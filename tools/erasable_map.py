"""Who lives in each erasable (read/write) memory cell of an AGC program? Data for blog 08 and memory/index.html.

1. Resolve ERASABLE_ASSIGNMENTS.agc ourselves (two passes): SETLOC sets the location counter; NAME ERASE [+n] reserves
   n+1 words (1 if no operand); NAME EQUALS/= SYMBOL [+-n] or a number defines an alias. Numbers are octal unless
   they end in D. Addresses are absolute erasable addresses 0-3777 octal (E0-E7, 256 words each); E3-E7 are
   switched banks and print as Ek,14xx-17xx in the listings.
   NAME EQUALS with no operand names the current location. NAME ERASE A - B reserves the absolute range A..B.
   An alias to a plain decimal number (ZPRIME = 22D, or a flag-bit number such as FREEFLAG = 012D) is a constant, and
   so is a small octal one below 61 after the first SETLOC (UNX/2 = 0); constants are left off the map. An octal
   number above that is an address (W EQUALS 2400); plain octal numbers before the first SETLOC name the hardware
   registers (A = 0, ...) - or I/O channels, which share those numbers: a name used only by channel instructions
   (READ, WRITE, RAND, WAND, ROR, WOR, RXOR) is a channel, not memory, and is left off the map too.
   Size of a name: ERASE's count; for an alias, the first size note in its comment such as I(2) or B(1); else 1 word.
2. Check every resolved address against Virtual AGC's published yaYUL listing (optional argument), if given.
3. Usage: every other source file is scanned; a code line that names an erasable symbol uses all of its cells.
   Lines are credited to the file and to the GitGalaxy routine whose span holds them.

usage: python3 -I tools/erasable_map.py SYM_DIR OUT_DIR [listing_dir]
  SYM_DIR has src_<prog>/ and scan_<prog>/ for Luminary099 and Comanche055 (as in later_missions/);
  listing_dir holds <prog>-ERASABLE.html saved from https://www.ibiblio.org/apollo/listings/<prog>/ERASABLE_ASSIGNMENTS.agc.html
writes OUT_DIR/data.js (window.MEM) and OUT_DIR/summary.json
"""
import json, re, sqlite3, sys
from collections import Counter, defaultdict
from pathlib import Path

SYM, OUT = Path(sys.argv[1]), Path(sys.argv[2])
LST = Path(sys.argv[3]) if len(sys.argv) > 3 else None
PROGS = ['Luminary099', 'Comanche055']
OPS = {'ERASE', 'EQUALS', '='}
CHANOPS = {'READ', 'WRITE', 'RAND', 'WAND', 'ROR', 'WOR', 'RXOR'}


def num(t):
    t = t.strip()
    neg = t.startswith('-'); t = t.lstrip('+-')
    v = int(t[:-1], 10) if t.endswith('D') else int(t, 8)
    return -v if neg else v


def isnum(t):
    return bool(re.fullmatch(r'[+-]?(\d+D|[0-7]+)', t.strip()))


def parse_lines(path):
    rows = []
    for n, raw in enumerate(path.read_text(errors='replace').splitlines(), 1):
        code, _, com = raw.partition('#')
        if not code.strip(): continue
        f = code.split()
        label = None if raw[:1] in (' ', '\t') else f[0]
        rest = f[1:] if label else f
        if not rest: continue
        rows.append((n, label, rest[0], rest[1:], com.strip()))
    return rows


def resolve(path):
    rows = parse_lines(path)
    sym, loc, defs = {}, 0, {}
    pending, seen_setloc = [], False
    for n, label, op, args, com in rows:
        if op == 'SETLOC' and args and isnum(args[0]):
            loc = num(args[0]); seen_setloc = True; continue
        if op == 'ERASE':
            size = 1 + (num(args[0]) if args and args[0].startswith('+') else 0) if args else 1
            if args and not args[0].startswith(('+', '-')) and isnum(args[0]):   # ERASE <absolute address> [- <end>]
                at = num(args[0])
                size = num(args[2]) - at + 1 if len(args) >= 3 and args[1] == '-' and isnum(args[2]) else 1
            else:
                at = loc; loc += size
            if label: sym[label] = at; defs[label] = dict(line=n, kind='ERASE', op=op, size=size, expr=' '.join(args), comment=com)
            continue
        if op in ('EQUALS', '=') and label:
            m = re.search(r'\b[A-Z]\((\d+)\)', com)
            defs[label] = dict(line=n, kind='alias', op=op, size=int(m.group(1)) if m else 1, expr=' '.join(args), comment=com)
            if not args:
                sym[label] = loc; defs[label]['kind'] = 'marker'; continue
            if isnum(args[0]) and len(args) == 1 and (args[0].endswith('D') or (seen_setloc and num(args[0]) < 0o61)):
                defs[label]['kind'] = 'constant'; continue
            pending.append((label, args, n))
    # aliases may point forward: iterate to a fixed point
    for _ in range(20):
        changed = False
        for label, args, n in pending:
            if label in sym: continue
            if not args:
                continue
            base, off = args[0], 0
            if len(args) > 1 and isnum(args[1]): off = num(args[1])
            if isnum(base): sym[label] = num(base) + off; changed = True
            elif base in sym: sym[label] = sym[base] + off; changed = True; defs[label]['base'] = base; defs[label]['offset'] = off
        if not changed: break
    return sym, defs


