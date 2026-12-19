"""Small static SVG chart helpers (print report). Colors from the validated reference palette."""
S1 = '#257de0'   # series 1 blue
S2 = '#f47230'   # series 2 orange
S3 = '#00b894'   # series 3 aqua
INK = '#14213D'; TXT = '#1F2937'; MUTED = '#5B6472'; GRID = '#E3E6EB'; AXIS = '#9AA1AC'
NEG = '#c2410c'

def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def _svg(w, h, label, body):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" '
            f'style="display:block;font-family:Inter,system-ui,sans-serif">{body}</svg>')

def nice_max(v):
    import math
    if v <= 0: return 1
    e = 10 ** math.floor(math.log10(v)); f = v / e
    for m in (1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10):
        if f <= m: return m * e
    return 10 * e

def bars(cats, vals, w=320, h=170, color=S1, fmt='{:,.0f}', label='', hi=None, ymax=None, est_from=None):
    """Vertical bars, value labels on top. est_from: index from which bars are estimates (lighter/hatched)."""
    pl, pr, pt, pb = 8, 8, 18, 22
    iw, ih = w - pl - pr, h - pt - pb
    mx = ymax or nice_max(max(vals) * 1.05)
    n = len(vals); slot = iw / n; bw = min(34, slot * 0.58)
    out = [f'<line x1="{pl}" x2="{w-pr}" y1="{pt+ih}" y2="{pt+ih}" stroke="{AXIS}" stroke-width="1"/>']
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = pl + slot * i + (slot - bw) / 2
        bh = max(1, ih * v / mx); y = pt + ih - bh
        est = est_from is not None and i >= est_from
        col = color
        op = '0.45' if est else '1'
        r = min(4, bw / 2)
        out.append(f'<path d="M{x:.1f},{pt+ih:.1f} V{y+r:.1f} Q{x:.1f},{y:.1f} {x+r:.1f},{y:.1f} H{x+bw-r:.1f} Q{x+bw:.1f},{y:.1f} {x+bw:.1f},{y+r:.1f} V{pt+ih:.1f} Z" fill="{col}" fill-opacity="{op}"/>')
        if est:
            out.append(f'<path d="M{x:.1f},{pt+ih:.1f} V{y+r:.1f} Q{x:.1f},{y:.1f} {x+r:.1f},{y:.1f} H{x+bw-r:.1f} Q{x+bw:.1f},{y:.1f} {x+bw:.1f},{y+r:.1f} V{pt+ih:.1f} Z" fill="none" stroke="{col}" stroke-width="1.2"/>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{y-5:.1f}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{TXT}">{esc(fmt.format(v))}</text>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{h-7}" text-anchor="middle" font-size="10" fill="{MUTED}">{esc(c)}</text>')
    return _svg(w, h, label, ''.join(out))

def stacked(cats, series, names, colors, w=340, h=180, label='', fmt='{:,.0f}', totals=True):
    pl, pr, pt, pb = 8, 8, 18, 22
    iw, ih = w - pl - pr, h - pt - pb
    tot = [sum(s[i] for s in series) for i in range(len(cats))]
    mx = nice_max(max(tot) * 1.05)
    n = len(cats); slot = iw / n; bw = min(34, slot * 0.58)
    out = [f'<line x1="{pl}" x2="{w-pr}" y1="{pt+ih}" y2="{pt+ih}" stroke="{AXIS}" stroke-width="1"/>']
    for i in range(n):
        x = pl + slot * i + (slot - bw) / 2; base = pt + ih
        for k, s in enumerate(series):
            bh = ih * s[i] / mx
            y = base - bh
            gap = 2 if k > 0 else 0
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(0,bh-gap):.1f}" fill="{colors[k]}" {"rx=\"3\"" if k==len(series)-1 else ""}/>')
            base = y
        if totals:
            out.append(f'<text x="{x+bw/2:.1f}" y="{base-5:.1f}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{TXT}">{esc(fmt.format(tot[i]))}</text>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{h-7}" text-anchor="middle" font-size="10" fill="{MUTED}">{esc(cats[i])}</text>')
    return _svg(w, h, label, ''.join(out))

def legend(names, colors):
    items = ''.join(f'<span style="display:inline-flex;align-items:center;gap:6px;margin-right:14px">'
                    f'<span style="width:10px;height:10px;border-radius:2px;background:{c};display:inline-block"></span>{esc(n)}</span>'
                    for n, c in zip(names, colors))
    return f'<div style="font-size:11px;color:{MUTED};margin-top:4px">{items}</div>'

