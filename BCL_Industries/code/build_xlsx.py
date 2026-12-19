import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

M = json.load(open('/home/claude/bcl/work/model.json'))
wb = Workbook()
F = 'Arial'
BLUE = Font(name=F, color='0000FF', size=10)
BLK = Font(name=F, color='000000', size=10)
GRN = Font(name=F, color='008000', size=10)
BOLD = Font(name=F, bold=True, size=10)
HDR = Font(name=F, bold=True, color='FFFFFF', size=10)
TITLE = Font(name=F, bold=True, size=14, color='14213D')
NOTE = Font(name=F, italic=True, size=9, color='5B6472')
HFILL = PatternFill('solid', fgColor='14213D')
YEL = PatternFill('solid', fgColor='FFFF00')
EST = PatternFill('solid', fgColor='EEF3FA')
thin = Side(style='thin', color='C9CED6')
NUM = '#,##0;(#,##0);-'
NUM1 = '#,##0.0;(#,##0.0);-'
NUM2 = '#,##0.00;(#,##0.00);-'
PCT = '0.0%;(0.0%);-'
MULT = '0.0x'

def hdr(ws, row, vals, col=1):
    for i, v in enumerate(vals):
        c = ws.cell(row=row, column=col + i, value=v)
        c.font = HDR; c.fill = HFILL; c.alignment = Alignment(horizontal='center' if i else 'left', wrap_text=True)

def put(ws, ref, v, font=BLK, fmt=None, fill=None, note=None):
    c = ws[ref]; c.value = v; c.font = font
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    if note: c.comment = Comment(note, 'Lnv Lochan Ch')
    return c

def widths(ws, ws_w):
    for i, w in enumerate(ws_w, start=1): ws.column_dimensions[L(i)].width = w

# ===================== README =====================
ws = wb.active; ws.title = 'README'
widths(ws, [110])
lines = [
 ('BCL Industries Ltd (NSE: BCLIND) — financial model', TITLE),
 ('Companion to the equity research initiation dated 19 Dec 2026 · Author: Lnv Lochan Ch · Student research, not investment advice', NOTE),
 ('', BLK),
 ('How to use', BOLD),
 ('1. Pick a scenario on the Assumptions sheet (cell C4): 1 = Bear, 2 = Base, 3 = Bull. Everything flows from there.', BLK),
 ('2. Change any blue number on Assumptions to test your own view. Yellow cells are the key levers.', BLK),
 ('3. Model = segment build and P&L FY27E–FY29E; Valuation = SOTP, P/E and the 12-month target; DCF = 3–5 year value; Sensitivity = target grid.', BLK),
 ('4. History, Peers and Prices hold the source data (values, with sources noted).', BLK),
 ('', BLK),
 ('Colour code', BOLD),
 ('Blue text = hard-coded input · Black = formula · Green = link to another sheet · Yellow fill = key assumption', BLK),
 ('', BLK),
 ('Units', BOLD),
 ('₹ crore unless stated. Volumes in KL (kilolitres). Per-litre figures in ₹. FY = April–March. ESY = ethanol supply year (Nov–Oct).', BLK),
 ('', BLK),
 ('Sources', BOLD),
 ('Company annual reports FY22–FY26; investor presentations Q3 FY25–Q2 FY27; concall transcripts; Q2 FY27 results; Infomerics rating (29 Jun 2026);', BLK),
 ('Screener.in export; NSE daily price file (19 Dec 2021 – 18 Dec 2026); OMC ESY 2026-27 tender (Deccan Chronicle, AgroSpectrum, Chinimandi); peer prices (Valueresearch, Screener, rupeezy).', BLK),
 ('Estimates, multiples and per-litre economics are the author’s judgements.', NOTE),
]
for i, (t, f) in enumerate(lines, start=1):
    c = ws.cell(row=i, column=1, value=t); c.font = f; c.alignment = Alignment(wrap_text=True)

# ===================== ASSUMPTIONS =====================
A = wb.create_sheet('Assumptions')
widths(A, [44, 12, 12, 12, 12, 56])
put(A, 'A1', 'Assumptions', TITLE)
put(A, 'A2', 'Blue = input. Change the scenario in C4.', NOTE)
put(A, 'A4', 'Scenario selected (1 Bear, 2 Base, 3 Bull)', BOLD)
put(A, 'C4', 2, BLUE, '0', YEL)
put(A, 'D4', '=INDEX({"Bear","Base","Bull"},C4)', BLK)

