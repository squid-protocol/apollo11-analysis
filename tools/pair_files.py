"""File pairing between Comanche055 and Luminary099: same-name files plus renamed counterparts.
Counterparts = reciprocal-best code-text match (4-token shingles of the code part, comments excluded) among the files
with no same-name partner, plus the role pairs and the one split recorded below (each checked by reading both files).
For every pair: routine-name Jaccard (the old measure) and code-text Jaccard / containment (the fairer one for renames).
usage: python3 pair_files.py SYM_DIR OUT_JSON"""
import json, re, sqlite3, sys
from collections import defaultdict
from pathlib import Path
SYM = Path(sys.argv[1]); OUT = sys.argv[2]
norm = lambda s: re.sub(r'[-_,]+', '_', s.upper()).strip('_')
COUNTERPARTS = [  # (comanche, luminary, tier)
    ('P32_P33_P72_P73', 'P32_P35_P72_P75', 'renamed'), ('INTERPRETIVE_CONSTANTS', 'INTERPRETIVE_CONSTANT', 'renamed'),
    ('RT8_OP_CODES', 'RTB_OP_CODES', 'renamed (transcription spelling)'), ('ANGLFIND', 'ATTITUDE_MANEUVER_ROUTINE', 'renamed'),
    ('STAR_TABLES', 'CONTROLLED_CONSTANTS', 'contained (98% of STAR_TABLES code is inside CONTROLLED_CONSTANTS)'),
    ('IMU_CALIBRATION_AND_ALIGNMENT', 'IMU_PERFORMANCE_TEST_2', 'split (one CM file, two LM files)'),
    ('IMU_CALIBRATION_AND_ALIGNMENT', 'IMU_PERFORMANCE_TESTS_4', 'split (one CM file, two LM files)'),
    ('S_BAND_ANTENNA_FOR_CM', 'S_BAND_ANTENNA_FOR_LM', 'same role, rewritten'), ('CSM_GEOMETRY', 'LEM_GEOMETRY', 'same role, rewritten'),
    ('SERVICER207', 'SERVICER', 'same role, rewritten'), ('SXTMARK', 'AOTMARK', 'same role, rewritten (sextant vs AOT marks)')]
def prog(p):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{p}').glob('*master.db'))}?mode=ro", uri=True)
    fid = {i: norm(Path(fp).stem) for i, fp in db.execute('select id, file_path from file_data') if fp.endswith('.agc')}
    units = defaultdict(set)
    for f, n in db.execute('select file_id, func_name from function_data'):
        if f in fid: units[fid[f]].add(n)
    sh = {}
    for f in (SYM / f'src_{p}').rglob('*.agc'):
        toks = [t.upper() for ln in f.read_text(errors='replace').split('\n') for t in ln.split('#', 1)[0].split()]
        sh[norm(f.stem)] = {tuple(toks[i:i + 4]) for i in range(len(toks) - 3)}
    return units, sh
uC, sC = prog('Comanche055'); uL, sL = prog('Luminary099')
pairs = [(f, f, 'same name') for f in sorted(set(sC) & set(sL))] + COUNTERPARTS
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
print('same-name pairs', len(rows) - len(COUNTERPARTS), '| counterparts', len(COUNTERPARTS))
print('still unpaired C', len(out['comanche_only']), out['comanche_only']); print('still unpaired L', len(out['luminary_only']), out['luminary_only'])
