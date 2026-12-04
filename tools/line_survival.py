"""How much of program A's code is still in program B? Line by line, whole program and routine by routine.
Boundary-independent companion to tools/lineage_layers.py.

Code line = definition A (tools/code_lines.py): a source line that is not blank and not only a comment; comment
removed and whitespace collapsed before comparing. Whole program = every .agc file except Virtual AGC's non-program
files (HeaderTemplate, MAIN, CONTRACT_AND_APPROVALS).

Whole program (the headline number: code_lines, kept, share):
1. File pass: every code line of each A file is matched, in order, against every code line of its partner file in B
   (difflib.SequenceMatcher, autojunk off). Partner, in this order: the B file that holds most of the file's routine
   successors (lineage_layers *_routines.csv, column b); the B file of the same name; the B file whose name is the same
   after tools/code_lines.file_key (P30-P37 = P30,P37); the B file holding most of the A file's distinct code lines,
   if it holds at least a quarter of them (files with no routines that were renamed or merged, e.g. STAR_TABLES ->
   CONTROLLED_CONSTANTS, the LM FLAGWORD_ASSIGNMENTS -> CM ERASABLE_ASSIGNMENTS; an unrelated file holds about 10%).
2. Successor pass: a routine that kept less than all its lines is also matched against its layer-test successor and
   the better count kept. This catches code moved to another file. Lines outside every routine (erasable
   assignments, constant pools, tables) get the file pass only.

Inside routines (inside_routines, and the per-routine CSV): the same two passes restricted to the lines inside
GalaxyScope's routine spans (start_line .. start_line+loc), the file pass aligning only those lines. Use it for
routine-level breakdowns (routines with every line, per-file tables); say "code lines inside routines".

Output: <OUT>/<A>_to_<B>_lines.csv (one row per A routine, inside routines: lines, kept) and a summary printed as JSON
(whole program, per file on definition A, inside routines).
usage: python3 -I line_survival.py SYM_DIR A B OUT_DIR      (scan_<p>/ and src_<p>/ in SYM_DIR; reads OUT_DIR/<A>_to_<B>_routines.csv)

Robustness knobs (environment):
  LS_MIN_BLOCK=k     credit only runs of at least k consecutive matching lines (default 1)
  LS_SHUFFLE=seed    chance control: pair each A file with a randomly chosen *wrong* B file and skip the successor pass
  LS_NO_WRITE=1      print the summary only; do not write the per-routine CSV
"""
import os, random, sys
import csv, json, re, sqlite3
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from code_lines import code_text as norm, file_key, program_files  # noqa: E402

SYM, A, B, OUT = Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4])
MINBLK = int(os.environ.get('LS_MIN_BLOCK', '1'))
SHUF = os.environ.get('LS_SHUFFLE')


def load(prog):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{prog}').glob('*master.db'))}?mode=ro", uri=True)
    rows = db.execute('select f.func_name, d.file_path, f.start_line, f.loc from function_data f '
                      'join file_data d on d.id = f.file_id').fetchall()
    files = {p.name: p.read_text(errors='replace').splitlines() for p in program_files(SYM / f'src_{prog}')}
    routines = []
    for name, fp, start, loc in rows:
        fname = Path(fp).name
        if fname not in files: raise SystemExit(f'{prog}: routine {name} in {fname}, not a program file')
        idx = [k for k in range(start - 1, min(start - 1 + max(loc, 1), len(files[fname]))) if norm(files[fname][k])]
        routines.append(dict(name=name, file=fname, idx=idx))
    return files, routines


fa, ra = load(A)
fb, rb = load(B)
code_b = {r['name']: [norm(fb[r['file']][k]) for k in r['idx']] for r in rb}
rfiles_a = {r['file'] for r in ra}; rfiles_b = {r['file'] for r in rb}

succ = {}
for row in csv.DictReader(open(OUT / f'{A}_to_{B}_routines.csv')):
    if row['b']: succ[(row['file_a'], row['a'])] = row['b']
bfile = {r['name']: r['file'] for r in rb}
votes = defaultdict(Counter)
for r in ra:
    b = succ.get((Path(r['file']).stem, r['name']))
    if b in bfile: votes[r['file']][bfile[b]] += len(r['idx'])

# partners. Inside routines: votes, else the same-name file with routines (the published rule).
p_in = {f: (votes[f].most_common(1)[0][0] if votes[f] else (f if f in rfiles_b else None)) for f in rfiles_a}
# Whole program: votes, same name, same file_key, else most of the file's distinct code lines (>= a quarter).
key_b = defaultdict(list)
for f in fb: key_b[file_key(f)].append(f)
code_set_b = {f: {norm(x) for x in fb[f]} - {''} for f in fb}
p_all, p_how = {}, {}
for f in fa:
    if votes[f]: p_all[f], p_how[f] = votes[f].most_common(1)[0][0], 'routine successors'
    elif f in fb: p_all[f], p_how[f] = f, 'same name'
    elif len(key_b[file_key(f)]) == 1: p_all[f], p_how[f] = key_b[file_key(f)][0], 'same name (normalised)'
    else:
        mine = {norm(x) for x in fa[f]} - {''}
        best = max(fb, key=lambda g: (len(mine & code_set_b[g]), g)) if mine else None
        if best and len(mine & code_set_b[best]) >= len(mine) / 4: p_all[f], p_how[f] = best, 'code content'
        else: p_all[f], p_how[f] = None, 'none'
