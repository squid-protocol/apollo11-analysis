"""Apollo 11 -> a later mission's program: how much of the Apollo 11 code base survives, routine by routine?

Exploratory (not registered). The layer test is twins/twin_layers.py (doom-dna E22 layers, adapted to AGC), run with
an Apollo 11 program as A and one of its descendants as B instead of the CM/LM pair. Unchanged from twin_layers.py:
  layers    T code text (own-name-masked 4-token shingles, Jaccard, kept at >= 0.6), B body shape (sfs 'structure'),
            C comments, L literals, D data symbols, W wiring, P placement (definitions in twin_layers.py)
  kept      a layer is kept when it beats the 99th percentile of 20,000 random cross-program pairs AND every same-file
            decoy in B; a decoy that ties = 'tie'; nothing to compare = 'unobs'
  candidates  routine names unique in both programs (N), plus sfs name-blind pairs whose names differ
Added for lineage:
  same_code   the routine's instruction text (comments and blank lines removed, whitespace normalised) is identical
              in B (as tools/apollo12_twins.py); for renamed candidates the own name is masked first
  verdict     one per Apollo 11 routine (rows with source 'name' take precedence over 'sfs'):
                unchanged      same_code
                edited         code text (T) or body shape (B) kept, code not identical
                recoded        same name, neither T nor B kept (the routine is there in name, the code is different)
                renamed copy   sfs pair under another name, T or B kept
                weak match     sfs pair under another name, no T or B
                gone           no candidate at all
  Each Apollo 11 routine is counted once; shares are given by routine count and by lines (GalaxyScope loc).

Caveat for reconstructed programs (Comanche067, Comanche072, Luminary178, Skylark048): their labels, comments and
layout were carried over from the program they were rebuilt from, so N, C and P are inherited by construction there.
The code (T, B, same_code) reproduces the flown binary (bank checksums match), so it is a fair measure.

usage: python -I lineage_layers.py SYM_DIR A B SFS_JSON OUT_DIR     (needs SFS_SRC, numpy; scan_<p>/ and src_<p>/ in SYM_DIR)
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

sys.path.insert(0, str(Path(__file__).resolve().parent))
from code_lines import file_key  # noqa: E402

SYM, A, B, SFS_JSON, OUT = Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4]), Path(sys.argv[5])
OUT.mkdir(parents=True, exist_ok=True)
PROGS = (A, B)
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
            # exact-code body, as tools/apollo12_twins.py: [start, start+loc), comments/blank removed
            body = lines[s:s + max(fn[k]['loc'], 1)]
            fn[k]['code'] = [x for x in (re.sub(r'\s+', ' ', l.split('#')[0]).strip() for l in body) if x]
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

df = Counter(); n_docs = 0
for p in PROGS:
    for x in feat[p]: df.update(set(x['words'])); n_docs += 1
for p in PROGS:
    for x in feat[p]:
        tf = Counter(x['words'])
        v = {w: (1 + math.log(c)) * math.log((1 + n_docs) / (1 + df[w])) for w, c in tf.items()}
        n = math.sqrt(sum(a * a for a in v.values()))
        x['tfidf'] = {w: a / n for w, a in v.items()} if n else {}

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

fa, fb = data[A][0], data[B][0]
name_a = defaultdict(list); name_b = defaultdict(list)
for k, f in enumerate(fa): name_a[f['name']].append(k)
for k, f in enumerate(fb): name_b[f['name']].append(k)
anchor_ab = {name_a[n][0]: name_b[n][0] for n in name_a if n in name_b and len(name_a[n]) == 1 and len(name_b[n]) == 1}


def jac(x, y):
    return len(x & y) / len(x | y) if (x or y) else None


def score(layer, i, j):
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
        tot = cons = 0
        for srcs_a, srcs_b in ((ca, cb), (ra, rb)):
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
cut['T'] = max(cut['T'], 0.6 - 1e-9)
filemates_b = defaultdict(list)
for k, f in enumerate(fb): filemates_b[f['file']].append(k)


def state(L, i, j):
    s = score(L, i, j)
    if s is None: return None, 'unobs'
    if s <= cut[L]: return s, 'changed'
    tie = L == 'B' and s >= 0.999 and min(fa[i]['loc'], fb[j]['loc']) < 12
    for d in filemates_b[fb[j]['file']]:
        if d != j:
            sd = score(L, i, d)
            if sd is not None and sd > s + 1e-9: return s, 'changed'
            if sd is not None and abs(sd - s) <= 1e-9: tie = True
    return s, ('tie' if tie else 'kept')


def same_code(i, j):
    ca, cb = fa[i]['code'], fb[j]['code']
    if fa[i]['name'] != fb[j]['name']:   # renamed: mask the own name on both sides
        ca = [re.sub(rf'(?<![A-Z0-9_/]){re.escape(fa[i]["name"])}(?![A-Z0-9_/])', 'SELF', x) for x in ca]
        cb = [re.sub(rf'(?<![A-Z0-9_/]){re.escape(fb[j]["name"])}(?![A-Z0-9_/])', 'SELF', x) for x in cb]
    return bool(ca) and ca == cb


cands = [(i, j, 'name') for i, j in anchor_ab.items()]
sfs = json.load(open(SFS_JSON))['pairs']
ia = {(Path(f['file']).name, f['name']): k for k, f in enumerate(fa)}
ib = {(Path(f['file']).name, f['name']): k for k, f in enumerate(fb)}
sfs_map = {}
for p in sfs:
    i, j = ia.get((Path(p['fa']).name, p['a'])), ib.get((Path(p['fb']).name, p['b']))
    if i is None or j is None: raise SystemExit(f"sfs pair {p['a']} ({p['fa']}) -> {p['b']} ({p['fb']}) is not in the scans")
    sfs_map[i] = j
    if p['a'] != p['b']: cands.append((i, j, 'sfs'))

rows = []
for i, j, src in cands:
    r = dict(a=fa[i]['name'], b=fb[j]['name'], file_a=Path(fa[i]['file']).stem, file_b=Path(fb[j]['file']).stem,
             loc_a=fa[i]['loc'], loc_b=fb[j]['loc'], source=src, sfs_agrees=sfs_map.get(i) == j, same_code=same_code(i, j))
    K, U = set(), set()
    for L in LAYERS:
        s, st = state(L, i, j)
        r[L] = '' if s is None else round(s, 3); r[L + '_state'] = st
        if st == 'kept': K.add(L)
        if st in ('unobs', 'tie'): U.add(L)
    r['kept'] = ''.join(L for L in LAYERS if L in K)
    tb = bool(K & {'T', 'B'})
    if r['same_code']: v = 'unchanged' if src == 'name' else 'renamed copy'
    elif src == 'name': v = 'edited' if tb else 'recoded'
    else: v = 'renamed copy' if tb else 'weak match'
    r['verdict'] = v
    rows.append(r)

# one verdict per Apollo 11 routine: name rows first, then the sfs row
best = {}
for r in sorted(rows, key=lambda r: r['source'] != 'name'):
    best.setdefault((r['file_a'], r['a']), r)
routines = []
for k, f in enumerate(fa):
    key = (Path(f['file']).stem, f['name'])
    r = best.get(key)
    routines.append(dict(a=f['name'], file_a=key[0], loc_a=f['loc'], verdict=r['verdict'] if r else 'gone',
                         b=r['b'] if r else '', kept=r['kept'] if r else '', dup_name=len(name_a[f['name']]) > 1))

with open(OUT / f'{A}_to_{B}_pairs.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(OUT / f'{A}_to_{B}_routines.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(routines[0])); w.writeheader(); w.writerows(routines)

VERDICTS = ['unchanged', 'edited', 'recoded', 'renamed copy', 'weak match', 'gone']
tot_n, tot_loc = len(routines), sum(r['loc_a'] for r in routines)
summ = dict(a=A, b=B, routines_a=len(fa), routines_b=len(fb), loc_a=tot_loc,
            names_shared=len(set(name_a) & set(name_b)), unique_name_anchors=len(anchor_ab), sfs_pairs=len(sfs),
            cutoffs_p99_random={L: round(cut[L], 3) for L in LAYERS},
            verdicts={v: dict(n=sum(r['verdict'] == v for r in routines),
                              loc=sum(r['loc_a'] for r in routines if r['verdict'] == v)) for v in VERDICTS},
            layer_kept_of_observable={L: dict(kept=sum(r[L + '_state'] == 'kept' for r in rows if r['source'] == 'name'),
                                              tie=sum(r[L + '_state'] == 'tie' for r in rows if r['source'] == 'name'),
                                              observable=sum(r[L + '_state'] != 'unobs' for r in rows if r['source'] == 'name'))
                                      for L in LAYERS},
            new_in_b=dict(n=sum(1 for k in range(len(fb)) if k not in set(anchor_ab.values()) | set(sfs_map.values())),
                          loc=sum(fb[k]['loc'] for k in range(len(fb)) if k not in set(anchor_ab.values()) | set(sfs_map.values()))))
for v in VERDICTS:
    summ['verdicts'][v]['share_n'] = round(summ['verdicts'][v]['n'] / tot_n, 4)
    summ['verdicts'][v]['share_loc'] = round(summ['verdicts'][v]['loc'] / tot_loc, 4)
json.dump(summ, open(OUT / f'{A}_to_{B}_summary.json', 'w'), indent=1)
print(json.dumps({k: summ[k] for k in ('a', 'b', 'routines_a', 'routines_b', 'verdicts', 'new_in_b')}))