hdr(A, 6, ['Scenario levers', 'Bear', 'Base', 'Bull', 'Selected', 'Note'])
lev = [
 ('Distillery EBITDA/L, H2 FY27E (₹)', 6.5, 7.5, 8.5, NUM2, 'Maize price cut to ₹68.86/L for ESY 2026-27; maize ₹29–30/kg'),
 ('Distillery EBITDA/L, FY28E (₹)', 6.5, 8.25, 10.0, NUM2, 'FY22–H1 FY27 actual range ₹8.4–11.3'),
 ('Distillery EBITDA/L, FY29E (₹)', 7.0, 8.75, 10.5, NUM2, ''),
 ('Utilisation, H2 FY27E', 0.80, 0.85, 0.92, PCT, 'Of 900 KLPD'),
 ('Utilisation, FY28E', 0.82, 0.88, 0.93, PCT, ''),
 ('Utilisation, FY29E', 0.82, 0.88, 0.93, PCT, ''),
 ('Refinery EBITDA margin', 0.03, 0.04, 0.045, PCT, 'FY26 3.7%, H1 FY27 4.5%'),
 ('SOTP multiple, distillery (EV/EBITDA)', 5.0, 6.0, 7.0, MULT, 'BCL trades ~4.6x TTM'),
 ('SOTP multiple, refinery (EV/EBITDA)', 3.0, 4.0, 4.5, MULT, ''),
 ('Target P/E on FY28E EPS', 7.0, 9.0, 11.0, MULT, 'BCL 5-yr median 12.7x; peers ~22x'),
]
for i, (lab, b, m, u, fmt, nt) in enumerate(lev):
    r = 7 + i
    put(A, f'A{r}', lab)
    for col, v in zip('BCD', (b, m, u)): put(A, f'{col}{r}', v, BLUE, fmt)
    put(A, f'E{r}', f'=INDEX(B{r}:D{r},$C$4)', BLK, fmt, YEL)
    put(A, f'F{r}', nt, NOTE)
# named rows for reference
LV = {k: f'Assumptions!$E${7+i}' for i, k in enumerate(['epl_h2', 'epl28', 'epl29', 'u_h2', 'u28', 'u29', 'refm', 'm_d', 'm_r', 'pe'])}

hdr(A, 19, ['Common inputs', 'FY27E', 'FY28E', 'FY29E', '', 'Source / note'])
common = [
 ('Distillery capacity (KLPD)', 900, 900, 900, NUM, 'Sangat 550 + Svaksha 350; Goyal added separately'),
 ('Operating days', 182, 330, 330, NUM, 'FY27E = H2 days only'),
 ('Goyal volume (KL)', 0, 0, 21000, NUM, '250 KLPD from H2 FY29, ~70% use, ~120 days'),
 ('Distillery revenue per litre (₹)', 80, 81, 82, NUM1, 'FY26 actual ₹80.6, H1 FY27 ₹81.4'),
 ('Refinery revenue', 700, 750, 800, NUM, 'Mgmt: ₹700–800 Cr per year'),
 ('Other revenue (trading, real estate)', 25, 25, 25, NUM, ''),
 ('Other EBITDA', 2, 3, 3, NUM, ''),
 ('Depreciation', 59, 61, 69, NUM, 'H1 FY27 ₹29 Cr'),
 ('Finance cost', 30, 27, 30, NUM, 'H1 FY27 ₹15 Cr'),
 ('Capex', 60, 160, 150, NUM, 'Goyal ~₹250 Cr over FY28–29, CBG start, maintenance'),
 ('Change in working capital (− = build)', -40, -10, -10, NUM, ''),
 ('Dividends paid', 9, 9, 9, NUM, '~₹10 Cr FY26'),
 ('Other cash outflow (Svaksha 25% buy-out)', 55, 0, 0, NUM, '~₹55 Cr, Jun 2026'),
 ('Minority interest in PAT', 3.6, 0, 0, NUM1, 'Q1 FY27; Svaksha 100% from 30 Jun 2026'),
]
for i, (lab, a, b, c, fmt, nt) in enumerate(common):
    r = 20 + i
    put(A, f'A{r}', lab)
    for col, v in zip('BCD', (a, b, c)): put(A, f'{col}{r}', v, BLUE, fmt)
    put(A, f'F{r}', nt, NOTE)
CM = {k: 20 + i for i, k in enumerate(['cap', 'days', 'goyal', 'revl', 'refrev', 'orev', 'oebitda', 'dep', 'fin', 'capex', 'wc', 'div', 'oth', 'nci'])}

hdr(A, 35, ['Single inputs', 'Value', '', '', '', 'Source / note'])
single = [
 ('Share price (₹, NSE close 18 Dec 2026)', 26.84, NUM2, 'NSE'),
 ('Shares outstanding (crore)', 29.5163, '0.0000', 'Face value ₹1'),
 ('Tax rate', 0.252, PCT, 'FY26 effective ~24.6%'),
 ('H1 FY27 distillery volume (KL)', 119178, NUM, 'Q2 FY27 deck'),
 ('H1 FY27 distillery revenue', 970, NUM, ''),
 ('H1 FY27 distillery EBITDA', 117, NUM, ''),
 ('H1 FY27 refinery revenue', 337, NUM, ''),
 ('H1 FY27 refinery EBITDA', 15, NUM, ''),
 ('Net debt, 31 Mar 2026 (incl. MF investments)', 370.5, NUM1, 'Borrowings 568.1 − cash 157.5 − current investments 40.1'),
 ('Net debt, 30 Sep 2026', 405.1, NUM1, 'Borrowings 502.6 − cash 35.9 − MF 61.6'),
 ('Land and plots value (after 25% haircut)', 30, NUM, 'Oil-mill land ~₹30 Cr + plots ~₹10 Cr'),
 ('Non-current investments (book)', 41.2, NUM1, 'Sep 2026 balance sheet'),
 ('Weight of SOTP in target', 0.6, PCT, 'Rest = P/E method'),
]
for i, (lab, v, fmt, nt) in enumerate(single):
    r = 36 + i
    put(A, f'A{r}', lab); put(A, f'B{r}', v, BLUE, fmt); put(A, f'F{r}', nt, NOTE)
