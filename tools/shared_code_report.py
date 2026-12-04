"""Tables for shared_code/FINDING.md from the outputs of line_survival.py (lines_<A>_to_<B>.json) and lineage_layers.py.

Shares are code lines on definition A (tools/code_lines.py: every line that is not blank and not only a comment, whole
program). The inside-routines share (lines inside GalaxyScope routine spans only) is printed beside it for reference.
Optional ROBUST_DIR: the LS_MIN_BLOCK=4 and LS_SHUFFLE=1/2 runs, as <A>_<B>_min4.json, <A>_<B>_shuf1.json, <A>_<B>_shuf2.json.
usage: python3 -I tools/shared_code_report.py <repo dir> [ROBUST_DIR]
"""
import json, sys
from pathlib import Path

R = Path(sys.argv[1]); D = R / 'shared_code'
ROB = Path(sys.argv[2]) if len(sys.argv) > 2 else None
MIS = [('Apollo 9', 'Colossus249', 'Sundance306ish'), ('Apollo 10', 'Comanche045', 'Luminary069'),
       ('Apollo 11', 'Comanche055', 'Luminary099'), ('Apollo 12', 'Comanche067', 'Luminary116'),
       ('Apollo 13', 'Comanche072', 'Luminary131'), ('Apollo 15-17', 'Artemis072', 'Luminary210')]
pct = lambda x: f'{100 * x:.1f}%'
J = lambda a, b: json.load(open(D / f'lines_{a}_to_{b}.json'))
cell = lambda j: f"**{pct(j['share'])}** ({j['kept']:,} of {j['code_lines']:,})"
print('## CM and LM code lines also in the other craft\'s program (definition A)\n')
print('| Mission | CM / LM program | CM code lines also in the LM program | LM code lines also in the CM program | inside routines only (CM, LM) |')
print('|---|---|---|---|---|')
for m, c, l in MIS:
    x, y = J(c, l), J(l, c)
    print(f"| {m} | {c} / {l} | {cell(x)} | {cell(y)} | {pct(x['inside_routines']['share'])}, {pct(y['inside_routines']['share'])} |")
for a, b in (('Comanche055', 'Luminary099'), ('Luminary099', 'Comanche055')):
    j = J(a, b); s = j['whole_program_split']
    print(f"\n{a} -> {b}: inside routines {s['inside_routines']['kept']:,} of {s['inside_routines']['lines']:,} "
          f"({pct(s['inside_routines']['kept'] / s['inside_routines']['lines'])}); outside routines {s['outside_routines']['kept']:,} "
          f"of {s['outside_routines']['lines']:,} ({pct(s['outside_routines']['kept'] / s['outside_routines']['lines'])}); "
          f"partners by content: { {f: p for f, (p, how) in j['partner_not_same_name'].items() if how == 'code content'} }")
    print('per file (code lines, share also in the other craft):')
    pf = sorted(j['per_file'].items(), key=lambda kv: -kv[1]['kept'] / max(1, kv[1]['lines']))
    print('; '.join(f"{f[:-4]} {v['lines']:,} {pct(v['kept'] / v['lines'])}" for f, v in pf if v['lines']))

print('\n## Layer verdict "gone" (no counterpart in the other craft), Apollo 11, share of lines inside routines\n')
for a, b in (('Comanche055', 'Luminary099'), ('Luminary099', 'Comanche055')):
    v = json.load(open(D / f'{a}_to_{b}_summary.json'))['verdicts']
    print(a, '->', b, {k: pct(v[k]['share_loc']) for k in ('gone', 'weak match')})

if ROB:
    print('\n## Checks: runs of 4+ lines only, wrong-file control (whole program; inside routines in brackets)\n')
    print('| Comparison | measured | runs of 4+ lines only | wrong-file control (2 seeds) |')
    print('|---|---|---|---|')
    ROWS = [('Comanche055', 'Comanche067', 'later_missions/lines_Comanche067.json'), ('Comanche055', 'Artemis072', 'later_missions/lines_Artemis072.json'),
            ('Luminary099', 'Luminary210', 'later_missions/lines_Luminary210.json'), ('Comanche055', 'Colossus237', 'earlier_missions/lines_Colossus237.json'),
            ('Luminary099', 'Luminary069', 'earlier_missions/lines_Luminary069.json'), ('Comanche055', 'Luminary099', 'shared_code/lines_Comanche055_to_Luminary099.json'),
            ('Artemis072', 'Luminary210', 'shared_code/lines_Artemis072_to_Luminary210.json')]
    sp = lambda p: p.replace('Comanche', 'Comanche ').replace('Luminary', 'Luminary ').replace('Artemis', 'Artemis ').replace('Colossus', 'Colossus ')
    for a, b, f in ROWS:
        m = json.load(open(R / f)); m4 = json.load(open(ROB / f'{a}_{b}_min4.json'))
        s1, s2 = (json.load(open(ROB / f'{a}_{b}_shuf{k}.json')) for k in (1, 2))
        two = lambda j: f"{pct(j['share'])} ({pct(j['inside_routines']['share'])})"
        print(f"| {sp(a)} -> {sp(b)} | {two(m)} | {two(m4)} | {pct(s1['share'])}, {pct(s2['share'])} ({pct(s1['inside_routines']['share'])}, {pct(s2['inside_routines']['share'])}) |")
