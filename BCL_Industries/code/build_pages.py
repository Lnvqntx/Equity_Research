import json, os, sys
sys.path.insert(0, '/home/claude/bcl/work')
from charts import *

M = json.load(open('/home/claude/bcl/work/model.json'))
F = M['forecast']; B = F['base']; T = M['tech']
ROOT = '/home/claude/bcl/canvas/project'
os.makedirs(ROOT, exist_ok=True)
W, H = 794, 1123
DATE = '19 December 2026'
NPAGES = 18

def f0(v): return f'{v:,.0f}'
def f1(v): return f'{v:,.1f}'
def f2(v): return f'{v:,.2f}'
def pct(v, d=1): return f'{v*100:.{d}f}%'

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Source+Serif+4:opsz,wght@8..60,500;8..60,600;8..60,700&amp;display=swap" rel="stylesheet">'
STYLE = """<style>
body{margin:0;background:#fff}
a{color:#1d5fb0}a:hover{color:#14213D}
.t{width:100%;border-collapse:separate;border-spacing:0;overflow:clip;font-size:12px;line-height:1.38}
.t th,.t td{padding:5px 7px;border-bottom:1px solid #E3E6EB;text-align:left;vertical-align:top}
.t thead th{background:#14213D;color:#fff;font-weight:600;border-bottom:1px solid #14213D}
.t tbody th{font-weight:500;color:#1F2937}
.t tbody tr:last-child td,.t tbody tr:last-child th{border-bottom:1px solid #14213D}
.t tfoot td,.t tfoot th{font-weight:700;border-bottom:1px solid #14213D}
.n{text-align:right !important;font-variant-numeric:tabular-nums}
.e{background:#F1F5FB}
.t thead th.e{background:#2B3C5E}
</style>"""

def page(fname, title, n, section, body, w=W, h=H, footer=True):
    head = '' if n in (None, 1) else f'''<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #14213D;padding-bottom:8px;margin-bottom:18px;font-size:11px;letter-spacing:0.04em;color:#5B6472">
<span style="font-weight:700;color:#14213D">BCL INDUSTRIES LTD · NSE: BCLIND</span><span>{section}</span></div>'''
    foot = '' if not footer else f'''<div style="position:absolute;left:56px;right:56px;bottom:28px;display:flex;justify-content:space-between;font-size:10.5px;color:#5B6472;border-top:1px solid #D5D9E0;padding-top:7px">
<span>Lnv Lochan Ch · Independent student research · Not investment advice</span><span>{DATE} · {n} / {NPAGES}</span></div>'''
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
{STYLE}
</helmet>
<div style="width:{w}px;height:{h}px;box-sizing:border-box;padding:40px 56px 64px;position:relative;overflow:hidden;background:#ffffff;font-family:Inter,system-ui,sans-serif;color:#1F2937;font-size:13px;line-height:1.52">
{head}
{body}
{foot}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>'''
    open(os.path.join(ROOT, fname), 'w').write(html)

def h1(t, sub=None):
    s = f'<h1 style="margin:0 0 4px;font-family:\'Source Serif 4\',Georgia,serif;font-size:27px;line-height:1.2;color:#14213D;font-weight:700;text-wrap:balance">{t}</h1>'
    if sub: s += f'<p style="margin:0 0 16px;font-size:13.5px;color:#5B6472">{sub}</p>'
    return s

def h3(t, mt=14):
    return f'<h3 style="margin:{mt}px 0 6px;font-size:12px;letter-spacing:0.06em;text-transform:uppercase;color:#C2410C;font-weight:700">{t}</h3>'

def p(t, mt=0, size=13):
    return f'<p style="margin:{mt}px 0 8px;font-size:{size}px;text-wrap:pretty">{t}</p>'

def note(t):
    return f'<p style="margin:4px 0 0;font-size:10.5px;color:#5B6472;line-height:1.4">{t}</p>'

def sowhat(t):
    return f'<div style="margin-top:6px;padding:7px 10px;background:#FFF4EC;border-radius:6px;font-size:12px"><b style="color:#C2410C">So what:</b> {t}</div>'

def card(inner, bg='#F5F6F8', pad=12):
    return f'<div style="background:{bg};border-radius:8px;padding:{pad}px">{inner}</div>'

def grid(cols, *items, gap=18):
    inner = ''.join(f'<div style="min-width:0">{it}</div>' for it in items)
    return f'<div style="display:grid;grid-template-columns:{cols};gap:{gap}px">{inner}</div>'

def table(head, rows, widths, est_cols=(), foot=None, numcols=None):
    nc = len(head)
    numcols = numcols if numcols is not None else list(range(1, nc))
    def cls(i, hdr=False):
        c = []
        if i in numcols: c.append('n')
        if i in est_cols: c.append('e')
        return f' class="{" ".join(c)}"' if c else ''
    th = ''.join(f'<th scope="col"{cls(i)} style="width:{widths[i]}%">{x}</th>' for i, x in enumerate(head))
    body = ''
    for r in rows:
        bold = isinstance(r, tuple) and len(r) == 2 and r[1] == 'b'
        cells = r[0] if bold else r
        st = ' style="font-weight:700"' if bold else ''
        body += '<tr>' + f'<th scope="row"{st}>{cells[0]}</th>' + ''.join(f'<td{cls(i)}{st}>{x}</td>' for i, x in enumerate(cells[1:], start=1)) + '</tr>'
    tf = ''
    if foot:
        tf = '<tfoot><tr>' + f'<th scope="row">{foot[0]}</th>' + ''.join(f'<td{cls(i)}>{x}</td>' for i, x in enumerate(foot[1:], start=1)) + '</tr></tfoot>'
    return f'<table class="t"><thead><tr>{th}</tr></thead><tbody>{body}</tbody>{tf}</table>'

def kpi(label, value, sub='', color='#14213D'):
    return f'''<div style="border-top:3px solid {color};padding-top:6px"><div style="font-size:10.5px;letter-spacing:0.06em;text-transform:uppercase;color:#5B6472;font-weight:600">{label}</div>
