#!/usr/bin/env python3
"""Fill code blocks in blog drafts from the AGC source, so no quoted code is ever retyped.

A template in blog/src/NN-name.md marks each block as {{snip FILE FIRST LAST}} (Luminary099 file, line range,
both as in the Virtual AGC transcription at commit b2608ca). Each is replaced by the exact lines in a code block
plus a link to them on GitHub (virtualagc/virtualagc at b2608ca); the result is written to blog/NN-name.md.
Edit the template, not the output. Stops if a file is missing or a range starts or ends on a blank line.

Usage: python3 -I tools/fill_snippets.py <repo dir> <Luminary099 dir of a virtualagc checkout at b2608ca>
"""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
if len(sys.argv) < 3:
    sys.exit(__doc__)
src = pathlib.Path(sys.argv[2])
GH = 'https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/'


def block(m):
    f, a, b = m.group(1), int(m.group(2)), int(m.group(3))
    if not (src / f).is_file():
        sys.exit(f'no {src / f}')
    lines = (src / f).read_text(errors='replace').splitlines()[a - 1:b]
    if len(lines) != b - a + 1 or not lines[0].strip() or not lines[-1].strip():
        sys.exit(f'bad range {f}:{a}-{b} (past the end, or starts/ends on a blank line)')
    # a name like BURN,_BABY,_BURN_--_... would render as emphasis and a dash: show it as code
    label = f'{f}:{a}-{b}'
    if ',' in f or '--' in f:
        label = f'`{label}`'
    return '```\n' + '\n'.join(lines) + f'\n```\n\n<small>[{label}]({GH}{f}#L{a}-L{b})</small>'


for tpl in sorted((root / 'blog' / 'src').glob('[0-9]*.md')):
    out = root / 'blog' / tpl.name
    text, n = re.subn(r'\{\{snip (\S+) (\d+) (\d+)\}\}', block, tpl.read_text())
    out.write_text(text)
    print(f'{out.relative_to(root)}: {n} code blocks')
