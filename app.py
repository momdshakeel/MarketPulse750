"""MarketPulse 750 - All Scans demo.

A Streamlit rebuild of MarketPulse_all_scans_preview.html: sticky top bar with dropdown menus,
hero + six clickable scan cards, breadth & sector panels and single-scan views, all driven by the
saved scan in data/latest.csv. Run with:  streamlit run app.py
"""
import os
from datetime import datetime

import numpy as np
import pandas as pd
import streamlit as st

import nse500_rs_rating as m
import theme
import ui

st.set_page_config(page_title="MarketPulse 750 · All Scans", page_icon="📈", layout="wide",
                   initial_sidebar_state="collapsed")

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
ss = st.session_state

# ------------------------------------------------------------------ state
DEFAULTS = {"s_liquid": True, "s_cap": 500, "s_minrs": 1, "s_prefrs": m.PREFERRED_RS, "s_rsi": 50,
            "s_sector": [], "s_density": "Comfortable", "q": ""}
ss.setdefault("page", "home")
ss.setdefault("theme", "light")
ss.setdefault("menu_n", 0)                       # bumping this remounts the menus, which closes them
for _k, _v in DEFAULTS.items():
    ss.setdefault(_k, list(_v) if isinstance(_v, list) else _v)


def go(page):
    ss.page = page
    ss.menu_n += 1


def toggle_theme():
    ss.theme = "dark" if ss.theme == "light" else "light"


def reset_filters():
    for k, v in DEFAULTS.items():
        ss[k] = list(v) if isinstance(v, list) else v


def reload_data():
    load.clear()


# ------------------------------------------------------------------ data
@st.cache_data(show_spinner="Loading the saved scan…")
def load():
    return m.load_saved_results(DATA_DIR)


try:
    result, info = load()
except Exception as e:                        # noqa: BLE001
    st.error(f"Could not read the saved scan in `data/` ({e}). Run `python build_data.py` first.")
    st.stop()

as_of = pd.Timestamp(info["as_of"])
generated = datetime.fromisoformat(info["generated_at"])
n_universe = int(info.get("universe", len(result)))
n_liquid = int(result["Liquid"].sum())
cap_ok = bool(result["Market_Cap_Cr"].notna().mean() >= 0.5)


def b(frame, col):
    """A boolean column with blanks treated as False."""
    return frame[col].fillna(False).astype(bool) if col in frame.columns else pd.Series(False, index=frame.index)


# ------------------------------------------------------------------ filters -> scans
df = result
if ss.s_liquid:
    df = df[df["Liquid"]]
if cap_ok and ss.s_cap > 0:
    df = df[df["Market_Cap_Cr"] > ss.s_cap]
df = df[df["RS_Rating"] >= ss.s_minrs]
if ss.s_sector:
    df = df[df["Sector"].isin(ss.s_sector)]
if str(ss.q).strip():
    s_ = str(ss.q).strip().lower()
    df = df[df["Symbol"].str.lower().str.contains(s_, regex=False)
            | df["Company Name"].str.lower().str.contains(s_, regex=False, na=False)]

pref, rsi_min = int(ss.s_prefrs), int(ss.s_rsi)
S2 = m.STAGE_NAMES[2]
frames = {
    "top": df[b(df, "TT_Pass") & (df.RS_Rating >= pref) & b(df, "RS_Line_Near_High") & (df.RSI14 > rsi_min)],
    "trend": df[b(df, "TT_Pass")],
    "vcp": df[b(df, "VCP_Setup")].sort_values("Pct_To_Pivot"),
    "breakout": df[b(df, "Vol_Breakout")].sort_values(["Breakout_Days_Ago", "Breakout_Vol_x"], ascending=[True, False]),
    "stage1": df[b(df, "Stage1_Base")].sort_values("Base_Days", ascending=False),
    "blue": df[b(df, "RS_Blue_Dot") & (df.RS_Rating >= pref)],
}

# Momentum Leader: market gate + objective pre-conditions (same rules as the main app's momentum screen)
gate_ok = bool(result["Market_Trend_OK"].fillna(False).astype(bool).iloc[0]) if "Market_Trend_OK" in result else False
mom = df[(pd.to_numeric(df["Stage_Num"], errors="coerce") > 0)
         & (df["Pct_From_52W_High"] >= -25) & (df["Pct_Above_50SMA"] >= 0)
         & b(df, "Base_Forming") & (df["Base_Depth_%"] <= 20)
         & df["Pct_To_Pivot"].between(0, 10) & b(df, "RS_Line_Near_High")]
