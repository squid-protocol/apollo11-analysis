#!/usr/bin/env python3
"""Build the public gitgalaxy.io/apollo-11/ bundle from an apollo11-analysis checkout.

Usage: python3 -I tools/site_bundle.py <repo checkout> <out dir>

Deploy (first done 2026-12-05, owner-approved; served at https://gitgalaxy.io/apollo-11/):
    python3 -I tools/build_blog.py . && python3 -I tools/site_bundle.py . /tmp/apollo11-site
    rsync -az --delete --chmod=D755,F644 /tmp/apollo11-site/ gitgalaxy-io:/var/www/apollo11/
The droplet's nginx has `location ^~ /apollo-11/ { alias /var/www/apollo11/; ... }` with X-Robots-Tag noindex
and Cache-Control no-cache (config backup /etc/nginx/sites-available/gitgalaxy.bak-2026-12-05-apollo11).
When the Draft label comes off: drop the noindex meta below and the X-Robots-Tag line on the server.
Public copy only: strips HTML comments (EDITOR/OWNER notes) and "Before publishing" sections from the blog pages,
adds a robots noindex meta to every page, writes an index page from blog/README.md's reading-order table,
then crawls every local link and reports anything missing.
"""
import html, pathlib, re, shutil, sys

src = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]).resolve()
if out.exists(): shutil.rmtree(out)
out.mkdir(parents=True)
WEB = {'.html', '.css', '.js', '.json', '.png', '.svg', '.jpg', '.gif', '.mp4', '.webp', '.txt', '.woff2'}

def copy(rel):
    s = src / rel; d = out / rel
    d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(s, d)

# blog pages, images, methods, stylesheet
for p in src.glob('blog/[0-9]*.html'): copy(p.relative_to(src))
for p in (src / 'blog/methods').glob('*.html'): copy(p.relative_to(src))
for p in (src / 'blog/img').rglob('*'):
    if p.is_file() and p.suffix.lower() in WEB | {'.txt'}: copy(p.relative_to(src))
copy('tools/article.css')
# interactive pages: whole folders, web files only
for d in ['emulator', 'viewer', 'bugs', 'eggs', 'interpreter', 'lineage', 'memory']:
    for p in (src / d).rglob('*'):
        if p.is_file() and p.suffix.lower() in WEB and '__pycache__' not in p.parts: copy(p.relative_to(src))

# pull in any other local file the pages link to (research pages, figures, superseded drafts)
LINK = re.compile(r'(?:src|href)="([^"#?]+)')
def local_refs(page):
    for m in LINK.findall(page.read_text(errors='replace')):
        if re.match(r'^[a-z]+:', m) or m.startswith('//') or m.startswith('/'): continue
        yield (page.parent / html.unescape(m)).resolve()
for _ in range(3):
    for page in list(out.rglob('*.html')):
        for t in local_refs(page):
            try: rel = t.relative_to(out)
            except ValueError: continue
            if not (out / rel).exists() and (src / rel).is_file(): copy(rel)

# build the Markdown research/recount pages the posts link to as .html
import subprocess
GH = 'https://github.com/squid-protocol/apollo11-analysis/blob/main/'
built = set()
for page in list(out.rglob('*.html')):
    for t2 in local_refs(page):
        try: rel = t2.relative_to(out)
        except ValueError: continue
        md = src / rel.with_suffix('.md')
        if not (out / rel).exists() and rel.suffix == '.html' and md.is_file():
            css = '../' * (len(rel.parts) - 1) + 'tools/article.css'
            (out / rel).parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(['pandoc', str(md), '-s', '--css', css, '--metadata', f'pagetitle={rel.stem}', '-o', str(out / rel)], check=True)
            built.add(rel)
for rel in built:
    h = (out / rel).read_text()
    def fix(m):
        u = m.group(1)
        if re.match(r'^[a-z]+:', u) or u.startswith(('#', '/')): return m.group(0)
        tgt = ((src / rel).parent / u.split('#')[0]).resolve()
        try: r = tgt.relative_to(src)
        except ValueError: return m.group(0)
        if (out / r.with_suffix('.html')).exists() and r.suffix == '.md':
            return f'href="{u.split("#")[0][:-3]}.html"'
        if (out / r).exists(): return m.group(0)
        return f'href="{GH}{r}"'
    (out / rel).write_text(re.sub(r'href="([^"]+)"', fix, h))
print('built', sorted(map(str, built)))

# strip internal notes from the blog pages
def strip(text):
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = re.sub(r'<h2[^>]*id="before-publishing"[^>]*>.*?(?=<h2|<section[^>]*footnotes|</body>)', '', text, flags=re.S)
    return text