SG = {k: f'Assumptions!$B${36+i}' for i, k in enumerate(['price', 'shares', 'tax', 'h1vol', 'h1drev', 'h1de', 'h1rrev', 'h1re', 'nd26', 'ndsep', 'land', 'inv', 'wsotp'])}
A.freeze_panes = 'B7'

# ===================== MODEL =====================
Mo = wb.create_sheet('Model')
widths(Mo, [40, 13, 13, 13, 13, 50])
put(Mo, 'A1', 'Segment build and P&L (₹ Cr)', TITLE)
put(Mo, 'A2', '="Scenario: "&Assumptions!D4', BOLD)
hdr(Mo, 4, ['', 'FY26A', 'FY27E', 'FY28E', 'FY29E', 'Logic'])
yc = {'FY27E': 'C', 'FY28E': 'D', 'FY29E': 'E'}
acol = {'FY27E': 'B', 'FY28E': 'C', 'FY29E': 'D'}
eplref = {'FY27E': LV['epl_h2'], 'FY28E': LV['epl28'], 'FY29E': LV['epl29']}
uref = {'FY27E': LV['u_h2'], 'FY28E': LV['u28'], 'FY29E': LV['u29']}
rows = {}
def row(key, label, fy26, formula_fn, fmt=NUM, bold=False, logic=''):
    r = len(rows) + 5; rows[key] = r
    put(Mo, f'A{r}', label, BOLD if bold else BLK)
    if fy26 is not None: put(Mo, f'B{r}', fy26, BLUE, fmt)
    for y, c in yc.items():
        cell = put(Mo, f'{c}{r}', formula_fn(y, c, acol[y]), BOLD if bold else BLK, fmt, EST)
    put(Mo, f'F{r}', logic, NOTE)
    return r
A_ = lambda k, ac: f'Assumptions!{ac}{CM[k]}'
row('vol', 'Distillery volume (KL)', 250781,
    lambda y, c, a: (f'={SG["h1vol"]}+{A_("cap",a)}*{A_("days",a)}*{uref[y]}' if y == 'FY27E' else f'={A_("cap",a)}*{A_("days",a)}*{uref[y]}+{A_("goyal",a)}'),
    logic='Capacity × days × utilisation (+ H1 actual for FY27E, + Goyal FY29E)')
row('h2vol', '  of which new-period volume (KL)', None,
    lambda y, c, a: f'={A_("cap",a)}*{A_("days",a)}*{uref[y]}+{A_("goyal",a)}', logic='H2 only for FY27E')
row('drev', 'Distillery revenue', 2020,
    lambda y, c, a: (f'={SG["h1drev"]}+{c}{rows["h2vol"]}*{A_("revl",a)}/10000' if y == 'FY27E' else f'={c}{rows["vol"]}*{A_("revl",a)}/10000'),
    logic='KL × ₹/L ÷ 10,000 = ₹ Cr')
row('rrev', 'Refinery revenue', 749, lambda y, c, a: f'={A_("refrev",a)}')
row('orev', 'Other revenue', 135, lambda y, c, a: f'={A_("orev",a)}', logic='FY26 incl. packaged-oil wind-down')
row('rev', 'Revenue from operations', 2904, lambda y, c, a: f'={c}{rows["drev"]}+{c}{rows["rrev"]}+{c}{rows["orev"]}', bold=True)
row('de', 'Distillery EBITDA', 223,
    lambda y, c, a: (f'={SG["h1de"]}+{c}{rows["h2vol"]}*{eplref[y]}/10000' if y == 'FY27E' else f'={c}{rows["vol"]}*{eplref[y]}/10000'))
row('epl', 'Distillery EBITDA per litre (₹)', 8.89, lambda y, c, a: f'={c}{rows["de"]}*10000/{c}{rows["vol"]}', NUM2)
row('re', 'Refinery EBITDA', 28,
    lambda y, c, a: (f'={SG["h1re"]}+({c}{rows["rrev"]}-{SG["h1rrev"]})*{LV["refm"]}' if y == 'FY27E' else f'={c}{rows["rrev"]}*{LV["refm"]}'))
