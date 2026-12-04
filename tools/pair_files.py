"""File pairing between Comanche055 and Luminary099: same-name files plus renamed counterparts.
Files: the program files of tools/code_lines.py (Virtual AGC's HeaderTemplate, MAIN and CONTRACT_AND_APPROVALS are
not program files). Names are compared after code_lines.file_key (case, and runs of - _ , folded), so a punctuation
difference is a same-name pair.
Counterparts = reciprocal-best code-text match (4-token shingles of the code part, comments excluded) among the files
with no same-name partner, plus the role pairs and the one split recorded below (each checked by reading both files).
The run stops if a listed counterpart is missing from its program or has a same-name partner (the list is stale).
For every pair: routine-name Jaccard (the old measure) and code-text Jaccard / containment (the fairer one for renames).
Also prints the reciprocal-best code matches among the files still unpaired, to check the list.
usage: python3 -I tools/pair_files.py SYM_DIR OUT_JSON"""
import json, sqlite3, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from code_lines import file_key as norm, program_files  # noqa: E402
SYM = Path(sys.argv[1]); OUT = sys.argv[2]
COUNTERPARTS = [  # (comanche, luminary, tier), Virtual AGC b2608ca names
    ('P32-P33,_P72-P73', 'P32-P35,_P72-P75', 'renamed'),
    ('ANGLFIND', 'ATTITUDE_MANEUVER_ROUTINE', 'renamed'),
    ('STAR_TABLES', 'CONTROLLED_CONSTANTS', 'contained (98% of STAR_TABLES code is inside CONTROLLED_CONSTANTS)'),
    ('IMU_CALIBRATION_AND_ALIGNMENT', 'IMU_PERFORMANCE_TESTS_2', 'split (one CM file, two LM files)'),
    ('IMU_CALIBRATION_AND_ALIGNMENT', 'IMU_PERFORMANCE_TESTS_4', 'split (one CM file, two LM files)'),
    ('S-BAND_ANTENNA_FOR_CM', 'S-BAND_ANTENNA_FOR_LM', 'same role, rewritten'), ('CSM_GEOMETRY', 'LEM_GEOMETRY', 'same role, rewritten'),
    ('SERVICER207', 'SERVICER', 'same role, rewritten'), ('SXTMARK', 'AOTMARK', 'same role, rewritten (sextant vs AOT marks)')]
COUNTERPARTS = [(norm(a), norm(b), t) for a, b, t in COUNTERPARTS]


def prog(p):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{p}').glob('*master.db'))}?mode=ro", uri=True)
    fid = {i: norm(fp) for i, fp in db.execute('select id, file_path from file_data') if fp.endswith('.agc')}
    units = defaultdict(set)
    for f, n in db.execute('select file_id, func_name from function_data'):
        if f in fid: units[fid[f]].add(n)
    sh = {}
    for f in program_files(SYM / f'src_{p}'):
        if norm(f) in sh: raise SystemExit(f'{p}: two files with the key {norm(f)}')
        toks = [t.upper() for ln in f.read_text(errors='replace').split('\n') for t in ln.split('#', 1)[0].split()]
        sh[norm(f)] = {tuple(toks[i:i + 4]) for i in range(len(toks) - 3)}
    return units, sh


uC, sC = prog('Comanche055'); uL, sL = prog('Luminary099')
same = sorted(set(sC) & set(sL))
bad = [(a, b) for a, b, _ in COUNTERPARTS if a not in sC or b not in sL]
stale = [(a, b) for a, b, _ in COUNTERPARTS if a in sL or b in sC]
if bad or stale:
    raise SystemExit(f'COUNTERPARTS: not found {bad}; has a same-name partner {stale}')
pairs = [(f, f, 'same name') for f in same] + COUNTERPARTS
rows = []
for a, b, tier in pairs:
    na, nb = uC.get(a, set()), uL.get(b, set()); xa, xb = sC[a], sL[b]
    rows.append(dict(comanche=a, luminary=b, tier=tier, routines_c=len(na), routines_l=len(nb),
                     name_jaccard=round(len(na & nb) / len(na | nb), 2) if na | nb else None,
                     code_jaccard=round(len(xa & xb) / len(xa | xb), 2) if xa | xb else None,
                     code_containment=round(len(xa & xb) / min(len(xa), len(xb)), 2) if xa and xb else None))
paired_c = {r['comanche'] for r in rows}; paired_l = {r['luminary'] for r in rows}
out = dict(pairs=rows, comanche_only=sorted(set(sC) - paired_c), luminary_only=sorted(set(sL) - paired_l))
json.dump(out, open(OUT, 'w'), indent=1)
for r in rows[-len(COUNTERPARTS):]: print(r)
print('same-name pairs', len(same), '| counterparts', len(COUNTERPARTS))
print('without a same-name partner C', len(set(sC) - set(same)), '| L', len(set(sL) - set(same)))
print('still unpaired C', len(out['comanche_only']), out['comanche_only']); print('still unpaired L', len(out['luminary_only']), out['luminary_only'])
uc, ul = out['comanche_only'], out['luminary_only']
J = lambda x, y: len(x & y) / len(x | y) if x | y else 0
bc = {a: max(ul, key=lambda b: J(sC[a], sL[b])) for a in uc if sC[a]}
bl = {b: max(uc, key=lambda a: J(sC[a], sL[b])) for b in ul if sL[b]}
print('reciprocal-best among still-unpaired:', [(a, b, round(J(sC[a], sL[b]), 2)) for a, b in bc.items() if bl.get(b) == a and J(sC[a], sL[b]) > 0.02])
