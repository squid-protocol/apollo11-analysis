# Parse the answer key ("Faults in the flown Apollo 11 program") of catalogue-099-116.md into research/modern-checks/key.json.
# Usage: python3 -I tools/modern_checks_key.py CATALOGUE.md VIRTUALAGC_DIR/Luminary099 OUT.json  (rows hand-checked 2026-12-04)
import json, re, sys
from pathlib import Path
cat, srcdir, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
text = cat.read_text()
sec = text.split('## Faults in the flown Apollo 11 program, confirmed in code', 1)[1].split('\n## ', 1)[0]
stems = sorted(p.stem for p in srcdir.glob('*.agc'))
def match(name):
    if name in stems: return name + '.agc'
    c = [s for s in stems if s.startswith(name)]
    assert len(c) == 1, (name, c)
    return c[0] + '.agc'
rows = []
for m in re.finditer(r'^(\d+)\. \*\*(.+?)\*\* \(([^)]*)\)', sec, re.M):
    n, title, par = int(m.group(1)), m.group(2), m.group(3)
    ranges = []
    for chunk in par.split(';'):
        mm = re.match(r'\s*([A-Z][A-Z0-9_,\-]*[A-Z0-9])\s+((?:\d+(?:-\d+)?)(?:,\s*\d+(?:-\d+)?)*)', chunk)
        if not mm: continue
        f = match(mm.group(1))
        for r in re.split(r',\s*', mm.group(2)):
            a, _, b = r.partition('-')
            ranges.append(dict(file=f, start=int(a), end=int(b or a)))
    tag = title.split(',')[0]
    rows.append(dict(row=n, id=tag, title=title, source=par, ranges=ranges,
                     coding_fault=n not in (18, 19),
                     designed_for=sorted({'LNY-63': ['C1', 'C2a', 'C2b'], 'LNY-64': ['C1', 'C2a', 'C2b'], 'LNY-66': ['C3'], 'LNY-74': ['C3']}.get(tag, []))))
assert [r['row'] for r in rows] == list(range(1, 26)), [r['row'] for r in rows]
out.write_text(json.dumps(dict(source='research/fixes-after-apollo11/catalogue-099-116.md, section "Faults in the flown Apollo 11 program, confirmed in code"',
    note='Line ranges are Luminary099 (Virtual AGC b2608ca). Rows 18 and 19 are not coding faults (registration). designed_for: the checks built knowing that row (registration "Bias").',
    rows=rows), indent=1))
for r in rows: print(r['row'], r['id'], '|', r['source'], '=>', [(x['file'][:20], x['start'], x['end']) for x in r['ranges']])
