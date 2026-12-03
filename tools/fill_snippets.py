#!/usr/bin/env python3
"""Fill code blocks in blog drafts from the AGC source, so no quoted code is ever retyped.

A template in blog/src/NN-name.md marks each block as {{snip FILE FIRST LAST}} (Luminary099 file, line range).
Each is replaced by the exact lines in a code block plus a link to them on GitHub; the result is written to
blog/NN-name.md. Edit the template, not the output. Stops if a range starts or ends on a blank line.

Reads <repo>/src_Luminary099/Luminary099/*.agc (see README).
Usage: python3 -I tools/fill_snippets.py <repo dir>
"""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
src = root / 'src_Luminary099' / 'Luminary099'
GH = 'https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/'


def block(m):
    f, a, b = m.group(1), int(m.group(2)), int(m.group(3))
    lines = (src / f).read_text(errors='replace').splitlines()[a - 1:b]
    if len(lines) != b - a + 1 or not lines[0].strip() or not lines[-1].strip():
        sys.exit(f'bad range {f}:{a}-{b} (past the end, or starts/ends on a blank line)')
    return '```\n' + '\n'.join(lines) + f'\n```\n\n<small>[{f}:{a}-{b}]({GH}{f}#L{a}-L{b})</small>'


for tpl in sorted((root / 'blog' / 'src').glob('[0-9]*.md')):
    out = root / 'blog' / tpl.name
    text, n = re.subn(r'\{\{snip (\S+) (\d+) (\d+)\}\}', block, tpl.read_text())
    out.write_text(text)
    print(f'{out.relative_to(root)}: {n} code blocks')
