"""Tables for later_missions/FINDING.md from the outputs of lineage_layers.py and line_survival.py.
Whole-program shares use code lines on definition A (tools/code_lines.py); routine-level columns and the per-file
tables use code lines inside routines (line_survival.py inside_routines / *_lines.csv) and say so.

usage: python3 -I tools/later_missions_report.py <repo dir>     (prints markdown; writes later_missions/survival.svg)
"""
import csv, json, sys
from collections import Counter, defaultdict
from pathlib import Path

D = Path(sys.argv[1]) / 'later_missions'
LIN = [  # (lineage, mission, A, B, provenance)
    ('CM', 'Apollo 12', 'Comanche055', 'Comanche067', 'reconstructed from Comanche 055 + flown rope dumps'),
    ('CM', 'Apollo 13', 'Comanche055', 'Comanche072', 'reconstructed from Comanche 067 + changelogs; checksums match'),
    ('CM', 'Apollo 15-17', 'Comanche055', 'Artemis072', 'original listing'),
    ('CM', 'Skylab, ASTP', 'Comanche055', 'Skylark048', 'disassembled flown ropes; labels from Artemis 072'),
    ('LM', 'Apollo 12', 'Luminary099', 'Luminary116', 'original listing'),
    ('LM', 'Apollo 13', 'Luminary099', 'Luminary131', 'original listing'),
    ('LM', 'Apollo 14', 'Luminary099', 'Luminary178', 'reconstructed from Luminary 131/210 + Zerlina 56; checksums match'),
    ('LM', 'Apollo 15-17', 'Luminary099', 'Luminary210', 'original listing'),
]
pct = lambda x: f'{100 * x:.1f}%'
S, Lj, lines, routs = {}, {}, {}, {}
for _, _, a, b, _ in LIN:
    S[b] = json.load(open(D / f'{a}_to_{b}_summary.json'))
    Lj[b] = json.load(open(D / f'lines_{b}.json'))
    lines[b] = list(csv.DictReader(open(D / f'{a}_to_{b}_lines.csv')))
    routs[b] = {(r['file_a'], r['a']): r for r in csv.DictReader(open(D / f'{a}_to_{b}_routines.csv'))}

print('## How much of Apollo 11 is still there\n')
print('| Craft | Mission | Program | Source | Apollo 11 code lines still present (whole program) | routines with every line (inside routines) | with none |')
print('|---|---|---|---|---|---|---|')
for lin, m, a, b, prov in LIN:
    l = Lj[b]; rb = l['inside_routines']['routines_by_share']; n = sum(rb.values())
    print(f"| {lin} | {m} | {b} | {prov} | **{pct(l['share'])}** ({l['kept']:,} of {l['code_lines']:,}) | "
          f"{rb['all lines']:,} of {n:,} ({pct(rb['all lines'] / n)}) | {rb['none']} |")

print('\n## Routine by routine: layer verdicts (share of Apollo 11 code lines inside routines)\n')
V = ['unchanged', 'edited', 'recoded', 'renamed copy', 'weak match', 'gone']
print('| Craft | Mission | Program | ' + ' | '.join(V) + ' | new routines in the later program |')
print('|---|---|---|' + '---|' * len(V) + '---|')
for lin, m, a, b, _ in LIN:
    v = S[b]['verdicts']
    print(f"| {lin} | {m} | {b} | " + ' | '.join(f"{v[k]['n']:,} ({pct(v[k]['share_loc'])})" for k in V) +
          f" | {S[b]['new_in_b']['n']} ({S[b]['new_in_b']['loc']:,} lines) |")

print('\n## Layers kept (shared-name pairs; kept of observable)\n')
LAY = ['T', 'B', 'C', 'L', 'D', 'W', 'P']
names = dict(T='code text', B='body shape', C='comments', L='literals', D='data', W='wiring', P='placement')
print('| Program | ' + ' | '.join(names[x] for x in LAY) + ' |')
print('|---|' + '---|' * len(LAY))
for lin, m, a, b, _ in LIN:
    k = S[b]['layer_kept_of_observable']
    print(f'| {b} ({m}) | ' + ' | '.join(pct(k[x]['kept'] / k[x]['observable']) if k[x]['observable'] else '-' for x in LAY) + ' |')

