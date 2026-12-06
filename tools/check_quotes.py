#!/usr/bin/env python3
"""Check that the blog's AGC quotes and citations match the series source (Virtual AGC, commit b2608ca).

Usage: python3 -I tools/check_quotes.py <virtualagc checkout> FILE.md [FILE.md ...] [--verbose]

For each Markdown file it checks:
  1. Links. Every github.com/virtualagc/virtualagc/blob/<commit>/<Prog>/<file>#La-Lb link: the commit is b2608ca,
     the file exists, the lines exist. Any chrislgarry/Apollo-11 link is an error (the mirror is no longer cited).
  2. Plain citations. `FILE.agc:12`, `FILE.agc:12-14`, `FILE.agc, line 12`, `FILE.agc, lines 12-14`: the file exists in
     the program named nearby (Luminary 099 / lunar module, Comanche 055 / command module), or in exactly one of the two.
  3. Quotes. In each paragraph that cites lines, every quoted AGC text (mostly capitals, in "..." or `...`) must be on
     the cited lines (+-2). A quote may span lines (written with " / " or across a line break); "..." or an ellipsis
     splits it into fragments that must each be found. A quote found elsewhere in the program is reported as MOVED.
  4. Code blocks. Every non-blank line of a fenced code block next to a citation must appear, in order, in the cited
     file (whitespace normalised; "..." lines skipped). A block of comment lines only may be rewrapped to fit the
     page: then its words, in order, must be the words of the cited lines.

Lines starting "##" in the Virtual AGC files are modern transcriber notes, not 1969 code: a quote that matches only
a "##" line is reported as TRANSCRIBER.

Exit status 1 if anything failed. Run it before publishing any draft.
"""
import re, sys
from pathlib import Path

COMMIT = 'b2608ca'
PROGS = {'Luminary099': ('luminary 099', 'luminary099', 'luminary 1a', 'lunar module', ' lm '),
         'Comanche055': ('comanche 055', 'comanche055', 'colossus 2a', 'command module', ' cm ')}
SKIP = {'HeaderTemplate.agc', 'MAIN.agc', 'CONTRACT_AND_APPROVALS.agc'}

args = [a for a in sys.argv[1:] if not a.startswith('--')]
VERBOSE = '--verbose' in sys.argv
ROOT = Path(args[0]); DOCS = [Path(a) for a in args[1:]]
_cache = {}


def lines_of(prog, f):
    key = (prog, f)
    if key not in _cache:
        p = ROOT / prog / f
        _cache[key] = p.read_text(errors='replace').split('\n') if p.is_file() else None
    return _cache[key]


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def comment_and_code(line):
    """Searchable text of a source line: the whole line normalised (code and comment)."""
    return norm(line.lstrip('#'))


def find_frag(frag, src, lo, hi):
    """Line numbers (1-based) in [lo, hi] whose text, or a join of up to 3 consecutive lines, contains frag."""
    f = norm(frag)
    hits = []
    for i in range(max(0, lo - 1), min(len(src), hi)):
        joined = ''
        for k in range(3):
            if i + k >= len(src):
                break
            part = comment_and_code(src[i + k])
            joined = (joined + ' ' + part).strip() if joined else part
            if f in joined:
                hits.append(i + 1)
                break
    return hits


def is_agc_quote(q):
    letters = [c for c in q if c.isalpha()]
    return len(q.strip()) >= 6 and letters and sum(c.isupper() for c in letters) / len(letters) >= 0.8


def prog_hint(text):
    t = ' ' + text.lower() + ' '
    found = [p for p, keys in PROGS.items() if any(k in t for k in keys)]
    return found


LINK = re.compile(r'https?://github\.com/virtualagc/virtualagc/blob/([0-9a-f]+)/([A-Za-z0-9]+)/([^#)\s]+\.agc)(?:#L(\d+)(?:-L(\d+))?)?')
MIRROR = re.compile(r'github\.com/chrislgarry/Apollo-11')
PLAIN = re.compile(r'`?([A-Za-z0-9_,.\-]+\.agc)`?(?:\s*\(?(?:line|lines)?\s*|:|,\s*lines?\s+)(\d+)(?:\s*[-–]\s*(\d+))?')
BARE = re.compile(r'\blines?\s+(\d+)(?:\s*[-–]\s*(\d+))?')
QUOTE = re.compile(r'"([^"\n]{4,400})"|“([^”\n]{4,400})”|`([^`\n]{4,200})`')