row('oe', 'Other EBITDA', 0, lambda y, c, a: f'={A_("oebitda",a)}')
row('ebitda', 'EBITDA (incl. other income)', 251, lambda y, c, a: f'={c}{rows["de"]}+{c}{rows["re"]}+{c}{rows["oe"]}', bold=True)
row('mgn', 'EBITDA margin', 0.0864, lambda y, c, a: f'=IF({c}{rows["rev"]}=0,0,{c}{rows["ebitda"]}/{c}{rows["rev"]})', PCT)
row('dep', 'Depreciation', 51, lambda y, c, a: f'={A_("dep",a)}')
row('fin', 'Finance cost', 33, lambda y, c, a: f'={A_("fin",a)}')
row('pbt', 'Profit before tax', 167, lambda y, c, a: f'={c}{rows["ebitda"]}-{c}{rows["dep"]}-{c}{rows["fin"]}', bold=True)
row('tax', 'Tax', 41, lambda y, c, a: f'={c}{rows["pbt"]}*{SG["tax"]}')
row('pat', 'PAT (incl. minority)', 125.4, lambda y, c, a: f'={c}{rows["pbt"]}-{c}{rows["tax"]}', NUM1)
row('patb', 'PAT to BCL owners', 115.0, lambda y, c, a: f'={c}{rows["pat"]}-{A_("nci",a)}', NUM1, True)
row('eps', 'EPS (₹)', 3.90, lambda y, c, a: f'={c}{rows["patb"]}/{SG["shares"]}', NUM2, True)
row('pe', 'P/E at current price (x)', 6.9, lambda y, c, a: f'={SG["price"]}/{c}{rows["eps"]}', MULT)
r0 = len(rows) + 6
put(Mo, f'A{r0}', 'Cash flow and net debt', BOLD)
rows_extra_start = r0 + 1
def row2(key, label, fy26, fn, fmt=NUM, bold=False, logic=''):
    r = rows_extra_start + len([k for k in rows if k.startswith('x_')]); rows['x_' + key] = r
    put(Mo, f'A{r}', label, BOLD if bold else BLK)
    if fy26 is not None: put(Mo, f'B{r}', fy26, BLUE, fmt)
    for y, c in yc.items(): put(Mo, f'{c}{r}', fn(y, c, acol[y]), BOLD if bold else BLK, fmt, EST)
    put(Mo, f'F{r}', logic, NOTE)
row2('fcf', 'Free cash flow after interest and dividends', None,
     lambda y, c, a: f'={c}{rows["ebitda"]}-{c}{rows["tax"]}+{A_("wc",a)}-{A_("capex",a)}-{c}{rows["fin"]}-{A_("div",a)}-{A_("oth",a)}',
     logic='EBITDA − tax + ΔWC − capex − interest − dividends − other')
row2('nd', 'Net debt, year-end', 370.5,
     lambda y, c, a: (f'={SG["nd26"]}-{c}{rows["x_fcf"]}' if y == 'FY27E' else f'={chr(ord(c)-1)}{rows["x_nd"]}-{c}{rows["x_fcf"]}'), NUM1, True)
row2('nde', 'Net debt ÷ EBITDA (x)', None, lambda y, c, a: f'={c}{rows["x_nd"]}/{c}{rows["ebitda"]}', MULT)
Mo.freeze_panes = 'B5'

