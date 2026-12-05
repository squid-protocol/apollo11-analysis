"""blog/img/18-checks-trade.svg and blog/img/19-fault-sort.svg: the 25 flown faults as one 5x5 grid, drawn the same
way for both closing posts so a reader can compare them square by square.

18 (Would Modern Tooling Have Helped?): left, the checking work (1,411 flags -> 166 questions; a random sample of 65
read -> 1 real hazard); right, the 25 faults, the 4 the checks were built around (all caught) and the 21 others (none).
19 (Would We Build It Differently?): the same grid coloured by the majority of the three AI readers' fault sort.

Sources: research/modern-checks/key.json (designed-for rows), amend2.json (flag and question counts), AMENDMENT-2.md
section 4 (the 65-flag sample; no JSON copy, so the table is restated below and checked against the post's sums);
research/fault-sort/score.json (each reader's category per row) and reader-A.json (short fault ids).
Square order: the 4 designed-for faults first, then the other 21 by the majority category of post 19, each group in
catalogue row order. Colours: no blue or orange (those mean the two spacecraft in this series).
usage: python3 -I tools/fault_waffle.py <repo dir>"""
import json
import sys
from collections import Counter
from pathlib import Path

R = Path(sys.argv[1])
key = json.load(open(R / 'research/modern-checks/key.json'))['rows']
a2 = json.load(open(R / 'research/modern-checks/amend2.json'))['Luminary099']
fs = json.load(open(R / 'research/fault-sort/score.json'))['all25']['rows']
ids = {r['row']: r['id'] for r in json.load(open(R / 'research/fault-sort/reader-A.json'))}

# --- checks (post 18) ---
caught = [r['row'] for r in key if r['designed_for']]
assert sorted(ids[r] for r in caught) == ['LNY-63', 'LNY-64', 'LNY-66', 'LNY-74'], caught
alias, task = a2['C1'], a2['C2a_fixdelay'] + a2['C2b']
mem, groups = a2['C3_registered'], a2['C3_registered_clusters']
flags, questions = a2['flags_fixdelay_only'], a2['questions_fixdelay_only']
assert (alias, task, mem, groups) == (57, 22, 1332, 87)
assert flags == alias + task + mem == 1411 and questions == alias + task + groups == 166
# AMENDMENT-2.md section 4: check -> (sampled, real hazard, harmless by design, can't tell)
sample = {'C1': (20, 0, 20, 0), 'C2a': (5, 0, 5, 0), 'C2b': (20, 1, 19, 0), 'C3': (20, 0, 14, 6)}
read = sum(v[0] for v in sample.values())
hazard, harmless, cant = (sum(v[i] for v in sample.values()) for i in (1, 2, 3))
assert (read, hazard, harmless, cant) == (65, 1, 58, 6) and hazard + harmless + cant == read

# --- fault sort (post 19) ---
CATS = [  # code, legend label, fill, ink inside the square
    ('L', 'A modern language', '#008a17', '#fff'),
    ('A', 'An analyzer or contracts', '#6a4ce2', '#fff'),
    ('M', 'Model checking a model of the design', '#ee7fac', '#191919'),
    ('R', 'Only someone who knows the intended behavior', '#d0d0d0', '#191919'),
    ('D', 'A design choice, not a defect', '#fff', '#191919'),
]
maj = {}
for r in fs:
    (c, n), = Counter((r['A'], r['B'], r['C'])).most_common(1)
    assert n >= 2, r
    maj[r['row']] = c
tally = Counter(maj.values())
assert [tally[c[0]] for c in CATS] == [4, 4, 5, 11, 1], tally  # post 19's table, "Majority of three" column
assert len(maj) == len(ids) == 25

order = sorted(ids, key=lambda r: (r not in caught, [c[0] for c in CATS].index(maj[r]), r))

W = 760
GX, GY, CELL, GAP = 418, 74, 62, 4


def label(r):
    s = ids[r]
    return s.split(' ', 1) if s.startswith('RCS') else [s]


def grid(fill_of, ring=()):
    out = []
    for i, r in enumerate(order):
        x, y = GX + (i % 5) * (CELL + GAP), GY + (i // 5) * (CELL + GAP)
        fill, ink, tip = fill_of(r)
        stroke = ' stroke="#999" stroke-dasharray="4 3"' if fill == '#fff' else ''
        out.append(f'<g><title>{ids[r]}: {tip}</title><rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="4" fill="{fill}"{stroke}/>')
        if r in ring:
            out.append(f'<rect x="{x + 3.5}" y="{y + 3.5}" width="{CELL - 7}" height="{CELL - 7}" rx="2" fill="none" stroke="#191919" stroke-width="2.5"/>')
        lines = label(r)
        for j, t in enumerate(lines):
            ty = y + CELL / 2 + 4.5 + (j - (len(lines) - 1) / 2) * 15
            out.append(f'<text x="{x + CELL / 2}" y="{ty:.1f}" text-anchor="middle" font-size="12.5" fill="{ink}">{t}</text>')
        out.append('</g>')
    return out


def head(title, sub, h, aria):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" font-family="Georgia,serif" font-size="13" role="img" aria-label="{aria}">',
            f'<rect width="{W}" height="{h}" fill="#fff"/>',
            f'<text x="20" y="26" font-size="15" font-weight="bold" fill="#222">{title}</text>',
            f'<text x="20" y="46" fill="#555">{sub}</text>']