def line_price(series, w=690, h=250, label='', levels=None, show_sma=True, start=None, ylog=False):
    """series: list of dict(d,c,s50,s200). Weekly sampled."""
    pts = [p for p in series if (start is None or p['d'] >= start)]
    pts = pts[::max(1, len(pts)//260)]
    pl, pr, pt, pb = 34, (86 if levels else 12), 10, 22
    iw, ih = w - pl - pr, h - pt - pb
    vals = [p['c'] for p in pts] + [p['s200'] for p in pts if p['s200']] + [p['s50'] for p in pts if p['s50']]
    lo, hi = min(vals), max(vals)
    lo = max(0, lo - (hi-lo)*0.06); hi = hi + (hi-lo)*0.06
    X = lambda i: pl + iw * i / (len(pts)-1)
    Y = lambda v: pt + ih * (1 - (v - lo) / (hi - lo))
    out = []
    # grid
    import math
    step = nice_max((hi-lo)/4)/ (1 if (hi-lo)/4 > 1 else 1)
    stp = [1,2,2.5,5,10,20,25,50]
    raw = (hi-lo)/4; st = min([s for s in stp if s >= raw] or [50])
    v = math.ceil(lo/st)*st
    while v <= hi:
        out.append(f'<line x1="{pl}" x2="{pl+iw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{pl-6}" y="{Y(v)+3.5:.1f}" text-anchor="end" font-size="9.5" fill="{MUTED}">{v:g}</text>')
        v += st
    # year ticks
    seen = set()
    for i, p in enumerate(pts):
        yr = p['d'][:4]
        if yr not in seen and p['d'][5:7] == '01':
            seen.add(yr)
            out.append(f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{pt+ih}" y2="{pt+ih+4}" stroke="{AXIS}"/>')
            out.append(f'<text x="{X(i):.1f}" y="{h-6}" text-anchor="middle" font-size="9.5" fill="{MUTED}">{yr}</text>')
    if levels:
        for (v, txt, col) in levels:
            out.append(f'<line x1="{pl}" x2="{pl+iw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{col}" stroke-width="1" stroke-dasharray="4 3"/>')
            out.append(f'<text x="{pl+iw+4}" y="{Y(v)+3.5:.1f}" font-size="9.5" fill="{TXT}">{esc(txt)}</text>')
    def path(key, col, wdt, dash=''):
        d = ''; started = False
        for i, p in enumerate(pts):
            v = p[key]
            if v is None: started = False; continue
            d += ('L' if started else 'M') + f'{X(i):.1f},{Y(v):.1f} '; started = True
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round" {dash}/>'
    if show_sma:
        out.append(path('s200', S2, 1.6))
        out.append(path('s50', S3, 1.4))
    out.append(path('c', S1, 1.8))
    return _svg(w, h, label, ''.join(out))

def hbars(cats, vals, w=330, h=None, color=S1, fmt='{:.1f}x', label='', hi_idx=None, hi_color=S2, zero_mid=False):
    n = len(cats); rowh = 24; h = h or (n * rowh + 10)
    lw = 118; pr = 46
    iw = w - lw - pr
    mn = min(0, min(vals)); mx = max(vals) * 1.08
    if mn < 0: mx = max(mx, 0.0001)
    X = lambda v: lw + iw * (v - mn) / (mx - mn)
    out = []
    x0 = X(0)
    out.append(f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="2" y2="{h-4}" stroke="{AXIS}" stroke-width="1"/>')
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = 6 + i * rowh; bh = 14
        col = hi_color if hi_idx is not None and i == hi_idx else (NEG if v < 0 else color)
        xa, xb = sorted([X(0), X(v)])
        out.append(f'<rect x="{xa:.1f}" y="{y:.1f}" width="{max(1,xb-xa):.1f}" height="{bh}" rx="3" fill="{col}"/>')
        out.append(f'<text x="{lw-8}" y="{y+11}" text-anchor="end" font-size="10.5" fill="{TXT}">{esc(c)}</text>')
        tx = (xb + 5) if v >= 0 else (x0 + 5)
        anc = 'start'
        out.append(f'<text x="{tx:.1f}" y="{y+11}" text-anchor="{anc}" font-size="10.5" font-weight="600" fill="{TXT}">{esc(fmt.format(v))}</text>')
    return _svg(w, h, label, ''.join(out))

def lines(cats, series, names, colors, w=330, h=170, label='', fmt='{:.1f}', ymin=None, ymax=None):
    pl, pr, pt, pb = 30, 40, 14, 22
    iw, ih = w - pl - pr, h - pt - pb
    allv = [v for s in series for v in s if v is not None]
    lo = ymin if ymin is not None else min(allv) * 0.9
    hi = ymax if ymax is not None else max(allv) * 1.08
    X = lambda i: pl + iw * i / (len(cats) - 1)
    Y = lambda v: pt + ih * (1 - (v - lo) / (hi - lo))
    out = [f'<line x1="{pl}" x2="{pl+iw}" y1="{pt+ih}" y2="{pt+ih}" stroke="{AXIS}"/>']
    for i, c in enumerate(cats):
        out.append(f'<text x="{X(i):.1f}" y="{h-6}" text-anchor="middle" font-size="10" fill="{MUTED}">{esc(c)}</text>')
    for s, col, nm in zip(series, colors, names):
        d = ' '.join(('M' if i == 0 else 'L') + f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(s))
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"/>')
        for i, v in enumerate(s):
            out.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" fill="{col}" stroke="#fff" stroke-width="2"/>')
        out.append(f'<text x="{X(len(s)-1)+8:.1f}" y="{Y(s[-1])+3.5:.1f}" font-size="10" font-weight="600" fill="{TXT}">{esc(fmt.format(s[-1]))}</text>')
        out.append(f'<text x="{X(0)-4:.1f}" y="{Y(s[0])-8:.1f}" font-size="10" fill="{TXT}">{esc(fmt.format(s[0]))}</text>')
    return _svg(w, h, label, ''.join(out))
