"""Look & feel of the demo: CSS ported from MarketPulse_all_scans_preview.html and
small HTML builders. Streamlit supplies the behaviour; this file supplies the skin."""
from html import escape as esc

LIGHT_VARS = """
:root{
  --bg:#f4f7fc; --surface:#ffffff; --surface2:#eef3fa; --text:#101c30;
  --muted:#60728d; --line:#d9e3f0; --accent:#0284c7; --accent2:#7c3aed;
  --good:#059669; --bad:#e11d48; --warn:#b45309;
  --shadow:0 14px 38px rgba(16,28,48,.10); --shadow-sm:0 3px 12px rgba(16,28,48,.05);
  --glow:rgba(2,132,199,.12);
  --chart1:#16a36a; --chart2:#3b82f6; --chart3:#9299a6; --chart4:#e6a323; --chart5:#dc4c5a;
  color-scheme:light;
}"""

DARK_VARS = """
:root{
  --bg:#0a1120; --surface:#111c2e; --surface2:#18273e; --text:#e8f0ff;
  --muted:#96a9c6; --line:#2a3d5c; --accent:#22d3ee; --accent2:#a78bfa;
  --good:#34d399; --bad:#fb7185; --warn:#fbbf24;
  --shadow:0 16px 42px rgba(0,0,0,.44); --shadow-sm:0 3px 12px rgba(0,0,0,.26);
  --glow:rgba(34,211,238,.14);
  --chart1:#16a36a; --chart2:#3b82f6; --chart3:#9299a6; --chart4:#e6a323; --chart5:#dc4c5a;
  color-scheme:dark;
}"""

BASE_CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root{--font:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Arial,sans-serif;
  --display:'Space Grotesk','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
  --navh:66px;--maxw:1560px;--r:18px}

/* ---------- Streamlit chrome off ---------- */
header[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],
[data-testid="stStatusWidget"],[data-testid="stAppDeployButton"],footer,#MainMenu{display:none!important}
.stApp{
  background-color:var(--bg)!important;
  background-image:
    radial-gradient(1100px 560px at 8% -14%, color-mix(in srgb,var(--accent) 8%,transparent), transparent 64%),
    radial-gradient(900px 460px at 94% -10%, color-mix(in srgb,var(--accent2) 7%,transparent), transparent 62%)!important;
  background-attachment:fixed;
  color:var(--text)!important;font-family:var(--font)!important;font-size:14px;-webkit-font-smoothing:antialiased;
}
.stApp *{font-family:var(--font)}
[data-testid="stIconMaterial"],.material-symbols-rounded{font-family:'Material Symbols Rounded'!important}
[data-testid="stMainBlockContainer"],.block-container{max-width:var(--maxw)!important;padding:0 22px 40px!important}
[data-testid="stMain"] [data-testid="stVerticalBlock"]{gap:.9rem}
[data-testid="stElementContainer"]:has([data-testid="stMarkdown"] style),
[data-testid="stElementContainer"]:has([data-testid="stHtml"] style){display:none!important}
.stApp h1,.stApp h2,.stApp h3{font-family:var(--display)!important;color:var(--text)}
.stApp a{color:var(--accent)}

/* ---------- top bar ---------- */
.st-key-topbar{
  position:sticky;top:0;z-index:60;margin:0 -22px;padding:0 22px;
  background:color-mix(in srgb,var(--bg) 88%,transparent);
  -webkit-backdrop-filter:saturate(180%) blur(14px);backdrop-filter:saturate(180%) blur(14px);
  border-bottom:1px solid var(--line);
}
.st-key-topbar [data-testid="stHorizontalBlock"]{flex-wrap:nowrap!important;gap:10px;min-height:var(--navh);align-items:center}
.st-key-topbar [data-testid="stColumn"]{width:auto!important;flex:0 0 auto!important;min-width:0!important}
.st-key-topbar [data-testid="stColumn"]:has(.st-key-q){flex:1 1 auto!important}
.st-key-topbar [data-testid="stVerticalBlock"]{gap:0}
.brand{display:flex;align-items:center;gap:10px;min-width:0;flex:none}
.logo-tile{width:38px;height:38px;flex:none;border-radius:11px;display:grid;place-items:center;
  background:linear-gradient(135deg,var(--accent),var(--accent2));
  box-shadow:0 6px 16px var(--glow),inset 0 1px 0 rgba(255,255,255,.35)}
.logo-tile svg{width:22px;height:22px;display:block}
.brandtext{display:flex;flex-direction:column;gap:3px;min-width:0}
.wordmark{font-family:var(--display);font-weight:700;font-size:18px;letter-spacing:-.025em;line-height:1;white-space:nowrap;color:var(--text)}
.wordmark b{font-weight:700;background:linear-gradient(90deg,var(--accent),var(--accent2));
  -webkit-background-clip:text;background-clip:text;color:transparent}