frames["momentum"] = (mom if gate_ok else mom.iloc[0:0]).sort_values(["Pct_To_Pivot", "RS_Rating"], ascending=[True, False])

# Master List: eleven confluence tags, liquid stocks only, ranked
ml = df[df["Liquid"]].copy()
tag_masks = {
    "Trend Template": b(ml, "TT_Pass"), "RS ≥ 80": ml.RS_Rating >= 80, "RS line near high": b(ml, "RS_Line_Near_High"),
    "RS line new high": b(ml, "RS_Line_New_High"), "Blue dot": b(ml, "RS_Blue_Dot"), "VCP setup": b(ml, "VCP_Setup"),
    "Volume breakout": b(ml, "Vol_Breakout"), "Stage 2": ml.Stage.eq(S2), "RS improving": b(ml, "RS_Improving"),
    "Base forming": b(ml, "Base_Forming"), "Top-5 sector": ml.Sector_Rank.le(5).fillna(False),
}
tags = pd.DataFrame(tag_masks)
ml["Confluence"] = tags.sum(axis=1).astype(int)
ml["Tag_List"] = [", ".join(tags.columns[row]) for row in tags.to_numpy(dtype=bool)]   # also fine for 0 rows
ml = ml.sort_values(["Confluence", "RS_Rating"], ascending=False)
ml.insert(0, "Rank", range(1, len(ml) + 1))
top20 = ml[ml.Stage.eq(S2)].head(20).copy()
top20["Rank"] = range(1, len(top20) + 1)

