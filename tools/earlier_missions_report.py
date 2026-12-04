"""Tables for earlier_missions/FINDING.md from the outputs of lineage_layers.py and line_survival.py.
Whole-program shares use code lines on definition A (tools/code_lines.py); routine-level columns and the per-file
tables use code lines inside routines (line_survival.py inside_routines / *_lines.csv) and say so.

usage: python3 -I tools/earlier_missions_report.py <repo dir>     (prints markdown; writes earlier_missions/lineage.svg, Apollo 8 to Skylab)
"""
import csv, json, sys
from collections import Counter, defaultdict
from pathlib import Path

D = Path(sys.argv[1]) / 'earlier_missions'
DL = Path(sys.argv[1]) / 'later_missions'
LIN = [  # (lineage, mission, A, B, provenance)
    ('CM', 'Apollo 8', 'Comanche055', 'Colossus237', 'original listing (typed from Colossus 249 files, then checked against scans)'),
    ('CM', 'Apollo 9', 'Comanche055', 'Colossus249', 'original listing'),
    ('CM', 'Apollo 10', 'Comanche055', 'Comanche045', 'reconstructed from Comanche 044/055; checksums match drawing 2021153D'),
    ('LM', 'Apollo 9', 'Luminary099', 'Sundance306ish', 'reconstruction attempt from SundanceXXX + Luminary 69; not checksum-confirmed'),
    ('LM', 'Apollo 10', 'Luminary099', 'Luminary069', 'original listing (typed from Luminary 99 files, then checked against scans)'),
]
pct = lambda x: f'{100 * x:.1f}%'
S, Lj, lines, routs = {}, {}, {}, {}
for _, _, a, b, _ in LIN:
    S[b] = json.load(open(D / f'{a}_to_{b}_summary.json'))
    Lj[b] = json.load(open(D / f'lines_{b}.json'))
    lines[b] = list(csv.DictReader(open(D / f'{a}_to_{b}_lines.csv')))
    routs[b] = {(r['file_a'], r['a']): r for r in csv.DictReader(open(D / f'{a}_to_{b}_routines.csv'))}

print('## How much of Apollo 11 already existed\n')
print('| Craft | Mission | Program | Source | Apollo 11 code lines already present (whole program) | routines with every line (inside routines) | with none |')
print('|---|---|---|---|---|---|---|')
for lin, m, a, b, prov in LIN:
    l = Lj[b]; rb = l['inside_routines']['routines_by_share']; n = sum(rb.values())
    print(f"| {lin} | {m} | {b} | {prov} | **{pct(l['share'])}** ({l['kept']:,} of {l['code_lines']:,}) | "
          f"{rb['all lines']:,} of {n:,} ({pct(rb['all lines'] / n)}) | {rb['none']} |")

print('\n## Routine by routine: layer verdicts (share of Apollo 11 code lines inside routines)\n')
V = ['unchanged', 'edited', 'recoded', 'renamed copy', 'weak match', 'gone']
print('| Craft | Mission | Program | ' + ' | '.join(V) + ' | routines in the earlier program that Apollo 11 dropped |')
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

for b in ('Luminary069', 'Colossus249', 'Colossus237'):
    print(f'\n## Where {b} lacked most (Apollo 11 files by code lines inside routines not yet present)\n')
    per = defaultdict(lambda: [0, 0])
    for r in lines[b]:
        per[r['file_a']][0] += int(r['lines']); per[r['file_a']][1] += int(r['kept'])
    rows = sorted(per.items(), key=lambda kv: kv[1][1] - kv[1][0])[:12]
    print('| Apollo 11 file | code lines inside routines | already present | new by Apollo 11 |')
    print('|---|---|---|---|')
    for f, (n, k) in rows:
        print(f'| {f} | {n:,} | {pct(k / n) if n else "-"} | {n - k:,} |')
    print(f'\nLargest Apollo 11 routines with none of their lines in {b} (new by Apollo 11):')
    gone = sorted((r for r in lines[b] if int(r['lines']) and int(r['kept']) == 0), key=lambda r: -int(r['lines']))[:12]
    print(', '.join(f"{r['a']} ({r['file_a']}, {r['lines']})" for r in gone))


order = ['Apollo 8', 'Apollo 9', 'Apollo 10', 'Apollo 11', 'Apollo 12', 'Apollo 13', 'Apollo 14', 'Apollo 15-17', 'Skylab, ASTP']
late = [('CM', 'Apollo 12', 'Comanche067'), ('CM', 'Apollo 13', 'Comanche072'), ('CM', 'Apollo 15-17', 'Artemis072'),
        ('CM', 'Skylab, ASTP', 'Skylark048'), ('LM', 'Apollo 12', 'Luminary116'), ('LM', 'Apollo 13', 'Luminary131'),
        ('LM', 'Apollo 14', 'Luminary178'), ('LM', 'Apollo 15-17', 'Luminary210')]