GB = GY + 5 * CELL + 4 * GAP  # grid bottom
CAUGHT, MISSED = '#3d3d3d', '#d0d0d0'

# ---------- post 18 ----------
H = GB + 40
s = head('Three simple checks: the work they make, and what they catch',
         'Run over the lunar module program that flew on Apollo 11 (Luminary 099)', H,
         'The checks raised 1,411 flags, 166 questions to settle; of 65 flags read, 1 was a real hazard. '
         'They caught the 4 faults they were built around and none of the other 21.')
s.append(f'<text x="20" y="{GY + 4}" font-weight="bold" fill="#222">The work</text>')
BX, BW = 20, 360  # bar area; bar length proportional to count, 1,411 = BW


def bar(y, n, big, small, fill='#9a9a9a', tip=''):
    w = max(2.0, BW * n / flags)
    return [f'<g><title>{tip or big}</title><rect x="{BX}" y="{y}" width="{w:.1f}" height="16" rx="3" fill="{fill}"/></g>',
            f'<text x="{BX}" y="{y + 36}" fill="#222"><tspan font-weight="bold">{big}</tspan></text>',
            f'<text x="{BX}" y="{y + 53}" fill="#666">{small}</text>']


y = GY + 20
s += bar(y, flags, f'{flags:,} flags raised', f'{alias} aliases, {task} task references, {mem:,} memory pairs')
y += 82
s += bar(y, questions, f'{questions} questions to settle', f'the memory pairs fall into {groups} groups: {alias} + {task} + {groups}')
y += 82
s += bar(y, read, f'{read} flags read by hand', f'a random sample: {harmless} harmless by design, {cant} could not be settled',
         tip=f'{read} flags read: {harmless} harmless by design, {cant} could not be settled, {hazard} real hazard')
y += 82
s += bar(y, hazard, f'{hazard} real hazard', 'the known ZOOM restart entry (LNY-64)', fill=CAUGHT)
s.append(f'<text x="{BX}" y="{GB + 30}" fill="#666" font-size="12">Bar lengths to scale; the 65 are drawn from all the flags.</text>')
s.append(f'<text x="{GX}" y="{GY - 10}" font-weight="bold" fill="#222">The 25 faults that flew</text>')
s += grid(lambda r: (CAUGHT, '#fff', 'built around it, caught') if r in caught else (MISSED, '#191919', 'not caught'))
ly = GB + 24
s.append(f'<rect x="{GX}" y="{ly - 11}" width="13" height="13" rx="2" fill="{CAUGHT}"/><text x="{GX + 19}" y="{ly}" fill="#222">{len(caught)} built around and caught</text>')
s.append(f'<rect x="{GX + 190}" y="{ly - 11}" width="13" height="13" rx="2" fill="{MISSED}"/><text x="{GX + 209}" y="{ly}" fill="#222">{25 - len(caught)} others: none caught</text>')
s.append('</svg>')
(R / 'blog/img/18-checks-trade.svg').write_text('\n'.join(s) + '\n')

# ---------- post 19 ----------
H = GB + 24
s = head('The same 25 faults, sorted by the cheapest modern technique that catches each',
         'Majority of three AI readers (two Claude, one Gemini); same squares as the previous post', H,
         'Modern tools reach 13 of the 25 flown faults by the readers\' majority: 4 by language, 4 by an analyzer, '
         '5 by model checking; 11 need someone who knows the intended behavior; 1 was a design choice.')
s.append(f'<text x="20" y="{GY + 4}" font-weight="bold" fill="#222">Cheapest technique</text>')
y = GY + 30
for i, (c, lab, fill, _) in enumerate(CATS):
    stroke = ' stroke="#999" stroke-dasharray="4 3"' if fill == '#fff' else ''
    s.append(f'<rect x="20" y="{y - 14}" width="18" height="18" rx="3" fill="{fill}"{stroke}/>')
    s.append(f'<text x="46" y="{y}" fill="#222"><tspan font-weight="bold">{tally[c]}</tspan>  {lab}</text>')
    y += 34 if i != 2 else 50
s.append(f'<line x1="20" x2="380" y1="{GY + 30 + 2 * 34 + 25}" y2="{GY + 30 + 2 * 34 + 25}" stroke="#ccc"/>')
y += 4
s.append(f'<rect x="21" y="{y - 14}" width="16" height="16" rx="2" fill="none" stroke="#191919" stroke-width="2.5"/>')
s.append(f'<text x="46" y="{y}" fill="#222">caught by the previous post\'s three checks</text>')
s.append(f'<text x="20" y="{y + 30}" fill="#666" font-size="12">Above the line: within reach of tools, {sum(tally[c] for c in "LAM")} of 25.</text>')
cat = {c: (f, ink, lab) for c, lab, f, ink in CATS}
s += grid(lambda r: (cat[maj[r]][0], cat[maj[r]][1], cat[maj[r]][2]), ring=caught)
s.append('</svg>')
(R / 'blog/img/19-fault-sort.svg').write_text('\n'.join(s) + '\n')
print('order:', ' '.join(f'{ids[r]}:{maj[r]}' for r in order))