# ===================== VALUATION =====================
V = wb.create_sheet('Valuation')
widths(V, [44, 14, 14, 14, 14, 44])
put(V, 'A1', 'Valuation: SOTP, P/E and 12-month target', TITLE)
put(V, 'A2', '="Scenario: "&Assumptions!D4', BOLD)
hdr(V, 4, ['SOTP on FY28E', 'EBITDA', 'Multiple', '₹ Cr', '₹/share', 'Note'])
sp = SG['shares']
put(V, 'A5', 'Distillery'); put(V, 'B5', f'=Model!D{rows["de"]}', GRN, NUM); put(V, 'C5', f'={LV["m_d"]}', GRN, MULT); put(V, 'D5', '=B5*C5', BLK, NUM); put(V, 'E5', f'=D5/{sp}', BLK, NUM1)
put(V, 'A6', 'Refinery and extraction'); put(V, 'B6', f'=Model!D{rows["re"]}', GRN, NUM); put(V, 'C6', f'={LV["m_r"]}', GRN, MULT); put(V, 'D6', '=B6*C6', BLK, NUM); put(V, 'E6', f'=D6/{sp}', BLK, NUM1)
put(V, 'A7', 'Land and plots'); put(V, 'D7', f'={SG["land"]}', GRN, NUM); put(V, 'E7', f'=D7/{sp}', BLK, NUM1)
put(V, 'A8', 'Investments (book)'); put(V, 'D8', f'={SG["inv"]}', GRN, NUM1); put(V, 'E8', f'=D8/{sp}', BLK, NUM1)
put(V, 'A9', 'Enterprise value', BOLD); put(V, 'D9', '=SUM(D5:D8)', BOLD, NUM); put(V, 'E9', f'=D9/{sp}', BOLD, NUM1)
put(V, 'A10', 'Less: net debt, FY27E'); put(V, 'D10', f'=-Model!C{rows["x_nd"]}', GRN, NUM); put(V, 'E10', f'=D10/{sp}', BLK, NUM1)
put(V, 'A11', 'Equity value / per share', BOLD); put(V, 'D11', '=D9+D10', BOLD, NUM); put(V, 'E11', f'=D11/{sp}', BOLD, NUM2)
hdr(V, 13, ['P/E method', 'Value', '', '', '', ''])
put(V, 'A14', 'FY28E EPS (₹)'); put(V, 'B14', f'=Model!D{rows["eps"]}', GRN, NUM2)
put(V, 'A15', 'Target P/E (x)'); put(V, 'B15', f'={LV["pe"]}', GRN, MULT)
put(V, 'A16', 'Value per share (₹)', BOLD); put(V, 'B16', '=B14*B15', BOLD, NUM2)
hdr(V, 18, ['Target', 'Value', '', '', '', ''])
put(V, 'A19', 'Blended value (₹)'); put(V, 'B19', f'={SG["wsotp"]}*E11+(1-{SG["wsotp"]})*B16', BLK, NUM2)
put(V, 'A20', '12-month target, rounded (₹)', BOLD); put(V, 'B20', '=ROUND(B19,0)', BOLD, NUM, YEL)
put(V, 'A21', 'Upside / (downside)'); put(V, 'B21', f'=B20/{SG["price"]}-1', BLK, PCT)
put(V, 'A22', 'Implied P/E on FY28E (x)'); put(V, 'B22', '=B20/B14', BLK, MULT)
put(V, 'A23', 'Implied EV/EBITDA FY28E (x)'); put(V, 'B23', f'=(B20*{sp}-D10)/Model!D{rows["ebitda"]}', BLK, MULT)
put(V, 'A24', 'Rating rule'); put(V, 'B24', '=IF(B21>0.15,"BUY",IF(B21>-0.05,"HOLD","SELL"))', BOLD)
put(V, 'F24', 'BUY > +15%; HOLD −5% to +15%; SELL < −5%', NOTE)
hdr(V, 26, ['Scenario summary (author’s run)', 'Bear', 'Base', 'Bull', 'Prob.-weighted', ''])
tg = M['targets']
put(V, 'A27', 'Value per share (₹)')
for col, k in zip('BCD', ['bear', 'base', 'bull']): put(V, f'{col}27', round(tg[k], 2), BLUE, NUM2)
put(V, 'A28', 'Probability')
for col, v in zip('BCD', [0.25, 0.5, 0.25]): put(V, f'{col}28', v, BLUE, PCT)
put(V, 'E27', '=SUMPRODUCT(B27:D27,B28:D28)', BLK, NUM2)
put(V, 'F27', 'Values pasted from running the three scenarios (switch C4 on Assumptions to reproduce)', NOTE)

# ===================== DCF =====================
D = wb.create_sheet('DCF')
widths(D, [36, 12, 12, 12, 12, 12, 12, 40])
put(D, 'A1', 'DCF (FCFF) — 3–5 year value', TITLE)
put(D, 'A2', 'Uses the scenario selected on Assumptions for FY28E–FY29E', NOTE)
hdr(D, 4, ['Input', 'Value', '', '', '', '', '', 'Note'])
dins = [('Risk-free rate', 0.067, PCT, '10-yr G-sec'), ('Beta', 1.1, NUM2, 'Assumed'), ('Equity risk premium', 0.07, PCT, ''), ('Small-cap premium', 0.01, PCT, ''),
        ('Pre-tax cost of debt', 0.07, PCT, 'Mgmt: under 7%'), ('Debt weight (market)', 0.388, PCT, 'Debt ₹503 Cr vs m-cap ₹792 Cr'),
        ('WACC premium added for policy/execution risk', 0.01, PCT, ''), ('Terminal growth', 0.04, PCT, ''), ('EBITDA growth FY31E–FY33E', 0.05, PCT, ''),
        ('Goyal full-year utilisation (FY30E+)', 0.75, PCT, ''), ('Goyal capacity (KLPD)', 250, NUM, ''), ('Other cash cost in FCFF (₹ Cr)', 10, NUM, ''),
        ('Years from valuation date to FY28E mid-point', 0.8, NUM1, 'Dec 2026 → Oct 2027')]
for i, (lab, v, fmt, nt) in enumerate(dins):
    r = 5 + i; put(D, f'A{r}', lab); put(D, f'B{r}', v, BLUE, fmt); put(D, f'H{r}', nt, NOTE)
