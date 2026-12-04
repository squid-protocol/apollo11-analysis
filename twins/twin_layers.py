"""Comanche055 vs Luminary099: in which layers are candidate twin routines twins?

Exploratory (not registered). Layers follow doom-dna docs/notes/FUNCTION_IDENTITY_LAYERS.md (E22), adapted to AGC:
  N name        same routine name
  T code text   own-name-masked 4-token shingles of the code part (comments excluded), Jaccard
  B body shape  sfs 'structure' fingerprint (keyword density), 1 - euclid/sqrt(dim) so higher = closer;
                observable when both routines have >= 6 lines, an exact match counts only at >= 12 (E22 F-1)
  C comments    identifier-masked comment words (header block above the routine + body comments), TF-IDF cosine
  L literals    numbers in the routine's data words (DEC, 2DEC, DEC*, 2DEC*, OCT, 2OCT, OCTAL), Jaccard; yaYUL has no
                string literals, and address offsets such as `TC Q +2` are not literals (v1 counted them: 1.00 on '+2')
  D data        operand symbols that are not routines (erasable variables, constants by name), Jaccard
  W wiring      callers + callees conserved through name anchors (needs >= 3 anchored neighbours)
  P placement   same file stem (0.5) + same previous (0.25) and next (0.25) routine in the file
Kept: T at Jaccard >= 0.6 (E22 F-2); other layers score > 99th percentile of 20,000 random cross-program pairs AND beats every same-file decoy (other routines in
the partner's file; a decoy that ties instead = 'tie', agrees but cannot single out the partner). Unobservable when the layer has nothing to compare (no shingles, no comments, ...).
usage: python -I twin_layers.py SYM_DIR OUT_DIR
"""
import os
import csv, json, math, random, re, sqlite3, sys
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

sys.path.insert(0, os.environ['SFS_SRC'])  # path to the structural-fingerprint-scanner (sfs) src/ directory
from structural_fingerprint.reference import load_reference
from structural_fingerprint.scan_io import load_scan, resolve_scans
from structural_fingerprint.fingerprint import build

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent / 'tools')]  # tools/ or twins/ copy
from code_lines import file_key, find_files  # noqa: E402

SYM, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
PROGS = ('Comanche055', 'Luminary099')
DATAOPS = {'DEC', '2DEC', 'DEC*', '2DEC*', 'OCT', '2OCT', 'OCTAL'}
NUM = re.compile(r"^[+-]?(\d+\.?\d*|\.\d+)([EB][+-]?\d+)*[DB]?$")
WORD = re.compile(r"[a-z]{3,}")
STOP = set('the and for this that with are from into its not but has have will when then than which be was were by of to in on or as at is it an if'.split())


def load(prog):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{prog}').glob('*master.db'))}?mode=ro", uri=True)
    files = {i: p for i, p in db.execute('select id, file_path from file_data')}
    fn = [dict(id=i, name=n, file=files[fid], start=s, loc=l)
          for i, n, fid, s, l in db.execute('select id, func_name, file_id, start_line, loc from function_data')]
    byid = {f['id']: k for k, f in enumerate(fn)}
    callees, callers = defaultdict(set), defaultdict(set)
    for s, d in db.execute('select src_func_id, dst_func_id from fcall_data'):
        if s in byid and d in byid and s != d:
            callees[byid[s]].add(byid[d]); callers[byid[d]].add(byid[s])
    src = SYM / f'src_{prog}'
    paths = {p.name: p for p in src.rglob('*.agc')}
    perfile = defaultdict(list)
    for k, f in enumerate(fn): perfile[f['file']].append(k)
    text = {}
    for fp, ks in perfile.items():
        lines = paths[Path(fp).name].read_text(errors='replace').split('\n')
        ks.sort(key=lambda k: fn[k]['start'])
        for j, k in enumerate(ks):
            s = fn[k]['start'] - 1
            e = fn[ks[j + 1]]['start'] - 1 if j + 1 < len(ks) else len(lines)
            e = max(e, s + 1)
            h = s
            while h > 0 and (lines[h - 1].lstrip().startswith('#') or not lines[h - 1].strip()) and s - h < 40: h -= 1
            text[k] = (lines[h:s], lines[s:e])
            fn[k]['prev'] = fn[ks[j - 1]]['name'] if j else None
            fn[k]['next'] = fn[ks[j + 1]]['name'] if j + 1 < len(ks) else None
            fn[k]['stem'] = file_key(fp)   # P30-P37 = P30,P37
    return fn, callees, callers, text


