"""Data for the routine-lineage finder (lineage/index.html) and the 'moon trips' counts in blog 07.

Reads the GalaxyScope scans + Virtual AGC sources of 15 AGC programs (Apollo 8 to Skylab) from SYM_DIR
(scan_<prog>/ and src_<prog>/, as in later_missions/ and earlier_missions/), writes:
  lineage/data.js      window.LIN = {programs, lines (shared string table), routines per program}
  lineage/flights.csv  every Apollo 11 routine: on how many flights / Moon trips its code flew (every line present)
  lineage/flights.json summary used in the post (code_lines = code lines inside the routine, definition A's rule applied
                       inside the routine's span; definition_A_code_lines = whole-program totals; routines are counted
                       per program, so a CM/LM twin pair counts twice in the overall histogram)
Matching (identical in lineage/index.html): a routine's code = its source lines with comments removed, whitespace
collapsed, blanks dropped. In another program the candidates are the routine of the same name plus the 3 routines
sharing the most of its code lines (lines used by more than 30 routines there are ignored for this vote). Each
candidate scores LCS(code) / len(code): the share of the routine's code lines present, in order. Best score wins;
ties go to the same name, then the earlier routine.
usage: python3 -I tools/lineage_data.py SYM_DIR REPO_DIR
"""
import csv, json, re, sqlite3, sys
from collections import Counter, defaultdict
from pathlib import Path

SYM, REPO = Path(sys.argv[1]), Path(sys.argv[2])
VAGC = 'b2608ca'
# (id, craft, flights [(mission, reached the Moon?)], source note, Rankin release date)
PROGS = [
    ('Colossus237', 'CM', [('Apollo 8', True)], 'original listing', '8/68'),
    ('Colossus249', 'CM', [('Apollo 9', False)], 'original listing', '10/68'),
    ('Comanche045', 'CM', [('Apollo 10', True)], 'reconstruction (checksums match)', '4/69'),
    ('Comanche055', 'CM', [('Apollo 11', True)], 'original listing', '4/69'),
    ('Comanche067', 'CM', [('Apollo 12', True)], 'reconstruction (checksums match)', '7/69'),
    ('Comanche072', 'CM', [('Apollo 13', True)], 'reconstruction (checksums match)', '12/69'),
    ('Artemis072', 'CM', [('Apollo 15', True), ('Apollo 16', True), ('Apollo 17', True)], 'original listing', ''),
    ('Skylark048', 'CM', [('Skylab 2', False), ('Skylab 3', False), ('Skylab 4', False), ('Apollo-Soyuz', False)], 'disassembled from flown ropes', ''),
    ('Sundance306ish', 'LM', [('Apollo 9', False)], 'reconstruction attempt (not checksum-confirmed)', '10/68'),
    ('Luminary069', 'LM', [('Apollo 10', True)], 'original listing', '3/69'),
    ('Luminary099', 'LM', [('Apollo 11', True)], 'original listing', '6/69'),
    ('Luminary116', 'LM', [('Apollo 12', True)], 'original listing', '8/69'),
    ('Luminary131', 'LM', [('Apollo 13', True)], 'original listing', '2/70'),
    ('Luminary178', 'LM', [('Apollo 14', True)], 'reconstruction (checksums match)', '9/70'),
    ('Luminary210', 'LM', [('Apollo 15', True), ('Apollo 16', True), ('Apollo 17', True)], 'original listing', ''),
]
LANDED = {'Apollo 11', 'Apollo 12', 'Apollo 14', 'Apollo 15', 'Apollo 16', 'Apollo 17'}


sys.path.insert(0, str(Path(__file__).resolve().parent))
from code_lines import code_text as norm, program_code_lines  # noqa: E402  (definition A, tools/code_lines.py)


strings, sid = [], {}
def intern(s):
    if s not in sid: sid[s] = len(strings); strings.append(s)
    return sid[s]


progs = []
for pid, craft, flights, src, date in PROGS:
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{pid}').glob('*master.db'))}?mode=ro", uri=True)
    rows = db.execute('select f.func_name, d.file_path, f.start_line, f.loc from function_data f join file_data d on d.id = f.file_id '
                      'order by d.file_path, f.start_line').fetchall()
    paths = {p.name: p for p in (SYM / f'src_{pid}').rglob('*.agc')}
    text = {}
    files, fidx, R = [], {}, []
    for name, fp, start, loc in rows:
        fn = Path(fp).name
        if fn not in text: text[fn] = paths[fn].read_text(errors='replace').splitlines()
        if fn not in fidx: fidx[fn] = len(files); files.append(fn[:-4])
        span = text[fn][start - 1: start - 1 + max(loc, 1)]
        ids = [intern(l.rstrip()) for l in span]
        R.append([name, fidx[fn], start, ids])
    progs.append(dict(id=pid, craft=craft, flights=flights, source=src, date=date, files=files, routines=R))