for b in ('Luminary210', 'Artemis072'):
    print(f'\n## Where {b} differs most (Apollo 11 files by code lines inside routines not carried over)\n')
    per = defaultdict(lambda: [0, 0])
    for r in lines[b]:
        per[r['file_a']][0] += int(r['lines']); per[r['file_a']][1] += int(r['kept'])
    rows = sorted(per.items(), key=lambda kv: kv[1][1] - kv[1][0])[:12]
    print('| Apollo 11 file | code lines inside routines | still present | not carried over |')
    print('|---|---|---|---|')
    for f, (n, k) in rows:
        print(f'| {f} | {n:,} | {pct(k / n) if n else "-"} | {n - k:,} |')
    print(f'\nLargest Apollo 11 routines with none of their lines in {b}:')
    gone = sorted((r for r in lines[b] if int(r['lines']) and int(r['kept']) == 0), key=lambda r: -int(r['lines']))[:12]
    print(', '.join(f"{r['a']} ({r['file_a']}, {r['lines']})" for r in gone))

# chart: line survival by mission, one line per craft (log of nothing; plain percent axis)
order = ['Apollo 11', 'Apollo 12', 'Apollo 13', 'Apollo 14', 'Apollo 15-17', 'Skylab, ASTP']
pts = {'LM': [(0, 1.0)], 'CM': [(0, 1.0)]}
for lin, m, a, b, _ in LIN:
    pts[lin].append((order.index(m), Lj[b]['share']))
W, H, x0, x1, y0, y1 = 760, 340, 70, 700, 40, 270
X = lambda i: x0 + (x1 - x0) * i / (len(order) - 1)
Y = lambda v: y1 - (y1 - y0) * (v - 0.6) / 0.4
col = {'LM': '#b5651d', 'CM': '#2a6db0'}
lab = {'LM': 'Lunar module (Luminary)', 'CM': 'Command module (Comanche, Artemis, Skylark)'}
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" font-size="13">',
       f'<rect width="{W}" height="{H}" fill="#fff"/>',
       '<text x="20" y="22" font-size="15" font-weight="bold" fill="#222">Apollo 11 code lines still present in later programs</text>']
for v in (0.6, 0.7, 0.8, 0.9, 1.0):
    svg.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#eee"/><text x="{x0 - 8}" y="{Y(v) + 4:.1f}" text-anchor="end" fill="#777">{int(v * 100)}%</text>')
for i, m in enumerate(order):
    svg.append(f'<text x="{X(i):.1f}" y="{y1 + 20}" text-anchor="middle" fill="#555">{m}</text>')
val = {k: dict(pts[k]) for k in pts}
for k in ('LM', 'CM'):
    p = pts[k]
    for (i, v), (j, w) in zip(p, p[1:]):   # dashed across a mission with no program (CM, Apollo 14)
        dash = ' stroke-dasharray="5 5"' if j - i > 1 else ''
        svg.append(f'<line x1="{X(i):.1f}" y1="{Y(v):.1f}" x2="{X(j):.1f}" y2="{Y(w):.1f}" stroke="{col[k]}" stroke-width="2"{dash}/>')
    for i, v in p:
        other = val['CM' if k == 'LM' else 'LM'].get(i)
        above = other is None or v >= other
        txt = '100% (baseline)' if i == 0 else pct(v)
        if i == 0 and k == 'CM': txt = ''
        svg.append(f'<g><title>{lab[k]}, {order[i]}: {pct(v)}</title><circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="5" fill="{col[k]}" stroke="#fff" stroke-width="2"/>'
                   f'<text x="{X(i) + (10 if i else 0):.1f}" y="{Y(v) + (20 if i == 0 else (-10 if above else 20)):.1f}" fill="#222" font-size="12"{" text-anchor=\"start\"" }>{txt}</text></g>')
svg.append(f'<text x="{X(3):.1f}" y="{Y(0.86):.1f}" text-anchor="middle" fill="#777" font-size="11">CM program for</text>')
svg.append(f'<text x="{X(3):.1f}" y="{Y(0.86) + 14:.1f}" text-anchor="middle" fill="#777" font-size="11">Apollo 14 not available</text>')
svg.append(f'<rect x="{x0}" y="{H - 34}" width="12" height="12" fill="{col["LM"]}"/><text x="{x0 + 18}" y="{H - 24}" fill="#222">{lab["LM"]}</text>')
svg.append(f'<rect x="{x0 + 260}" y="{H - 34}" width="12" height="12" fill="{col["CM"]}"/><text x="{x0 + 278}" y="{H - 24}" fill="#222">{lab["CM"]}</text>')
svg.append('</svg>')
(D / 'survival.svg').write_text('\n'.join(svg))