data = {p: load(p) for p in PROGS}
routine_names = set(f['name'] for p in PROGS for f in data[p][0])


def features(fn, text):
    out = []
    for k, f in enumerate(fn):
        head, body = text[k]
        toks, consts, syms, comm = [], set(), set(), []
        for ln in head: comm.append(ln.split('#', 1)[1] if '#' in ln else '')
        for ln in body:
            code, _, c = ln.partition('#'); comm.append(c)
            parts = code.split()
            if not parts: continue
            if not code[:1].isspace(): parts = parts[1:]  # label field
            for i, t in enumerate(parts):
                t = t.upper().rstrip(',')
                toks.append('SELF' if t == f['name'] else t)
                if i == 0: continue
                if parts[0].upper() in DATAOPS and NUM.match(t): consts.add(t)
                elif t not in routine_names and re.match(r'^[A-Z][A-Z0-9_+\-*/&]*$', t) and not t.isdigit(): syms.add(t)
        sh = {tuple(toks[i:i + 4]) for i in range(len(toks) - 3)}
        words = [('ID' if w.upper() in routine_names else w) for w in WORD.findall(' '.join(comm).lower()) if w not in STOP]
        out.append(dict(sh=sh, consts=consts, syms=syms, words=words))
    return out


feat = {p: features(data[p][0], data[p][3]) for p in PROGS}

# comment TF-IDF over both programs
df = Counter(); docs = []
for p in PROGS:
    for x in feat[p]: df.update(set(x['words'])); docs.append(1)
N_DOCS = len(docs)
for p in PROGS:
    for x in feat[p]:
        tf = Counter(x['words'])
        v = {w: (1 + math.log(c)) * math.log((1 + N_DOCS) / (1 + df[w])) for w, c in tf.items()}
        n = math.sqrt(sum(a * a for a in v.values()))
        x['tfidf'] = {w: a / n for w, a in v.items()} if n else {}

# body-shape vectors
ref = load_reference('structure')
vec = {}
for p in PROGS:
    sc = load_scan(resolve_scans([SYM / f'scan_{p}'])[0], ref.signal_columns, name=p)
    t = build(sc, ref, min_loc=3, keyword_mode='density').functions
    key = {(Path(str(pa)).name, str(nm)): i for i, (pa, nm) in enumerate(zip(t.path, t.name))}
    vec[p] = {}
    for k, f in enumerate(data[p][0]):
        i = key.get((Path(f['file']).name, f['name']))
        if i is not None: vec[p][k] = np.asarray(t.vectors[i], float)
DIM = len(next(iter(vec[PROGS[0]].values())))

A, B = PROGS
fa, fb = data[A][0], data[B][0]
name_a = defaultdict(list); name_b = defaultdict(list)
for k, f in enumerate(fa): name_a[f['name']].append(k)
for k, f in enumerate(fb): name_b[f['name']].append(k)
anchor_ab = {name_a[n][0]: name_b[n][0] for n in name_a if n in name_b and len(name_a[n]) == 1 and len(name_b[n]) == 1}


def jac(x, y):
    return len(x & y) / len(x | y) if (x or y) else None


