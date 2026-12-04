"""Data for the twin viewer: every routine pair from twins/twin_layers.csv with GitGalaxy facts, sfs facts, layer
profile and both routines' source (header comments + body). usage: python3 -I tools/viewer_data.py SYM_DIR OUT_JSON
sfs pairs: sfs_<A>_to_<B>.json from tools/sfs_pairs.py (SFS_ALIGN=1). Its output has no 'sufficient' flag (only the old
local sfs edit behind tools/sfs_match.py wrote one); the viewer gets the flag only when the file has it.
Every twin_layers.csv row must resolve to a routine in the scans, or the run stops."""
import csv, json, re, sqlite3, sys
from collections import defaultdict
from pathlib import Path
SYM = Path(sys.argv[1]); OUT = sys.argv[2]
P = ('Comanche055', 'Luminary099')
USAGE = {0: 'reached', 1: 'orphan (nothing calls it)'}  # detector.py: 0 = Normal, 1 = Orphan / Unused

def load(prog):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{prog}').glob('*master.db'))}?mode=ro", uri=True)
    files = {i: p for i, p in db.execute('select id, file_path from file_data')}
    rows = db.execute('select id, func_name, file_id, start_line, loc, complexity, func_fan_in, func_fan_out, '
                      'func_pagerank, func_archetype, usage_status from function_data').fetchall()
    fn = {r[0]: dict(name=r[1], file=files[r[2]], start=r[3], loc=r[4], complexity=r[5], fan_in=r[6], fan_out=r[7],
                     pagerank=r[8], archetype=r[9], usage=r[10]) for r in rows}
    callees, callers = defaultdict(set), defaultdict(set)
    for s, d, kind in db.execute('select src_func_id, dst_func_id, kind from fcall_data'):
        if s in fn and d in fn and s != d:
            callees[s].add((fn[d]['name'], kind)); callers[d].add((fn[s]['name'], kind))
    src = {p.name: p for p in (SYM / f'src_{prog}').rglob('*.agc')}
    byfile = defaultdict(list)
    for i, f in fn.items(): byfile[f['file']].append(i)
    for fp, ids in byfile.items():
        lines = src[Path(fp).name].read_text(errors='replace').split('\n')
        ids.sort(key=lambda i: fn[i]['start'])
        for k, i in enumerate(ids):
            s = fn[i]['start'] - 1
            e = max(fn[ids[k + 1]]['start'] - 1 if k + 1 < len(ids) else len(lines), s + 1)
            h = s
            while h > 0 and (lines[h - 1].lstrip().startswith('#') or not lines[h - 1].strip()) and s - h < 25: h -= 1
            while h < s and not lines[h].strip(): h += 1
            fn[i]['text'] = '\n'.join(lines[h:e]).rstrip('\n'); fn[i]['first'] = h + 1; fn[i]['label_line'] = s + 1
    key = {(Path(f['file']).stem, f['name']): i for i, f in fn.items()}
    for i, f in fn.items():
        f['callees'] = sorted(n for n, _ in callees[i]); f['callers'] = sorted(n for n, _ in callers[i])
    return fn, key

data = {p: load(p) for p in P}
sfs = {}
for a, b in (P, P[::-1]):
    for m in json.load(open(SYM / f'sfs_{a}_to_{b}.json'))['pairs']:
        k = (m['a'], m['b']) if a == P[0] else (m['b'], m['a'])
        sfs.setdefault(k, {})[f'{a[:8]}->{b[:8]}'] = dict(tier=m['tier'], **({'sufficient': m['sufficient']} if 'sufficient' in m else {}))
routines = {p: {} for p in P}
def rid(p, stem, name):
    i = data[p][1].get((stem, name))
    if i is None: return None
    if i not in routines[p]:
        f = dict(data[p][0][i]); f['file'] = Path(f['file']).name; f['usage'] = USAGE.get(f['usage'], str(f['usage']))
        f['pagerank'] = round(f['pagerank'] or 0, 5); routines[p][i] = f
    return i
pairs = []
LAY = ['T', 'B', 'C', 'L', 'D', 'W', 'P']
for r in csv.DictReader(open(SYM / 'twins' / 'twin_layers.csv')):
    i, j = rid(P[0], r['file_a'], r['a']), rid(P[1], r['file_b'], r['b'])
    if i is None or j is None: raise SystemExit(f"twin_layers.csv row {r['a']} ({r['file_a']}) / {r['b']} ({r['file_b']}) is not in the scans")
    pairs.append(dict(c=i, l=j, source=r['source'], kind=r['kind'],
                      layers={L: [r[L], r[L + '_state']] for L in LAY}, sfs=sfs.get((r['a'], r['b']), {})))
fp = json.load(open(SYM / 'file_pairs.json'))
cut = json.load(open(SYM / 'twins' / 'twin_layers_summary.json'))['cutoffs_p99_random']
json.dump(dict(cutoffs=cut, routines={p: {str(k): v for k, v in routines[p].items()} for p in P}, pairs=pairs, file_pairs=fp),
          open(OUT, 'w'), separators=(',', ':'))
print('pairs', len(pairs), 'routines', {p: len(routines[p]) for p in P}, 'bytes', Path(OUT).stat().st_size)
