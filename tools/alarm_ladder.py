#!/usr/bin/env python3
"""Count Luminary099's failure handling: every alarm call site by routine (TC, TCF or CADR to an ALARM_AND_ABORT entry,
from outside ALARM_AND_ABORT.agc), checkpoint calls (TC/TCF PHASCHNG, 2PHSCHNG, PHSCHNGA),
and the share of code lines in files whose whole job is failure. Numbers for blog/05-when-to-give-up.md.

Reads the program files under <repo>/src_Luminary099/ (see README and tools/code_lines.py). Comments are stripped
before matching. A "code line" is definition A (tools/code_lines.py): not blank and not only a comment, over every
.agc file except HeaderTemplate, MAIN and CONTRACT_AND_APPROVALS (40,039 lines in Luminary099). Files are named by
normalised name (code_lines.file_key); a named file that is not found stops the run.

Usage: python3 -I tools/alarm_ladder.py <repo dir> [--sites]
"""
import collections, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from code_lines import is_code, find_files, program_files  # noqa: E402

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
files = program_files(root / 'src_Luminary099')

RUNGS = {
    'carry on (lamp only)': ['ALARM', 'ALARM1', 'ALARM2', 'VARALARM', 'CURTAINS'],
    'ask the crew': ['PRIOLARM'],
    'restart': ['BAILOUT', 'BAILOUT1'],
    'give up the program': ['POODOO', 'POODOO1'],
    'cannot happen (1103, give up)': ['CCSHOLE'],
    'last step of give-up': ['WHIMPER'],
}
ROUTINE = {r: rung for rung, rs in RUNGS.items() for r in rs}

sites, checkpoints, cp_files, code_lines = [], collections.Counter(), set(), {}
fastchng = 0
NAMED = ['ALARM_AND_ABORT', 'FRESH_START_AND_RESTART', 'RESTART_TABLES', 'RESTARTS_ROUTINE', 'PHASE_TABLE_MAINTENANCE',
         'P70-P71', 'RCS_FAILURE_MONITOR', 'AGS_INITIALIZATION', 'AGC_BLOCK_TWO_SELF-CHECK']
stem_of = find_files(NAMED, [f.stem for f in files], 'Luminary099 files')
for f in files:
    lines = f.read_text(errors='replace').splitlines()
    n = 0
    for i, line in enumerate(lines):
        code = line.split('#')[0]
        if is_code(line):
            n += 1
        m = re.match(r'^\s*\S*\s+(TC|TCF|CADR)\s+(\S+)', code)   # a label may follow a stray space (' -2  TC PHASCHNG')
        if not m:
            continue
        target = m.group(2)
        # checkpoint = a call of a phase-table entry in PHASE_TABLE_MAINTENANCE (PHASCHNG, 2PHSCHNG, PHSCHNGA).
        # Not NEWPHASE: in Luminary099 that is a landing-guidance jump table (LUNAR_LANDING_GUIDANCE_EQUATIONS), not
        # the restart phase table. FASTCHNG (the landing guidance's own short phase change) is counted on its own.
        if target in ('PHASCHNG', '2PHSCHNG', 'PHSCHNGA') and m.group(1) in ('TC', 'TCF'):
            checkpoints[target] += 1
            cp_files.add(f.name)
        if target == 'FASTCHNG' and m.group(1) in ('TC', 'TCF'):
            fastchng += 1
        if target in ROUTINE and f.stem != stem_of['ALARM_AND_ABORT']:
            code_word = ''
            for nxt in lines[i + 1:i + 4]:
                c = nxt.split('#')[0]
                if c.strip():
                    mm = re.match(r'^\s*\S*\s+OCT\s+(\S+)', c)
                    code_word = mm.group(1) if mm else ''
                    break
            sites.append((ROUTINE[target], target, f.name, i + 1, code_word))
    code_lines[f.stem] = n

total = sum(code_lines.values())
print(f'source files: {len(files)}   code lines: {total}')
print(f'alarm call sites: {len(sites)}')
by_rung = collections.Counter(s[0] for s in sites)
for rung in RUNGS:
    print(f'  {rung:32s} {by_rung[rung]:4d}')
print(f'checkpoint calls: {sum(checkpoints.values())} {dict(checkpoints)} in {len(cp_files)} files; plus FASTCHNG {fastchng}')

GROUPS = [
    ('ALARM_AND_ABORT', ['ALARM_AND_ABORT']),
    ('FRESH_START_AND_RESTART', ['FRESH_START_AND_RESTART']),
    ('restart tables', ['RESTART_TABLES', 'RESTARTS_ROUTINE', 'PHASE_TABLE_MAINTENANCE']),
    ('P70-P71', ['P70-P71']),
    ('RCS_FAILURE_MONITOR', ['RCS_FAILURE_MONITOR']),
    ('AGS_INITIALIZATION', ['AGS_INITIALIZATION']),
]
sub = 0
for name, stems in GROUPS:
    k = sum(code_lines[stem_of[s]] for s in stems)
    sub += k
    print(f'  {name:26s} {k:5d} {100 * k / total:5.1f}%')
selfcheck = code_lines[stem_of['AGC_BLOCK_TWO_SELF-CHECK']]
scattered = 2 * (sum(checkpoints.values()) + len(sites))
print(f'  subtotal {sub} ({100 * sub / total:.1f}%); with self-check {sub + selfcheck} ({100 * (sub + selfcheck) / total:.1f}%)')
print(f'  scattered calls ~{scattered} lines; all told {100 * (sub + scattered) / total:.1f}% to {100 * (sub + selfcheck + scattered) / total:.1f}%')

if '--sites' in sys.argv:
    for s in sorted(sites):
        print('\t'.join(map(str, s)))