if SHUF is not None:
    rng = random.Random(int(SHUF)); names_b = sorted(fb)
    p_in = {f: rng.choice([x for x in sorted(rfiles_b) if x != p_in[f]]) for f in sorted(rfiles_a)}
    rng = random.Random(int(SHUF))
    p_all = {f: rng.choice([x for x in names_b if x != p_all[f]]) for f in sorted(fa)}

owner = {}   # (file, line index) -> routine index in ra
for n, r in enumerate(ra):
    for k in r['idx']: owner.setdefault((r['file'], k), n)


def file_pass(partner, inside_only):
    """kept lines per routine, plus kept lines outside every routine (whole-program pass only)."""
    kept, out_kept = defaultdict(int), Counter()
    for fname, lines in fa.items():
        pf = partner.get(fname)
        if pf is None: continue
        ia = [k for k in range(len(lines)) if ((fname, k) in owner if inside_only else norm(lines[k]))]
        ib = [k for k in range(len(fb[pf])) if norm(fb[pf][k])]
        sa, sb = [norm(lines[k]) for k in ia], [norm(fb[pf][k]) for k in ib]
        for blk in SequenceMatcher(None, sa, sb, autojunk=False).get_matching_blocks():
            if blk.size < MINBLK: continue
            for t in range(blk.size):
                o = owner.get((fname, ia[blk.a + t]))
                if o is None: out_kept[fname] += 1
                else: kept[o] += 1
    return kept, out_kept


def successor_pass(kept):
    for n, r in enumerate(ra):
        if kept[n] >= len(r['idx']) or SHUF is not None: continue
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
    return kept


# inside routines (per-routine CSV)
kept_in, _ = file_pass(p_in, True)
kept_in = successor_pass(kept_in)
out = [dict(a=r['name'], file_a=Path(r['file']).stem, lines=len(r['idx']), kept=min(kept_in[n], len(r['idx'])))
       for n, r in enumerate(ra)]
if not os.environ.get('LS_NO_WRITE'):
    with open(OUT / f'{A}_to_{B}_lines.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)

# whole program (definition A)
kept_w, out_kept = file_pass(p_all, False)
kept_w = successor_pass(kept_w)
per_file = {f: [sum(1 for x in fa[f] if norm(x)), out_kept[f]] for f in sorted(fa)}
for n, r in enumerate(ra): per_file[r['file']][1] += min(kept_w[n], len(r['idx']))
total = sum(v[0] for v in per_file.values())
in_lines = len(owner); in_kept_w = sum(min(kept_w[n], len(r['idx'])) for n, r in enumerate(ra))
K = in_kept_w + sum(out_kept.values())

Li = sum(x['lines'] for x in out); Ki = sum(x['kept'] for x in out)
buckets = {'all lines': 0, '90-99%': 0, '50-89%': 0, '1-49%': 0, 'none': 0}
bl = dict.fromkeys(buckets, 0)
for x in out:
    if not x['lines']: continue
    f = x['kept'] / x['lines']
    k = 'all lines' if f == 1 else '90-99%' if f >= .9 else '50-89%' if f >= .5 else '1-49%' if f > 0 else 'none'
    buckets[k] += 1; bl[k] += x['lines']
print(json.dumps(dict(
    a=A, b=B, definition='A: lines not blank and not only a comment, every .agc file except HeaderTemplate, MAIN, CONTRACT_AND_APPROVALS',
    code_lines=total, kept=K, share=round(K / total, 4),
    whole_program_split=dict(inside_routines=dict(lines=in_lines, kept=in_kept_w), outside_routines=dict(lines=total - in_lines, kept=sum(out_kept.values()))),
    per_file={f: dict(lines=v[0], kept=v[1]) for f, v in per_file.items()},
    files=len(fa), files_without_partner=sorted(f for f in fa if p_all[f] is None),
    partner_not_same_name={f: [p_all[f], p_how[f]] for f in sorted(fa) if p_all[f] and p_all[f] != f},
    inside_routines=dict(code_lines=Li, kept=Ki, share=round(Ki / Li, 4), routines_by_share=buckets, lines_by_share=bl,
                         files_without_partner=sorted(f for f in rfiles_a if p_in[f] is None),
                         renamed_partners={f: p_in[f] for f in sorted(rfiles_a) if p_in[f] and p_in[f] != f}))))