def oracle(prog):
    """symbol -> absolute address from Virtual AGC's yaYUL HTML listing."""
    h = (LST / f'{prog}-ERASABLE.html').read_text(errors='replace')
    h = re.sub(r'<[^>]*>', '', h).replace('&nbsp;', ' ').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    def addr(t):
        m = re.fullmatch(r'E([0-7]),([0-7]{4})', t)
        if m: return int(m.group(1)) * 256 + int(m.group(2), 8) - 0o1400
        if re.fullmatch(r'[0-7]{4,7}', t): return int(t, 8)
        return None
    out = {}
    for line in h.splitlines():
        m = re.match(r'^\d{6},\d{6}:\s*(.*)$', line)
        if not m: continue
        body = m.group(1).split('#')[0].split()
        k = next((i for i, t in enumerate(body) if t in OPS), None)
        if k is None or k == 0: continue
        name, addrs = body[k - 1], [a for a in (addr(t) for t in body[:k - 1]) if a is not None]
        if not addrs: continue
        if body[k] == 'ERASE':
            if len(body) > k + 1 and re.fullmatch(r'[0-7]+', body[k + 1]): continue   # absolute ERASE: column is the counter
            out[name] = addrs[0]
        elif len(addrs) >= 2:          # EQUALS/=: location counter, then the value; no value printed for bare numbers
            out[name] = addrs[-1]
    return out


def routines(prog):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{prog}').glob('*master.db'))}?mode=ro", uri=True)
    spans = defaultdict(list)
    for name, fp, start, loc in db.execute('select f.func_name, d.file_path, f.start_line, f.loc from function_data f join file_data d on d.id = f.file_id'):
        spans[Path(fp).name].append((start, start + max(loc, 1) - 1, name))
    return {k: sorted(v) for k, v in spans.items()}