.wordmark .num{font-weight:600;color:var(--muted);letter-spacing:-.01em;margin-left:1px}
.tagline{font-size:10.5px;line-height:1;color:var(--muted);font-weight:500;letter-spacing:.01em;white-space:nowrap}

/* nav pills = st.popover triggers */
[class*="st-key-nav_"] button{
  height:38px;min-height:38px;padding:0 14px;border:0!important;border-radius:999px;background:transparent!important;
  color:var(--muted)!important;font-size:13px;font-weight:650;box-shadow:none!important;white-space:nowrap;
}
[class*="st-key-nav_"] button p{font-size:13px;font-weight:650;color:inherit!important}
[class*="st-key-nav_"] button:hover{background:var(--surface2)!important;color:var(--text)!important}
[class*="st-key-nav_"] button svg{color:inherit;opacity:.7}
.nav-active button{color:var(--accent)!important;background:color-mix(in srgb,var(--accent) 11%,transparent)!important}

/* search pill */
.st-key-q [data-baseweb="input"],.st-key-q [data-baseweb="base-input"]{
  border-radius:999px!important;height:40px;background:var(--surface2)!important;border:1px solid var(--line)!important;
  max-width:440px;margin-left:auto}
.st-key-q [data-baseweb="input"]:focus-within{background:var(--surface)!important;border-color:var(--accent)!important;box-shadow:0 0 0 4px var(--glow)}
[data-testid="stTextInputRootElement"]{background:var(--surface2)!important;border-color:var(--line)!important;border-radius:999px}
.st-key-q input{font-size:12.5px;font-weight:500;padding-left:14px!important}
.st-key-q input::placeholder{color:var(--muted)!important;opacity:.9}

/* status + theme + icon buttons */
.live{display:inline-flex;align-items:center;gap:7px;height:34px;padding:0 11px;border:1px solid var(--line);
  border-radius:999px;background:var(--surface2);color:var(--muted);font-size:11px;font-weight:650;white-space:nowrap}
.live .dot{width:7px;height:7px;border-radius:50%;background:var(--good);
  box-shadow:0 0 0 3px color-mix(in srgb,var(--good) 18%,transparent);animation:lpulse 2.2s ease-out infinite}
@keyframes lpulse{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--good) 45%,transparent)}
  70%{box-shadow:0 0 0 7px transparent}100%{box-shadow:0 0 0 0 transparent}}
.st-key-themebtn button{width:38px;height:38px;min-height:38px;padding:0;border-radius:11px;border:1px solid var(--line)!important;
  background:var(--surface)!important;color:var(--text)!important;font-size:15px;box-shadow:none!important}
.st-key-themebtn button:hover{border-color:var(--accent)!important;color:var(--accent)!important}

.st-key-open_mom{padding:0 16px 14px}

/* ---------- popover menus ---------- */
[data-testid="stPopoverBody"]{
  background:var(--surface)!important;color:var(--text);border:1px solid var(--line)!important;border-radius:14px!important;
  box-shadow:var(--shadow)!important;padding:8px!important;max-height:calc(100vh - 90px);overflow:auto}
[data-testid="stPopoverBody"]:has(.st-key-menu_scans),[data-testid="stPopoverBody"]:has(.st-key-menu_lists){width:382px}
[data-testid="stPopoverBody"]:has(.st-key-menu_settings){width:min(1180px,96vw)!important;max-width:min(1180px,96vw)!important;
  padding:18px 20px 14px!important;transform:translate(calc((100vw - min(1180px,96vw))/2),56px)!important}
.menu-head{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 9px 7px;
  border-bottom:1px solid var(--line);margin-bottom:5px;color:var(--muted);font-size:10px;font-weight:800;
  letter-spacing:.12em;text-transform:uppercase}
.menu-head span{letter-spacing:0;text-transform:none;font-weight:600;font-size:10.5px;opacity:.85}
.menu-item{display:flex;align-items:center;gap:10px;padding:8px 9px;border-radius:9px;color:var(--text);
  transition:background .13s ease,color .13s ease}
.menu-item .mi{width:28px;height:28px;flex:none;border-radius:8px;display:grid;place-items:center;
  background:color-mix(in srgb,var(--accent) 9%,var(--surface2));color:var(--accent);font-size:12px;font-weight:800}
.menu-item .mt{display:flex;flex-direction:column;gap:1px;min-width:0}
.menu-item .mt b{font-size:12.5px;font-weight:650;line-height:1.2}
.menu-item .mt small{font-size:10.5px;color:var(--muted);line-height:1.25}
.menu-item .mcount{margin-left:auto;flex:none;min-width:24px;height:20px;padding:0 6px;border-radius:999px;
  display:inline-grid;place-items:center;background:var(--surface2);border:1px solid var(--line);
  color:var(--muted);font-size:9.5px;font-weight:800;font-variant-numeric:tabular-nums}
.menu-item.active{background:color-mix(in srgb,var(--accent) 8%,transparent)}
[class*="st-key-cb_menu"]:hover .menu-item{background:var(--surface2);color:var(--accent)}
[class*="st-key-menu_"] [data-testid="stVerticalBlock"]{gap:2px}

