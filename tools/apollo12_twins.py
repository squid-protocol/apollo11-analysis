#!/usr/bin/env python3
"""Do the Apollo 11 twins (Comanche055 <-> Luminary099, twins/twin_layers.csv) survive into Apollo 12
(Comanche067 <-> Luminary116)? Writes apollo12/twins_in_apollo12.json and prints the tables in apollo12/FINDING.md.

Inputs (see apollo12/FINDING.md "Rebuild"):
  scan_<prog>/ for the four programs; src_Comanche055/, src_Luminary099/ in this folder;
  the Apollo 12 source at <apollo12 src dir>/src_Comanche067/, src_Luminary116/;
  sfs pairs apollo12/sfs_<A>_to_<B>.json from tools/sfs_pairs.py for
  Comanche055->Luminary099, Comanche067->Luminary116, Luminary099->Luminary116, Comanche055->Comanche067.

Usage: python3 -I tools/apollo12_twins.py <repo dir> <apollo12 src dir>
"""
import collections, csv, json, pathlib, re, sqlite3, sys

D = pathlib.Path(sys.argv[1]).resolve()
A12 = pathlib.Path(sys.argv[2]).resolve()
SRC = {'Comanche055': D / 'src_Comanche055', 'Luminary099': D / 'src_Luminary099',
       'Comanche067': A12 / 'src_Comanche067', 'Luminary116': A12 / 'src_Luminary116'}
KINDS = ['full twin', 'edited twin', 'annotated namesake', 'rewired/re-coded namesake', 'namesake (name only)',
         'disguised copy (renamed)', 'renamed, context only', 'structural guess (no layer agrees)']


def routines(prog):
    db = next((D / f'scan_{prog}').glob('*_galaxy_master.db'))
    c = sqlite3.connect(f'file:{db}?mode=ro', uri=True)
    out = {}
    for name, loc, start, path in c.execute(
            'select f.func_name, f.loc, f.start_line, d.file_path from function_data f join file_data d on d.id = f.file_id'):
        out.setdefault(name, (path, start, loc))
    return out


R = {p: routines(p) for p in SRC}


def body(prog, name):
    """The routine's instruction text, comments and blank lines removed, whitespace normalised."""
    if name not in R[prog]:
        return None
    path, start, loc = R[prog][name]
    f = SRC[prog] / path
    lines = f.read_text(errors='replace').splitlines()[start - 1:start - 1 + max(loc, 1)]
    return [x for x in (re.sub(r'\s+', ' ', l.split('#')[0]).strip() for l in lines) if x]


def sfs(a, b):
    return json.load(open(D / 'apollo12' / f'sfs_{a}_to_{b}.json'))['pairs']


P11 = {(p['a'], p['b']) for p in sfs('Comanche055', 'Luminary099')}
P12 = {(p['a'], p['b']) for p in sfs('Comanche067', 'Luminary116')}
linC = {p['a']: p['b'] for p in sfs('Comanche055', 'Comanche067')}
linL = {p['a']: p['b'] for p in sfs('Luminary099', 'Luminary116')}

rows = []
for r in csv.DictReader(open(D / 'twins' / 'twin_layers.csv')):
    a, b = r['a'], r['b']
    a12, b12 = linC.get(a), linL.get(b)        # sfs lineage (name-blind) into Apollo 12
    x = {k: r[k] for k in ('a', 'b', 'kind', 'source', 'file_a', 'file_b')}
    x.update(a12=a12, b12=b12, name_in_c67=a in R['Comanche067'], name_in_l116=b in R['Luminary116'],
             sfs_pair_a11=(a, b) in P11, sfs_pair_a12=bool(a12 and b12 and (a12, b12) in P12))
    cA, cB, lA, lB = (body('Comanche055', a), body('Comanche067', a), body('Luminary099', b), body('Luminary116', b))
    x['cm_code'] = 'gone' if cB is None else ('same' if cA == cB else 'changed')
    x['lm_code'] = 'gone' if lB is None else ('same' if lA == lB else 'changed')
    x['identical_a11'] = cA is not None and cA == lA
    x['identical_a12'] = cB is not None and lB is not None and cB == lB
    rows.append(x)
json.dump(rows, open(D / 'apollo12' / 'twins_in_apollo12.json', 'w'), indent=0)

print('## Programs')
for p in SRC:
    print(f'{p}: {len(R[p])} routines')
print(f"shared CM/LM names: Apollo 11 {len(R['Comanche055'].keys() & R['Luminary099'].keys())}, "
      f"Apollo 12 {len(R['Comanche067'].keys() & R['Luminary116'].keys())}")
print(f"names kept: Comanche055->067 {len(R['Comanche055'].keys() & R['Comanche067'].keys())}, "
      f"Luminary099->116 {len(R['Luminary099'].keys() & R['Luminary116'].keys())}")

print('\n## Twins by Apollo 11 kind')
print('| Apollo 11 kind | pairs | names in both Apollo 12 programs | sfs pair in Apollo 11 | sfs pair in Apollo 12 | in both | code unchanged in both programs |')
print('|---|---|---|---|---|---|---|')
tot = collections.Counter()
for k in KINDS:
    g = [x for x in rows if x['kind'] == k]
    c = collections.Counter(n=len(g), names=sum(x['name_in_c67'] and x['name_in_l116'] for x in g),
                            s11=sum(x['sfs_pair_a11'] for x in g), s12=sum(x['sfs_pair_a12'] for x in g),
                            both=sum(x['sfs_pair_a11'] and x['sfs_pair_a12'] for x in g),
                            same=sum(x['cm_code'] == 'same' and x['lm_code'] == 'same' for x in g))
    tot.update(c)
    print(f"| {k} | {c['n']} | {c['names']} | {c['s11']} | {c['s12']} | {c['both']} | {c['same']} |")
print(f"| **all** | {tot['n']} | {tot['names']} | {tot['s11']} | {tot['s12']} | {tot['both']} | {tot['same']} |")

nm = [x for x in rows if x['source'] == 'name']
print('\n## Shared-name pairs (967)')
print('word-for-word identical CM/LM (instruction text):', sum(x['identical_a11'] for x in nm), 'in Apollo 11,',
      sum(x['identical_a12'] for x in nm), 'in Apollo 12')
lost = [x for x in nm if x['sfs_pair_a11'] and not x['sfs_pair_a12']]
print(f"sfs pair in Apollo 11 but not Apollo 12: {len(lost)};",
      dict(collections.Counter((x['cm_code'], x['lm_code']) for x in lost)))
for x in lost:
    print(f"  {x['a']:10s} {x['kind']:28s} {x['file_a']:38s} CM {x['cm_code']:8s} LM {x['lm_code']}")
new = [x for x in nm if x['sfs_pair_a12'] and not x['sfs_pair_a11']]
print(f'sfs pair in Apollo 12 only: {len(new)}:', ', '.join(f"{x['a']} ({x['kind']})" for x in new))
missing = [x for x in nm if not (x['name_in_c67'] and x['name_in_l116'])]
print(f'names missing from an Apollo 12 program: {len(missing)}')
for x in missing:
    print(f"  {x['a']:10s} {x['file_a']:38s} in Comanche067: {x['name_in_c67']}  in Luminary116: {x['name_in_l116']}")
both = [x for x in rows if x['kind'] == 'full twin' and x['cm_code'] == 'changed' and x['lm_code'] == 'changed']
print(f'\nfull twins whose code changed in both programs: {len(both)}')
for x in both:
    print(f"  {x['a']:10s} {x['file_a']:38s} identical A11: {x['identical_a11']}  identical A12: {x['identical_a12']}")
