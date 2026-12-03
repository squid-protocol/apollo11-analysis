"""How much of Apollo 11's program memory is interpretive code? Data for blog 09 and interpreter/index.html.

Each source line is classified by its operator:
  native       an AGC machine instruction (TC, CA, EXTEND, ...)
  interpretive an interpreter opcode (VLOAD, VXV, STODL, ...), or an operand word that follows one
               (address lines such as RRECT or 14D, which only appear in interpretive code)
  data         a constant or address constant (DEC, 2DEC, OCT, CADR, 2CADR, ...)
The words each line occupies come from Virtual AGC's assembled (yaYUL) listings, one page per source file, saved from
https://www.ibiblio.org/apollo/listings/<prog>/<file>.agc.html. Lines that assemble to no word (SETLOC, EQUALS,
comments) are not counted.

Check: each interpretive opcode word is decoded (complement the 15-bit word; bits 1-7 and 8-14 each hold an opcode
plus one) and compared with the opcode names written on the source line. Opcode numbers are facts taken from the
Block II table in Virtual AGC's yaYUL (Pass.c), saved as name/octal/operand-count lines in OPS_FILE.

usage: python3 -I tools/interpreter_census.py SYM_DIR LISTING_DIR OPS_FILE OUT_DIR   (OPS_FILE: interpreter/opcodes.txt)
  SYM_DIR has src_<prog>/ and scan_<prog>/ (GitGalaxy) for Luminary099 and Comanche055
writes OUT_DIR/data.js (window.INT: opcode table), OUT_DIR/data-<prog>.js (window.INTP[prog]) and OUT_DIR/summary.json
"""
import json, re, sqlite3, sys
from difflib import SequenceMatcher
from collections import Counter, defaultdict
from pathlib import Path

SYM, LST, OPS, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
PROGS = ['Luminary099', 'Comanche055']

NATIVE = set('''AD ADS AUG BZF BZMF CA CAE CAF CCS COM CS DAS DCA DCOM DCS DDOUBL DIM DOUBLE DTCB DTCF DV DXCH EDRUPT
EXTEND INCR INDEX INHINT LXCH MASK MP MSU NDX NOOP OVSK QXCH RAND READ RELINT RESUME RETURN ROR RXOR SQUARE SU TC TCAA
TCF TS WAND WOR WRITE XCH XLQ XXALQ ZL ZQ MSK TCR CAR'''.split())
DATA = set('''DEC 2DEC DEC* 2DEC* OCT 2OCT CADR 2CADR FCADR GENADR ADRES ECADR BBCON 2BCADR 2FCADR REMADR DNCHAN DNPTR
1DNADR 2DNADR 3DNADR 4DNADR 5DNADR 6DNADR -1DNADR -2DNADR -3DNADR -4DNADR -5DNADR -6DNADR -GENADR -CCS MM VN BNKSUM
OCTAL NV P CHECK= =ECADR =MINUS -2CADR'''.split())
OPC, NOPS = {}, {}
for line in OPS.read_text().split('\n'):
    if line.strip():
        n, code, k = line.split(); OPC[n] = int(code, 8); NOPS[n] = int(k)
STORES = {'STORE', 'STODL', 'STOVL', 'STCALL'}          # one word: store opcode bits + a 10/11-bit address
INTERP = set(OPC) | STORES


def norm(line):
    return ' '.join(line.split('#')[0].split())