/* ---------- overlay-button cards (whole card clickable) ---------- */
[class*="st-key-cb_"]{position:relative}
[class*="st-key-cb_"] [data-testid="stVerticalBlock"]{gap:0}
[class*="st-key-cb_"] [data-testid="stElementContainer"]:has(button){position:absolute!important;inset:0;z-index:5;width:100%!important;height:100%!important;margin:0!important}
[class*="st-key-cb_"] [data-testid="stButton"],[class*="st-key-cb_"] [data-testid="stButton"] button{width:100%;height:100%;min-height:0;padding:0}
[class*="st-key-cb_"] button{opacity:0;cursor:pointer;border:0;background:transparent}

/* ---------- hero (today) ---------- */
.st-key-today{position:relative;overflow:hidden;isolation:isolate;border:1px solid var(--line);border-radius:22px;
  background:linear-gradient(150deg,var(--surface) 28%,color-mix(in srgb,var(--surface2) 76%,var(--surface)));
  box-shadow:var(--shadow);padding:20px 20px 18px;margin-top:24px}
.st-key-today:before{content:"";position:absolute;z-index:-1;right:-90px;top:-130px;width:430px;height:330px;border-radius:50%;
  background:radial-gradient(closest-side,color-mix(in srgb,var(--accent) 16%,transparent),transparent 72%),
             radial-gradient(closest-side at 70% 60%,color-mix(in srgb,var(--accent2) 13%,transparent),transparent 72%);
  filter:blur(4px);pointer-events:none}
.today-top{display:flex;align-items:flex-start;justify-content:space-between;gap:22px}
.today-copy{min-width:0}
.eyebrow{display:inline-flex;align-items:center;gap:7px;padding:5px 10px;border-radius:999px;
  border:1px solid color-mix(in srgb,var(--accent) 24%,var(--line));background:color-mix(in srgb,var(--accent) 8%,transparent);
  color:var(--accent);font-size:9.5px;font-weight:800;letter-spacing:.11em;text-transform:uppercase;white-space:nowrap}
.eyebrow .dot{width:6px;height:6px;border-radius:50%;background:var(--good);box-shadow:0 0 0 3px color-mix(in srgb,var(--good) 17%,transparent)}
.today h1{font-family:var(--display)!important;font-size:clamp(27px,2.7vw,37px);line-height:1.04;letter-spacing:-.045em;
  font-weight:700;margin:10px 0 5px;padding:0;color:var(--text)}
.today .desc{color:var(--muted);font-size:13px;line-height:1.48;max-width:760px;margin:0}
.today .desc b{color:var(--text);font-weight:700}
.status-card{max-width:620px;min-width:300px;padding:12px;border:1px solid var(--line);border-radius:14px;
  background:color-mix(in srgb,var(--surface) 72%,transparent);box-shadow:var(--shadow-sm)}
.status-k{font-size:9.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:0 0 8px}
.status-sub{margin-top:8px;font-size:10px;color:var(--muted);opacity:.85}
.pills{display:flex;flex-wrap:wrap;gap:7px}
.pill{display:inline-flex;align-items:center;gap:5px;padding:5px 10px;border-radius:999px;border:1px solid var(--line);
  background:color-mix(in srgb,var(--surface) 86%,transparent);color:var(--muted);font-size:10.5px;box-shadow:var(--shadow-sm);white-space:nowrap}
.pill b{color:var(--text);font-weight:750}
.pill.ok{color:var(--good);border-color:color-mix(in srgb,var(--good) 34%,var(--line));background:color-mix(in srgb,var(--good) 7%,var(--surface))}
.pill.ok b{color:var(--good)}

/* quick links under the hero copy (real buttons) */
.st-key-todaylinks{margin-top:-4px}
.st-key-todaylinks [data-testid="stHorizontalBlock"]{gap:6px 18px;flex-wrap:wrap!important}
.st-key-todaylinks [data-testid="stColumn"]{width:auto!important;flex:0 0 auto!important;min-width:0!important}
.st-key-todaylinks button{padding:0;min-height:0;height:auto;border:0!important;background:transparent!important;box-shadow:none!important;
  color:var(--muted)!important;font-size:12.5px;font-weight:500}
.st-key-todaylinks button:hover{color:var(--accent)!important}
.st-key-todaylinks button p{font-size:12.5px;color:inherit!important}

/* KPI grid */
.st-key-kpis [data-testid="stHorizontalBlock"]{display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px}
.st-key-kpis [data-testid="stColumn"]{width:auto!important;min-width:0!important;flex:none!important}
.kpi{position:relative;overflow:hidden;min-width:0;padding:12px 11px 11px 14px;border:1px solid var(--line);border-radius:14px;
  background:linear-gradient(155deg,var(--surface),color-mix(in srgb,var(--surface2) 82%,var(--surface)));
  box-shadow:var(--shadow-sm);transition:transform .18s ease,box-shadow .18s ease}