def score(layer, i, j):
    """Score of layer at (A routine i, B routine j); None = unobservable."""
    xa, xb = feat[A][i], feat[B][j]
    if layer == 'T':
        return jac(xa['sh'], xb['sh']) if xa['sh'] and xb['sh'] else None
    if layer == 'B':
        if i not in vec[A] or j not in vec[B] or min(fa[i]['loc'], fb[j]['loc']) < 6: return None
        return 1 - float(np.linalg.norm(vec[A][i] - vec[B][j])) / math.sqrt(DIM)
    if layer == 'C':
        if not xa['tfidf'] or not xb['tfidf']: return None
        return sum(v * xb['tfidf'].get(w, 0) for w, v in xa['tfidf'].items())
    if layer == 'L':
        return jac(xa['consts'], xb['consts']) if (xa['consts'] or xb['consts']) else None
    if layer == 'D':
        return jac(xa['syms'], xb['syms']) if (xa['syms'] or xb['syms']) else None
    if layer == 'W':
        ca, cb = data[A][1], data[B][1]; ra, rb = data[A][2], data[B][2]
        nb = [(x, set(ca[i]) if d == 'out' else set(ra[i])) for d in ('out', 'in') for x in (ca[i] if d == 'out' else ra[i])]
        tot = cons = 0
        for d, (srcs_a, srcs_b) in (('out', (ca, cb)), ('in', (ra, rb))):
            for x in srcs_a[i]:
                if x in anchor_ab and x != i:
                    tot += 1; cons += anchor_ab[x] in srcs_b[j]
        return cons / tot if tot >= 3 else None
    if layer == 'P':
        a, b = fa[i], fb[j]
        return 0.5 * (a['stem'] == b['stem']) + 0.25 * (a['prev'] is not None and a['prev'] == b['prev']) + \
            0.25 * (a['next'] is not None and a['next'] == b['next'])
    raise ValueError(layer)


LAYERS = ['T', 'B', 'C', 'L', 'D', 'W', 'P']
rng = random.Random(9972)
null = {L: [] for L in LAYERS}
for _ in range(20000):
    i, j = rng.randrange(len(fa)), rng.randrange(len(fb))
    for L in LAYERS:
        s = score(L, i, j)
        if s is not None: null[L].append(s)
cut = {L: (float(np.percentile(null[L], 99)) if null[L] else 1.0) for L in LAYERS}
cut['T'] = max(cut['T'], 0.6 - 1e-9)  # E22 F-2: code text kept at Jaccard >= 0.6
filemates_b = defaultdict(list)
for k, f in enumerate(fb): filemates_b[f['file']].append(k)


def state(L, i, j):
    s = score(L, i, j)
    if s is None: return None, 'unobs'
    if s <= cut[L]: return s, 'changed'
    tie = L == 'B' and s >= 0.999 and min(fa[i]['loc'], fb[j]['loc']) < 12  # E22: an exact shape match decides only at loc>=12
    for d in filemates_b[fb[j]['file']]:
        if d != j:
            sd = score(L, i, d)
            if sd is not None and sd > s + 1e-9: return s, 'changed'
            if sd is not None and abs(sd - s) <= 1e-9: tie = True
    return s, ('tie' if tie else 'kept')


# candidate pairs: unique shared names + sfs pairs (A->B) whose names differ
cands = [(i, j, 'name') for i, j in anchor_ab.items()]
sfs = json.load(open(SYM / f'sfs_{A}_to_{B}.json'))['pairs']
ia = {(Path(f['file']).name, f['name']): k for k, f in enumerate(fa)}
ib = {(Path(f['file']).name, f['name']): k for k, f in enumerate(fb)}
for p in sfs:
    if p['a'] != p['b']:
        i, j = ia.get((Path(p['fa']).name, p['a'])), ib.get((Path(p['fb']).name, p['b']))
        if i is None or j is None: raise SystemExit(f"sfs pair {p['a']} ({p['fa']}) -> {p['b']} ({p['fb']}) is not in the scans")
        cands.append((i, j, 'sfs'))


def kind(src, K, U):
    """K = kept layers, U = unobservable layers; an unobservable layer does not count against a pair."""
    if src == 'name':
        if ('T' in K or 'T' in U) and ('B' in K or 'B' in U) and (K & {'T', 'B'}): return 'full twin'
        if 'T' in K or 'B' in K: return 'edited twin'
        if 'C' in K: return 'annotated namesake'
        if K & {'W', 'D', 'L'}: return 'rewired/re-coded namesake'
        return 'namesake (name only)'
    if 'T' in K or 'B' in K: return 'disguised copy (renamed)'
    if K & {'C', 'W', 'D'}: return 'renamed, context only'
    return 'structural guess (no layer agrees)'


