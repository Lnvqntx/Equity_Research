"""Render each artboard's markup as plain HTML and screenshot it; report overflow of content past the footer."""
import re, glob, os, sys, asyncio
from playwright.async_api import async_playwright

SRC = '/home/claude/bcl/canvas/project'
OUT = '/home/claude/bcl/preview'
os.makedirs(OUT, exist_ok=True)

def to_plain(html):
    helmet = re.search(r'<helmet>(.*?)</helmet>', html, re.S).group(1)
    body = re.search(r'</helmet>(.*?)</x-dc>', html, re.S).group(1)
    return f'<!doctype html><html><head><meta charset="utf-8">{helmet}</head><body>{body}</body></html>'

async def main(names):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 794, 'height': 1123})
        for f in names:
            html = to_plain(open(f).read())
            await pg.set_content(html, wait_until='domcontentloaded')
            await pg.wait_for_timeout(150)
            # measure: bottom of last content child before footer
            res = await pg.evaluate('''() => {
              const root = document.body.firstElementChild;
              const kids = [...root.children].filter(k => getComputedStyle(k).position !== 'absolute');
              let maxb = 0; kids.forEach(k => { const r = k.getBoundingClientRect(); maxb = Math.max(maxb, r.bottom); });
              // overflow inside elements (text wider than box)
              let wide = [];
              root.querySelectorAll('*').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible' ) wide.push(e.tagName); });
              const rr = root.getBoundingClientRect();
              return {contentBottom: Math.round(maxb), rootH: Math.round(rr.height), rootW: Math.round(rr.width)};
            }''')
            name = os.path.basename(f).replace('.dc.html', '')
            await pg.screenshot(path=f'{OUT}/{name}.png', clip={'x': 0, 'y': 0, 'width': 794, 'height': 1123})
            flag = 'OVER' if res['contentBottom'] > 1123 - 64 else 'ok'
            print(name, res, flag)
        await b.close()

names = sorted(glob.glob(f'{SRC}/*.dc.html')) if len(sys.argv) < 2 else [f'{SRC}/{n}' for n in sys.argv[1:]]
asyncio.run(main(names))