[class*="st-key-cb_kpi"]:hover .kpi{transform:translateY(-2px);box-shadow:var(--shadow)}
.kpi:before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:linear-gradient(180deg,var(--accent),var(--accent2))}
.kpi.c2:before{background:linear-gradient(180deg,var(--chart2),var(--accent))}
.kpi.c3:before{background:linear-gradient(180deg,var(--good),var(--chart2))}
.kpi.c4:before{background:linear-gradient(180deg,var(--chart4),var(--chart5))}
.kpi.c5:before{background:linear-gradient(180deg,var(--chart1),var(--chart4))}
.kpi.c6:before{background:linear-gradient(180deg,var(--chart3),var(--accent2))}
.kpi .ic{position:absolute;right:8px;top:8px;width:25px;height:25px;border-radius:8px;background:var(--glow);display:grid;place-items:center;font-size:11px}
.kpi .l{font-size:9px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-right:24px}
.kpi .v{font-size:24px;font-weight:800;line-height:1.08;letter-spacing:-.035em;margin-top:6px;color:var(--text)}
.kpi .s{font-size:9.5px;color:var(--muted);margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kpi.hot .v{color:var(--accent)}.kpi.good .v{color:var(--good)}.kpi.blue .v{color:var(--chart2)}
.kpi.amber .v{color:var(--chart4)}.kpi.muted .v{color:var(--muted)}

/* ---------- sections & panels ---------- */
.section-head{display:flex;align-items:flex-end;justify-content:space-between;gap:18px;flex-wrap:wrap;margin:10px 0 2px}
.section-kicker{font-size:9.5px;font-weight:800;letter-spacing:.15em;text-transform:uppercase;color:var(--accent)}
.section-head h2{font-family:var(--display)!important;font-size:clamp(21px,2vw,27px);letter-spacing:-.035em;line-height:1.1;margin:5px 0 4px;padding:0;font-weight:700}
.section-head p{color:var(--muted);font-size:12.5px;line-height:1.45;margin:0;max-width:720px}
.chip{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 10px;border-radius:999px;border:1px solid var(--line);
  background:var(--surface);color:var(--muted);font-size:10.5px;font-weight:650;white-space:nowrap}
.chip .dot{width:6px;height:6px;border-radius:50%;background:var(--accent)}
.chip.good{color:var(--good);border-color:color-mix(in srgb,var(--good) 30%,var(--line))}.chip.good .dot{background:var(--good)}
.section-tools{display:flex;align-items:center;gap:8px;flex-wrap:wrap}

.panel{border:1px solid var(--line);border-radius:var(--r);background:var(--surface);box-shadow:var(--shadow);overflow:hidden;min-width:0}
.panel-head{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:13px 16px;border-bottom:1px solid var(--line);flex-wrap:wrap}
.panel-title{font-size:11.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);display:flex;align-items:center;gap:7px}
.panel-title .tick{width:7px;height:7px;border-radius:2px;background:var(--accent)}
.panel-title span.sub{color:var(--muted);font-weight:500;font-size:10.5px;letter-spacing:0;text-transform:none}
.panel-body{padding:14px 16px 15px}
.badge{display:inline-flex;align-items:center;gap:5px;padding:3px 8px;border-radius:999px;font-size:9.5px;font-weight:750;
  border:1px solid var(--line);background:var(--surface2);color:var(--muted);white-space:nowrap}
.badge.good{color:var(--good);border-color:color-mix(in srgb,var(--good) 32%,var(--line));background:color-mix(in srgb,var(--good) 8%,transparent)}
.badge.warn{color:var(--warn);border-color:color-mix(in srgb,var(--warn) 32%,var(--line));background:color-mix(in srgb,var(--warn) 8%,transparent)}
.badge.bad{color:var(--bad);border-color:color-mix(in srgb,var(--bad) 32%,var(--line));background:color-mix(in srgb,var(--bad) 8%,transparent)}

/* keyed containers that act as panels around Streamlit elements (tables) */
[class*="st-key-panel_"]{border:1px solid var(--line);border-radius:var(--r);background:var(--surface);box-shadow:var(--shadow);overflow:hidden;gap:0!important}
[class*="st-key-panel_"] [data-testid="stVerticalBlock"]{gap:0}
[class*="st-key-panel_"] .panel-head{border-radius:0}
[class*="st-key-panel_"] [data-testid="stElementContainer"]:has(iframe){padding:13px 16px 0}
.table-foot{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 16px 14px;color:var(--muted);font-size:10.5px;flex-wrap:wrap}
.demo-note{display:inline-flex;align-items:center;gap:6px}.demo-note .dot{width:6px;height:6px;border-radius:50%;background:var(--accent2)}