for page in list((out / 'blog').rglob('*.html')):
    page.write_text(strip(page.read_text()))

# index page from the README's reading-order table
readme = (src / 'blog/README.md').read_text()
table = readme.split('## The series, in reading order', 1)[1].split('\n## ', 1)[0]
rows = []
for line in table.splitlines():
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) >= 2 and cells[1].startswith('**'):
        rows.append(('track', cells[1].strip('*'))); continue
    if len(cells) < 4 or set(cells[0]) <= set('-: ') or cells[0] == '#': continue
    m = re.match(r'\[(.+?)\]\(([^)]+)\.md\)(.*)', cells[1])
    if not m: continue
    title, target, extra = m.groups()
    blurb = re.sub(r'\s*Draft.*$', '', cells[3])
    blurb = re.sub(r'\s*Frame:.*$', '', blurb)
    inter = re.sub(r'\]\(\.\./([^)]+)\)', r'](\1)', cells[4]) if len(cells) > 4 else ''
    rows.append(('post', cells[0], title, f'blog/{target}.html', extra.strip(), blurb, inter))
def md_links(s):
    s = html.escape(s, quote=False)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: m.group(1) if m.group(2).endswith('.md') else f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
items = []
for r in rows:
    if r[0] == 'track':
        items.append(f'</ol>\n<h2>{html.escape(r[1])}</h2>\n<ol class="series">')
    else:
        _, n, title, href, extra, blurb, inter = r
        x = f' <span class="extra">{html.escape(extra)}</span>' if extra else ''
        i = f'<br><span class="inter">Try it: {md_links(inter)}</span>' if inter.strip() and inter.strip().lower() != 'none' else ''
        items.append(f'<li value="{re.sub(r"[^0-9]", "", n) or 0}"><a href="{href}">{html.escape(title)}</a>{x}<br>{md_links(blurb)}{i}</li>')
body = '<ol class="series">\n' + '\n'.join(items) + '\n</ol>'
body = body.replace('<ol class="series">\n</ol>\n', '')
index = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Apollo 11, read from its code</title>
<link rel="stylesheet" href="tools/article.css">
<style>ol.series{{padding-left:1.6em}} ol.series li{{margin:0 0 1em}} .extra,.inter{{color:#666;font-size:.95em}}</style>
</head>
<body>
<header><h1 class="title">Apollo 11, read from its code</h1>
<p class="subtitle">A series about the software that flew Apollo 11, built on the 1969 source code itself.</p></header>
<blockquote><p><strong>Draft.</strong> These posts are drafts and still changing. Every quotation of the Apollo code is copied from the
<a href="https://github.com/virtualagc/virtualagc">Virtual AGC</a> transcription (commit b2608ca) and linked to its lines.</p></blockquote>
<p>Start anywhere. If you only read one, read <a href="blog/04-program-alarm.html">Program Alarm</a>.
How we measured: <a href="blog/methods/index.html">methods</a> and a <a href="blog/methods/glossary.html">glossary</a>.
The work behind it: <a href="https://github.com/squid-protocol/apollo11-analysis">squid-protocol/apollo11-analysis</a>.</p>
{body}
<p><a href="https://gitgalaxy.io/">GitGalaxy</a></p>
</body>
</html>
'''
(out / 'index.html').write_text(index)

# the repo's planning index is not public: send it to the series index
if (out / 'blog/README.html').exists():
    (out / 'blog/README.html').write_text('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=../index.html"><title>Apollo 11, read from its code</title></head>\n<body><p><a href="../index.html">Apollo 11, read from its code</a></p></body></html>\n')

# noindex on every page
for page in out.rglob('*.html'):
    t = page.read_text(errors='replace')
    if 'name="robots"' not in t:
        t = re.sub(r'<head([^>]*)>', r'<head\1>\n<meta name="robots" content="noindex">', t, count=1)
        page.write_text(t)

# crawl report
missing = {}
for page in out.rglob('*.html'):
    for t in local_refs(page):
        try: rel = t.relative_to(out)
        except ValueError: missing.setdefault(str(t), page.relative_to(out)); continue
        if not (out / rel).exists(): missing.setdefault(str(rel), page.relative_to(out))
print('files', sum(1 for _ in out.rglob('*') if _.is_file()))
for k, v in sorted(missing.items()): print('MISSING', k, '<-', v)
left = [str(p.relative_to(out)) for p in (out / 'blog').rglob('*.html') if re.search(r'EDITOR|OWNER:|Before publishing', p.read_text())]
print('pages still mentioning EDITOR/OWNER/Before publishing:', left)