fails = 0


def report(kind, doc, lineno, msg):
    global fails
    bad = kind not in ('OK',)
    if bad:
        fails += 1
    if bad or VERBOSE:
        print(f'{kind:12} {doc}:{lineno}  {msg}')


for doc in DOCS:
    text = doc.read_text()
    # strip HTML comments (editor notes) but keep line numbers
    text = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)
    doc_lines = text.split('\n')
    counts = dict(ok=0, bad=0)

    for n, l in enumerate(doc_lines, 1):
        if MIRROR.search(l):
            report('MIRROR-LINK', doc, n, l.strip()[:120])

    # paragraphs (and fenced code blocks) with their start line
    blocks, cur, start, in_code = [], [], 1, False
    for n, l in enumerate(doc_lines, 1):
        if l.startswith('```'):
            if in_code:
                cur.append(l); blocks.append((start, '\n'.join(cur), True)); cur, in_code = [], False
                start = n + 1
                continue
            if cur:
                blocks.append((start, '\n'.join(cur), False))
            cur, start, in_code = [l], n, True
            continue
        if in_code:
            cur.append(l); continue
        if not l.strip() or re.match(r'\s*(?:[-*]|\d+\.)\s', l):
            if cur:
                blocks.append((start, '\n'.join(cur), False))
            cur, start = ([], n + 1) if not l.strip() else ([l], n)
            continue
        else:
            if not cur:
                start = n
            cur.append(l)
    if cur:
        blocks.append((start, '\n'.join(cur), in_code))

    last = {'file': None, 'progs': None}

    def citations(block, start):
        out = []
        for m in LINK.finditer(block):
            commit, prog, f, a, b = m.groups()
            ln = start + block[:m.start()].count('\n')
            f = f.replace('%2C', ',')
            if commit[:7] != COMMIT:
                report('COMMIT', doc, ln, f'link is at {commit}, series source is {COMMIT}: {f}')
            src = lines_of(prog, f)
            if src is None:
                report('NO-FILE', doc, ln, f'{prog}/{f}'); continue
            if a:
                a, b = int(a), int(b or a)
                if b > len(src) or a < 1 or b < a:
                    report('NO-LINE', doc, ln, f'{prog}/{f}#L{a}-L{b} (file has {len(src)} lines)'); continue
                out.append((prog, f, a, b, ln))
        no_links = LINK.sub('', block)
        for m in PLAIN.finditer(no_links):
            f, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
            ln = start + no_links[:m.start()].count('\n')
            hint = prog_hint(no_links[max(0, m.start() - 160):m.end() + 40])
            cands = [p for p in PROGS if lines_of(p, f) is not None]
            progs = [p for p in cands if p in hint] or cands
            if not cands:
                report('NO-FILE', doc, ln, f); continue
            last['file'], last['progs'] = f, progs
            for p in progs:
                src = lines_of(p, f)
                if b <= len(src):
                    out.append((p, f, a, b, ln))
            if not any(b <= len(lines_of(p, f)) for p in progs):
                report('NO-LINE', doc, ln, f'{f}:{a}-{b}')
        if last['file']:
            for m in BARE.finditer(PLAIN.sub('', no_links)):
                a, b = int(m.group(1)), int(m.group(2) or m.group(1))
                hint = prog_hint(no_links[max(0, m.start() - 80):m.end() + 10])
                for p in ([h for h in hint if lines_of(h, last['file']) is not None] or last['progs']):
                    if b <= len(lines_of(p, last['file'])):
                        out.append((p, last['file'], a, b, start + no_links[:m.start()].count('\n')))
        return out

    for start, block, is_code in blocks:
        if is_code:
            continue
        cites = citations(block, start)
        if not cites:
            continue
        for m in QUOTE.finditer(block):
            q = next(g for g in m.groups() if g)
            if 'http' in q or q.endswith('.agc') or not is_agc_quote(q) or ' ' not in q.strip():
                continue
            ln = start + block[:m.start()].count('\n')
            frags = [norm(f).lstrip('# ') for f in re.split(r'\s*(?:\.\.\.|…)\s*', q.replace(' / ', ' ').replace('[sic]', '')) if len(norm(f).lstrip('# ')) >= 3]
            ok = True; where = []
            for frag in frags:
                hit = False
                for p, f, a, b, _ in cites:
                    src = lines_of(p, f)
                    hs = find_frag(frag, src, a - 2, b + 2)
                    real = [h for h in hs if not src[h - 1].startswith('##')]
                    if real:
                        hit = True; break
                    if hs:
                        where.append(f'only in a ## transcriber line {f}:{hs[0]}')
                if not hit:
                    ok = False
                    # search the whole of the cited files' programs
                    for p in sorted({c[0] for c in cites}):
                        for fp in sorted((ROOT / p).glob('*.agc')):
                            if fp.name in SKIP:
                                continue
                            hs = [h for h in find_frag(frag, lines_of(p, fp.name), 1, 10**6) if not lines_of(p, fp.name)[h - 1].startswith('##')]
                            if hs:
                                where.append(f'found at {p}/{fp.name}:{hs[0]}'); break
            if ok:
                counts['ok'] += 1; report('OK', doc, ln, q[:80])
            else:
                counts['bad'] += 1
                cited = '; '.join(f'{c[0]}/{c[1]}:{c[2]}-{c[3]}' for c in cites[:3])
                kind = 'TRANSCRIBER' if where and all('##' in w for w in where) else ('MOVED' if any('found at' in w for w in where) else 'NOT-FOUND')
                if kind == 'MOVED' and (len(q.split()) < 3 or m.group(3)):   # backticks = a code reference, not a quotation
                    counts['bad'] -= 1; print(f'{"note":12} {doc}:{ln}  short code phrase "{q}" is not on the cited lines (fine if it is quoted as an example)'); continue
                report(kind, doc, ln, f'"{q[:90]}" | cited {cited} | {"; ".join(where[:2]) or "not in the cited programs"}')

    # code blocks: check against citations in the paragraph just before or just after
    for i, (start, block, is_code) in enumerate(blocks):
        if not is_code:
            continue
        near = []
        for j in (i - 1, i + 1):
            if 0 <= j < len(blocks) and not blocks[j][2]:
                near += citations(blocks[j][1], blocks[j][0])
        body = [norm(x) for x in block.split('\n')[1:-1] if norm(x) and norm(x) not in ('...', '…') and not norm(x).startswith('…')]
        if not body or not near:
            continue
        best = None
        for p, f, a, b, _ in near:
            src = [norm(x) for x in lines_of(p, f)]
            code = [norm(x.split('#')[0]) for x in lines_of(p, f)]
            pos, ok_lines = 0, 0
            for line in body:
                if '...' in line or '…' in line:   # an elided line: each piece must appear within 3 source lines
                    frs = [norm(x) for x in re.split(r'\.\.\.|…', line) if norm(x).strip('# ')]
                    k = next((k for k in range(pos, len(src)) if all(fr.lstrip('# ') in ' '.join(src[k:k + 3]) for fr in frs)), None)
                else:
                    k = next((k for k in range(pos, len(src)) if src[k] == line or ('#' not in line and code[k] == line)), None)
                if k is not None:
                    ok_lines += 1; pos = k + 1
            if best is None or ok_lines > best[0]:
                best = (ok_lines, f)
        if best[0] != len(body) and all(x.startswith('#') for x in body):
            # a comment-only block rewrapped to fit the page: its words, in order, must be the cited lines' words
            words = ' '.join(x.lstrip('#').strip() for x in body).split()
            for p, f, a, b, _ in near:
                cited = ' '.join(x.lstrip('#').strip() for x in lines_of(p, f)[max(a - 3, 0):b + 2]).split()
                if any(cited[k:k + len(words)] == words for k in range(len(cited) - len(words) + 1)):
                    best = (len(body), f + ', rewrapped comment')
                    break
        if best[0] == len(body):
            counts['ok'] += 1; report('OK', doc, start, f'code block ({len(body)} lines) in {best[1]}')
        else:
            counts['bad'] += 1
            report('CODE-BLOCK', doc, start, f'{len(body) - best[0]} of {len(body)} lines not found in order in {best[1]}: ' + ' | '.join(x for x in body if x not in [norm(y) for y in lines_of(next(c[0] for c in near if c[1] == best[1]), best[1])])[:160])

    print(f'-- {doc}: {counts["ok"]} quotes/blocks verified, {counts["bad"]} failed' + ('' if counts['ok'] + counts['bad'] else ' (no line citations to check)'))

sys.exit(1 if fails else 0)