rows = []
for i, j, src in cands:
    r = dict(a=fa[i]['name'], b=fb[j]['name'], file_a=Path(fa[i]['file']).stem, file_b=Path(fb[j]['file']).stem,
             loc_a=fa[i]['loc'], loc_b=fb[j]['loc'], source=src)
    K, U = set(), set()
    for L in LAYERS:
        s, st = state(L, i, j)
        r[L] = '' if s is None else round(s, 3); r[L + '_state'] = st
        if st == 'kept': K.add(L)
        if st in ('unobs', 'tie'): U.add(L)  # agrees but cannot single out the partner
    r['kept'] = ''.join(L for L in LAYERS if L in K); r['kind'] = kind(src, K, U)
    rows.append(r)

with open(OUT / 'twin_layers.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

summ = {'cutoffs_p99_random': {L: round(cut[L], 3) for L in LAYERS}, 'n_pairs': Counter(r['source'] for r in rows)}
for src in ('name', 'sfs'):
    R = [r for r in rows if r['source'] == src]
    summ[src] = {
        'layer_kept_of_observable': {L: f"kept {sum(r[L+'_state']=='kept' for r in R)}, tie {sum(r[L+'_state']=='tie' for r in R)}, of {sum(r[L+'_state']!='unobs' for r in R)}"
                                     for L in LAYERS},
        'kinds': Counter(r['kind'] for r in R).most_common()}
# "System files": the operating-system and interface files, by normalised file name (code_lines.file_key), so
# spellings such as PINBALL_GAME__BUTTONS_AND_LIGHTS / PINBALL_GAME_BUTTONS_AND_LIGHTS or KEYRUPT,_UPRUPT /
# KEYRUPT_UPRUPT match. Every listed file must be found in both programs, or the run stops.
SYSTEM_FILES = ['EXECUTIVE', 'WAITLIST', 'INTERPRETER', 'PINBALL_GAME_BUTTONS_AND_LIGHTS', 'PINBALL_NOUN_TABLES',
                'AGC_BLOCK_TWO_SELF_CHECK', 'RESTARTS_ROUTINE', 'FRESH_START_AND_RESTART', 'PHASE_TABLE_MAINTENANCE',
                'ALARM_AND_ABORT', 'INTER_BANK_COMMUNICATION', 'SERVICE_ROUTINES', 'SINGLE_PRECISION_SUBROUTINES',
                'DOWN_TELEMETRY_PROGRAM', 'T4RUPT_PROGRAM', 'KEYRUPT_UPRUPT', 'INTERRUPT_LEAD_INS',
                'DISPLAY_INTERFACE_ROUTINES', 'EXTENDED_VERBS', 'IMU_MODE_SWITCHING_ROUTINES', 'RESTART_TABLES',
                'UPDATE_PROGRAM']
for p in PROGS:
    find_files(SYSTEM_FILES, {Path(f['file']).stem for f in data[p][0]}, f'{p} system files')
SYSTEM = {file_key(f) for f in SYSTEM_FILES}
grp = lambda r: 'system' if file_key(r['file_a']) in SYSTEM else 'mission/guidance'
for g in ('system', 'mission/guidance'):
    R = [r for r in rows if r['source'] == 'name' and grp(r) == g]
    summ['name_' + g] = {'n': len(R), 'layer_kept_of_observable': {L: f"kept {sum(r[L+'_state']=='kept' for r in R)}, tie {sum(r[L+'_state']=='tie' for r in R)}, of {sum(r[L+'_state']!='unobs' for r in R)}" for L in LAYERS},
                         'kinds': Counter(r['kind'] for r in R).most_common()}
json.dump(summ, open(OUT / 'twin_layers_summary.json', 'w'), indent=1, default=dict)
print(json.dumps(summ, indent=1, default=dict))
