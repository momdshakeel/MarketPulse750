# MarketPulse 750 · All Scans demo (Streamlit)

A Streamlit rebuild of `MarketPulse_all_scans_preview.html`, running on your real saved scan in `data/`.

## Run
```
pip install -r requirements.txt
streamlit run app.py
```
Refresh the data with `python build_data.py` (writes `data/latest.csv` + `data/meta.json`).

## What is in it
- Sticky top bar: brand, **All Scans / List & Portfolio / Settings** dropdowns, search, data pill, light/dark toggle
- Hero with data status and six clickable scan cards (Top Picks, Trend Template, VCP, Volume Breakout, Stage 1, RS Blue Dot)
- Breadth and signals panels, Momentum Leader preview, Sector strength table with rotation counts
- Seven scan views, plus Top 20, Master List (11 confluence tags) and a ₹10L equal-weight Model Portfolio
- Settings: liquidity, market cap, RS thresholds, sector, table density, reload, reset

## Not included (needs data or rules the project does not have yet)
Darvas Box, Entry Candidates, Weekly/Monthly shortlists, MF Inflow, the mobile bottom-sheet and bottom bar, and the ⌘K shortcut.

## Files
`app.py` page logic · `theme.py` CSS and HTML builders (edit colours here) · `ui.py` sortable table · `nse500_rs_rating.py` calculations
