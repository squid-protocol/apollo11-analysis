#!/usr/bin/env python3
"""The bugs that flew to the Moon: curated list (bugs/spec.json) -> bugs/bugs.json and bugs/index.html.

Each bug pairs the flown Apollo 11 code (Luminary 099 rev. 1 or Comanche 055) with the fix in a later program and
the 1969-70 MIT document that recorded it. For every code excerpt the spec names the lines to highlight and a piece of
text each highlighted range must contain; the build fails if the source does not match, so a quoted line cannot drift.

spec.json entries:
  n, status ("seen" = happened during Apollo 11 per an MIT report; "ran" = the faulty code ran during Apollo 11 and
  no document records an effect; "flew" = faulty code confirmed in the flown program, its conditions never met;
  "waived" = known, deliberately left in for Apollo 11),
  title, summary (one line), what (what could go wrong), when (mission phase), odds (how likely, per the documents),
  day (what happened on Apollo 11); in these notes a link may be written [text](url), doc {id, author, date, title, quote, url},
  flown: [{program, file, hl: [[a, b, "must contain", "label"], ...]}, ...], fix: [...] or [], fixnote.
Source: Virtual AGC (virtualagc/virtualagc, commit b2608ca).

Usage: python3 -I tools/bugs_data.py VIRTUALAGC_DIR REPO_ROOT
"""
import json, sys
from pathlib import Path

PAD = 8  # context lines around the highlighted span
STATUSES = ('seen', 'ran', 'flew', 'waived')


def excerpt(src, part):
    lines = (src / part['program'] / part['file']).read_text(errors='replace').split('\n')
    hl = []
    for a, b, must, label in part['hl']:
        text = '\n'.join(lines[a - 1:b])
        assert must in text, (part['program'], part['file'], a, b, must)
        hl.append([a, b, label])
    lo = max(1, min(h[0] for h in hl) - PAD)
    hi = min(len(lines), max(h[1] for h in hl) + PAD)
    return dict(program=part['program'], file=part['file'], first=lo, code=lines[lo - 1:hi], hl=hl)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, root = Path(sys.argv[1]), Path(sys.argv[2])
    spec = json.loads((root / 'bugs' / 'spec.json').read_text(encoding='utf-8'))
    out = []
    for b in spec:
        assert b['status'] in STATUSES, b['n']
        e = {k: v for k, v in b.items() if k not in ('flown', 'fix')}
        e['flown'] = [excerpt(src, p) for p in b['flown']]
        e['fix'] = [excerpt(src, p) for p in b.get('fix') or []]
        out.append(e)
    data = json.dumps(out, indent=0, ensure_ascii=False)
    (root / 'bugs' / 'bugs.json').write_text(data, encoding='utf-8')
    tpl = (root / 'bugs' / 'template.html').read_text(encoding='utf-8')
    (root / 'bugs' / 'index.html').write_text(tpl.replace('__DATA__', data.replace('</', '<\\/')), encoding='utf-8')
    print(len(out), 'bugs:', {s: sum(x['status'] == s for x in out) for s in STATUSES})


if __name__ == '__main__':
    main()