CAPITAL, N_HOLD = 1_000_000, 20
pf = top20.head(N_HOLD).copy()
if len(pf):
    each = CAPITAL / len(pf)
    pf["Weight_%"] = round(100 / len(pf), 1)
    pf["Qty"] = (each // pf["Close"]).astype(int)
    pf["Amount"] = (pf["Qty"] * pf["Close"]).round(0)

# ------------------------------------------------------------------ scan catalogue
HERO_DESC = {
    "top": f"Trend Template + RS ≥ {pref} + RS line near its high + RSI above {rsi_min}.",
    "momentum": "Market gate on, price within 25% of its 52-week high and above the 50-day average, a base ≤ 20% deep, "
                "0–10% below the pivot and the RS line near its high. Closest to the pivot first.",
    "trend": "All 8 Minervini conditions: price above the 50/150/200 SMA, 150 &gt; 200 SMA, 200 SMA rising, 30% above the "
             "52-week low, within 25% of the 52-week high, RS ≥ 70.",
    "vcp": "<b>Stage 2</b> stocks with 2+ successively tighter pullbacks (last one ≤ 10%), volume dried up over the last 10 "
           f"days and price 0–{m.VCP_NEAR_PIVOT:.0f}% below the <b>pivot</b>. Closest to the pivot first.",
    "breakout": f"Closed above the prior {m.BREAKOUT_LOOKBACK}-session high on <b>≥ {m.BREAKOUT_VOL_X}× the 50-day average "
                f"volume</b> in the last {m.BREAKOUT_RECENT_DAYS} sessions, after a base no deeper than {int(m.MAX_BASE_DEPTH * 100)}%.",
    "stage1": "<b>Stage 1</b> = price around a flat 150-day (30-week) average after a decline, with a sideways base forming. "
              "Early candidates: they become buyable only after a breakout into Stage 2. Longest bases first.",
    "blue": f"RS line at a 52-week high while price is still more than 2% below its own high (RS ≥ {pref}).",
}
MOM_COLS = ["Symbol", "RS_Rating", "Stage", "Pct_To_Pivot", "Pivot", "Close", "Base_Days", "Base_Depth_%",
            "Pct_From_52W_High", "RS_Line_Near_High", "Sector", "Company Name"]
SCANS = {   # key: icon, title, menu subtitle, hero card class, columns, default sort
    "top": ("★", "Top Picks", f"RS ≥ {pref} · trend · RS line", "hot", ui.COLS_DEFAULT, ("RS_Rating", -1)),
    "momentum": ("↗", "Momentum Leader", "Market gate · RS · near pivot", "", MOM_COLS, ("Pct_To_Pivot", 1)),
    "trend": ("✓", "Trend Template", "All 8 Minervini rules pass", "blue", ui.COLS_DEFAULT, ("RS_Rating", -1)),
    "vcp": ("◧", "VCP Setup", "Tight base · near pivot", "good", ui.COLS_PATTERN, ("Pct_To_Pivot", 1)),
    "breakout": ("↥", "Volume Breakout", f"Last {m.BREAKOUT_RECENT_DAYS} days · above average", "amber", ui.COLS_PATTERN, ("Breakout_Days_Ago", 1)),
    "stage1": ("🌱", "Stage 1 Bases", "Early setups · flat 30-week average", "", ui.COLS_PATTERN, ("Base_Days", -1)),
    "blue": ("●", "RS Blue Dot", "RS line at a new high", "muted", ui.COLS_DEFAULT, ("RS_Rating", -1)),
}
HERO_ORDER = [("top", "c1"), ("trend", "c2"), ("vcp", "c3"), ("breakout", "c4"), ("stage1", "c5"), ("blue", "c6")]
LIST_COLS = ["Rank", "Symbol", "Confluence", "RS_Rating", "Stage", "TT_Score", "Close", "Sector", "Tag_List", "Company Name"]
LISTS = {
    "top20": ("◎", "Top 20", "Stage 2 · most confluence tags", LIST_COLS, ("Rank", 1)),
    "master": ("▣", "Master List", "11 confluence tags · ranked", LIST_COLS, ("Rank", 1)),
    "portfolio": ("◫", "Model Portfolio", f"{N_HOLD} equal-weight holdings · ₹{CAPITAL / 1e5:.0f}L",
                  ["Symbol", "Company Name", "Sector", "RS_Rating", "Close", "Weight_%", "Qty", "Amount"], ("Amount", -1)),
}
LIST_FRAMES = {"top20": top20, "master": ml, "portfolio": pf}
COUNTS = {k: len(v) for k, v in frames.items()}


# ------------------------------------------------------------------ helpers
def card_button(key: str, html: str, page: str, label: str):
    """A card that is a real, whole-card-clickable Streamlit button (transparent button over HTML)."""
    with st.container(key=f"cb_{key}"):
        st.html(html)
        st.button(label, key=f"btn_{key}", on_click=go, args=(page,))


def table(frame, cols, sort, **kw):
    ui.table(frame, cols, sort, "Inter", ss.s_density, search_keys=["Symbol", "Company Name"], market_context=BREADTH, **kw)


def fmt_date(ts, with_year=True):
    return f"{ts:%-d %b %Y}" if with_year else f"{ts:%-d %b}"


BREADTH = m.market_breadth(result)
page = ss.page
active_nav = "nav_scans" if page == "home" or page.startswith("scan:") else ("nav_lists" if page.startswith("list:") else "")

# ------------------------------------------------------------------ CSS
st.markdown(theme.stylesheet(ss.theme, f"nav_{'scans' if active_nav == 'nav_scans' else 'lists'}_{ss.menu_n}" if active_nav else "")
        + "<style>[data-testid='stSidebar'],[data-testid='stSidebarCollapsedControl'],[data-testid='collapsedControl']{display:none!important}"
          ".tlink{display:inline-flex;align-items:center;gap:5px;color:var(--muted);font-weight:500;font-size:12.5px;text-decoration:none}"
          ".tlink:hover{color:var(--accent)}.tlink .li{color:var(--accent);font-weight:800;font-size:10.5px}</style>",
            unsafe_allow_html=True)

# ------------------------------------------------------------------ top bar
with st.container(key="topbar"):
    c = st.columns([2.5, 1.15, 1.6, 1.15, 4, 1.4, 0.5], vertical_alignment="center")
    c[0].html(theme.brand())

    with c[1]:
        with st.popover(f"All Scans · {len(SCANS)}", key=f"nav_scans_{ss.menu_n}", on_change="ignore"):
            with st.container(key="menu_scans"):
                st.html(theme.menu_head("All Scans", f"{len(SCANS)} scans"))
                card_button("menu_home", theme.menu_item("▦", "All Scans overview", "Six headline cards · breadth below",
                                                         active=page == "home"), "home", "Open overview")
                for k, (icon, title, sub, _cls, _cols, _sort) in SCANS.items():
                    card_button(f"menu_{k}", theme.menu_item(icon, title, sub, COUNTS[k], active=page == f"scan:{k}"),
                                f"scan:{k}", f"Open {title}")

    with c[2]:
        with st.popover(f"List & Portfolio · {len(LISTS)}", key=f"nav_lists_{ss.menu_n}", on_change="ignore"):
            with st.container(key="menu_lists"):
                st.html(theme.menu_head("List & Portfolio", f"{len(LISTS)} views"))
                for k, (icon, title, sub, _cols, _sort) in LISTS.items():
                    card_button(f"menu_l_{k}", theme.menu_item(icon, title, sub, len(LIST_FRAMES[k]), active=page == f"list:{k}"),
                                f"list:{k}", f"Open {title}")

    with c[3]:
        with st.popover("Settings · 5", key="nav_settings", on_change="ignore"):
            with st.container(key="menu_settings"):
                st.html('<div class="mega-top"><h3>Filters, data &amp; appearance</h3>'
                        '<p>Everything that used to live in the sidebar, grouped under one menu. '
                        'Changes apply instantly to every scan.</p></div>')
                g = st.columns(5)
                with g[0]:
                    st.html('<div class="mega-title"><span class="md"></span>Universe &amp; liquidity</div>'
                            '<p class="mega-sub">The pond you fish in, before any scan rule is applied.</p>')
                    st.toggle("Liquid stocks only", key="s_liquid",
                              help=f"Liquid = average daily traded value ≥ ₹{m.MIN_TRADED_VALUE_CR:.0f} cr over {m.LIQUIDITY_DAYS} sessions.")
                    st.number_input("Market cap above (₹ cr)", min_value=0, step=100, key="s_cap", disabled=not cap_ok,
                                    help="0 switches the filter off.")
                    st.html(f'<div class="mega-row"><span>Universe</span><b>{m.UNIVERSE_NAME}</b></div>'
                            f'<div class="mega-row"><span>Rated</span><b>{len(result):,} / {n_universe:,}</b></div>')
                with g[1]:
                    st.html('<div class="mega-title"><span class="md" style="background:var(--accent2)"></span>Rating &amp; momentum</div>'
                            '<p class="mega-sub">Relative strength, trend and the Top Picks thresholds.</p>')
                    st.slider("Minimum RS Rating", 1, 99, key="s_minrs")
                    st.slider("RS for Top Picks", 50, 99, key="s_prefrs")
                    st.slider("RSI above (Top Picks)", 0, 80, key="s_rsi")
                with g[2]:
                    st.html('<div class="mega-title"><span class="md" style="background:var(--warn)"></span>Sector &amp; search</div>'
                            '<p class="mega-sub">Narrow by group, then jump straight to a stock.</p>')
                    st.multiselect("Sector", sorted(result["Sector"].dropna().unique()), key="s_sector",
                                   placeholder="All sectors")
                    st.html(f'<div class="mega-row"><span>Stocks in current filter</span><b>{len(df):,}</b></div>'
                            '<div class="mega-row"><span>Search</span><b>top bar</b></div>')
                with g[3]:
                    st.html('<div class="mega-title"><span class="md" style="background:var(--good)"></span>Data status &amp; reset</div>'
                            '<p class="mega-sub">Know how fresh the numbers are, then start clean.</p>'
                            f'<div class="mega-row"><span>Prices as of</span><b>{fmt_date(as_of)}</b></div>'
                            f'<div class="mega-row"><span>Last updated</span><b>{generated:%H:%M} IST</b></div>'
                            f'<div class="mega-row"><span>Coverage</span><b>{len(result) / max(n_universe, 1) * 100:.1f}%</b></div>')
                    st.button("Reset filters", on_click=reset_filters, key="reset_btn", width="stretch")
                    st.button("🔄 Reload saved scan", on_click=reload_data, key="reload_btn", width="stretch")
                with g[4]:
                    st.html('<div class="mega-title"><span class="md" style="background:var(--bad)"></span>Appearance</div>'
                            '<p class="mega-sub">Theme and table density.</p>')
                    st.radio("Table density", ["Comfortable", "Compact"], key="s_density", horizontal=True)
                    st.html(f'<div class="mega-row"><span>Theme</span><b>{ss.theme.title()}</b></div>'
                            '<div class="mega-row"><span>Font</span><b>Inter</b></div>')
                st.html('<div class="mega-foot"><span class="dot"></span>Filters apply to scans and lists; '
                        'breadth and sector figures always use the liquid universe.</div>')

    c[4].text_input("Search", key="q", placeholder="Search any stock — symbol or company…", label_visibility="collapsed")
    c[5].html(theme.live_pill(f"Data to {fmt_date(as_of, False)}"))
    c[6].button("🌙" if ss.theme == "light" else "☀️", key="themebtn", on_click=toggle_theme,
                help="Switch light / dark theme")


# ------------------------------------------------------------------ pages
def render_home():
    desc = ("Seven scans refreshed together. Counts below follow the current filters; "
            "breadth and sector strength always use the <b>liquid universe</b>.")
    pills = [("As of", fmt_date(as_of), False), ("Updated", f"{generated:%-d %b, %H:%M} IST", False),
             (f"{len(result):,}", f"of {n_universe:,} stocks rated", False), (f"{n_liquid:,}", "liquid", True)]
    with st.container(key="today"):
        st.html(theme.hero_top(f"Today · data to {fmt_date(as_of)}", "All scans at a glance", desc, pills,
                               "Yahoo Finance end-of-day prices · liquid universe"))
        with st.container(key="todaylinks", horizontal=True):
            st.button("▣ Master List", key="tl_master", type="tertiary", on_click=go, args=("list:master",))
            st.button("◫ Model Portfolio", key="tl_pf", type="tertiary", on_click=go, args=("list:portfolio",))
            st.html('<a class="tlink" href="#breadth"><span class="li">↗</span>Breadth &amp; Sectors</a>')
        with st.container(key="kpis"):
            cols = st.columns(6)
            for col, (k, cls) in zip(cols, HERO_ORDER):
                icon, title, _sub, _c, _cc, _s = SCANS[k]
                sub = {"top": f"RS ≥ {pref} · trend · RS line", "trend": "8 rules pass", "vcp": "tight · near pivot",
                       "breakout": f"last {m.BREAKOUT_RECENT_DAYS} days", "stage1": "early setups",
                       "blue": "RS line leads"}[k]
                label = {"vcp": "VCP Setups", "breakout": "Volume Breakouts"}.get(k, title)
                css = {"top": "hot", "trend": f"{cls} blue", "vcp": f"{cls} good", "breakout": f"{cls} amber",
                       "stage1": cls, "blue": f"{cls} muted"}[k]
                with col:
                    card_button(f"kpi_{k}", theme.kpi_card(css, icon, label, f"{COUNTS[k]:,}", sub), f"scan:{k}", f"Open {title}")

    # ---- breadth & sectors
    groups = m.sector_strength(result, min_stocks=3)
    h1, h2 = st.columns([6, 1], vertical_alignment="bottom")
    h1.html(theme.section_head("Market internals", "Breadth & Sectors",
                               "Participation across the liquid universe, followed by relative strength by sector. "
                               "These figures ignore the scan filters.",
                               theme.chip(f"Liquid only · {BREADTH['stocks']:,}", True) + theme.chip(f"As of {fmt_date(as_of)}"))
            .replace('<div class="section-head">', '<div class="section-head" id="breadth">'))
    h2.download_button("⬇ CSV", groups.to_csv(index=False).encode("utf-8"), file_name=f"marketpulse_sectors_{as_of.date()}.csv",
                       mime="text/csv", key="dl_sectors", width="content")

    state = BREADTH["market_state"]
    lead = ", ".join(groups.head(2)["Group"]) if len(groups) >= 2 else "a few groups"
    head = {"Supportive": "Broad participation.", "Weak": "Narrow and weak.", "Mixed": "Mixed, not broad."}.get(state, state)
    note = (f"<b>{head}</b> {BREADTH['pct_above_200']:.0f}% of liquid stocks sit above their 200-day average and "
            f"{BREADTH['pct_above_50']:.0f}% above the 50-day. Leadership is concentrated in {lead}.")
    a, z = st.columns([1.42, 1])
    a.html(theme.breadth_panel(BREADTH))
    z.html(theme.signals_panel(BREADTH, note))

    # ---- momentum leader panel
    mom_frame = frames["momentum"]
    with st.container(key="panel_momentum"):
        st.html(theme.panel_head("Momentum Leader", f"· {min(12, len(mom_frame))} of {len(mom_frame)} stocks shown",
                                 theme.badge("Market gate ✓ · pivot ≤ 10%" if gate_ok else "Market gate off", "good" if gate_ok else "warn")))
        table(mom_frame.head(12), MOM_COLS, ("Pct_To_Pivot", 1))
        st.html(theme.table_foot("Click a column to sort · search matches symbol or company name"))
        st.button("Open the full Momentum Leader list →", key="open_mom", on_click=go, args=("scan:momentum",))

    # ---- sector strength panel
    liquid = result[result["Liquid"] & result["Sector"].notna()]
    rot = liquid.groupby("Sector").agg(rs3=("RS_Excess_3M_%", "median"), imp=("RS_Improving", "mean"),
                                       n=("Symbol", "size")).dropna()
    rot = rot[rot.n >= 3]
    quad = np.select([(rot.rs3 >= 0) & (rot.imp >= .5), (rot.rs3 < 0) & (rot.imp >= .5), (rot.rs3 >= 0) & (rot.imp < .5)],
                     ["Leading", "Improving", "Weakening"], default="Lagging")
    counts = pd.Series(quad).value_counts().to_dict()
    with st.container(key="panel_sector"):
        st.html(theme.panel_head("Sector strength", f"· {len(groups)} sectors", theme.badge("Ranked by score")))
        st.html('<div class="panel-body" style="padding-bottom:0">' + theme.quad_band(counts) + "</div>")
        ui.table(groups, ui.COLS_SECTOR_STRENGTH, ("Rank", 1), "Inter", ss.s_density, titles={"Group": "Sector"},
                 search_keys=["Group"], search_label="Search sector")
        st.html(theme.table_foot("Score = 50% median RS Rating · 25% share with RS ≥ 80 · 25% share passing the Trend Template"))


def render_view(kicker, icon, title, desc, frame, cols, sort, meta, key):
    st.button("← Back to overview", key="back_btn", on_click=go, args=("home",))
    with st.container(key="panel_view"):
        st.html(theme.view_top(kicker, title, desc, meta))
        table(frame, cols, sort)
        st.html(theme.table_foot("Click a column to sort · the table search filters this view"))
        if len(frame):
            st.download_button("⬇ Download CSV", frame.to_csv(index=False).encode("utf-8"),
                               file_name=f"marketpulse_{key}_{as_of.date()}.csv", mime="text/csv", key=f"dl_{key}")


if page == "home":
    render_home()
elif page.startswith("scan:"):
    k = page.split(":", 1)[1]
    icon, title, sub, _cls, cols, sort = SCANS[k]
    render_view("All Scans", icon, title, HERO_DESC[k], frames[k], cols, sort,
                theme.badge(f"{COUNTS[k]:,} stocks", "good") + theme.badge(f"As of {fmt_date(as_of)}"), k)
elif page.startswith("list:"):
    k = page.split(":", 1)[1]
    icon, title, sub, cols, sort = LISTS[k]
    desc = {"top20": "The 20 best Stage 2 stocks by number of confluence tags, then RS Rating.",
            "master": "Every liquid stock in the current filter with the 11 confluence tags it satisfies, ranked by tag count then RS.",
            "portfolio": f"Equal-weight model basket of the Top 20 for a hypothetical ₹{CAPITAL:,.0f}. "
                         "Quantities are whole shares at the latest close. Illustrative only, not advice."}[k]
    frame = LIST_FRAMES[k]
    extra = ""
    if k == "portfolio" and len(frame):
        extra = theme.badge(f"Invested ₹{frame['Amount'].sum():,.0f}", "good") + theme.badge(f"Cash ₹{CAPITAL - frame['Amount'].sum():,.0f}")
    render_view("List & Portfolio", icon, title, desc, frame, cols, sort,
                theme.badge(f"{len(frame):,} stocks", "good") + extra, k)
else:
    go("home")

st.html(theme.footer(f"{generated:%-d %b %Y, %H:%M} IST", fmt_date(as_of)))
