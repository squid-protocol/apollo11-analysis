#!/usr/bin/env python3
"""Count the flag bits of an AGC program and the code lines that name one.

Reads FLAGWORD_ASSIGNMENTS.agc: each slot is headed "# BIT n FLAG m"; a named slot is followed by
"NAME = dddD", a spare one by a bare "= dddD". A code line "names a flag" when, with its comment
removed, one of its words is a flag name (the BIT names used with MASK are not counted, so this is a floor).

Usage: python3 -I tools/flag_census.py VIRTUALAGC_DIR [PROGRAM]     (PROGRAM defaults to Luminary099)
"""
import re, sys
from pathlib import Path

prog = Path(sys.argv[1]) / (sys.argv[2] if len(sys.argv) > 2 else 'Luminary099')
src = (prog / 'FLAGWORD_ASSIGNMENTS.agc').read_text().split('\n')
words = sum(1 for l in src if re.match(r'FL(AG|G)WRD?\d+\s+=\s+STATE', l))
slots, names = {}, set()
for i, line in enumerate(src):
    m = re.match(r'#\s*BIT\s+(\d+)\s+FLAG\s+(\d+)', line)
    if not m:
        continue
    j = i + 1
    while j < len(src) and not src[j].strip():
        j += 1
    d = re.match(r'([A-Z0-9/.+*\-]+)\s+=\s+\d+D', src[j]) if j < len(src) else None
    key = (int(m.group(2)), int(m.group(1)))
    slots[key] = slots.get(key, False) or bool(d)
    if d:
        names.add(d.group(1))
lines, files = 0, set()
for f in sorted(prog.glob('*.agc')):
    if f.name == 'FLAGWORD_ASSIGNMENTS.agc':
        continue
    for l in f.read_text().split('\n'):
        if set(re.findall(r'[A-Z0-9/.+*\-]+', l.split('#')[0])) & names:
            lines += 1
            files.add(f.name)
print(f'{prog.name}: {words} flag words, {len(slots)} bit slots, {sum(slots.values())} named '
      f'({len(names)} names), {len(slots) - sum(slots.values())} spare')
print(f'code lines naming a flag: {lines}, in {len(files)} files')