put(D, 'A18', 'Cost of equity'); put(D, 'B18', '=B5+B6*B7+B8', BLK, PCT)
put(D, 'A19', 'Cost of debt after tax'); put(D, 'B19', f'=B9*(1-{SG["tax"]})', BLK, PCT)
put(D, 'A20', 'WACC (build)'); put(D, 'B20', '=B18*(1-B10)+B19*B10', BLK, PCT)
put(D, 'A21', 'WACC used', BOLD); put(D, 'B21', '=B20+B11', BOLD, PCT, YEL)
hdr(D, 23, ['₹ Cr', 'FY28E', 'FY29E', 'FY30E', 'FY31E', 'FY32E', 'FY33E', ''])
put(D, 'A24', 'EBITDA'); put(D, 'B24', f'=Model!D{rows["ebitda"]}', GRN, NUM); put(D, 'C24', f'=Model!E{rows["ebitda"]}', GRN, NUM)
put(D, 'D24', f'=C24+(B15*330*B14*{LV["epl29"]}/10000-Assumptions!D{CM["goyal"]}*{LV["epl29"]}/10000)', BLK, NUM)
for c, p in zip('EFG', 'DEF'): put(D, f'{c}24', f'={p}24*(1+$B$13)', BLK, NUM)
put(D, 'A25', 'Depreciation'); put(D, 'B25', f'=Model!D{rows["dep"]}', GRN, NUM); put(D, 'C25', f'=Model!E{rows["dep"]}', GRN, NUM)
for c, p in zip('DEFG', 'CDEF'): put(D, f'{c}25', f'={p}25+3', BLK, NUM)
put(D, 'A26', 'EBIT'); [put(D, f'{c}26', f'={c}24-{c}25', BLK, NUM) for c in 'BCDEFG']
put(D, 'A27', 'Capex'); put(D, 'B27', f'=Assumptions!C{CM["capex"]}', GRN, NUM); put(D, 'C27', f'=Assumptions!D{CM["capex"]}', GRN, NUM)
for c, v in zip('DEFG', [70, 75, 80, 85]): put(D, f'{c}27', v, BLUE, NUM)
put(D, 'A28', 'FCFF'); [put(D, f'{c}28', f'={c}26*(1-{SG["tax"]})+{c}25-{c}27-$B$16', BLK, NUM) for c in 'BCDEFG']
put(D, 'A29', 'Discount factor'); [put(D, f'{c}29', f'=(1+$B$21)^($B$17+{i})', BLK, '0.000') for i, c in enumerate('BCDEFG')]
put(D, 'A30', 'Present value'); [put(D, f'{c}30', f'={c}28/{c}29', BLK, NUM) for c in 'BCDEFG']
put(D, 'A32', 'PV of FCFF'); put(D, 'B32', '=SUM(B30:G30)', BLK, NUM)
put(D, 'A33', 'Terminal value'); put(D, 'B33', '=G28*(1+B12)/(B21-B12)', BLK, NUM)
put(D, 'A34', 'PV of terminal value'); put(D, 'B34', '=B33/G29', BLK, NUM)
put(D, 'A35', '+ investments and land'); put(D, 'B35', f'={SG["inv"]}+{SG["land"]}', GRN, NUM)
put(D, 'A36', 'Enterprise value'); put(D, 'B36', '=B32+B34+B35', BOLD, NUM)
put(D, 'A37', '− net debt (Sep 2026)'); put(D, 'B37', f'={SG["ndsep"]}', GRN, NUM)
put(D, 'A38', 'Equity value'); put(D, 'B38', '=B36-B37', BOLD, NUM)
put(D, 'A39', 'Value per share (₹)', BOLD); put(D, 'B39', f'=B38/{SG["shares"]}', BOLD, NUM2, YEL)
put(D, 'A40', 'Terminal value share of EV'); put(D, 'B40', '=B34/B36', BLK, PCT)
put(D, 'A42', 'Reverse DCF', BOLD)
put(D, 'A43', 'EV at current price, ex investments and land'); put(D, 'B43', f'={SG["price"]}*{SG["shares"]}+{SG["ndsep"]}-B35', BLK, NUM)
put(D, 'A44', 'Steady FCFF needed (EV × (WACC − g))'); put(D, 'B44', '=B43*(B21-B12)', BLK, NUM)
put(D, 'A45', 'Implied steady EBITDA (dep 65, maint. capex 60)'); put(D, 'B45', f'=(B44-5)/(1-{SG["tax"]})+65', BLK, NUM)
put(D, 'A46', 'Implied distillery EBITDA/L at 88% of 900 KLPD (₹)'); put(D, 'B46', '=(B45-33)*10000/(900*330*0.88)', BOLD, NUM2)

# ===================== SENSITIVITY =====================
Sx = wb.create_sheet('Sensitivity')
widths(Sx, [30, 11, 11, 11, 11, 11, 40])
put(Sx, 'A1', 'Target-price sensitivity: FY28E EPS × target P/E', TITLE)
put(Sx, 'A2', 'Rows: distillery EBITDA per litre (₹). Columns: utilisation of 900 KLPD. Uses FY28E inputs from Assumptions.', NOTE)
hdr(Sx, 4, ['EBITDA/L \\ utilisation', '', '', '', '', '', ''])
utils = [0.78, 0.83, 0.88, 0.93]; epls = [6.0, 7.0, 8.25, 9.0, 10.0]
for j, u in enumerate(utils): put(Sx, f'{L(2+j)}4', u, Font(name=F, bold=True, color='FFFFFF', size=10), PCT, HFILL)
for i, e in enumerate(epls):
    r = 5 + i; put(Sx, f'A{r}', e, BLUE, NUM2)
    for j in range(len(utils)):
        c = L(2 + j)
        f = (f'=((Assumptions!$C${CM["cap"]}*Assumptions!$C${CM["days"]}*{c}$4*$A{r}/10000'
             f'+Assumptions!$C${CM["refrev"]}*{LV["refm"]}+Assumptions!$C${CM["oebitda"]}'
             f'-Assumptions!$C${CM["dep"]}-Assumptions!$C${CM["fin"]})*(1-{SG["tax"]})/{SG["shares"]})*{LV["pe"]}')
        put(Sx, f'{c}{r}', f, BLK, NUM1)