/* breadth */
.breadth-top{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;flex-wrap:wrap}
.breadth-top .big{font-family:var(--display);font-size:22px;letter-spacing:-.03em;line-height:1.05;color:var(--text)}
.breadth-top .sub{font-size:10.5px;color:var(--muted);margin-top:2px}
.advbar{display:flex;height:12px;border-radius:999px;overflow:hidden;background:var(--line);margin:12px 0 7px}
.advbar i{display:block;height:100%}
.advbar .adv{background:linear-gradient(90deg,color-mix(in srgb,var(--good) 72%,var(--chart1)),var(--good))}
.advbar .unch{background:var(--chart3);opacity:.55}
.advbar .dec{background:linear-gradient(90deg,var(--chart5),var(--bad))}
.adv-legend{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:2px 0 15px}
.adv-legend .al{padding:8px 10px;border:1px solid var(--line);border-radius:10px;background:var(--surface2);min-width:0}
.adv-legend .al small{display:block;font-size:9px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:750}
.adv-legend .al b{display:block;font-size:16px;line-height:1.1;margin-top:2px;letter-spacing:-.02em;color:var(--text)}
.adv-legend .al.g b{color:var(--good)}.adv-legend .al.r b{color:var(--bad)}
.adv-legend .al span{font-size:9.5px;color:var(--muted)}
.meters{display:grid;gap:9px}
.meter .top{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:11px;font-weight:600}
.meter .top span{color:var(--muted);font-weight:500;font-size:10px}.meter .top b{font-variant-numeric:tabular-nums;font-weight:750}
.meter .track{height:6px;border-radius:999px;background:var(--surface2);overflow:hidden;margin-top:4px;border:1px solid color-mix(in srgb,var(--line) 60%,transparent)}
.meter .fill{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,var(--accent),var(--accent2))}
.meter .fill.g{background:linear-gradient(90deg,var(--chart1),var(--good))}
.meter .fill.a{background:linear-gradient(90deg,var(--chart4),var(--chart5))}
.signal-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.signal{padding:10px 11px;border:1px solid var(--line);border-radius:11px;background:var(--surface2);min-width:0}
.signal .sl{font-size:9px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.signal .sv{font-size:21px;font-weight:800;letter-spacing:-.03em;line-height:1.1;margin-top:5px;color:var(--text)}
.signal .ss{font-size:9.5px;color:var(--muted);margin-top:2px}
.signal.g .sv{color:var(--good)}.signal.r .sv{color:var(--bad)}.signal.a .sv{color:var(--chart4)}.signal.b .sv{color:var(--chart2)}
.market-note{display:flex;gap:9px;align-items:flex-start;margin-top:10px;padding:10px 11px;border:1px solid color-mix(in srgb,var(--accent) 22%,var(--line));
  border-radius:11px;background:color-mix(in srgb,var(--accent) 6%,var(--surface2));color:var(--muted);font-size:10.5px;line-height:1.42}
.market-note .mi{width:20px;height:20px;flex:none;border-radius:6px;display:grid;place-items:center;background:var(--glow);color:var(--accent);font-size:10px}
.market-note b{color:var(--text)}
.quad-band{display:flex;flex-wrap:wrap;gap:7px;margin:0}
.quad{display:inline-flex;align-items:center;gap:8px;padding:6px 10px;border-radius:9px;border:1px solid var(--line);background:var(--surface2);font-size:10.5px;color:var(--muted)}
.quad b{color:var(--text);font-size:12px;font-weight:800}
.quad i{width:7px;height:7px;border-radius:50%;background:var(--chart1)}
.quad.im i{background:var(--chart2)}.quad.we i{background:var(--chart4)}.quad.la i{background:var(--chart5)}

/* ---------- scan view ---------- */
.st-key-panel_view{padding:0}
.view-top{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:16px 16px 4px}
.view-copy{min-width:0;flex:1 1 420px}
.view-kicker{display:flex;align-items:center;gap:7px;font-size:9.5px;font-weight:800;letter-spacing:.15em;text-transform:uppercase;color:var(--accent)}
.view-kicker .dot{width:6px;height:6px;border-radius:50%;background:var(--accent)}
.view-title{font-family:var(--display)!important;font-size:clamp(23px,2.4vw,31px);letter-spacing:-.035em;line-height:1.07;margin:6px 0 4px;padding:0;font-weight:700;color:var(--text)}
.view-desc{margin:0;color:var(--muted);font-size:12.5px;line-height:1.5;max-width:760px}
.view-desc b{color:var(--text)}
.view-meta{display:flex;align-items:center;gap:7px;flex-wrap:wrap;justify-content:flex-end}

/* ---------- native widgets that stay visible ---------- */
.stApp [data-testid="stWidgetLabel"] p,.stApp label p{color:var(--muted)!important;font-size:12px;font-weight:600}
.stApp [data-baseweb="input"],.stApp [data-baseweb="base-input"],.stApp [data-baseweb="select"]>div{
  background:var(--surface2)!important;border-color:var(--line)!important;color:var(--text)!important}
.stApp input,.stApp textarea{color:var(--text)!important;-webkit-text-fill-color:var(--text)!important;background:transparent!important}
.stApp [data-baseweb="select"] *{color:var(--text)!important}
[data-baseweb="popover"] [data-baseweb="menu"],[data-baseweb="popover"] ul{background:var(--surface)!important}
[data-baseweb="popover"] li{color:var(--text)!important}
[data-baseweb="popover"] li:hover{background:var(--surface2)!important}
.stApp [data-baseweb="tag"]{background:color-mix(in srgb,var(--accent) 14%,var(--surface2))!important}
.stApp [data-baseweb="tag"] *{color:var(--text)!important}
.stApp [data-testid="stThumbValue"],.stApp [data-testid="stTickBarMin"],.stApp [data-testid="stTickBarMax"]{color:var(--muted)!important}
.stApp [data-baseweb="slider"] [role="slider"]{background:var(--accent)!important}
.stApp [data-testid="stToggle"] label p,.stApp [data-testid="stRadio"] label p{color:var(--text)!important}
.stApp .stButton>button,.stApp .stDownloadButton>button{border-radius:9px;border:1px solid var(--line);background:var(--surface);color:var(--text);font-weight:650;font-size:11px}
.stApp .stButton>button:hover,.stApp .stDownloadButton>button:hover{border-color:var(--accent);color:var(--accent)}
.stApp [data-testid="stCaptionContainer"],.stApp [data-testid="stCaptionContainer"] p{color:var(--muted)!important}
.stApp [data-testid="stNumberInput"] button{background:var(--surface2)!important;color:var(--text)!important}

/* settings mega panel */
.mega-top h3{font-family:var(--display);font-size:17px;letter-spacing:-.02em;margin:0 0 3px;color:var(--text)}
.mega-top p{margin:0 0 12px;color:var(--muted);font-size:12px}
.mega-title{display:flex;align-items:center;gap:7px;font-size:11.5px;font-weight:750;line-height:1.25;margin-bottom:3px;color:var(--text)}
.mega-title .md{width:7px;height:7px;border-radius:50%;flex:none;background:var(--accent)}
.mega-sub{font-size:10.5px;color:var(--muted);line-height:1.4;margin:0 0 6px;min-height:29px}
.mega-row{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:6px 0;border-top:1px dashed color-mix(in srgb,var(--line) 82%,transparent);font-size:11.5px;color:var(--muted)}
.mega-row b{color:var(--text);font-weight:650;font-size:11.5px;text-align:right}
.mega-foot{display:flex;align-items:center;gap:7px;margin-top:10px;padding-top:10px;border-top:1px solid var(--line);color:var(--muted);font-size:11px}
.mega-foot .dot{width:6px;height:6px;border-radius:50%;background:var(--accent2)}
[data-testid="stPopoverBody"]:has(.st-key-menu_settings) [data-testid="stColumn"]{
  padding:10px 12px;border:1px solid var(--line);border-radius:13px;
  background:linear-gradient(160deg,var(--surface),color-mix(in srgb,var(--surface2) 68%,var(--surface)))}

/* ---------- footer ---------- */
.site-foot{margin:34px -22px 0;border-top:1px solid var(--line);background:color-mix(in srgb,var(--surface) 72%,var(--bg))}
.foot-in{max-width:var(--maxw);margin:0 auto;padding:26px 22px 46px;color:var(--muted);font-size:12.5px;line-height:1.62}
.foot-in b{color:var(--text);font-weight:750}
.foot-credit{margin-top:8px}.foot-meta{margin-top:9px;font-size:11.5px}.foot-meta .sep{opacity:.45;margin:0 6px}
.foot-copy{margin-top:16px;padding-top:14px;border-top:1px solid var(--line);font-size:11.5px;opacity:.85}

/* ---------- responsive ---------- */
@media (max-width:1380px){.kpi .v{font-size:22px}}
@media (max-width:1180px){
    .st-key-kpis [data-testid="stHorizontalBlock"]{grid-template-columns:repeat(3,minmax(0,1fr))}
}
@media (max-width:980px){
  [data-testid="stColumn"]:has(.st-key-q){display:none}
  .st-key-today [data-testid="stHorizontalBlock"]{flex-wrap:wrap}
  .today-top{flex-direction:column;gap:14px}.status-card{max-width:none;width:100%;min-width:0}
}
@media (max-width:760px){
  :root{--navh:58px}
  .st-key-topbar [data-testid="stHorizontalBlock"]{flex-wrap:wrap!important;row-gap:0;min-height:0;padding:8px 0 6px}
  .st-key-topbar [data-testid="stColumn"]:nth-child(1){flex:1 1 calc(100% - 56px)!important;order:1}
  .st-key-topbar [data-testid="stColumn"]:nth-child(7){order:2}
  .st-key-topbar [data-testid="stColumn"]:nth-child(2),.st-key-topbar [data-testid="stColumn"]:nth-child(3),
  .st-key-topbar [data-testid="stColumn"]:nth-child(4){order:3}
  .st-key-topbar [data-testid="stColumn"]:nth-child(5),.st-key-topbar [data-testid="stColumn"]:nth-child(6){display:none}
  .st-key-topbar [data-testid="stHorizontalBlock"]{column-gap:2px}
  [class*="st-key-nav_"] button{height:34px;min-height:34px;padding:0 9px;gap:0}
  [class*="st-key-nav_"] button p{font-size:11.5px}
  [class*="st-key-nav_"] [data-testid="stIconMaterial"]{display:none}
  [data-testid="stMainBlockContainer"],.block-container{padding:0 14px 40px!important}
  .st-key-topbar{margin:0 -14px;padding:0 14px}
  .tagline,.live{display:none}
  .wordmark{font-size:16px}.logo-tile{width:34px;height:34px;border-radius:10px}
  .st-key-today{padding:16px 14px 14px;border-radius:17px;margin-top:16px}
  .today h1{font-size:27px}
  .st-key-kpis [data-testid="stHorizontalBlock"]{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
  .kpi{padding:11px 9px 10px 12px;border-radius:12px}.kpi .v{font-size:21px}
  .site-foot{margin:26px -14px 0}
}
@media (max-width:480px){.wordmark .num{display:none}.kpi .v{font-size:20px}}
@media (prefers-reduced-motion:reduce){*,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important}}
"""


def stylesheet(theme: str, active_nav: str) -> str:
    """Full <style> block for the current theme; `active_nav` is the key of the highlighted nav pill."""
    vars_ = DARK_VARS if theme == "dark" else LIGHT_VARS
    active = f".st-key-{active_nav} button{{color:var(--accent)!important;background:color-mix(in srgb,var(--accent) 11%,transparent)!important}}" if active_nav else ""
    return f"<style>{vars_}{BASE_CSS}{active}</style>"


# ------------------------------------------------------------------ HTML builders
LOGO = ('<svg viewBox="0 0 24 24" fill="none"><path d="M2 13.5h3.2L7.4 6l3.5 12.5L14 10l2.1 3.5H22" '
        'stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def brand() -> str:
    return (f'<div class="brand"><span class="logo-tile">{LOGO}</span><span class="brandtext">'
            '<span class="wordmark">Market<b>Pulse</b> <span class="num">750</span></span>'
            '<span class="tagline">Nifty Total Market · Scanner</span></span></div>')


def live_pill(text: str) -> str:
    return f'<span class="live"><span class="dot"></span>{esc(text)}</span>'


def menu_head(title: str, sub: str) -> str:
    return f'<div class="menu-head">{esc(title)} <span>{esc(sub)}</span></div>'


def menu_item(icon: str, title: str, sub: str, count=None, active=False) -> str:
    c = f'<span class="mcount">{count}</span>' if count is not None else ""
    return (f'<div class="menu-item{" active" if active else ""}"><span class="mi">{icon}</span>'
            f'<span class="mt"><b>{esc(title)}</b><small>{esc(sub)}</small></span>{c}</div>')


def kpi_card(cls: str, icon: str, label: str, value, sub: str) -> str:
    return (f'<div class="kpi {cls}"><div class="ic">{icon}</div><div class="l">{esc(label)}</div>'
            f'<div class="v">{value}</div><div class="s">{esc(sub)}</div></div>')


def hero_top(eyebrow: str, title: str, desc_html: str, pills: list, sub: str) -> str:
    ps = "".join(f'<span class="pill{" ok" if ok else ""}"><b>{b}</b> {esc(t)}</span>' for b, t, ok in pills)
    return (f'<div class="today"><div class="today-top"><div class="today-copy">'
            f'<span class="eyebrow"><span class="dot"></span>{esc(eyebrow)}</span><h1>{esc(title)}</h1>'
            f'<p class="desc">{desc_html}</p></div>'
            f'<div class="status-card"><div class="status-k">Data status</div><div class="pills">{ps}</div>'
            f'<div class="status-sub">{esc(sub)}</div></div></div></div>')


def section_head(kicker: str, title: str, desc: str, chips: str) -> str:
    return (f'<div class="section-head"><div><div class="section-kicker">{esc(kicker)}</div><h2>{esc(title)}</h2>'
            f'<p>{esc(desc)}</p></div><div class="section-tools">{chips}</div></div>')


def chip(text: str, good=False) -> str:
    return f'<span class="chip{" good" if good else ""}"><span class="dot"></span>{esc(text)}</span>'


def panel_head(title: str, sub: str = "", badge: str = "") -> str:
    s = f'<span class="sub">{esc(sub)}</span>' if sub else ""
    return (f'<div class="panel-head"><div class="panel-title"><span class="tick"></span>{esc(title)} {s}</div>'
            f'{badge}</div>')


def badge(text: str, kind: str = "") -> str:
    return f'<span class="badge {kind}">{esc(text)}</span>'


def table_foot(left: str, right: str = "Saved scan data") -> str:
    return (f'<div class="table-foot"><span>{esc(left)}</span>'
            f'<span class="demo-note"><span class="dot"></span>{esc(right)}</span></div>')


def breadth_panel(b: dict) -> str:
    n = max(b["stocks"], 1)
    adv, dec, unch = b["advancers"], b["decliners"], b["unchanged"]
    pa, pu, pd_ = adv / n * 100, unch / n * 100, dec / n * 100
    kind = {"Supportive": "good", "Weak": "bad"}.get(b["market_state"], "warn")
    ad = adv - dec
    meters = [
        ("Above 50-day SMA", b["pct_above_50"], ""), ("Above 150-day SMA", b["pct_above_150"], ""),
        ("Above 200-day SMA", b["pct_above_200"], "a" if b["pct_above_200"] < 50 else ""),
        ("Stage 2 · advancing", b["pct_stage2"], "g"), ("Pass Trend Template", b["pct_tt"], ""),
    ]
    ms = "".join(f'<div class="meter"><div class="top"><span>{t}</span><b>{v:.0f}%</b></div>'
                 f'<div class="track"><span class="fill {c}" style="width:{min(v, 100):.0f}%"></span></div></div>'
                 for t, v, c in meters)
    return (f'<div class="panel">{panel_head("Market breadth", "· closing basis", badge(b["market_state"], kind))}'
            f'<div class="panel-body"><div class="breadth-top"><div><div class="big">{adv:,} advancers</div>'
            f'<div class="sub">{pa:.1f}% of {b["stocks"]:,} liquid stocks</div></div>'
            f'{badge(f"AD line {ad:+,}", "good" if ad >= 0 else "bad")}</div>'
            f'<div class="advbar"><i class="adv" style="width:{pa:.1f}%"></i><i class="unch" style="width:{pu:.1f}%"></i>'
            f'<i class="dec" style="width:{pd_:.1f}%"></i></div>'
            f'<div class="adv-legend"><div class="al g"><small>Advancers</small><b>{adv:,}</b><span>{pa:.1f}%</span></div>'
            f'<div class="al"><small>Unchanged</small><b>{unch:,}</b><span>{pu:.1f}%</span></div>'
            f'<div class="al r"><small>Decliners</small><b>{dec:,}</b><span>{pd_:.1f}%</span></div></div>'
            f'<div class="meters">{ms}</div></div></div>')


def signals_panel(b: dict, note_html: str) -> str:
    sig = [("g", "52-week highs", f'{b["new_52w_highs"]:,}', "closing basis"),
           ("r", "52-week lows", f'{b["new_52w_lows"]:,}', "closing basis"),
           ("b", "RS line at high", f'{b["pct_rsline_high"]:.0f}%', "of liquid stocks"),
           ("a", "RS ≥ 80", f'{b["pct_rs80"]:.0f}%', "market leaders")]
    cells = "".join(f'<div class="signal {c}"><div class="sl">{l}</div><div class="sv">{v}</div><div class="ss">{s}</div></div>'
                    for c, l, v, s in sig)
    n_badge = badge(f'{b["stocks"]:,} stocks')
    return (f'<div class="panel">{panel_head("Breadth signals", "· liquid universe", n_badge)}'
            f'<div class="panel-body"><div class="signal-grid">{cells}</div>'
            f'<div class="market-note"><span class="mi">i</span><span>{note_html}</span></div></div></div>')


def quad_band(counts: dict) -> str:
    items = [("", "Leading", "Leading"), ("im", "Improving", "Improving"),
             ("we", "Weakening", "Weakening"), ("la", "Lagging", "Lagging")]
    return '<div class="quad-band">' + "".join(
        f'<span class="quad {c}"><i></i>{t} <b>{counts.get(k, 0)}</b></span>' for c, t, k in items) + "</div>"


def view_top(kicker: str, title: str, desc_html: str, meta_html: str = "") -> str:
    return (f'<div class="view-top"><div class="view-copy"><span class="view-kicker"><span class="dot"></span>{esc(kicker)}</span>'
            f'<h1 class="view-title">{esc(title)}</h1><p class="view-desc">{desc_html}</p></div>'
            f'<div class="view-meta">{meta_html}</div></div>')


def footer(updated: str, as_of: str) -> str:
    return (f'<div class="site-foot"><div class="foot-in"><div><b>MarketPulse 750</b> is a personal stock-screening and '
            'market-analytics dashboard for Indian equities. It is not investment advice. Model portfolios are '
            'hypothetical and past performance does not predict future results.'
            '<div class="foot-credit">Prices come from Yahoo Finance (NSE tickers) and are end-of-day; the universe is the '
            'NSE Nifty Total Market list.</div>'
            f'<div class="foot-meta">Updated · {esc(updated)}<span class="sep">|</span>Prices as of · {esc(as_of)}'
            '<span class="sep">|</span>Built for personal research</div></div>'
            '<div class="foot-copy">© 2026 MarketPulse 750</div></div></div>')