def listing(prog, fname, src):
    """our source line number -> assembled words. The listing's own source text is matched to our copy line by line
    (difflib on comment-free code), because the two transcriptions differ in places (e.g. TIME_OF_FREE_FALL.agc is
    a few lines apart). Returns (map, words in the listing, words matched)."""
    p = LST / prog / f'{fname}.html'
    if not p.exists(): return {}, 0, 0
    lines = []
    for raw in re.sub(r'<[^>]*>', '', p.read_text(errors='replace')).replace('&nbsp;', ' ').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').splitlines():
        m = re.match(r'^\d{6},\d{6}: ?(.*)$', raw)
        if not m: continue
        body = m.group(1)
        w = re.match(r'^\s*((?:\d\d,)?[0-7]{4})\s+((?:[0-7]{5} ?)+)(?=\s)', body)
        if w:
            words, text = [int(x, 8) for x in w.group(2).split()], body[w.end():]
        else:   # no words: drop any address / value columns in front of the source text
            words, text = [], re.sub(r'^\s*(?:(?:E\d,|\d\d,)?[0-7]{4,7}\s+)*', '', body)
        lines.append((norm(text), words))
    sa = [norm(x) for x in src]
    sb = [t for t, _ in lines]
    out = {}
    for blk in SequenceMatcher(None, sa, sb, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            if lines[blk.b + k][1]: out[blk.a + k + 1] = lines[blk.b + k][1]
    return out, sum(len(w) for _, w in lines), sum(len(w) for w in out.values())


def spans(prog):
    db = sqlite3.connect(f"file:{next((SYM / f'scan_{prog}').glob('*master.db'))}?mode=ro", uri=True)
    s = defaultdict(list)
    for name, fp, start, loc in db.execute('select f.func_name, d.file_path, f.start_line, f.loc from function_data f join file_data d on d.id = f.file_id'):
        s[Path(fp).name].append((start, start + max(loc, 1) - 1, name))
    return {k: sorted(v) for k, v in s.items()}


summary, data = {}, dict(programs=[], ops={n: [OPC[n], NOPS[n]] for n in OPC})
for prog in PROGS:
    files = sorted((SYM / f'src_{prog}').rglob('*.agc'), key=lambda p: p.name)
    sp = spans(prog)
    W = Counter(); per_file = {}; per_routine = defaultdict(Counter); opfreq = Counter()
    dec = dict(words=0, match=0, bad=[]); unknown = Counter(); out_files = []; align = [0, 0, []]
    for p in files:
        src = p.read_text(errors='replace').splitlines()
        words, lw, mw = listing(prog, p.name, src)
        align[0] += lw; align[1] += mw
        if lw != mw: align[2].append((p.name, lw - mw))
        if not words: continue
        rs = sp.get(p.name, [])
        kind_prev, rows, fc = None, [], Counter()
        pending = 0
        for n, raw in enumerate(src, 1):
            code = raw.split('#')[0]
            w = words.get(n, [])
            t = code.split()
            if t and raw[:1] not in (' ', '\t'): t = t[1:]          # drop the label
            op = t[0] if t else None
            operand_line = False
            if w and pending > 0 and op not in INTERP:
                kind = 'interpretive'; pending -= 1; operand_line = True          # an operand word, whatever its name (a variable may be called TC)
            elif op in NATIVE: kind = 'native'
            elif op in INTERP:
                kind = 'interpretive'
                pending = sum(NOPS.get(x, 0) for x in t[:2] if x in OPC) + (1 if op in STORES and op != 'STORE' else 0)
            elif op in DATA: kind = 'data'
            elif w and kind_prev == 'interpretive': kind = 'interpretive'   # operand word beyond the table's count
            elif w: kind = 'other'; unknown[op] += len(w)
            else: kind = None
            if w and kind:
                kind_prev = kind
                W[kind] += len(w); fc[kind] += len(w)
                r = next((nm for a, b, nm in reversed(rs) if a <= n <= b), '')
                per_routine[(p.stem, r)][kind] += len(w)
                if kind == 'interpretive' and op in OPC and not operand_line:
                    names = [x for x in t[:2] if x in OPC]   # operands sit on their own lines; one or two opcodes here
                    for x in names: opfreq[x] += 1
                    c = w[0] ^ 0o77777
                    got = [(c & 0o177) - 1, ((c >> 7) & 0o177) - 1]
                    want = [OPC[x] for x in names]
                    ok = got[:len(want)] == want
                    dec['words'] += 1; dec['match'] += ok
                    if not ok and len(dec['bad']) < 12: dec['bad'].append((p.name, n, raw.strip()[:50], oct(w[0])))
                elif kind == 'interpretive' and op in STORES and not operand_line:
                    opfreq[op] += 1
            elif w and not kind:
                pass
            rows.append([raw.rstrip(), {'native': 1, 'interpretive': 2, 'data': 3, 'other': 4}.get(kind, 0) if w else 0,
                         ' '.join(f'{x:05o}' for x in w)])
        if sum(fc.values()):
            per_file[p.stem] = dict(fc)
            out_files.append(dict(name=p.stem, rows=rows, routines=[[a, b, nm] for a, b, nm in rs]))
    tot = sum(W.values())
    code = W['native'] + W['interpretive']
    rl = [dict(file=f, routine=r, **c) for (f, r), c in per_routine.items() if r]
    mixed = sum(1 for x in rl if x.get('native') and x.get('interpretive'))
    only_i = sum(1 for x in rl if x.get('interpretive') and not x.get('native'))
    only_n = sum(1 for x in rl if x.get('native') and not x.get('interpretive'))
    top_files = sorted(per_file.items(), key=lambda kv: -kv[1].get('interpretive', 0))
    summary[prog] = dict(
        listing_words=align[0], matched_words=align[1], files_not_fully_matched=align[2],
        words=tot, by_kind=dict(W), share_of_code_interpretive=round(W['interpretive'] / code, 4),
        decode_check=dict(words=dec['words'], match=dec['match'], mismatches=dec['bad']),
        unknown_ops=dict(unknown.most_common(15)),
        routines=dict(with_code=len(rl), interpretive_only=only_i, native_only=only_n, mixed=mixed),
        opcodes_used=len(opfreq), opcode_uses=sum(opfreq.values()), opcode_top=opfreq.most_common(25),
        files_most_interpretive=[(f, c.get('interpretive', 0), round(c.get('interpretive', 0) / max(1, c.get('interpretive', 0) + c.get('native', 0)), 3)) for f, c in top_files[:15]],
        files_least_interpretive=[(f, c.get('native', 0)) for f, c in sorted(per_file.items(), key=lambda kv: -kv[1].get('native', 0)) if not c.get('interpretive')][:12],
        interpreter_file_words=per_file.get('INTERPRETER', {}))
    data['programs'].append(dict(id=prog, files=out_files,
                                 per_file={f: [c.get('native', 0), c.get('interpretive', 0), c.get('data', 0)] for f, c in per_file.items()}))
    print(prog, json.dumps({k: summary[prog][k] for k in ('listing_words', 'matched_words', 'files_not_fully_matched', 'words', 'by_kind', 'share_of_code_interpretive', 'decode_check', 'unknown_ops', 'routines', 'opcodes_used')}))

OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'summary.json').write_text(json.dumps(summary, indent=1))
# data.js: the opcode table and the program list; data-<prog>.js: one program each, loaded by the page on demand
head = dict(ops=data['ops'], programs=[p['id'] for p in data['programs']])
js = '// generated by tools/interpreter_census.py; do not edit\nwindow.INT = ' + json.dumps(head, separators=(',', ':')) + ';\nwindow.INTP = {};\n'
(OUT / 'data.js').write_text(js)
for pr in data['programs']:
    pj = f"// generated by tools/interpreter_census.py; do not edit\nwindow.INTP[{json.dumps(pr['id'])}] = " + json.dumps(pr, separators=(',', ':')) + ';\n'
    (OUT / f"data-{pr['id']}.js").write_text(pj)
    print(f"data-{pr['id']}.js bytes", len(pj))
