"""blog/img/07-moontrips.svg: Apollo 11's code lines by the number of Moon trips they made whole (lineage/flights.csv).
Bars count code lines inside routines (a trip is counted per routine). Percentages are of all Apollo 11 code lines,
CM + LM, on definition A (tools/code_lines.py; needs src_Comanche055/ and src_Luminary099/ in the repo dir), so lines
outside routines (tables, erasable assignments) are in the denominator and in no bar.
usage: python3 -I tools/moontrips_chart.py <repo dir>"""
import csv, sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from code_lines import program_code_lines  # noqa: E402
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1])
rows = list(csv.DictReader(open(R / 'lineage/flights.csv')))
cm, lm = Counter(), Counter()
for r in rows:
    (cm if r['program'] == 'Comanche055' else lm)[int(r['moon_trips'])] += int(r['code_lines'])
tot = sum(sum(program_code_lines(R / f'src_{p}').values()) for p in ('Comanche055', 'Luminary099'))
W, H, x0, x1, y0, y1 = 760, 380, 70, 740, 60, 300
ymax = 12000
bw = (x1 - x0) / 16
X = lambda k: x0 + (k - 1) * bw
Y = lambda v: y1 - (y1 - y0) * v / ymax
col = {'CM': '#2a6db0', 'LM': '#b5651d'}
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" font-size="12">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>',
     '<text x="20" y="24" font-size="15" font-weight="bold" fill="#222">How many times did each line of Apollo 11 go to the Moon?</text>',
     '<text x="20" y="42" fill="#666">Code lines inside Apollo 11 routines, by how many of the 16 checkable Moon trips their whole routine made. % = of all code lines.</text>']
for v in range(0, ymax + 1, 2000):
    s.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#eee"/><text x="{x0 - 6}" y="{Y(v) + 4:.1f}" text-anchor="end" fill="#777">{v:,}</text>')
for k in range(1, 17):
    a, b = cm[k], lm[k]
    xa = X(k) + 3; w = bw - 6
    if a: s.append(f'<rect x="{xa:.1f}" y="{Y(a):.1f}" width="{w:.1f}" height="{Y(0) - Y(a):.1f}" rx="3" fill="{col["CM"]}"><title>{k} trips: {a:,} command module lines</title></rect>')
    if b: s.append(f'<rect x="{xa:.1f}" y="{Y(a + b):.1f}" width="{w:.1f}" height="{Y(a) - Y(a + b) - (2 if a else 0):.1f}" rx="3" fill="{col["LM"]}"><title>{k} trips: {b:,} lunar module lines</title></rect>')
    s.append(f'<text x="{X(k) + bw / 2:.1f}" y="{y1 + 16}" text-anchor="middle" fill="#555">{k}</text>')
s.append(f'<text x="{(x0 + x1) / 2}" y="{y1 + 34}" text-anchor="middle" fill="#444">Moon trips (of 16 we can check: 8 command module, 8 lunar module)</text>')
for k, txt in ((8, 'every trip in its own spacecraft'), (16, 'every trip, in both spacecraft')):
    v = cm[k] + lm[k]
    s.append(f'<text x="{X(k) + bw / 2:.1f}" y="{Y(v) - 22:.1f}" text-anchor="{"end" if k == 16 else "middle"}" fill="#222">{v:,} lines ({100 * v / tot:.0f}%)</text>')
    s.append(f'<text x="{X(k) + bw / 2:.1f}" y="{Y(v) - 8:.1f}" text-anchor="{"end" if k == 16 else "middle"}" fill="#666" font-size="11">{txt}</text>')
s.append(f'<rect x="{x0}" y="{H - 22}" width="11" height="11" fill="{col["CM"]}"/><text x="{x0 + 16}" y="{H - 12}" fill="#222">Command module (Comanche 055)</text>')
s.append(f'<rect x="{x0 + 240}" y="{H - 22}" width="11" height="11" fill="{col["LM"]}"/><text x="{x0 + 256}" y="{H - 12}" fill="#222">Lunar module (Luminary 099)</text>')
s.append('</svg>')
(R / 'blog/img/07-moontrips.svg').write_text('\n'.join(s))
print({k: (cm[k], lm[k]) for k in range(1, 17)}, tot)