# ---- matching (mirrors lineage/index.html) ----
codecache = {}
def code_of(p, i):
    k = (p, i)
    if k not in codecache:
        codecache[k] = [c for c in (norm(strings[x]) for x in progs[p]['routines'][i][3]) if c]
    return codecache[k]

inv = {}
def index_of(q):
    if q not in inv:
        d, byname = defaultdict(list), {}
        for i, r in enumerate(progs[q]['routines']):
            for c in set(code_of(q, i)): d[c].append(i)
            byname.setdefault(r[0], i)
        inv[q] = (d, byname)
    return inv[q]

def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b):
            cur.append(prev[j] + 1 if x == y else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]

def best_match(p, i, q):
    code = code_of(p, i)
    if not code: return None
    d, byname = index_of(q)
    votes = Counter()
    for c in set(code):
        lst = d.get(c, [])
        if len(lst) <= 30:
            for j in lst: votes[j] += 1
    cands = [j for j, _ in sorted(votes.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]
    name = progs[p]['routines'][i][0]
    same = byname.get(name)
    if same is not None and same not in cands: cands.append(same)
    best = None
    for j in cands:
        s = lcs(code, code_of(q, j)) / len(code)
        key = (s, progs[q]['routines'][j][0] == name, -j)
        if best is None or key > best[0]: best = (key, j, s)
    return (best[1], best[2]) if best else None

# ---- Apollo 11 routines: flights and Moon trips with every code line present ----
out = []
for pid in ('Comanche055', 'Luminary099'):
    p = [x['id'] for x in progs].index(pid)
    for i, r in enumerate(progs[p]['routines']):
        code = code_of(p, i)
        if not code: continue
        flights = moon = landed = 0; where = []
        for q, prog in enumerate(progs):
            m = (i, 1.0) if q == p else best_match(p, i, q)
            if m and m[1] == 1.0:
                for mission, lunar in prog['flights']:
                    flights += 1; moon += lunar; landed += prog['craft'] == 'LM' and mission in LANDED
                where.append(prog['id'])
        out.append(dict(program=pid, routine=r[0], file=progs[p]['files'][r[1]], code_lines=len(code),
                        flights=flights, moon_trips=moon, lm_landings=landed, programs=' '.join(where)))
with open(REPO / 'lineage/flights.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
maxmoon = sum(l for pr in progs for _, l in pr['flights'])
summ = dict(max_moon_trips_measurable=maxmoon, routines=len(out),
            moon_trips_hist={k: v for k, v in sorted(Counter(o['moon_trips'] for o in out).items())},
            code_lines_by_moon_trips={k: v for k, v in sorted(Counter() .items())})
cl = Counter()
for o in out: cl[o['moon_trips']] += o['code_lines']
summ['code_lines_by_moon_trips'] = dict(sorted(cl.items()))
summ['top'] = sorted(out, key=lambda o: (-o['moon_trips'], -o['code_lines']))[:40]
# per program: routines are counted in their own program (a CM/LM twin is two rows, one per program)
summ['all_moon_trips_by_program'] = {pid: dict(routines=sum(o['program'] == pid and o['moon_trips'] == maxmoon for o in out),
                                               code_lines=sum(o['code_lines'] for o in out if o['program'] == pid and o['moon_trips'] == maxmoon))
                                     for pid in ('Comanche055', 'Luminary099')}
summ['lm_routines_all_6_landings'] = dict(routines=sum(o['program'] == 'Luminary099' and o['lm_landings'] == 6 for o in out),
                                          of=sum(o['program'] == 'Luminary099' for o in out),
                                          code_lines=sum(o['code_lines'] for o in out if o['program'] == 'Luminary099' and o['lm_landings'] == 6))
# denominators: whole-program code lines on definition A (tools/code_lines.py), and how many of them are inside routines
summ['definition_A_code_lines'] = {pid: sum(program_code_lines(SYM / f'src_{pid}').values()) for pid in ('Comanche055', 'Luminary099')}
summ['code_lines_inside_routines'] = {pid: sum(o['code_lines'] for o in out if o['program'] == pid) for pid in ('Comanche055', 'Luminary099')}
(REPO / 'lineage/flights.json').write_text(json.dumps(summ, indent=1))

# ---- data.js ----
data = dict(vagc=VAGC, lines=strings,
            programs=[dict(id=pr['id'], craft=pr['craft'], flights=pr['flights'], source=pr['source'], date=pr['date'],
                           files=pr['files'], routines=pr['routines']) for pr in progs])
js = '// generated by tools/lineage_data.py; do not edit\nwindow.LIN = ' + json.dumps(data, separators=(',', ':')) + ';\n'
(REPO / 'lineage/data.js').write_text(js)
print(json.dumps(dict(strings=len(strings), routines=sum(len(p['routines']) for p in progs), data_js_bytes=len(js),
                      max_moon_trips=maxmoon, hist=summ['moon_trips_hist']), indent=1))
