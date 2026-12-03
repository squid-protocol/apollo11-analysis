"""Blog 08 chart: share of used erasable words by number of tenants, one 100% bar per computer.
usage: python3 -I tools/memory_chart.py <repo dir>   (reads memory/summary.json, writes blog/img/08-tenants.svg)"""
import json, sys
from pathlib import Path

R = Path(sys.argv[1])
S = json.loads((R / 'memory' / 'summary.json').read_text())
ROWS = [('Luminary099', 'Lunar module (Luminary 099)'), ('Comanche055', 'Command module (Comanche 055)')]
COL = {1: '#b6d5f8', 2: '#6aabf1', 3: '#257de0', 4: '#1b64be', 5: '#0e3d7e'}   # one-hue sequential ramp
INK = {1: '#141814', 2: '#141814', 3: '#fff', 4: '#fff', 5: '#fff'}
W, x0, x1, bh = 760, 250, 730, 34
H = 70 + len(ROWS) * 64 + 60
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" font-size="13" role="img" '
     f'aria-label="Share of used read/write memory words by number of tenants">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>',
     '<text x="20" y="26" font-size="15" font-weight="bold" fill="#222">How many jobs took turns in each word of read/write memory</text>',
     '<text x="20" y="46" fill="#555">Share of the words that code uses by name; tenants = groups of names never used by the same file</text>']
for r, (pid, lab) in enumerate(ROWS):
    h = {int(k): v for k, v in S[pid]['tenants_hist'].items()}
    tot = sum(h.values()); y = 76 + r * 64
    o.append(f'<text x="{x0 - 12}" y="{y + bh / 2 + 5}" text-anchor="end" fill="#222">{lab}</text>')
    o.append(f'<text x="{x0 - 12}" y="{y + bh / 2 + 21}" text-anchor="end" fill="#777" font-size="11">{tot:,} words used, '
             f'{S[pid]["tenants_mean"]} tenants on average</text>')
    x = x0
    for k in sorted(h):
        w = (x1 - x0) * h[k] / tot
        o.append(f'<g><title>{lab}: {h[k]:,} words with {k} tenant{"s" if k > 1 else ""} ({100 * h[k] / tot:.0f}%)</title>'
                 f'<rect x="{x:.1f}" y="{y}" width="{max(w - 2, 0.5):.1f}" height="{bh}" fill="{COL[k]}"/></g>')
        if w > 34:
            o.append(f'<text x="{x + w / 2 - 1:.1f}" y="{y + bh / 2 + 5}" text-anchor="middle" fill="{INK[k]}" font-size="12">{100 * h[k] / tot:.0f}%</text>')
        x += w
ly = H - 30
for i, k in enumerate(sorted(COL)):
    lx = x0 + i * 92
    o.append(f'<rect x="{lx}" y="{ly - 11}" width="12" height="12" fill="{COL[k]}"/><text x="{lx + 18}" y="{ly}" fill="#222">'
             f'{k} tenant{"s" if k > 1 else ""}</text>')
o.append('</svg>')
out = R / 'blog' / 'img' / '08-tenants.svg'
out.write_text('\n'.join(o))
print(out)
