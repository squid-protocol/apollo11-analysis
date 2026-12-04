#!/usr/bin/env python3
"""Build the blog drafts: blog/*.md and blog/methods/*.md -> .html with pandoc.

Not self-contained on purpose: the interactive pages are embedded by relative iframe
(../emulator/...), so the article and the emulator stay one copy each. Links between
drafts (*.md) are rewritten to their .html builds.

Usage: python3 -I tools/build_blog.py <repo root>
"""
import pathlib, re, subprocess, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
blog = root / 'blog'
pages = [(md, '../tools/article.css') for md in sorted(blog.glob('[0-9]*.md'))]
pages += [(md, '../../tools/article.css') for md in sorted((blog / 'methods').glob('*.md'))]  # "How we measured"
for md, css in pages:
    out = md.with_suffix('.html')
    subprocess.run(['pandoc', str(md), '-s', '--css', css, '-o', str(out)], check=True)
    html = out.read_text()
    # local links to other markdown pages -> their html builds (never touch http links)
    html = re.sub(r'href="((?!https?:)[^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', html)
    out.write_text(html)
    print(out.relative_to(root))
