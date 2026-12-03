"""Blog 09 chart: each computer's program memory by kind of word (native / interpretive / data), one 100% bar each.
usage: python3 -I tools/interpreter_chart.py <repo dir>   (reads interpreter/summary.json, writes blog/img/09-languages.svg)"""
import json, sys
from pathlib import Path

R = Path(sys.argv[1])
S = json.loads((R / 'interpreter' / 'summary.json').read_text())
ROWS = [('Luminary099', 'Lunar module (Luminary 099)'), ('Comanche055', 'Command module (Comanche 055)')]
KINDS = [('native', 'Native instructions', '#257de0', '#fff'), ('interpretive', 'Interpretive code', '#f47230', '#141814'),
         ('data', 'Data and constants', '#00b894', '#141814')]   # categorical slots 1-3, fixed order
W, x0, x1, bh = 760, 250, 730, 34
H = 70 + len(ROWS) * 64 + 60
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" font-size="13" role="img" '
     f'aria-label="Program memory by kind of word">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
     '<text x="20" y="26" font-size="15" font-weight="bold" fill="#222">What fills Apollo 11\'s program memory</text>',
     '<text x="20" y="46" fill="#555">Share of assembled words in each program, by kind (from the assembled listings)</text>']
for r, (pid, lab) in enumerate(ROWS):
    b = S[pid]['by_kind']; tot = sum(b.get(k, 0) for k, *_ in KINDS); y = 76 + r * 64
    o.append(f'<text x="{x0 - 12}" y="{y + bh / 2 + 5}" text-anchor="end" fill="#222">{lab}</text>')
    o.append(f'<text x="{x0 - 12}" y="{y + bh / 2 + 21}" text-anchor="end" fill="#777" font-size="11">{tot:,} words classified</text>')
    x = x0
    for k, name, col, ink in KINDS:
        v = b.get(k, 0); w = (x1 - x0) * v / tot
        o.append(f'<g><title>{lab}: {v:,} words of {name.lower()} ({100 * v / tot:.0f}%)</title>'
                 f'<rect x="{x:.1f}" y="{y}" width="{max(w - 2, .5):.1f}" height="{bh}" fill="{col}"/></g>')
        if w > 40:
            o.append(f'<text x="{x + w / 2 - 1:.1f}" y="{y + bh / 2 + 5}" text-anchor="middle" fill="{ink}" font-size="12">{100 * v / tot:.0f}%</text>')
        x += w
ly = H - 30
for i, (k, name, col, _) in enumerate(KINDS):
    lx = x0 + i * 165
    o.append(f'<rect x="{lx}" y="{ly - 11}" width="12" height="12" fill="{col}"/><text x="{lx + 18}" y="{ly}" fill="#222">{name}</text>')
o.append('</svg>')
out = R / 'blog' / 'img' / '09-languages.svg'
out.write_text('\n'.join(o)); print(out)
