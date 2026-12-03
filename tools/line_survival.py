"""How many of each Apollo 11 routine's code lines are still in a later program? Boundary-independent companion to
tools/lineage_layers.py.

A code line = a source line inside a routine's span (GalaxyScope start_line .. start_line+loc), comment removed,
whitespace normalised, blank lines dropped (the same normalisation as tools/apollo12_twins.py).

1. File pass: each Apollo 11 file is matched, in order, against its partner file in the later program
   (difflib.SequenceMatcher, autojunk off). The partner is the later file that holds most of the file's routine
   successors (file names are spelled differently between programs, e.g. P30_P37 / P30-P37); failing that, the file
   of the same name. Matched lines are credited to the Apollo 11 routine they sit in.
   This does not care where the later program draws routine boundaries (e.g. ABORT2 folded into POODOO).
2. Successor pass: for a routine whose file has no same-name file, or that kept less than all its lines, its code is
   also matched against its layer-test successor (lineage_layers *_routines.csv, column b) and the better count kept.
   This catches code moved to another file.

Output: <OUT>/<A>_to_<B>_lines.csv (one row per Apollo 11 routine: lines, kept) and a summary printed as JSON.
usage: python -I line_survival.py SYM_DIR A B OUT_DIR

Robustness knobs (environment; defaults reproduce the published numbers):
  LS_MIN_BLOCK=k     credit only runs of at least k consecutive matching lines (default 1)
  LS_SHUFFLE=seed    chance control: pair each A file with a randomly chosen *wrong* B file and skip the successor pass
  LS_NO_WRITE=1      print the summary only; do not write the per-routine CSV
"""
import os, random
import csv, json, re, sqlite3, sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

SYM, A, B, OUT = Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4])


def norm(line):
    return re.sub(r'\s+', ' ', line.split('#')[0]).strip()


def load(prog):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{prog}').glob('*master.db'))}?mode=ro", uri=True)
    rows = db.execute('select f.func_name, d.file_path, f.start_line, f.loc from function_data f '
                      'join file_data d on d.id = f.file_id').fetchall()
    paths = {p.name: p for p in (SYM / f'src_{prog}').rglob('*.agc')}
    files = {}
    for fp in {r[1] for r in rows}:
        files[Path(fp).name] = paths[Path(fp).name].read_text(errors='replace').splitlines()
    routines = []
    for name, fp, start, loc in rows:
        fname = Path(fp).name
        idx = [k for k in range(start - 1, min(start - 1 + max(loc, 1), len(files[fname]))) if norm(files[fname][k])]
        routines.append(dict(name=name, file=fname, idx=idx))
    return files, routines


fa, ra = load(A)
fb, rb = load(B)
code_b = {r['name']: [norm(fb[r['file']][k]) for k in r['idx']] for r in rb}

succ = {}
for row in csv.DictReader(open(OUT / f'{A}_to_{B}_routines.csv')):
    if row['b']: succ[(row['file_a'], row['a'])] = row['b']
bfile = {r['name']: r['file'] for r in rb}
votes = defaultdict(Counter)
for r in ra:
    b = succ.get((Path(r['file']).stem, r['name']))
    if b in bfile: votes[r['file']][bfile[b]] += len(r['idx'])
partner = {f: (votes[f].most_common(1)[0][0] if votes[f] else (f if f in fb else None)) for f in fa}
MINBLK = int(os.environ.get('LS_MIN_BLOCK', '1'))
SHUF = os.environ.get('LS_SHUFFLE')
if SHUF is not None:
    rng = random.Random(int(SHUF)); names_b = sorted(fb)
    partner = {f: rng.choice([x for x in names_b if x != partner[f]]) for f in fa}

# 1. file pass
owner = {}   # (file, line index) -> routine index in ra
for n, r in enumerate(ra):
    for k in r['idx']: owner.setdefault((r['file'], k), n)
kept = defaultdict(int)
for fname, lines in fa.items():
    pf = partner[fname]
    if pf is None: continue
    ia = [k for k in range(len(lines)) if (fname, k) in owner]
    ib = [k for k in range(len(fb[pf])) if norm(fb[pf][k])]
    sa, sb = [norm(lines[k]) for k in ia], [norm(fb[pf][k]) for k in ib]
    for blk in SequenceMatcher(None, sa, sb, autojunk=False).get_matching_blocks():
        if blk.size < MINBLK: continue
        for t in range(blk.size):
            kept[owner[(fname, ia[blk.a + t])]] += 1

# 2. successor pass
for n, r in enumerate(ra):
    total = len(r['idx'])
    if kept[n] >= total or SHUF is not None: continue
    b = succ.get((Path(r['file']).stem, r['name']))
    if b and b in code_b:
        mine = [norm(fa[r['file']][k]) for k in r['idx']]
        if r['name'] != b:
            pat = re.compile(rf'(?<![A-Z0-9_/]){re.escape(r["name"])}(?![A-Z0-9_/])')
            patb = re.compile(rf'(?<![A-Z0-9_/]){re.escape(b)}(?![A-Z0-9_/])')
            mine = [pat.sub('SELF', x) for x in mine]; other = [patb.sub('SELF', x) for x in code_b[b]]
        else:
            other = code_b[b]
        m = sum(x.size for x in SequenceMatcher(None, mine, other, autojunk=False).get_matching_blocks() if x.size >= MINBLK)
        kept[n] = max(kept[n], m)

out = []
for n, r in enumerate(ra):
    out.append(dict(a=r['name'], file_a=Path(r['file']).stem, lines=len(r['idx']), kept=min(kept[n], len(r['idx']))))
if not os.environ.get('LS_NO_WRITE'):
    with open(OUT / f'{A}_to_{B}_lines.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)

L = sum(x['lines'] for x in out); K = sum(x['kept'] for x in out)
buckets = {'all lines': 0, '90-99%': 0, '50-89%': 0, '1-49%': 0, 'none': 0}
bl = dict.fromkeys(buckets, 0)
for x in out:
    if not x['lines']: continue
    f = x['kept'] / x['lines']
    k = 'all lines' if f == 1 else '90-99%' if f >= .9 else '50-89%' if f >= .5 else '1-49%' if f > 0 else 'none'
    buckets[k] += 1; bl[k] += x['lines']
print(json.dumps(dict(a=A, b=B, code_lines=L, kept=K, share=round(K / L, 4), routines_by_share=buckets,
                      lines_by_share=bl, files_without_partner=sorted(f for f in fa if partner[f] is None), renamed_partners={f: partner[f] for f in fa if partner[f] and partner[f] != f})))