summary, data = {}, dict(programs=[])
for prog in PROGS:
    src = SYM / f'src_{prog}'
    files = {p.name: p for p in src.rglob('*.agc')}
    sym, defs = resolve(files['ERASABLE_ASSIGNMENTS.agc'])
    er = {k: v for k, v in sym.items() if 0 <= v < 2048 and k in defs and defs[k]['kind'] != 'constant'}
    check = None
    if LST:
        o = oracle(prog)
        both = [k for k in er if k in o]
        bad = [(k, oct(er[k]), oct(o[k])) for k in both if er[k] != o[k]]
        check = dict(compared=len(both), mismatches=len(bad), examples=bad[:10],
                      ours_not_in_listing=len([k for k in er if k not in o]), listing_not_ours=len([k for k in o if k not in er and 0 <= o[k] < 2048 and defs.get(k, {}).get('kind') != 'constant']), listing_not_ours_examples=[k for k in o if k not in er and 0 <= o[k] < 2048 and defs.get(k, {}).get('kind') != 'constant'][:12])
    # cells covered by each name
    cover = {k: list(range(a, min(2048, a + defs[k]['size']))) for k, a in er.items()}
    # usage
    spans = routines(prog)
    uses = defaultdict(lambda: defaultdict(set))   # name -> file -> set(routine)
    memuse = set()                                  # names used at least once as memory (not as a channel)
    tok = re.compile(r'[^\s,]+')
    for fn, p in sorted(files.items()):
        if fn == 'ERASABLE_ASSIGNMENTS.agc': continue
        sp = spans.get(fn, [])
        for n, raw in enumerate(p.read_text(errors='replace').splitlines(), 1):
            code = raw.split('#')[0]
            if not code.strip(): continue
            t = tok.findall(code)
            if raw[:1] not in (' ', '\t'): t = t[1:]          # skip the label being defined
            hit = [x for x in t if x in er]
            if not hit: continue
            for x in hit:
                if not (t and t[0] in CHANOPS): memuse.add(x)
            r = next((nm for a, b, nm in reversed(sp) if a <= n <= b), '')
            for x in hit: uses[x][fn[:-4]].add(r)
    chan = {k for k in er if uses[k] and k not in memuse}
    for k in chan: del er[k]; cover.pop(k, None)
    cells = [dict(names=[], files=set()) for _ in range(2048)]
    for k, cs in cover.items():
        for c in cs:
            cells[c]['names'].append(k)
            cells[c]['files'] |= set(uses[k])
    def tag(k):
        m = re.search(r'\b[BI]\(\d+D?\)\s*(?:(DSP|PRM|TMP|PL|IN|OUT)\b)?', defs[k]['comment'])   # \b: INTERCEPT is not an IN tag
        return (m.group(1) or '') if m else ''

    def tenants(c):
        # names on the cell that some code uses, grouped: two names are one tenant if a source file uses both, or if
        # the authors declared them the same data with '=' (X = Y; the file header: 'LOGICAL EQUIVALENCE, NOT SHARING')
        idx = [k for k in cells[c]['names'] if uses[k]]
        par = {k: k for k in idx}
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        for i, a in enumerate(idx):
            for b in idx[i + 1:]:
                same = (defs[a]['op'] == '=' and defs[a].get('base') == b) or (defs[b]['op'] == '=' and defs[b].get('base') == a)
                if same or set(uses[a]) & set(uses[b]): par[f(a)] = f(b)
        g = defaultdict(list)
        for k in idx: g[f(k)].append(k)
        return sorted(g.values(), key=lambda v: (er[v[0]], v[0]))
    TEN = [tenants(c) for c in range(2048)]
    named = [c for c in cells if c['names']]
    used = [c for c in cells if c['files']]
    nn = [len(c['names']) for c in named]; nf = [len(c['files']) for c in used]
    alias_over = [k for k, d in defs.items() if k in er and d['kind'] == 'alias' and d.get('base') in er
                  and uses[k] and uses[d['base']] and not (set(uses[k]) & set(uses[d['base']]))]
    summary[prog] = dict(
        check=check, channels_dropped=sorted(chan), symbols=len(er), erase_defs=sum(1 for k in er if defs[k]['kind'] == 'ERASE'),
        alias_defs=sum(1 for k in er if defs[k]['kind'] == 'alias'),
        cells_named=len(named), cells_used=len(used),
        names_per_named_cell=round(sum(nn) / len(nn), 2), names_per_cell_hist=dict(sorted(Counter(min(x, 10) for x in nn).items())),
        files_per_used_cell=round(sum(nf) / len(nf), 2), files_per_cell_hist=dict(sorted(Counter(min(x, 10) for x in nf).items())),
        max_names_cell=max(range(2048), key=lambda c: len(cells[c]['names'])), max_files_cell=max(range(2048), key=lambda c: len(cells[c]['files'])),
        disjoint_overlays=len(alias_over), disjoint_overlay_examples=sorted(alias_over)[:30],
        tenants_mean=round(sum(len(t) for t in TEN if t) / sum(1 for t in TEN if t), 2),
        tenants_hist=dict(sorted(Counter(len(t) for t in TEN if t).items())),
        multi_tenant_cells=sum(1 for t in TEN if len(t) > 1),
        tenants_by_bank={f'E{b}': round(sum(len(t) for t in TEN[b * 256:(b + 1) * 256]) / max(1, sum(1 for t in TEN[b * 256:(b + 1) * 256] if t)), 2) for b in range(8)},
        tags=dict(Counter(tag(k) or 'none' for k in er)),
        shares_comments=sum(1 for d in defs.values() if re.search(r'SHARE|OVERLAY|SHARING', d['comment'])),
        by_bank={f'E{b}': dict(named=sum(1 for c in cells[b * 256:(b + 1) * 256] if c['names']), used=sum(1 for c in cells[b * 256:(b + 1) * 256] if c['files']))
                 for b in range(8)})
    # data for the page: names table + cells as name indexes
    names = sorted(er, key=lambda k: (er[k], k))
    ni = {k: i for i, k in enumerate(names)}
    flist = sorted({f for k in names for f in uses[k]})
    fi = {f: i for i, f in enumerate(flist)}
    data['programs'].append(dict(
        id=prog, files=flist,
        names=[[k, er[k], defs[k]['size'], defs[k]['kind'], defs[k]['line'], defs[k]['expr'], defs[k]['comment'],
                {fi[f]: sorted(x for x in rs if x) for f, rs in sorted(uses[k].items())}] for k in names],
        cells=[[ni[k] for k in c['names']] for c in cells],
        tenants=[[[ni[k] for k in g] for g in t] for t in TEN],
        tags=[tag(k) for k in names], ops=[defs[k]['op'] for k in names]))
    print(prog, json.dumps({k: summary[prog][k] for k in ('check', 'symbols', 'cells_named', 'cells_used', 'tenants_mean', 'tenants_hist', 'multi_tenant_cells', 'tenants_by_bank', 'tags')}))

OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'summary.json').write_text(json.dumps(summary, indent=1))
js = '// generated by tools/erasable_map.py; do not edit\nwindow.MEM = ' + json.dumps(data, separators=(',', ':')) + ';\n'
(OUT / 'data.js').write_text(js)
print('data.js bytes', len(js))