put(Sx, 'A12', 'DCF value per share: WACC (rows) × terminal growth (columns)', BOLD)
put(Sx, 'A13', 'Values from the author’s run of the DCF sheet (base case).', NOTE)
hdr(Sx, 14, ['WACC \\ g', '3.0%', '3.5%', '4.0%', '4.5%', '5.0%', ''])
for i, w in enumerate(['0.115', '0.120', '0.125', '0.130', '0.135']):
    r = 15 + i; put(Sx, f'A{r}', float(w), BLUE, PCT)
    for j, g in enumerate(['0.030', '0.035', '0.040', '0.045', '0.050']):
        put(Sx, f'{L(2+j)}{r}', M['dcf_sens'][w][g], BLUE, NUM1)

# ===================== HISTORY =====================
Hs = wb.create_sheet('History')
widths(Hs, [40, 11, 11, 11, 11, 11, 11, 44])
put(Hs, 'A1', 'Historical data (company-reported consolidated unless noted)', TITLE)
hdr(Hs, 3, ['₹ Cr', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26', 'H1 FY27', 'Source'])
hist = [
 ('Revenue from operations', [1987.7, 1818.3, 2201, 2910, 2904, 1319], 'FY22–23 Screener (net of excise); FY24+ company'),
 ('EBITDA (incl. other income)', [146, 130, 199, 214, 251, 132], 'Company decks'),
 ('Depreciation', [14.7, 25.0, 36, 46, 51, 29], ''),
 ('Finance cost', [17.7, 19.8, 33, 31, 33, 15], ''),
 ('PAT (incl. minority)', [85, 64, 96, 103, 125.4, 65], ''),
 ('EPS, diluted (₹, split-adjusted)', [3.51, 2.74, 3.43, 3.26, 3.90, 2.08], ''),
 ('Net worth (incl. minority)', [378, 490, 673.5, 831.4, 951.1, 949.8], ''),
 ('Gross borrowings', [260.5, 437.6, 476.0, 535.2, 568.1, 502.6], ''),
 ('Cash from operations', [95.1, 28.6, 39, 63, 325, None], 'FY22–23 Screener'),
 ('Capex', [145.3, 250.4, 137, 134, 132, None], 'FY22–23 investing cash flow (Screener)'),
 ('Distillery volume, ethanol (KL)', [41697, 67914, 131876, 196099, 191323, 77288], 'Company decks'),
 ('Distillery volume, ENA/SDS (KL)', [30229, 36876, 40787, 33219, 59458, 41890], ''),
 ('Distillery revenue', [None, None, 1370, 1929, 2020, 970], ''),
 ('Distillery EBITDA', [81, 96, 178, 192, 223, 117], ''),
 ('Refinery revenue', [None, None, None, 981, 749, 337], ''),
 ('Refinery EBITDA', [None, None, None, 19, 28, 15], ''),
]
for i, (lab, vals, src) in enumerate(hist):
    r = 4 + i; put(Hs, f'A{r}', lab)
    for j, v in enumerate(vals):
        if v is not None: put(Hs, f'{L(2+j)}{r}', v, BLUE, NUM2 if 'EPS' in lab else NUM)
    put(Hs, f'H{r}', src, NOTE)
r = 4 + len(hist)
put(Hs, f'A{r}', 'Distillery volume, total (KL)', BOLD)
for j in range(6): c = L(2 + j); put(Hs, f'{c}{r}', f'={c}{r-6}+{c}{r-5}', BOLD, NUM)
put(Hs, f'A{r+1}', 'Distillery EBITDA per litre (₹)', BOLD)
for j in range(6): c = L(2 + j); put(Hs, f'{c}{r+1}', f'=IF({c}{r}=0,0,{c}{r-2}*10000/{c}{r})', BOLD, NUM2)
put(Hs, f'A{r+2}', 'Net debt (gross debt − cash & liquid inv.)')
for j, cash in enumerate([21.1, 7.6, 5.7, 27.7, 197.6, 97.5]):
    c = L(2 + j); put(Hs, f'{c}{r+2}', f'={c}11-{cash}', BLK, NUM)
put(Hs, f'H{r+2}', 'Cash incl. current MF investments', NOTE)
put(Hs, f'A{r+3}', 'EBITDA margin')
for j in range(6): c = L(2 + j); put(Hs, f'{c}{r+3}', f'=IF({c}4=0,0,{c}5/{c}4)', BLK, PCT)
# quarterly
q = M['quarters']; qr = r + 6
put(Hs, f'A{qr-1}', 'Quarterly (company)', BOLD)
hdr(Hs, qr, ['₹ Cr'] + q['labels'] + [''])
for i, (lab, key) in enumerate([('Revenue from operations', 'rev'), ('EBITDA', 'ebitda'), ('PAT', 'pat'), ('Ethanol volume (KL)', 'eth_kl'), ('ENA/SDS volume (KL)', 'ena_kl')]):
    put(Hs, f'A{qr+1+i}', lab)
    for j, v in enumerate(q[key]): put(Hs, f'{L(2+j)}{qr+1+i}', v, BLUE, NUM)

# ===================== PEERS =====================
P = wb.create_sheet('Peers')
widths(P, [26, 14, 10, 10, 44])
put(P, 'A1', 'Peer valuation snapshot (10–15 Dec 2026)', TITLE)
hdr(P, 3, ['Company', 'M-cap (₹ Cr)', 'P/E (x)', 'P/B (x)', 'Source'])
peers = [('Globus Spirits', 2206, 22.1, 1.7, 'rupeezy / Valueresearch'), ('Gulshan Polyols', 950, 22.2, 1.2, 'Screener / Valueresearch'),
         ('Associated Alcohols', 1001, 13.1, 1.37, 'Valueresearch'), ('Balrampur Chini', 13900, 34.9, 3.08, 'ICICIdirect')]
for i, (n, mc, pe, pb, s) in enumerate(peers):
    r = 4 + i; put(P, f'A{r}', n); put(P, f'B{r}', mc, BLUE, NUM); put(P, f'C{r}', pe, BLUE, MULT); put(P, f'D{r}', pb, BLUE, NUM2); put(P, f'E{r}', s, NOTE)
put(P, 'A8', 'Peer median', BOLD); put(P, 'C8', '=MEDIAN(C4:C7)', BOLD, MULT); put(P, 'D8', '=MEDIAN(D4:D7)', BOLD, NUM2)
put(P, 'A9', 'BCL Industries', BOLD); put(P, 'B9', f'={SG["price"]}*{SG["shares"]}', GRN, NUM)
put(P, 'C9', f'={SG["price"]}/(3.90-2.02+2.08)', BLK, MULT); put(P, 'D9', f'={SG["price"]}/(949.8/{SG["shares"]})', BLK, NUM2)
put(P, 'E9', 'TTM EPS = FY26 3.90 − H1 FY26 2.02 + H1 FY27 2.08; book value Sep 2026', NOTE)
put(P, 'A10', 'BCL discount to peer median'); put(P, 'C10', '=C9/C8-1', BLK, PCT)

# ===================== PRICES =====================
Pr = wb.create_sheet('Prices')
widths(Pr, [12, 10, 10, 10, 10, 12, 10, 10])
put(Pr, 'A1', 'NSE daily prices, split-adjusted (10:1 on 27 Oct 2023)', TITLE)
hdr(Pr, 3, ['Date', 'Open', 'High', 'Low', 'Close', 'Volume', '50-DMA', '200-DMA'])
ser = M['price_series']
import csv
from datetime import datetime
rows_px = []
with open('/mnt/user-data/uploads/5d5ab91e-19-12-2021-TO-19-12-2026-BCLIND-EQ-N.csv', encoding='utf-8-sig') as fh:
    rd = csv.reader(fh); next(rd)
    for rr in rd:
        d = datetime.strptime(rr[2].strip(), '%d-%b-%Y'); n = lambda s: float(s.replace(',', ''))
        k = 10 if d < datetime(2023, 10, 27) else 1
        rows_px.append((d, n(rr[4]) / k, n(rr[5]) / k, n(rr[6]) / k, n(rr[8]) / k, n(rr[10]) * k))
rows_px.sort()
for i, (d, o, h, l, c, v) in enumerate(rows_px):
    r = 4 + i
    Pr.cell(row=r, column=1, value=d).number_format = 'dd-mmm-yyyy'
    for j, val in enumerate([o, h, l, c]): cc = Pr.cell(row=r, column=2 + j, value=round(val, 2)); cc.number_format = NUM2; cc.font = BLUE
    cc = Pr.cell(row=r, column=6, value=v); cc.number_format = NUM; cc.font = BLUE
    if i >= 49: cc = Pr.cell(row=r, column=7, value=f'=AVERAGE(E{r-49}:E{r})'); cc.number_format = NUM2; cc.font = BLK
    if i >= 199: cc = Pr.cell(row=r, column=8, value=f'=AVERAGE(E{r-199}:E{r})'); cc.number_format = NUM2; cc.font = BLK
Pr.freeze_panes = 'A4'
for wsx in wb.worksheets:
    for rowc in wsx.iter_rows():
        for c in rowc:
            if c.font and c.font.name != F: c.font = Font(name=F, size=c.font.size or 10, bold=c.font.bold, italic=c.font.italic, color=c.font.color)

out = '/home/claude/bcl/out/BCL_Industries_Model.xlsx'
import os; os.makedirs('/home/claude/bcl/out', exist_ok=True)
wb.save(out); print('saved', out, 'model rows', rows)
