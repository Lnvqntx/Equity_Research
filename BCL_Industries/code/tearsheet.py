calls = f"""
{h3('The call in three lines', 0)}
<ol style="margin:0;padding-left:18px;font-size:12.5px;line-height:1.5">
<li><b>Flexible capacity:</b> 400 of 900 KLPD switches between ethanol and ENA, so a weak OMC allocation in FY26 still meant full plants and +16% distillery EBITDA.</li>
<li><b>Squeeze priced in:</b> maize ethanol price cut to ₹68.86/L with maize at ₹29–30/kg; we cut H2 FY27 to ₹7.5/L and keep FY28E EPS flat at ₹{eps28:.2f}.</li>
<li><b>Valuation:</b> 4.6x EV/EBITDA, 0.83x book; the price implies ₹5.9/L of distillery EBITDA forever vs ₹8.4–11.3/L since FY22.</li>
</ol>
{h3('By horizon', 10)}
{horizon}
"""
right = f"""
{fig('Price (₹) with 50- and 200-DMA', line_price(M['price_series'], w=300, h=140, label='Share price with moving averages', start='2025-01-01'))}
{legend(['Close', '50-DMA', '200-DMA'], [S1, S3, S2])}
{h3('Valuation', 8)}
{table(['Method', '₹/share'], [['SOTP FY28E (6x / 4x)', '38.4'], ['9x FY28E EPS', '36.6'], ['DCF (12.5%, g 4%)', str(DCFV)], ['<b>12-m target (60/40)</b>', f'<b>{TP}</b>']], [65, 35])}
"""
risks = f"""
{h3('Key risks', 10)}
<ul style="margin:0;padding-left:18px;font-size:12px;line-height:1.5"><li>Maize stays high, no price revision (₹1/L = ₹0.66 EPS)</li><li>Lower ESY 2026-27 allocation for the 500 KLPD dedicated lines</li><li>ENA price slips as sugar recovers</li><li>₹250 Cr Goyal capex into over-supply; IMFL cash burn</li><li>Filing lapses; past SEBI settlement</li></ul>
"""
cats = f"""
{h3('Catalysts', 10)}
<ul style="margin:0;padding-left:18px;font-size:12px;line-height:1.5"><li>ESY 2026-27 allocations (Dec–Jan)</li><li>Q3 FY27 results ~1 Feb 2027; insurance claim</li><li>Maize ethanol price revision (AIDA asks ₹75/L)</li><li>Oil-mill land sale (~₹30 Cr); CBG start</li><li>E21 / E25 roadmap decisions</li></ul>
"""
nd = M['net_debt']['base']
ts = f"""
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #14213D;padding-bottom:10px;margin-bottom:14px">
<div><div style="font-size:11px;letter-spacing:0.08em;color:#C2410C;font-weight:700">TEARSHEET · NSE: BCLIND · {DATE.upper()}</div>
<h1 style="margin:4px 0 0;font-family:'Source Serif 4',Georgia,serif;font-size:30px;line-height:1.15;color:#14213D">BCL Industries: priced for a margin collapse</h1></div>
<div style="background:#0F7B3F;color:#fff;border-radius:8px;padding:8px 14px;text-align:center"><div style="font-size:10.5px;font-weight:600;letter-spacing:0.08em">RATING</div><div style="font-family:'Source Serif 4',Georgia,serif;font-size:26px;font-weight:700;line-height:1">BUY</div></div></div>
<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin-bottom:14px">
{kpi('CMP', '₹26.84', '18 Dec 2026')}{kpi('Target (12m)', f'₹{TP}', f'+{UP*100:.0f}% upside', '#0F7B3F')}{kpi('Bear / bull', f'₹{BEAR} / ₹{BULL}', 'prob.-wtd ₹39', '#C2410C')}{kpi('3–5 yr value', f'₹{DCFV}', 'DCF, band ₹42–58')}{kpi('P/E TTM', f'{PRICE/ttm_eps:.1f}x', 'peers ~22x')}
</div>
{grid('minmax(0,1.2fr) minmax(0,1fr)', calls, right)}
{h3('Key numbers (₹ Cr)', 10)}
{table(['', 'FY24', 'FY25', 'FY26', 'FY27E', 'FY28E', 'FY29E'], [
    ['Revenue', '2,201', '2,910', '2,904', f0(B['FY27E']['rev']), f0(B['FY28E']['rev']), f0(B['FY29E']['rev'])],
    ['EBITDA', '199', '214', '251', f0(B['FY27E']['ebitda']), f0(B['FY28E']['ebitda']), f0(B['FY29E']['ebitda'])],
    ['EPS (₹)', '3.43', '3.26', '3.90', f2(eps27), f2(eps28), f2(eps29)],
    ['P/E (x)', '7.8', '8.2', '6.9', f1(PRICE/eps27), f1(PRICE/eps28), f1(PRICE/eps29)],
    ['Net debt', '470', '507', '371', f0(nd['FY27E']), f0(nd['FY28E']), f0(nd['FY29E'])],
], [28, 12, 12, 12, 12, 12, 12], est_cols=(4, 5, 6))}
{grid('minmax(0,1fr) minmax(0,1fr)', risks, cats)}
<div style="position:absolute;left:56px;right:56px;bottom:28px;border-top:1px solid #D5D9E0;padding-top:7px;font-size:10.5px;color:#5B6472">Lnv Lochan Ch · Student research, not investment advice. The author previously worked with BCL on research and roadshow material; public information only. Full report: 18 pages with sources and model.</div>
"""
page('Tearsheet.dc.html', 'BCL tearsheet', None, '', ts, footer=False)