pts = {'LM': [(3, 1.0)], 'CM': [(3, 1.0)]}
for lin, m, a, b, _ in LIN: pts[lin].append((order.index(m), Lj[b]['share']))
for lin, m, b in late: pts[lin].append((order.index(m), json.load(open(DL / f'lines_{b}.json'))['share']))
for k in pts: pts[k].sort()
lo = min(v for p in pts.values() for _, v in p)
ymin = max(0.0, (int(lo * 10) / 10))
W, H, x0, x1, y0, y1 = 900, 410, 70, 860, 85, 330
X = lambda i: x0 + (x1 - x0) * i / (len(order) - 1)
Y = lambda v: y1 - (y1 - y0) * (v - ymin) / (1 - ymin)
col = {'LM': '#b5651d', 'CM': '#2a6db0'}
lab = {'LM': 'Lunar module (Sundance, Luminary)', 'CM': 'Command module (Colossus, Comanche, Artemis, Skylark)'}
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" font-size="13">',
       f'<rect width="{W}" height="{H}" fill="#fff"/>',
       '<text x="20" y="22" font-size="15" font-weight="bold" fill="#222">Share of Apollo 11\'s code lines present in each mission\'s program</text>',
       '<text x="20" y="40" font-size="12" fill="#666">Left of Apollo 11: already written. Right: still there. Hollow dots = reconstructed source.</text>']
recon = {'Comanche045', 'Sundance306ish', 'Comanche067', 'Comanche072', 'Luminary178', 'Skylark048'}
prog = {('CM', 3): 'Comanche055', ('LM', 3): 'Luminary099'}
for lin, m, a, b, _ in LIN: prog[(lin, order.index(m))] = b
for lin, m, b in late: prog[(lin, order.index(m))] = b
v = ymin
while v <= 1.0001:
    svg.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#eee"/><text x="{x0 - 8}" y="{Y(v) + 4:.1f}" text-anchor="end" fill="#777">{round(v * 100)}%</text>')
    v += 0.1
svg.append(f'<line x1="{X(3):.1f}" x2="{X(3):.1f}" y1="{y0 - 5}" y2="{y1}" stroke="#bbb" stroke-dasharray="3 3"/>')
for i, m in enumerate(order):
    svg.append(f'<text x="{X(i):.1f}" y="{y1 + 20}" text-anchor="middle" fill="{"#222" if i == 3 else "#555"}" font-size="12"{" font-weight=\"bold\"" if i == 3 else ""}>{m}</text>')
val = {k: dict(pts[k]) for k in pts}
for k in ('LM', 'CM'):
    p = pts[k]
    for (i, v), (j, w) in zip(p, p[1:]):
        dash = ' stroke-dasharray="5 5"' if j - i > 1 else ''
        svg.append(f'<line x1="{X(i):.1f}" y1="{Y(v):.1f}" x2="{X(j):.1f}" y2="{Y(w):.1f}" stroke="{col[k]}" stroke-width="2"{dash}/>')
    for i, v in p:
        other = val['CM' if k == 'LM' else 'LM'].get(i)
        above = other is None or v >= other
        b = prog[(k, i)]; fill = '#fff' if b in recon else col[k]
        txt = '' if i == 3 else pct(v)
        svg.append(f'<g><title>{lab[k]}, {order[i]} ({b}): {pct(v)}</title><circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="5" fill="{fill}" stroke="{col[k]}" stroke-width="2"/>'
                   f'<text x="{X(i):.1f}" y="{Y(v) + (-10 if above else 20):.1f}" text-anchor="middle" fill="#222" font-size="12">{txt}</text></g>')
svg.append(f'<text x="{X(3):.1f}" y="{Y(1.0) - 10:.1f}" text-anchor="middle" fill="#222" font-size="12">100% (baseline)</text>')
svg.append(f'<rect x="{x0}" y="{H - 30}" width="12" height="12" fill="{col["LM"]}"/><text x="{x0 + 18}" y="{H - 20}" fill="#222">{lab["LM"]}</text>')
svg.append(f'<rect x="{x0 + 300}" y="{H - 30}" width="12" height="12" fill="{col["CM"]}"/><text x="{x0 + 318}" y="{H - 20}" fill="#222">{lab["CM"]}</text>')
svg.append('</svg>')
(D / 'lineage.svg').write_text('\n'.join(svg))