<div style="font-family:'Source Serif 4',Georgia,serif;font-size:24px;font-weight:700;color:#14213D;line-height:1.15;font-variant-numeric:tabular-nums">{value}</div><div style="font-size:11px;color:#5B6472">{sub}</div></div>'''

def fig(title, svg, cap=None):
    s = f'<figure style="margin:0"><figcaption style="font-size:12px;font-weight:600;color:#14213D;margin-bottom:6px">{title}</figcaption>{svg}'
    if cap: s += note(cap)
    return s + '</figure>'

# ---------------- numbers used in text ----------------
PRICE = 26.84; TP = 38; UP = TP / PRICE - 1
BEAR, BULL = 18, 62
DCFV = round(M['dcf']['per_share'])
eps27, eps28, eps29 = B['FY27E']['eps'], B['FY28E']['eps'], B['FY29E']['eps']
mcap = M['market']['mcap']; ev = M['market']['ev']
ttm_eps = 3.90 - 2.02 + 2.08
ttm_ebitda = 251 - 125 + 132
bvps = 949.8 / 29.5163

# =========================== PAGE 1: COVER ===========================
price_svg = line_price(M['price_series'], w=330, h=140, label='BCL share price, last two years, with 50- and 200-day averages', start='2025-01-01', levels=[(TP, f'TP ₹{TP}', '#0F7B3F')])
horizon = table(['Horizon', 'Call', 'Level / range', 'Basis'], [
    ['Next few weeks', '<b>Accumulate on dips</b>', 'Buy zone ₹25.5–27.5 · stop close &lt; ₹24.9 · first hurdle ₹28.6', 'Price below 50/200-DMA; momentum turning'],
    ['12 months', '<b style="color:#0F7B3F">BUY</b>', f'Target ₹{TP} (+{UP*100:.0f}%) · range ₹{BEAR}–₹{BULL}', 'SOTP (60%) + 9x FY28E P/E (40%)'],
    ['3–5 years', '<b>Long-term hold</b>', f'Fair value ₹{DCFV} (DCF) · ₹42–58 band', 'FCFF DCF, 12.5% WACC, 4% terminal growth'],
], [17, 20, 36, 27], numcols=[])
cover = f'''
<div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:10px">
<div style="font-size:11px;letter-spacing:0.08em;color:#5B6472;font-weight:600">EQUITY RESEARCH · INITIATION OF COVERAGE · {DATE.upper()}</div>
<div style="font-size:11px;color:#5B6472">Distilleries / Biofuels · India</div></div>
<div style="border-top:3px solid #14213D;padding-top:16px">
<div style="font-size:13px;color:#C2410C;font-weight:700;letter-spacing:0.04em">BCL INDUSTRIES LTD · NSE: BCLIND · BSE: 524332</div>
<h1 style="margin:6px 0 8px;font-family:'Source Serif 4',Georgia,serif;font-size:33px;line-height:1.12;color:#14213D;font-weight:700;text-wrap:balance">The market is pricing a margin collapse. The plants say otherwise.</h1>
<p style="margin:0 0 14px;font-size:14px;color:#374151;max-width:660px">A 900 KLPD grain distillery with ENA flexibility trades at 6.8x trailing earnings and 0.8x book. Today’s price implies ~₹5.9 of distillery EBITDA per litre forever, against ₹8.9 in FY26 and ₹9.8 in H1 FY27.</p>
</div>
<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-bottom:12px">
<div style="background:#0F7B3F;border-radius:8px;padding:10px 12px;color:#fff"><div style="font-size:10.5px;letter-spacing:0.08em;font-weight:600;opacity:0.9">RATING</div><div style="font-family:'Source Serif 4',Georgia,serif;font-size:30px;font-weight:700;line-height:1.1">BUY</div><div style="font-size:11px;opacity:0.9">12-month view</div></div>
{kpi('CMP', '₹26.84', 'NSE close, 18 Dec 2026')}
{kpi('Target', f'₹{TP}', '12 months', '#0F7B3F')}
{kpi('Upside', f'+{UP*100:.0f}%', 'plus ~1.3% dividend yield', '#0F7B3F')}
{kpi('Range', f'₹{BEAR}–{BULL}', 'bear – bull', '#C2410C')}
</div>
{grid('minmax(0,1.35fr) minmax(0,1fr)', f"""
{h3('Investment thesis', 0)}
<div style="display:flex;flex-direction:column;gap:9px">
<div><b style="color:#14213D">1 · Built-in flexibility protects margins.</b> 400 of 900 KLPD can switch between ethanol and ENA. When OMC orders fell short in FY26, BCL ran near full and grew ENA/spirit volume ~75%. Distillery EBITDA rose 16% to ₹223 Cr.</div>
<div><b style="color:#14213D">2 · The ESY 2026-27 squeeze is real, but priced in.</b> The maize ethanol price was cut to ₹68.86/L while maize trades at ₹29–30/kg. We cut H2 FY27 margins to ₹7.5/L and hold FY28E EPS flat at ₹{eps28:.2f}.</div>
<div><b style="color:#14213D">3 · Cheap on every lens.</b> 4.6x EV/EBITDA and 6.8x P/E vs distillery peers at ~22x. Our base value is ₹{TP}; even the 3–5 year DCF (₹{DCFV}) sits well above the 200-DMA (₹32.5).</div>
</div>""", f"""
{fig('Share price (₹), with 50-DMA and 200-DMA', price_svg)}
{legend(['Close', '50-DMA', '200-DMA'], [S1, S3, S2])}
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 14px;margin-top:10px;font-size:11.5px">
<div style="color:#5B6472">Market cap</div><div class="n" style="text-align:right;font-weight:600">₹{mcap:,.0f} Cr</div>
<div style="color:#5B6472">Enterprise value</div><div style="text-align:right;font-weight:600">₹{ev:,.0f} Cr</div>
<div style="color:#5B6472">52-week range</div><div style="text-align:right;font-weight:600">₹25.53–40.00</div>
<div style="color:#5B6472">Promoter holding</div><div style="text-align:right;font-weight:600">58.23% · nil pledge</div>
<div style="color:#5B6472">Credit rating</div><div style="text-align:right;font-weight:600">IVR A+/Positive</div>
</div>""")}
{h3('What to do, by horizon', 10)}
{horizon}
{h3('Key numbers (₹ Cr, consolidated)', 10)}
{table(['', 'FY24', 'FY25', 'FY26', 'FY27E', 'FY28E', 'FY29E'], [
    ['Revenue', '2,201', '2,910', '2,904', f0(B['FY27E']['rev']), f0(B['FY28E']['rev']), f0(B['FY29E']['rev'])],
    ['EBITDA (incl. other income)', '199', '214', '251', f0(B['FY27E']['ebitda']), f0(B['FY28E']['ebitda']), f0(B['FY29E']['ebitda'])],
    ['EPS (₹, attributable)', '3.43', '3.26', '3.90', f2(eps27), f2(eps28), f2(eps29)],
], [28, 12, 12, 12, 12, 12, 12], est_cols=(4, 5, 6))}
{note('E = our estimates. FY24–FY26 as reported (consolidated, incl. excise). Price data NSE; financials company filings; rating Infomerics (29 Jun 2026).')}
'''
page('Main.dc.html', 'BCL Industries — cover', 1, '', cover, footer=True)

# =========================== PAGE 2: THESIS IN DETAIL ===========================
ue = M['unit_econ']
p2 = f'''{h1('Investment summary', 'Three things the price misses, and one thing it gets right')}
<div style="display:flex;flex-direction:column;gap:14px">
{card(f"""<div style="font-weight:700;color:#14213D;font-size:14px">1. Flexibility turns an allocation shock into a volume story</div>
{p('In ESY 2025-26 OMC orders covered only ~1.07 lakh KL before a late top-up, against about 2.5 lakh KL of annual capacity. A pure ethanol plant would have idled. BCL instead pushed ENA, industrial alcohol and specially denatured spirit: ENA/SDS volume rose from 33,219 KL (FY25) to 59,458 KL (FY26), total volume rose 9%, and capacity use stayed near 100%. In H1 FY27, ENA was 35% of volume vs 16% a year earlier.', 4)}
{sowhat('The usual bear case for ethanol plants, “no allocation, no revenue”, applies to less than half of BCL’s capacity. ENA sells on a cost-plus basis to bottlers (Pernod Ricard, Diageo, ABD, Amrut) and pharma users, so grain inflation passes through there.')}""")}
{card(f"""<div style="font-weight:700;color:#14213D;font-size:14px">2. The ESY 2026-27 tender squeezes maize ethanol, so feedstock choice decides margin</div>
{p('OMCs tendered ~1,100 Cr litres and received bids for ~1,935 Cr litres. Sugar is excluded, and the maize price was cut ₹3 to ₹68.86/L. At ₹29/kg maize the litre loses ~₹7 on our math; FCI rice (₹2,390/qtl, 7.2 MT allocated) still earns ~₹6/L and broken rice ~₹16/L. BCL’s Punjab and Bengal plants run multi-grain and burn paddy straw for 100% of steam and power, so they sit at the low-cost end.', 4)}
{sowhat(f'We model distillery EBITDA/L falling from ₹9.8 (H1 FY27) to ₹7.5 in H2 FY27 and ₹8.25 in FY28E. FY28E EPS of ₹{eps28:.2f} is flat on FY27E. Our target needs no recovery in maize economics.')}""")}
{card(f"""<div style="font-weight:700;color:#14213D;font-size:14px">3. Valuation already assumes the worst</div>
{p(f'At ₹26.84 the EV of ₹{ev:,.0f} Cr is 4.6x trailing EBITDA. A reverse DCF (12.5% WACC, 4% growth) says the market expects ~₹{M["reverse_dcf"]["implied_ebitda"]:.0f} Cr of steady EBITDA, or ~₹{M["reverse_dcf"]["implied_per_l"]:.1f}/L on the distillery. That is below every year since FY22 (₹8.4–11.3/L). The stock also trades at 0.83x book and 6.8x P/E vs its own 5-year median of 12.7x.', 4)}
{sowhat(f'Our SOTP (6x distillery, 4x refinery EBITDA) gives ₹38.4 and 9x FY28E EPS gives ₹36.6. The 60/40 blend sets the 12-month target at ₹{TP} (+{UP*100:.0f}%).')}""")}
{card(f"""<div style="font-weight:700;color:#C2410C;font-size:14px">What the price gets right</div>
{p('Ethanol is a policy business: OMCs set the price, pick the feedstock and decide allocations, and the industry now has ~2,000 Cr litres of capacity for an ~1,100 Cr litre tender. Earnings will not compound fast until Goyal Distillery (250 KLPD, FY29) and the CBG plant arrive, and the company says it will reinvest cash in IMFL rather than raise dividends. That is why our target uses a 9x multiple, a ~60% discount to peers, and not the peer average.', 4)}""", bg='#FFF8F3')}
</div>
'''
page('P02-Summary.dc.html', 'Investment summary', 2, 'Investment summary', p2)

# =========================== PAGE 3: COMPANY SNAPSHOT ===========================
cap_svg = bars(['FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'FY27', 'FY29E'], [200, 200, 400, 700, 700, 750, 900, 1150], w=330, h=170, color=S1, label='Distillery capacity, KLPD', est_from=7)
mix_svg = stacked(['FY25', 'FY26', 'H1 FY27'], [[218, 352, 243], [1392, 1276, 506], [319, 392, 221]], ['ENA', 'Ethanol', 'DDGS, PML, other'], [S2, S1, S3], w=330, h=170, label='Distillery revenue mix, Rs crore')
p3 = f'''{h1('Company snapshot', 'From a 1976 rice-bran oil mill to one of India’s larger grain distillers')}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('What BCL does', 0)}
{p('BCL Industries (Bathinda, Punjab; Mittal family promoted) makes ethanol for petrol blending, extra-neutral alcohol (ENA) for liquor and pharma, country liquor under its own Punjab brands (PML), and grain by-products (DDGS, maize oil). A legacy edible-oil arm now runs only bulk soft-oil refining and trading. A small real-estate arm is selling its last stock.')}
{table(['Unit', 'Location', 'Capacity', 'Products'], [
 ['Sangat distillery', 'Bathinda, PB', '550 KLPD', 'Ethanol, ENA, PML'],
 ['Svaksha (100%)', 'Kharagpur, WB', '350 KLPD', 'Ethanol, ENA'],
 ['Goyal (100%)', 'Fatehabad, HR', '250 KLPD (FY29E)', 'Ethanol (+ENA applied)'],
 ['Refinery / extraction', 'Bathinda; Kharagpur', '400 TPD each', 'Soft oil, maize oil'],
 ['Biodiesel', 'Bathinda', '75 KLPD', 'Idle; flexes to refining'],
], [27, 23, 22, 28], numcols=[])}
{note('Flexible ENA/ethanol capacity: up to 200 KLPD at each site. Dedicated ethanol: 350 KLPD Bathinda + 150 KLPD Kharagpur (subsidised loans tie these to ethanol). Source: Q2 FY27 concall.')}
""", f"""
{fig('Distillery capacity (KLPD)', cap_svg, 'FY27 includes the 150 KLPD Bathinda unit commissioned Jul 2026; FY29E adds Goyal (shaded = estimate).')}
<div style="height:10px"></div>
{fig('Distillery revenue by product (₹ Cr)', mix_svg)}
{legend(['ENA', 'Ethanol', 'DDGS, PML, other'], [S2, S1, S3])}
""")}
{h3('Milestones', 14)}
{table(['Year', 'Event'], [
 ['1976–2005', 'Rice-bran oil extraction, vanaspati, edible-oil refining and packing; real estate (Ganpati Enclave, DD Mittal Towers) from 2005'],
 ['2007–2018', 'Enters distillery; 100 KLPD grain unit (2010), doubled to 200 KLPD; supplies OMCs from Dec 2018'],
 ['2021–2023', 'Svaksha 200 KLPD (Kharagpur) commissioned; Bathinda expanded to 400 KLPD with rice-straw power'],
 ['2024–2025', 'Svaksha to 350 KLPD; preferential warrants converted (equity 27.2 → 29.5 Cr shares); 10:1 stock split (Oct 2023)'],
 ['2026', 'Exits packaged oil; 150 KLPD Bathinda unit (Jul); fire at 200 KLPD unit 19 Jun – 28 Aug; Svaksha 100% owned (30 Jun); Goyal and CBG at Fatehabad planned'],
], [16, 84], numcols=[])}
{grid('repeat(4,minmax(0,1fr))', kpi('FY26 revenue', '₹2,904 Cr', 'ops; +0% y/y'), kpi('FY26 EBITDA', '₹251 Cr', '8.6% margin'), kpi('FY26 PAT', '₹125 Cr', '₹115 Cr to BCL owners'), kpi('Employees', '778', 'as of 31 Mar 2026'), gap=14)}
'''
page('P03-Snapshot.dc.html', 'Company snapshot', 3, 'Company snapshot', p3)

# =========================== PAGE 4: BUSINESS MODEL ===========================
flow_box = lambda t, s, c='#14213D', bg='#fff': f'<div style="border:1.5px solid {c};background:{bg};border-radius:8px;padding:8px 10px;text-align:center"><div style="font-weight:700;color:{c};font-size:12.5px">{t}</div><div style="font-size:11px;color:#5B6472">{s}</div></div>'
arrow = '<div style="text-align:center;color:#9AA1AC;font-size:18px;line-height:1">→</div>'
p4 = f'''{h1('Business model', 'One grain, five outputs, and the right to choose between them')}
<div style="display:grid;grid-template-columns:minmax(0,1fr) 24px minmax(0,1fr) 24px minmax(0,1.2fr);gap:8px;align-items:center;margin:6px 0 14px">
<div style="display:flex;flex-direction:column;gap:8px">{flow_box('FCI surplus rice', '₹2,390/qtl from Nov 2026')}{flow_box('Broken / damaged grain', 'market + auctions')}{flow_box('Maize', '₹29–30/kg delivered (Nov)')}</div>
{arrow}
<div style="display:flex;flex-direction:column;gap:8px">{flow_box('Distillation', '900 KLPD · 2 states', '#257de0', '#F1F6FD')}{flow_box('Paddy-straw boilers', '115 TPH · 100% steam + power', '#00866b', '#EEF9F6')}</div>
{arrow}
<div style="display:flex;flex-direction:column;gap:6px">{flow_box('Ethanol → OMCs', 'administered price, 21-day receivable')}{flow_box('ENA / SDS → bottlers, pharma', 'cost-plus, cash and carry', '#C2410C', '#FFF4EC')}{flow_box('PML country liquor', '12.8 lakh cases in H1 FY27')}{flow_box('DDGS + maize oil', 'feed and refinery by-products')}</div>
</div>
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('Why flexibility matters', 0)}
{p('Ethanol is sold at a fixed government price, so grain inflation hurts it directly. ENA is priced each month against grain costs, so rising grain can be passed on, though falling grain must be passed on too. Management describes about half of capacity as variable-cost-pass-through. Few distillers hold both licences: ENA clearances need public hearings and take years.')}
{h3('Cost edge')}
{p('BCL burns paddy straw, which Punjab farmers would otherwise burn in fields, in 60 + 55 TPH boilers. This covers all steam and power and shields it from the coal and husk costs that pressure peers. Distillery PBIT margin was ~10% in FY26 vs ~8% for the industry (company data).')}
""", f"""
{h3('Customers and contracts', 0)}
{table(['Product', 'Buyer', 'Pricing', 'Share of distillery rev.'], [
 ['Ethanol', 'IOCL, BPCL, HPCL', 'Fixed by feedstock, per ESY', '52% (H1 FY27)'],
 ['ENA', 'Pernod, Diageo, ABD, Amrut, Mohan Meakin', 'Monthly, market', '25%'],
 ['PML', 'Punjab trade (excise-paid)', 'Brand price', '12%'],
 ['DDGS', 'Poultry, cattle feed', 'Market', '8%'],
 ['Other', 'SDS / industrial', 'Market', '3%'],
], [16, 36, 26, 22], numcols=[3])}
{h3('Allocation history (BCL + Svaksha)')}
{table(['ESY', 'Original', 'Additional', 'Total'], [
 ['2025-26', '1,07,409 KL', '43,700 KL', '1,51,109 KL'],
 ['2026-27', '“Similar to last year” (mgmt)', 'n.a.', 'n.a.'],
], [22, 30, 24, 24], numcols=[1, 2, 3])}
{note('Additional Q4 allocation of 4.37 Cr litres = ~3% of the 149 Cr litre industry top-up; deliveries ran into Nov 2026.')}
""")}
'''
page('P04-Model.dc.html', 'Business model', 4, 'Business model', p4)

# =========================== PAGE 5: INDUSTRY I ===========================
price_tbl = table(['Feedstock', 'ESY 2025-26 (₹/L)', 'ESY 2026-27 (₹/L)', 'Change'], [
 ['Maize', '71.86', '68.86', '−3.00'],
 ['Damaged food grain', '64.00', '64.00', '0.00'],
 ['FCI surplus rice', '60.32', '60.32', '0.00'],
 ['C-heavy molasses', '57.97', '57.97', '0.00'],
 ['Cane juice / B-heavy', '65.61 / 60.73', 'Excluded', '—'],
], [34, 22, 22, 22])
supply_svg = hbars(['Industry capacity', 'Bids received', 'OMC tender'], [2000, 1934.5, 1100], w=330, color=S1, fmt='{:,.0f} Cr L', label='Ethanol capacity, bids and tender, crore litres', hi_idx=2, hi_color=S2)
p5 = f'''{h1('Industry: the ethanol programme after E20', 'Demand is fixed by policy; supply has overshot')}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('Where we are', 0)}
{p('India reached E20 blending ahead of schedule and made E20 the standard fuel from 1 Apr 2026. Capacity has grown about 5x since 2013-14 to ~2,000 Cr litres, of which grain is now over three-quarters of supply.')}
{p('For ESY 2026-27 (Nov 2026 – Oct 2027) OMCs tendered ~1,100 Cr litres and set sugar diversion to zero. Sugarcane juice, syrup and B-heavy molasses are out, so the full tender goes to grain and C-heavy molasses.')}
{h3('The catch')}
{p('Bids came in at ~1,935 Cr litres, about 1.8x the tender. With surplus capacity, OMCs can choose the cheapest litres, and the tender lets a bidder switch feedstock after award at the lower price. Management calls the year “survival of the fittest”.')}
""", f"""
{fig('Supply vs demand, ESY 2026-27 (crore litres)', supply_svg, 'Capacity ~2,000 Cr L (industry, Jul 2026); bids and tender per OMC data reported by Chinimandi.')}
{h3('Procurement prices', 12)}
{price_tbl}
{note('Source: OMC tender as reported by Deccan Chronicle and AgroSpectrum; BCL Q2 FY27 presentation. Some reports cite ₹58.50/L for FCI rice; the company and GEMA cite ₹60.32.')}
""")}
{h3('Beyond E20: optionality, not base case', 16)}
{table(['Step', 'Status (Dec 2026)', 'What it would mean for BCL'], [
 ['E22–E30 fuel standards', 'Notified by BIS, effective 15 May 2026', 'Removes a technical barrier; no mandate yet'],
 ['E21 by 2027, E25 by 2029', 'Roadmap being evaluated (Jul 2026 reports)', 'Each 1 pt of blending ≈ 55 Cr L more demand'],
 ['Higher-blend mandate', 'Ruled out “immediately” in Parliament (30 Jul 2026)', 'Overcapacity persists through FY28 in our base case'],
 ['Price revision for maize', 'AIDA seeks ₹75/L; GEMA seeks incentive restored', 'Every ₹1/L on ethanol ≈ ₹10–11 Cr EBITDA for BCL'],
 ['Flex-fuel, SAF, isobutanol', 'Testing / policy drafts', 'Long-dated; not in our numbers'],
], [24, 36, 40], numcols=[])}
{note('Blending maths: the ~1,100 Cr L tender covers E20, so 1 pt of blending ≈ 55 Cr L. BCL sensitivity uses ~1.1 lakh KL of ethanol a year.')}
'''
page('P05-Industry.dc.html', 'Industry: ethanol programme', 5, 'Industry', p5)

# =========================== PAGE 6: FEEDSTOCK ECONOMICS ===========================
ue_names = list(ue.keys())
ue_svg = hbars(['Maize @ ₹24/kg', 'Maize @ ₹29/kg', 'FCI rice @ ₹23.9/kg', 'Broken rice @ ₹20/kg'], [ue[k]['margin'] for k in ue_names], w=330, color=S1, fmt='₹{:+.1f}/L', label='Illustrative margin per litre by feedstock')
ue_rows = [[k.replace('Rs', '₹'), f"{ue[k]['price']:.2f}", f"{ue[k]['rm']:.1f}", f"+{ue[k]['ddgs']:.1f}", f"−{ue[k]['conv']:.1f}", f"<b>{ue[k]['margin']:+.1f}</b>"] for k in ue_names]
qv_svg = stacked(['Q1 26', 'Q2 26', 'Q3 26', 'Q4 26', 'Q1 27', 'Q2 27'], [M['quarters']['eth_kl'], M['quarters']['ena_kl']], ['Ethanol', 'ENA/SDS'], [S1, S2], w=330, h=170, label='Quarterly distillery volumes, KL', fmt='{:,.0f}')
p6 = f'''{h1('Feedstock economics: who makes money in 2026-27', 'An illustrative per-litre P&L by grain')}
{grid('minmax(0,1.1fr) minmax(0,1fr)', f"""
{table(['Feedstock', 'Price', 'Grain cost', 'DDGS', 'Conversion', 'Margin'], ue_rows, [30, 13, 15, 13, 15, 14])}
{note('₹ per litre. Yields: maize 0.37 L/kg (GEMA: ~2.75 kg per litre), rice 0.45 L/kg, broken rice 0.43 L/kg. DDGS credit and conversion costs are our assumptions; BCL’s paddy-straw fuel puts it below the ₹6/L conversion used here. Maize ₹29/kg per management (Nov 2026); FCI rice ₹2,390/qtl from 1 Nov 2026.')}
{h3('What this tells us')}
{p('At current maize prices, maize ethanol does not pay. FCI rice and broken rice still do. With 7.2 MT of FCI rice released for ESY 2026-27 (up from 5.2–5.5 MT), rice-capable plants in Punjab and Bengal, like BCL’s, are better placed than maize-only plants in central India.')}
{p('The risk: FCI rice offers are not accepted in Q4 of the ESY, and the surplus-grain allocation is capped at 108 Cr litres for the first three quarters. BCL must mix in maize or DFG later in the year, which is why we do not assume H1 FY27 margins persist.')}
""", f"""
{fig('Margin per litre, ESY 2026-27 (₹)', ue_svg)}
<div style="height:12px"></div>
{fig('Quarterly volume: ethanol vs ENA/SDS (KL)', qv_svg, 'Q1–Q2 FY27 hit by the 19 Jun – 28 Aug fire at the 200 KLPD unit; partly offset by the new 150 KLPD unit from July.')}
{legend(['Ethanol', 'ENA/SDS'], [S1, S2])}
""")}
{h3('ENA and the alcobev pull', 12)}
{p('ENA demand tracks India’s spirits market, which the company cites at 7–8% annual growth (IMFL ~12%). ENA prices rose to ₹68–70/L in Nov 2026 from ~₹58 in Q1 FY27, as sugar mills diverted less to ENA. BCL also sold ~15 lakh litres a month of denatured spirit to Punjab pharma users after imports of denatured alcohol fell ~99% y/y in Jul–Aug 2026 (per an analyst on the Q2 call). Its own PML volume grew 41% y/y in Q2 FY27 (6.42 lakh cases), and it is now the #2 country-liquor maker in Punjab.')}
'''
page('P06-Feedstock.dc.html', 'Feedstock economics', 6, 'Industry', p6)

# =========================== PAGE 7: DISTILLERY DEEP DIVE ===========================
dh = M['dist_hist']
vol_svg = stacked(['FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'H1 27'], [[dh[k]['eth'] for k in ['FY22','FY23','FY24','FY25','FY26','H1FY27']], [dh[k]['ena'] for k in ['FY22','FY23','FY24','FY25','FY26','H1FY27']]], ['Ethanol', 'ENA'], [S1, S2], w=330, h=180, label='Distillery volume, KL', fmt='{:,.0f}')
epl_svg = bars(['FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'H1 27', 'H2 27E', 'FY28E', 'FY29E'], [11.3, 9.2, 10.3, 8.4, 8.9, 9.8, 7.5, 8.25, 8.75], w=330, h=180, color=S1, fmt='{:g}', label='Distillery EBITDA per litre, rupees', est_from=6)
real_rows = [
 ['Ethanol realisation (₹/L)', '—', '—', '—', f"{dh['FY25']['eth_real']:.1f}", f"{dh['FY26']['eth_real']:.1f}", f"{dh['H1FY27']['eth_real']:.1f}"],
 ['ENA realisation (₹/L)', '—', '—', '—', f"{dh['FY25']['ena_real']:.1f}", f"{dh['FY26']['ena_real']:.1f}", f"{dh['H1FY27']['ena_real']:.1f}"],
 ['EBITDA (₹ Cr)', '81', '96', '178', '192', '223', '117'],
 ['EBITDA per litre (₹)', '11.3', '9.2', '10.3', '8.4', '8.9', '9.8'],
 ['Capacity use', '100%', '73%*', '100%', '100%', '100%', '~74%**'],
]
p7 = f'''{h1('Distillery deep dive', 'Volume up 3.5x in four years; margin per litre held in an ₹8–11 band')}
{grid('minmax(0,1fr) minmax(0,1fr)', fig('Volume: ethanol + ENA (KL)', vol_svg) + legend(['Ethanol', 'ENA/SDS'], [S1, S2]),
      fig('EBITDA per litre (₹) — history and our forecast', epl_svg, 'Shaded = our estimates.'))}
{h3('Unit economics', 14)}
{table(['', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'H1 FY27'], real_rows, [34, 11, 11, 11, 11, 11, 11])}
{note('Our calculations from company volume and revenue data. Realisation = segment revenue ÷ volume. *Expanded capacity available from H2 FY23. **Fire at the 200 KLPD unit (19 Jun – 28 Aug 2026).')}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('What drove the margin', 6)}
{p('Per-litre EBITDA fell in FY25 as maize rose and DDGS weakened, then recovered in FY26–H1 FY27 on rice feedstock, maize-oil extraction, the second paddy-straw boiler and a richer PML mix (12% of distillery revenue vs 7%). Segment margin was 12.1% in H1 FY27 vs 10.5% a year earlier.')}
""", f"""
{h3('Our forecast logic', 6)}
{p('FY28E volume: 900 KLPD × 330 days × 88% = 2.61 lakh KL (FY26: 2.51 lakh KL on 750 KLPD). EBITDA/L ₹8.25, below the FY24–H1 FY27 average of ₹9.3. FY29E adds ~21,000 KL from Goyal in the second half and ₹8.75/L as ENA flexibility at Goyal and PML scale help.')}
""")}
{h3('Distillery by quarter', 12)}
{table(['₹ Cr', 'Q1 FY26', 'Q2 FY26', 'Q3 FY26', 'Q4 FY26', 'Q1 FY27', 'Q2 FY27'], [
 ['Volume (KL)', '63,421', '63,879', '62,750', '51,903', '57,163', '62,015'],
 ['Revenue', '526', '555', '513', '426', '466', '504'],
 ['EBITDA', '53', '60', '60', '50', '58', '59'],
 ['EBITDA margin', '10.1%', '10.8%', '11.7%', '11.8%', '12.4%', '11.9%'],
 ['EBITDA per litre (₹)', '8.4', '9.4', '9.6', '9.6', '10.1', '9.5'],
], [28, 12, 12, 12, 12, 12, 12])}
{note('Q1 and Q3 FY26 derived from half-year and full-year segment totals.')}
{sowhat('Each ₹1/L of EBITDA on 2.6 lakh KL is ~₹26 Cr of EBITDA, or ~₹0.66 of EPS. Margin per litre is the single number to watch in each quarterly result.')}
'''
page('P07-Distillery.dc.html', 'Distillery deep dive', 7, 'Segments', p7)

# =========================== PAGE 8: OTHER SEGMENTS ===========================
seg_rows = [
 ['Distillery', '1,929', '192', '10.0%', '2,020', '223', '11.0%', '970', '117', '12.1%'],
 ['Maize oil extraction & refinery', '981', '19', '1.9%', '749', '28', '3.7%', '337', '15', '4.5%'],
 ['Real estate', '7', '—', '—', '5', '—', '—', '1', '—', '—'],
]
p8 = f'''{h1('Other businesses and hidden assets', 'Small earnings, but cash and optionality')}
{table(['Segment (₹ Cr)', 'FY25 rev.', 'EBITDA', 'Margin', 'FY26 rev.', 'EBITDA', 'Margin', 'H1 27 rev.', 'EBITDA', 'Margin'], seg_rows, [22, 9, 8, 8, 9, 8, 8, 10, 9, 9])}
{note('Company presentations. Segment revenue excludes oil trading (Q2 FY27: ₹7 Cr revenue). Real estate EBITDA not split out.')}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('Edible oil: from brand to back-office', 0)}
{p('BCL closed its city-centre oil and vanaspati unit (a red-category plant near housing), moved ~25–30% of the machines to the distillery site and exited packaged oil in FY26. What is left is crude soft-oil import, refining (400 TPD), maize-oil extraction from its own distillery grain, and some trading. Revenue falls, margin rises: refinery EBITDA margin went from 1.9% (FY25) to 4.5% (H1 FY27).')}
{h3('Biodiesel: a free option')}
{p('A 75 KLPD biodiesel plant is OMC-registered but runs as an oil refinery, because OMCs pay ~₹95/L, which management calls unviable. A pricing reset would let it switch.')}
""", f"""
{h3('Assets not in earnings', 0)}
{table(['Asset', 'Value (₹ Cr)', 'Status'], [
 ['Oil-mill land, 18 acres, Bathinda', '~30', 'For sale; management target “next year or so”'],
 ['Plots / flats (real estate)', '~10', 'Plots left; flats sold out'],
 ['Investment property (Gurgaon etc.)', '43', 'Book value, Sep 2026; pledged to banks'],
 ['Insurance claim (fire)', 'Undisclosed', 'Expected in Q3 FY27'],
 ['Non-current investments', '41', 'Book value, Sep 2026'],
], [44, 18, 38], numcols=[1])}
{note('In our SOTP we count land and plots at ₹30 Cr (25% haircut) and investments at book. We ignore the insurance claim and investment property.')}
{h3('New growth legs (not in base case)', 10)}
{table(['Project', 'Size', 'Timing', 'Economics (mgmt)'], [
 ['CBG, Fatehabad', '20 TPD', 'Clearances ~3 mths; then build', '₹70 Cr rev., 40–45% EBITDA'],
 ['IMFL brands', '—', 'FY28–29', '~₹100 Cr launch spend'],
 ['Malt plant, Bathinda', '—', 'After Punjab elections', 'Supports IMFL'],
], [28, 14, 30, 28], numcols=[])}
""")}
'''
page('P08-Segments.dc.html', 'Other segments', 8, 'Segments', p8)

# =========================== PAGE 9: FINANCIAL HISTORY ===========================
q = M['quarters']
qrev_svg = bars(['Q1 26', 'Q2 26', 'Q3 26', 'Q4 26', 'Q1 27', 'Q2 27'], q['ebitda'], w=330, h=160, color=S1, label='Quarterly EBITDA, Rs crore')
margin_svg = lines(['FY22', 'FY23', 'FY24', 'FY25', 'FY26'], [[7.3, 7.1, 9.0, 7.3, 8.6], [4.3, 3.5, 4.4, 3.5, 4.3]], ['EBITDA margin', 'PAT margin'], [S1, S2], w=330, h=160, fmt='{:.1f}%', ymin=0, ymax=11, label='EBITDA and PAT margin, percent')
pl_rows = [
 ['Revenue from operations', '1,988*', '1,818*', '2,201', '2,910', '2,904', '1,319'],
 ['Growth y/y', '39%', '−9%', '21%', '32%', '0%', '−14%'],
 ['EBITDA (incl. other income)', '146', '130', '199', '214', '251', '132'],
 ['EBITDA margin', '7.3%', '7.1%', '9.0%', '7.3%', '8.6%', '10.0%'],
 ['Depreciation', '15', '25', '36', '46', '51', '29'],
 ['Finance cost', '18', '20', '33', '31', '33', '15'],
 ['PAT (incl. minority)', '85', '64', '96', '103', '125', '65'],
 ['EPS, diluted (₹)', '3.51', '2.74', '3.43', '3.26', '3.90', '2.08'],
 ['ROE (our calc.)', '—', '14.7%', '16.5%', '13.7%', '14.1%', '13.7%†'],
 ['ROCE (EBIT ÷ avg. equity + debt)', '—', '—', '15.7%', '13.4%', '13.9%', '—'],
]
p9 = f'''{h1('Financial history', 'Revenue has stalled at ~₹2,900 Cr while the mix improves')}
{table(['₹ Cr (consolidated)', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'H1 FY27'], pl_rows, [34, 11, 11, 11, 11, 11, 11])}
{note('*FY22–FY23 revenue per Screener (net of excise); FY24 onward as reported. EPS for FY22–23 adjusted for the 10:1 split (Oct 2023). †Annualised. FY26 PAT attributable to BCL owners: ₹115 Cr (Svaksha 25% minority until 30 Jun 2026).')}
<div style="height:10px"></div>
{grid('minmax(0,1fr) minmax(0,1fr)', fig('EBITDA by quarter (₹ Cr)', qrev_svg, 'EBITDA held at ₹66 Cr in Q1–Q2 FY27 despite the fire, on ENA mix and refinery margins.'),
      fig('Margins (%)', margin_svg) + legend(['EBITDA margin', 'PAT margin'], [S1, S2]))}
{h3('DuPont: why ROE is only ~14%', 12)}
{table(['', 'FY24', 'FY25', 'FY26'], [
 ['PAT margin', '4.4%', '3.5%', '4.3%'],
 ['Asset turnover (rev. ÷ avg. assets)', '1.84x', '2.04x', '1.81x'],
 ['Leverage (avg. assets ÷ avg. equity)', '2.05x', '1.89x', '1.80x'],
 [('ROE', 'b')[0], '16.5%', '13.7%', '14.1%'],
], [46, 18, 18, 18])}
{note('A low-margin, high-turnover business: ROE rises with margin per litre, not with revenue. Leverage is falling as debt is repaid.')}
'''
page('P09-History.dc.html', 'Financial history', 9, 'Financials', p9)

# =========================== PAGE 10: BALANCE SHEET & CASH FLOW ===========================
cf_svg = stacked(['FY24', 'FY25', 'FY26'], [[39, 63, 325]], ['CFO'], [S1], w=200, h=150, label='Cash from operations')
cfo_capex = bars(['FY22', 'FY23', 'FY24', 'FY25', 'FY26'], [95, 29, 39, 63, 325], w=330, h=160, color=S1, label='Cash from operations, Rs crore')
capex_svg = bars(['FY22', 'FY23', 'FY24', 'FY25', 'FY26'], [145, 250, 137, 134, 132], w=330, h=160, color=S2, label='Capex, Rs crore')
rep_svg = bars(['FY27', 'FY28', 'FY29', 'FY30', 'FY31', 'FY32', 'FY33'], [49, 60, 60, 56, 50, 31, 14], w=330, h=150, color=S1, label='Term-debt repayment schedule, Rs crore')
p10 = f'''{h1('Balance sheet and cash flow', 'FY26 was the turn: capex done, inventory released, cash up')}
{grid('minmax(0,1fr) minmax(0,1fr)', fig('Cash from operations (₹ Cr)', cfo_capex), fig('Capex (₹ Cr)', capex_svg))}
{note('FY22–FY23 from Screener; FY24–FY26 from company cash-flow statements (FY26 CFO ₹325 Cr company / ₹268 Cr Screener, differing on classification).')}
{h3('Balance sheet (₹ Cr)', 10)}
{table(['', 'Mar-24', 'Mar-25', 'Mar-26', 'Sep-26'], [
 ['Net worth (incl. minority)', '673', '831', '951', '950'],
 ['Gross borrowings', '476', '535', '568', '503'],
 ['Cash + liquid investments', '6', '28', '198', '98'],
 [('Net debt', 'b')[0], '470', '507', '371', '405'],
 ['Net debt ÷ equity', '0.70x', '0.61x', '0.39x', '0.43x'],
 ['Inventory', '385', '445', '274', '267'],
 ['Trade receivables', '122', '132', '80', '149'],
], [40, 15, 15, 15, 15])}
{note('Sep-26 net debt rose on the ~₹55 Cr Svaksha buy-out and higher OMC receivables. Term loans ₹278 Cr + working capital ₹180 Cr (30 Sep 2026); ~₹120 Cr carries interest subvention at ~4.25%; average cost under 7%.')}
<div style="height:10px"></div>
{grid('minmax(0,1fr) minmax(0,1fr)', f"""{fig('Term-debt repayment (₹ Cr)', rep_svg, 'Company schedule (Q2 FY27 deck).')}""", f"""
{h3('Credit view', 0)}
{p('Infomerics reaffirmed <b>IVR A+</b> and revised the outlook to <b>Positive</b> (29 Jun 2026) on ₹333 Cr of bank facilities (Canara, SBI). Short-term IVR A1+.')}
{h3('Working capital')}
{p('Inventory days fell from 51 (FY25) to 45 (FY26) as edible-oil stock was sold off. Receivable days were 13. ENA and SDS sell cash-and-carry; OMCs pay in ~21 days. Management targets lower working-capital use and “debt-free in five years”.')}
""")}
'''
page('P10-Balance.dc.html', 'Balance sheet and cash flow', 10, 'Financials', p10)

# =========================== PAGE 11: FORECASTS ===========================
def fr(k, fmt=f0): return [fmt(B[y][k]) for y in ['FY27E', 'FY28E', 'FY29E']]
eq27 = 949.8 + (B['FY27E']['pat_attr'] - 61.4); eq28 = eq27 + B['FY28E']['pat_attr'] - 10; eq29 = eq28 + B['FY29E']['pat_attr'] - 10
fc_rows = [
 ['Distillery volume (KL)', '2,50,781', *[f"{B[y]['dist_vol']:,}" for y in ['FY27E','FY28E','FY29E']]],
 ['Distillery EBITDA/L (₹)', '8.89', '8.57*', '8.25', '8.75'],
 ['Distillery revenue', '2,020', *fr('dist_rev')],
 ['Refinery revenue', '749', *fr('ref_rev')],
 [('Revenue from operations', 'b')[0], '2,904', *fr('rev')],
 ['Distillery EBITDA', '223', *fr('dist_ebitda')],
 ['Refinery EBITDA', '28', *fr('ref_ebitda')],
 [('EBITDA', 'b')[0], '251', *fr('ebitda')],
 ['EBITDA margin', '8.6%', *[pct(B[y]['margin']) for y in ['FY27E','FY28E','FY29E']]],
 ['Depreciation', '51', *fr('dep')],
 ['Finance cost', '33', *fr('fin')],
 ['PBT', '167', *fr('pbt')],
 ['Tax (25.2%)', '41', *fr('tax')],
 ['PAT to BCL owners', '115', *fr('pat_attr')],
 [('EPS (₹)', 'b')[0], '3.90', *fr('eps', f2)],
 ['Capex', '132', *fr('capex')],
 ['Net debt, year-end', '371', *[f0(M['net_debt']['base'][y]) for y in ['FY27E','FY28E','FY29E']]],
 ['ROE', '14.1%', pct(B['FY27E']['pat_attr']/((949.8+eq27)/2)), pct(B['FY28E']['pat_attr']/((eq27+eq28)/2)), pct(B['FY29E']['pat_attr']/((eq28+eq29)/2))],
]
p11 = f'''{h1('Forecasts', 'Earnings flat to FY28, then Goyal adds growth')}
{grid('minmax(0,1.25fr) minmax(0,1fr)', f"""
{table(['₹ Cr', 'FY26A', 'FY27E', 'FY28E', 'FY29E'], fc_rows, [40, 15, 15, 15, 15], est_cols=(2, 3, 4))}
{note('*FY27E blends H1 actual (₹9.8/L) with H2E (₹7.5/L). FY27E PAT to owners deducts ₹3.6 Cr minority for Q1 FY27.')}
""", f"""
{h3('Key assumptions', 0)}
{table(['Driver', 'FY27E', 'FY28E', 'FY29E'], [
 ['Capacity (KLPD)', '900', '900', '900 + 250 (H2)'],
 ['Utilisation', '~74% H1 / 85% H2', '88%', '88%'],
 ['Distillery rev./L (₹)', '80 (H2)', '81', '82'],
 ['Refinery margin', '4.0%', '4.0%', '4.0%'],
 ['Other income', 'in EBITDA', '~₹9 Cr', '~₹9 Cr'],
], [34, 22, 22, 22], numcols=[])}
{h3('What we leave out')}
{p('Insurance claim (Q3 FY27), ₹30 Cr land sale, CBG plant (~₹28–32 Cr EBITDA at maturity on management’s numbers), IMFL launch, any ethanol price revision, any E21+ mandate. All are upside except IMFL spending.')}
{h3('Where we could be wrong')}
{p('Margin per litre is the swing factor (see p. 14). Utilisation above 88% needs either an OMC top-up like ESY 2025-26 or stronger ENA demand. The dedicated ethanol lines (500 KLPD) cannot switch to ENA.')}
{h3('Versus guidance')}
{p('Management sees FY27–28 EBITDA margins “similar or better” and peak revenue of ~₹2,900 Cr on current capacity. We are below them on margin and in line on revenue.')}
""")}
'''
p11 += grid('minmax(0,1fr) minmax(0,1fr)', fig('EBITDA (₹ Cr): history and forecast', bars(['FY22','FY23','FY24','FY25','FY26','FY27E','FY28E','FY29E'], [146,130,199,214,251,round(B['FY27E']['ebitda']),round(B['FY28E']['ebitda']),round(B['FY29E']['ebitda'])], w=330, h=160, color=S1, label='EBITDA history and forecast', est_from=5)), fig('EPS (₹): history and forecast', bars(['FY22','FY23','FY24','FY25','FY26','FY27E','FY28E','FY29E'], [3.51,2.74,3.43,3.26,3.90,round(eps27,2),round(eps28,2),round(eps29,2)], w=330, h=160, color=S2, fmt='{:.2f}', label='EPS history and forecast', est_from=5)))
page('P11-Forecasts.dc.html', 'Forecasts', 11, 'Forecasts', p11)

# =========================== PAGE 12: VALUATION I (SOTP + PEERS) ===========================
S = M['sotp']
sb = S['base']
sotp_rows = [
 ['Distillery', f"{B['FY28E']['dist_ebitda']:.0f}", '6.0x', f"{sb['dist']:,.0f}", f"{sb['dist']/29.5163:.1f}"],
 ['Refinery and extraction', f"{B['FY28E']['ref_ebitda']:.0f}", '4.0x', f"{sb['ref']:,.0f}", f"{sb['ref']/29.5163:.1f}"],
 ['Land and plots (25% haircut)', '—', '—', f"{sb['land']:,.0f}", f"{sb['land']/29.5163:.1f}"],
 ['Investments (book)', '—', '—', f"{sb['invest']:,.0f}", f"{sb['invest']/29.5163:.1f}"],
 [('Enterprise value', 'b')[0], '', '', f"{sb['ev']:,.0f}", f"{sb['ev']/29.5163:.1f}"],
 ['Less: net debt (FY27E)', '', '', f"−{sb['net_debt']:,.0f}", f"−{sb['net_debt']/29.5163:.1f}"],
 [('Equity value', 'b')[0], '', '', f"{sb['equity']:,.0f}", f"<b>{sb['per_share']:.1f}</b>"],
]
peer_svg = hbars(['Balrampur Chini', 'Gulshan Polyols', 'Globus Spirits', 'Associated Alc.', 'BCL (TTM)', 'BCL at target'], [34.9, 22.2, 22.1, 13.1, PRICE/ttm_eps, TP/ttm_eps], w=330, color=S1, fmt='{:.1f}x', label='Trailing P/E, distillery peers', hi_idx=4)
p12 = f'''{h1('Valuation I: sum of the parts and peers', 'Even at a ~55–60% discount to peers, the stock is worth ₹37–38')}
{grid('minmax(0,1.15fr) minmax(0,1fr)', f"""
{h3('SOTP on FY28E EBITDA', 0)}
{table(['Part', 'EBITDA', 'Multiple', '₹ Cr', '₹/share'], sotp_rows, [36, 14, 14, 18, 18])}
{note('Multiples: 6x EV/EBITDA for the distillery (BCL trades at 4.6x today) is a deliberate discount for size, policy exposure and history; peers trade at 13–35x earnings. 4x for a commodity refinery.')}
{h3('P/E cross-check', 12)}
{table(['', 'Value'], [
 ['FY28E EPS (₹)', f2(eps28)],
 ['Target P/E (x)', '9.0'],
 ['Value per share (₹)', f"{M['pe_val']['base']['value']:.1f}"],
 ['BCL own 5-yr median P/E (x)', '12.7'],
 ['BCL 10-yr range (x)', '2.4–17.0'],
], [70, 30])}
{fig('BCL year-end P/E (x), our calc.', bars(['FY20','FY21','FY22','FY23','FY24','FY25','FY26','TTM'], [2.4,6.2,12.7,14.3,17.0,11.1,6.7,round(PRICE/ttm_eps,1)], w=360, h=150, color=S1, fmt='{:.1f}', label='BCL year-end P/E history', est_from=7))}
{note('9x sits below BCL’s own 5-year median (12.7x, FY22–FY26 year-end) because earnings are flat to FY28. Median is our calc. from Screener year-end prices.')}
""", f"""
{fig('Trailing P/E (x)', peer_svg, 'Peers as of 10–15 Dec 2026 (Valueresearch, Screener, rupeezy, ICICIdirect). P/E bases differ across sites; treat as indicative.')}
<div style="height:8px"></div>
{table(['Peer', 'M-cap (₹ Cr)', 'P/E', 'P/B'], [
 ['Globus Spirits', '2,206', '22.1', '1.7'],
 ['Gulshan Polyols', '~950', '22.2', '1.2'],
 ['Associated Alcohols', '1,001', '13.1', '1.4'],
 ['Balrampur Chini', '~13,900', '34.9', '3.1'],
 [('BCL Industries', 'b')[0], '792', f'{PRICE/ttm_eps:.1f}', f'{PRICE/bvps:.2f}'],
], [40, 22, 19, 19])}
{h3('Target blend', 12)}
{table(['Method', 'Weight', '₹/share'], [
 ['SOTP (FY28E)', '60%', f"{sb['per_share']:.1f}"],
 ['P/E 9x FY28E', '40%', f"{M['pe_val']['base']['value']:.1f}"],
 [('12-month target', 'b')[0], '', f"<b>{M['targets']['base']:.1f} → ₹{TP}</b>"],
], [50, 20, 30])}
""")}
'''
page('P12-Valuation.dc.html', 'Valuation: SOTP and peers', 12, 'Valuation', p12)

# =========================== PAGE 13: DCF ===========================
D = M['dcf']
dcf_rows = [[r['year'], f"{r['ebitda']:.0f}", f"{r['ebit']:.0f}", f"{r['fcff']:.0f}", f"{r['df']:.2f}", f"{r['pv']:.0f}"] for r in D['rows']]
sens = M['dcf_sens']
sens_rows = [[f"{float(w)*100:.1f}%"] + [f"{sens[w][g]:.0f}" for g in ['0.030', '0.035', '0.040', '0.045', '0.050']] for w in ['0.115', '0.120', '0.125', '0.130', '0.135']]
wb = M['wacc_build']; rd = M['reverse_dcf']
p13 = f'''{h1('Valuation II: DCF and what the price implies', '3–5 year fair value ₹49; the market prices ₹5.9 per litre forever')}
{grid('minmax(0,1.2fr) minmax(0,1fr)', f"""
{h3('FCFF DCF (base case)', 0)}
{table(['₹ Cr', 'EBITDA', 'EBIT', 'FCFF', 'Discount', 'PV'], dcf_rows, [20, 16, 16, 16, 16, 16])}
{table(['', '₹ Cr'], [
 ['PV of FCFF, FY28E–FY33E', f"{D['pv_explicit']:,.0f}"],
 ['PV of terminal value (g = 4%)', f"{D['pv_tv']:,.0f}"],
 ['+ investments and land', '71'],
 ['Enterprise value', f"{D['ev']:,.0f}"],
 ['− net debt (Sep-26)', f"{M['net_debt_sep26']:.0f}"],
 [('Equity value / per share', 'b')[0], f"{D['equity']:,.0f} / ₹{D['per_share']:.1f}"],
], [64, 36])}
{note('FY30E adds a full year of Goyal at 75% use and ₹8.75/L; EBITDA then grows 5% a year to FY33E. Maintenance capex ₹70–85 Cr. Terminal value is 70% of EV, so treat this as a long-term anchor, not a 12-month target.')}
""", f"""
{h3('Discount rate', 0)}
{table(['Input', 'Value'], [
 ['Risk-free (10-yr G-sec)', '6.7%'],
 ['Beta (assumed, small-cap commodity)', '1.1'],
 ['Equity risk premium', '7.0%'],
 ['Small-cap premium', '1.0%'],
 ['Cost of equity', pct(wb['ke'])],
 ['Cost of debt (after tax)', pct(wb['kd'])],
 ['Weights E / D (market)', f"{wb['we']*100:.0f}% / {wb['wd']*100:.0f}%"],
 ['WACC (build)', pct(wb['wacc'])],
 [('WACC used', 'b')[0], '12.5%'],
], [64, 36])}
{note('We add ~100 bp to the build for policy and execution risk.')}
{h3('Sensitivity: value per share (₹)', 10)}
{table(['WACC \\ g', '3.0%', '3.5%', '4.0%', '4.5%', '5.0%'], sens_rows, [20, 16, 16, 16, 16, 16])}
""")}
{h3('Reverse DCF: what is in the price?', 14)}
{grid('repeat(4,minmax(0,1fr))', kpi('EV ex-investments', f"₹{rd['ev_now']:,.0f} Cr", 'at ₹26.84'), kpi('Implied steady EBITDA', f"₹{rd['implied_ebitda']:.0f} Cr", 'vs ₹251 Cr in FY26', '#C2410C'), kpi('Implied distillery EBITDA/L', f"₹{rd['implied_per_l']:.1f}", 'at 88% use of 900 KLPD', '#C2410C'), kpi('Lowest actual, FY22–H1 27', '₹8.4', 'FY25', '#0F7B3F'), gap=14)}
{sowhat('To justify today’s price, distillery margin would have to fall about a third below its worst year and stay there, with no value for Goyal, CBG or land. We think that is too pessimistic.')}
'''
page('P13-DCF.dc.html', 'Valuation: DCF', 13, 'Valuation', p13)

# =========================== PAGE 14: SCENARIOS ===========================
FB, FU = F['bear'], F['bull']
tg = M['targets']
scen_rows = [
 ['Distillery EBITDA/L FY28E (₹)', '6.50', '8.25', '10.00'],
 ['Utilisation FY28E', '82%', '88%', '93%'],
 ['FY28E EBITDA (₹ Cr)', f0(FB['FY28E']['ebitda']), f0(B['FY28E']['ebitda']), f0(FU['FY28E']['ebitda'])],
 ['FY28E EPS (₹)', f2(FB['FY28E']['eps']), f2(eps28), f2(FU['FY28E']['eps'])],
 ['SOTP multiples (distillery / refinery)', '5x / 3x', '6x / 4x', '7x / 4.5x'],
 ['P/E applied', '7x', '9x', '11x'],
 ['Value per share (₹)', f"{tg['bear']:.0f}", f"{TP} (calc. {tg['base']:.1f})", f"{tg['bull']:.0f}"],
 ['Return from ₹26.84', f"{(tg['bear']/PRICE-1)*100:+.0f}%", f"{UP*100:+.0f}%", f"{(tg['bull']/PRICE-1)*100:+.0f}%"],
 ['Probability (our view)', '25%', '50%', '25%'],
]
tps = M['tp_sens']
tsr = [[f"₹{k}"] + [f"{tps[k][u]:.0f}" for u in ['0.78', '0.83', '0.88', '0.93']] for k in ['6.0', '7.0', '8.25', '9.0', '10.0']]
p14 = f'''{h1('Scenarios and sensitivity', 'Probability-weighted value ₹39; downside to ₹18 needs margins to break')}
{table(['', 'Bear', 'Base', 'Bull'], scen_rows, [46, 18, 18, 18])}
{grid('minmax(0,1fr) minmax(0,1fr) minmax(0,1fr)', card(f"""<b style="color:#C2410C">Bear · ₹{tg['bear']:.0f}</b>{p('Maize stays ₹29–30/kg, FCI rice is short in Q4, ENA prices fall back as sugar mills divert more, and OMCs give BCL no top-up. Margin ₹6.5/L, utilisation 82%. Goyal capex pushes net debt to ~₹430 Cr.', 4, 12)}""", '#FFF4EC'),
 card(f"""<b style="color:#14213D">Base · ₹{TP}</b>{p('Margin settles at ₹8.25/L as BCL leans on rice and ENA. Volumes ~2.6 lakh KL. Goyal starts in H2 FY29. Stock re-rates to 9x, still below its own history.', 4, 12)}"""),
 card(f"""<b style="color:#0F7B3F">Bull · ₹{tg['bull']:.0f}</b>{p('Maize price restored toward ₹72–75/L or E21 lifts demand; 93% use; ₹10/L margin as in FY22/FY24; land sold; CBG on track. P/E 11x, still half of peers.', 4, 12)}""", '#EFF8F2'))}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('Target price sensitivity (₹, 9x FY28E EPS)', 14)}
{table(['EBITDA/L \\ use', '78%', '83%', '88%', '93%'], tsr, [24, 19, 19, 19, 19])}
{note('Rows: distillery EBITDA per litre in FY28E. Columns: utilisation of 900 KLPD.')}
""", f"""
{h3('Rules of thumb', 14)}
{table(['Change', 'FY28E EPS impact'], [
 ['±₹1/L distillery EBITDA', '±₹0.66 (±16%)'],
 ['±5 pts utilisation', '±₹0.30 (±7%)'],
 ['±₹1/L ethanol price (on ~1.1 lakh KL)', '±₹0.28'],
 ['±₹1/kg maize on ~30% of volume, not passed on', '∓₹0.54'],
 ['±1 pt refinery margin', '±₹0.19'],
 ['±100 bp interest on ₹500 Cr', '∓₹0.13'],
], [62, 38])}
""")}
'''
page('P14-Scenarios.dc.html', 'Scenarios and sensitivity', 14, 'Valuation', p14)

# =========================== PAGE 15: TECHNICALS ===========================
lv = [(28.6, '₹28.6 50-DMA', '#00866b'), (32.5, '₹32.5 200-DMA', '#C2410C'), (25.5, '₹25.5 support', '#14213D')]
px1 = line_price(M['price_series'], w=682, h=230, label='BCL share price since Jan 2025 with 50 and 200 day averages and key levels', start='2025-06-01', levels=lv)
px5 = line_price(M['price_series'], w=330, h=150, label='BCL share price, five years, split adjusted', show_sma=False)
p15 = f'''{h1('Technical view: the next few weeks', 'Down-trend intact, but selling is drying up near the 52-week low')}
{fig('Daily close since Jun 2025 (₹), 50-DMA, 200-DMA and levels', px1)}
{legend(['Close', '50-DMA', '200-DMA'], [S1, S3, S2])}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('Indicators (18 Dec 2026)', 10)}
{table(['Indicator', 'Reading', 'Read'], [
 ['Price vs 20 / 50 / 200-DMA', f"{T['sma20']} / {T['sma50']} / {T['sma200']}", 'Below all: down-trend'],
 ['RSI (14)', f"{T['rsi14']}", 'Weak, not oversold'],
 ['MACD vs signal', f"{T['macd']} vs {T['macd_signal']}", 'Just crossed up: early turn'],
 ['ATR (14)', f"₹{T['atr14']}", '~3% daily range'],
 ['Volume, 20d vs 100d avg.', f"{T['vol20']/1e5:.1f} vs {T['vol100']/1e5:.1f} lakh", 'Selling pressure fading'],
 ['Delivery %, 20d avg.', f"{T['dly20']}%", 'Holders, not traders'],
 ['Return 1m / 3m / 1y', f"{T['r1m']*100:.0f}% / {T['r3m']*100:.0f}% / {T['r1y']*100:.0f}%", 'Laggard'],
 ['Annualised volatility (1y)', f"{T['ann_vol']*100:.0f}%", 'High: size positions small'],
], [38, 30, 32], numcols=[])}
""", f"""
{h3('Trading plan (weeks)', 10)}
{table(['Level', '₹', 'Action'], [
 ['Buy zone', '25.5–27.5', 'Accumulate in 2–3 tranches'],
 ['Stop (daily close)', '< 24.9', 'Below 52-wk low less ~0.75 ATR'],
 ['First hurdle', '28.6–28.9', '50-DMA and Dec-4 high'],
 ['Second hurdle', '30.2–30.6', 'Nov high; breakout level'],
 ['Trend change', '> 32.5', 'Close above 200-DMA'],
], [30, 22, 48], numcols=[1])}
{note('Risk-reward to first hurdle ~1:1; to ₹30.5 ~2:1. Weeks call: Accumulate on dips, not chase.')}
<div style="height:6px"></div>
{fig('Five years, split-adjusted (₹)', px5, f"All-time high ₹{T['ath']:.1f} ({T['ath_date']}). Price fell ~60% over three years as earnings were flat and equity was diluted.")}
""")}
{note('Price data: NSE daily file 19 Dec 2021 – 18 Dec 2026, adjusted for the 10:1 split (Oct 2023). Gaps in the file: 4 Jan – 28 Mar 2022 and 8 Apr – 10 Jul 2022. Technical levels are judgement, not forecasts.')}
'''
page('P15-Technicals.dc.html', 'Technical view', 15, 'Technicals', p15)

# =========================== PAGE 16: GOVERNANCE ===========================
p16 = f'''{h1('Governance and capital allocation', 'Clean on pledges and audit; a few filing lapses and heavy dilution to watch')}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('Ownership (Sep 2026)', 0)}
{table(['Holder', '%'], [
 ['Promoters (Mittal family)', '58.23'],
 ['Public / retail', '40.72'],
 ['FIIs', '0.12'],
 ['DIIs', '0.01'],
 ['Government (custodian)', '0.92'],
], [70, 30])}
{note('No mutual-fund holding; nil promoter pledge. Promoters rose from 58.03% to 58.23% in Q4 FY26.')}
{h3('Board', 10)}
{table(['Name', 'Role'], [
 ['Maj. Gen. P. S. Bal (Retd.)', 'Chairman, independent'],
 ['Rajinder Mittal', 'Managing Director'],
 ['Kushal Mittal', 'Joint MD'],
 ['Sat Narain Goyal', 'Whole-time director (since 1981)'],
 ['Kahan Singh Pannu (ex-IAS)', 'Independent'],
 ['Neerja Jain', 'Independent'],
], [52, 48], numcols=[])}
""", f"""
{h3('Scorecard', 0)}
{table(['Test', 'Finding', 'Flag'], [
 ['Audit opinion', 'Unqualified; KAM on capitalisation (₹123 Cr FY26 capex). Auditor AMRG &amp; Associates', 'Green'],
 ['Pledge', 'Nil', 'Green'],
 ['Credit rating', 'IVR A+ / Positive', 'Green'],
 ['SEBI', 'Settled SCN against company and MD (LODR 31(4), ICDR, PIT) in Mar 2025', 'Amber'],
 ['Disclosure lapses', 'RPT filings 20 days and 1 day late; ₹23,600 exchange fine (Reg 13(3))', 'Amber'],
 ['Dilution', 'Shares up 22% FY23–FY25 via preferential warrants at ₹360 (pre-split)', 'Amber'],
 ['Related parties', 'Transactions with subsidiaries and promoter entities; stated arm’s length', 'Watch'],
 ['Dividend', '~₹10 Cr; mgmt says no higher payout as cash goes to growth', 'Watch'],
], [24, 60, 16], numcols=[])}
{h3('Capital allocation, past five years', 10)}
{p('Gross block rose from ₹264 Cr (FY22) to ₹1,068 Cr (FY26) while EBITDA went from ₹146 Cr to ₹251 Cr: ~₹800 Cr invested for ~₹105 Cr of extra EBITDA, a ~13% pre-tax return. Acceptable, not exceptional. The next ₹250 Cr (Goyal) goes into an over-supplied market, so we want ENA approval there before construction.')}
""")}
{sowhat('Governance is not a reason to avoid the stock, but it explains part of the discount. A cleaner filing record and a first mutual-fund holder would help the re-rating.')}
'''
page('P16-Governance.dc.html', 'Governance', 16, 'Governance', p16)

# =========================== PAGE 17: RISKS & CATALYSTS ===========================
p17 = f'''{h1('Risks, signals and catalysts', 'What could break the call, and how we would know')}
{table(['Risk', 'Impact', 'Signal we watch', 'Likelihood'], [
 ['Maize stays high, no price revision', '₹1/L margin = ₹0.66 EPS', 'Maize mandi price; OMC price notice', 'High'],
 ['Lower OMC allocation for ESY 2026-27', 'Dedicated 500 KLPD under-used', 'Allocation letters (Dec–Jan)', 'Medium'],
 ['FCI rice supply or price change', 'Rice is BCL’s cheapest feed', 'OMSS(D) notices; Q4 exclusion', 'Medium'],
 ['ENA price falls as sugar recovers', 'Hits the flexible 400 KLPD', 'ENA ₹/L in concalls (now ₹68–70)', 'Medium'],
 ['Goyal capex in an over-supplied market', 'Net debt up ~₹100 Cr', 'EC for ENA flexibility (~Aug 2027)', 'Medium'],
 ['IMFL launch burns cash', '~₹100 Cr spend', 'Launch plan, ad spend', 'Medium'],
 ['Plant accident (Jun 2026 fire)', 'Lost volume', 'Insurance settlement in Q3', 'Low'],
 ['Governance / filing lapses', 'Keeps discount wide', 'Exchange notices; RPT filings', 'Low–Med'],
 ['Punjab excise policy (PML)', '12% of distillery rev.', 'State excise policy, elections', 'Medium'],
], [30, 24, 30, 16], numcols=[])}
{grid('minmax(0,1fr) minmax(0,1fr)', f"""
{h3('Catalyst calendar', 12)}
{table(['When', 'Event', 'Why it matters'], [
 ['Dec 2026 – Jan 2027', 'ESY 2026-27 allocations', 'Sets FY28 ethanol volume'],
 ['~1 Feb 2027', 'Q3 FY27 results', 'First full quarter at 900 KLPD; insurance claim'],
 ['Q1 2027', 'CBG clearances; P&amp;M tender', 'Second growth leg'],
 ['2027', 'Oil-mill land sale', '~₹30 Cr cash'],
 ['Any time', 'Maize ethanol price revision', 'AIDA seeks ₹75/L'],
 ['~Aug 2027', 'Goyal ENA clearance', 'De-risks the ₹250 Cr capex'],
 ['2027–2029', 'E21 / E25 decisions', 'Structural demand'],
], [26, 34, 40], numcols=[])}
""", f"""
{h3('We would cut to HOLD if…', 12)}
<ul style="margin:4px 0 0;padding-left:18px;font-size:12.5px;line-height:1.55">
<li>Distillery EBITDA/L falls below ₹6.5 for two straight quarters.</li>
<li>ESY 2026-27 ethanol allocation is under ~90,000 KL with no ENA offset.</li>
<li>Net debt goes above ₹500 Cr before Goyal earns.</li>
<li>A new SEBI or exchange action on disclosure.</li>
</ul>
{h3('We would raise the target if…', 12)}
<ul style="margin:4px 0 0;padding-left:18px;font-size:12.5px;line-height:1.55">
<li>Maize ethanol price is restored to ₹71.86 or higher.</li>
<li>A blending mandate above E20 is notified.</li>
<li>Goyal gets ENA flexibility and CBG starts on time.</li>
</ul>
{h3('Strongest counter-argument', 12)}
{p('Earnings have not grown since FY24 on a per-share basis (₹3.43 → ₹3.90 → ~₹4.0E) despite ₹800 Cr of capex, and the next leg again depends on government pricing. A cheap stock can stay cheap.')}
""")}
'''
page('P17-Risks.dc.html', 'Risks and catalysts', 17, 'Risks', p17)

# =========================== PAGE 18: FINAL CALL + SOURCES ===========================
p18 = f'''{h1('Final call', 'BUY with a ₹38 target; accumulate on dips; long-term hold')}
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-bottom:12px">
{card(f"""<div style="font-size:10.5px;letter-spacing:0.08em;color:#5B6472;font-weight:700">NEXT FEW WEEKS</div><div style="font-family:'Source Serif 4',Georgia,serif;font-size:21px;font-weight:700;color:#14213D">Accumulate on dips</div>{p('Buy ₹25.5–27.5; stop on close below ₹24.9; hurdles ₹28.6 and ₹30.5. Q3 results (~1 Feb) are the next trigger.', 4, 12)}""")}
{card(f"""<div style="font-size:10.5px;letter-spacing:0.08em;color:#5B6472;font-weight:700">12 MONTHS</div><div style="font-family:'Source Serif 4',Georgia,serif;font-size:21px;font-weight:700;color:#0F7B3F">BUY · ₹{TP} (+{UP*100:.0f}%)</div>{p(f'Range ₹{BEAR} (bear) to ₹{BULL} (bull); probability-weighted ₹39. Implies 9.3x FY28E P/E and 5.9x EV/EBITDA.', 4, 12)}""", '#EFF8F2')}
{card(f"""<div style="font-size:10.5px;letter-spacing:0.08em;color:#5B6472;font-weight:700">3–5 YEARS</div><div style="font-family:'Source Serif 4',Georgia,serif;font-size:21px;font-weight:700;color:#14213D">Hold · fair value ₹{DCFV}</div>{p('DCF band ₹42–58. If delivered, ~22% a year over three years plus dividends; this rests on Goyal, CBG and stable policy.', 4, 12)}""")}
</div>
{h3('Quarterly checklist: what to track', 4)}
{table(['Metric', 'Where', 'Base-case level', 'Red flag'], [
 ['Distillery EBITDA per litre', 'Segment slide', '₹8–9', '&lt; ₹6.5 two quarters'],
 ['Total distillery volume', 'Ops slide', '~65,000 KL / qtr', '&lt; 55,000 KL'],
 ['ENA share of volume', 'Ops slide', '30–40%', 'ENA price &lt; ₹58/L'],
 ['Ethanol allocation (ESY 26-27)', 'Concall / OMC', '~1.1 lakh KL', '&lt; 90,000 KL'],
 ['Net debt', 'Balance sheet', '₹330–360 Cr', '&gt; ₹500 Cr'],
 ['Goyal ENA clearance', 'Concall', '~Aug 2027', 'Build starts without it'],
], [32, 18, 25, 25], numcols=[])}
{h3('Sources', 10)}
<ol style="margin:0;padding-left:18px;font-size:11px;line-height:1.45;color:#374151;columns:2;column-gap:24px">
<li>BCL Industries annual reports FY22–FY26 (46th–50th)</li>
<li>Investor presentations Q1 FY25, Q3 FY25 – Q2 FY27</li>
<li>Earnings-call transcripts Q3 FY25 – Q4 FY26, Q2 FY27 (6 Nov 2026); Q1 FY27 via Sovrenn summary</li>
<li>Unaudited results, quarter ended 30 Sep 2026</li>
<li>Infomerics rating letter, 29 Jun 2026</li>
<li>Screener.in export; NSE daily prices (19 Dec 2021 – 18 Dec 2026)</li>
<li>Deccan Chronicle, AgroSpectrum, Chinimandi: ESY 2026-27 tender, prices, bids</li>
<li>Outlook, Chinimandi, Bioenergy Times: FCI rice ₹2,390/qtl, 7.2 MT allocation</li>
<li>BusinessWorld, Business Today: AIDA price demand; maize prices vs MSP</li>
<li>Autocar India, Business Today, Outlook: E22–E30 standards; roadmap; no immediate hike</li>
<li>S&amp;P Global: grain share of ethanol supply</li>
<li>Peer prices: Valueresearch, Screener, rupeezy, ICICIdirect, upstox (10–15 Dec 2026)</li>
<li>Shareholding: arthneeti, pocketful, canmoney (BSE filing)</li>
</ol>
{h3('Method notes', 10)}
{p('All ₹ figures in crore unless stated. Historical figures are company-reported consolidated numbers including excise; Screener nets excise, so its revenue is ~4% lower. EPS is attributable to BCL owners. Estimates (E), scenarios, multiples, unit economics and technical levels are the author’s judgements. Price frozen at the NSE close of 18 Dec 2026 (₹26.84).', 0, 11.5)}
{h3('Disclosure', 10)}
<div style="font-size:11px;line-height:1.45;color:#374151;border:1px solid #D5D9E0;border-radius:8px;padding:10px 12px">
This report is independent student research by Lnv Lochan Ch and is not investment advice, a solicitation or a recommendation to any specific person; the author is not a SEBI-registered research analyst or investment adviser. The author previously worked with BCL Industries on research and investor roadshow material. This report uses only publicly available information. The author does/does not hold shares in BCL Industries [state before sharing]. Readers should do their own research and consult a registered adviser before investing. Small-cap stocks are volatile and illiquid; you can lose money.
</div>
'''
page('P18-Final.dc.html', 'Final call and sources', 18, 'Conclusion', p18)

exec(open('/home/claude/bcl/work/tearsheet.py').read())
print('pages written')
