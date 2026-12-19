import asyncio, glob, os, re, sys
sys.path.insert(0, '/home/claude/bcl/work')
from preview import to_plain
from playwright.async_api import async_playwright
from pypdf import PdfWriter, PdfReader

SRC = '/home/claude/bcl/canvas/project'
TMP = '/home/claude/bcl/pdfparts'
OUT = '/home/claude/bcl/out'
os.makedirs(TMP, exist_ok=True)
report = ['Main.dc.html'] + sorted(os.path.basename(f) for f in glob.glob(f'{SRC}/P*.dc.html'))

async def render(names):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 794, 'height': 1123})
        paths = []
        for n in names:
            html = to_plain(open(f'{SRC}/{n}').read()).replace('<body>', '<body style="margin:0">')
            await pg.set_content(html, wait_until='domcontentloaded')
            await pg.wait_for_timeout(200)
            out = f'{TMP}/{n}.pdf'
            await pg.pdf(path=out, width='794px', height='1123px', print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'}, page_ranges='1')
            paths.append(out)
        await b.close()
        return paths

def merge(paths, out):
    w = PdfWriter()
    for pth in paths:
        for pgx in PdfReader(pth).pages: w.add_page(pgx)
    w.add_metadata({'/Title': 'BCL Industries — Equity Research Initiation', '/Author': 'Lnv Lochan Ch'})
    with open(out, 'wb') as fh: w.write(fh)

parts = asyncio.run(render(report + ['Tearsheet.dc.html']))
merge(parts[:-1], f'{OUT}/BCL_Industries_Equity_Research.pdf')
merge(parts[-1:], f'{OUT}/BCL_Industries_Tearsheet.pdf')
print('done', len(parts))
