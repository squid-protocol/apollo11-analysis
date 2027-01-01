#!/usr/bin/env python3
"""Build the public gitgalaxy.io/blog/apollo-11/ bundle from an apollo11-analysis checkout.

Usage: python3 -I tools/site_bundle.py <repo checkout> <out dir>

Deploy (first done 2026-12-05, owner-approved; served at https://gitgalaxy.io/blog/apollo-11/; /apollo-11/ redirects there):
    python3 -I tools/build_blog.py . && python3 -I tools/site_bundle.py . /tmp/apollo11-site
    rsync -az --delete --chmod=D755,F644 /tmp/apollo11-site/ gitgalaxy-io:/var/www/apollo11/
The droplet's nginx has `location ^~ /blog/apollo-11/ { alias /var/www/apollo11/; ... }` with X-Robots-Tag noindex
and Cache-Control no-cache (config backup /etc/nginx/sites-available/gitgalaxy.bak-2026-12-05-apollo11).
When the Draft label comes off a post: add it to PUBLISHED below and to the server's $apollo_robots map (see the nginx note).
The series landing page (/blog/apollo-11/ itself) is built in the gitgalaxy repo from site/blog/catalog.yml: list a newly
published post there too. This bundle's index.html is post 00 and is not served at that address.
Public copy only: strips HTML comments (EDITOR/OWNER notes) and "Before publishing" sections from the blog pages,
adds a robots noindex meta to every page, serves post 00 (the introduction) as the landing page,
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
# older drafts, folded into later posts, live in blog/outdated/ and are not part of the bundle
for p in src.glob('blog/[0-9]*.html'):
    copy(p.relative_to(src))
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
            if not (out / rel).exists() and (src / rel).is_file() and rel.suffix != '.md': copy(rel)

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
            subprocess.run(['pandoc', str(md), '-s', '--tab-stop=8', '-M', 'lang=en', '--css', css, '--metadata', f'pagetitle={rel.stem}', '-o', str(out / rel)], check=True)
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

# the landing page is post 00 itself, with its relative links rewritten to work from the series root
intro = out / 'blog/00-introduction.html'
def reroot(m):
    attr, u = m.group(1), m.group(2)
    if re.match(r'^[a-z]+:', u) or u.startswith(('#', '/', '//')): return m.group(0)
    return f'{attr}="{pathlib.PurePosixPath(*pathlib.PurePosixPath("blog", u).parts) if not u.startswith("../") else u[3:]}"'
(out / 'index.html').write_text(re.sub(r'(src|href)="([^"]+)"', reroot, intro.read_text()))

# the repo's planning index is not public: send it to the series index
if (out / 'blog/README.html').exists():
    (out / 'blog/README.html').write_text('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=../index.html"><title>Apollo 11, read from its code</title></head>\n<body><p><a href="../index.html">Apollo 11, read from its code</a></p></body></html>\n')

# ---- dark site theme (gitgalaxy.io): stylesheet, site header/footer, charts recoloured for the dark ground ----
shutil.copy2(src / 'tools/site/apollo.css', out / 'apollo.css')
BASE = '/blog/apollo-11/'
# one pass over every hex colour: light-ground greys and series hues -> their dark-ground steps
NEUTRAL = {
    '#fff': '#07080d', '#ffffff': '#07080d', 'white': '#07080d', '#fdfdfd': '#07080d', '#fafafa': '#07080d',
    '#f4f4f4': '#121722', '#f3f3f3': '#121722',
    '#eee': '#1c2230', '#eeeeee': '#1c2230', '#e8e8e8': '#1c2230', '#e6e6e6': '#1c2230', '#e4e4e4': '#1c2230',
    '#ddd': '#2e3644', '#dddddd': '#2e3644', '#d0d0d0': '#2e3644', '#ccc': '#2e3644', '#cccccc': '#2e3644',
    '#bbb': '#4a5563', '#bbbbbb': '#4a5563', '#aaa': '#5b6673', '#aaaaaa': '#5b6673',
    '#999': '#7f8b97', '#999999': '#7f8b97', '#9a9a9a': '#7f8b97', '#888': '#7f8b97', '#888888': '#7f8b97',
    '#777': '#9aa6b1', '#777777': '#9aa6b1', '#767676': '#9aa6b1', '#666': '#9aa6b1', '#666666': '#9aa6b1', '#5f5f5f': '#9aa6b1',
    '#555': '#b7c1ca', '#555555': '#b7c1ca', '#444': '#c4ccd4', '#444444': '#c4ccd4', '#3d3d3d': '#c4ccd4',
    '#222': '#e8eef2', '#222222': '#e8eef2', '#1f1f1f': '#e8eef2', '#191919': '#e8eef2', '#1a1a1a': '#e8eef2',
    '#141814': '#e8eef2', '#000': '#e8eef2', '#000000': '#e8eef2', 'black': '#e8eef2',
}
SERIES = {
    '#2a6db0': '#4f9be8', '#4a8fd4': '#5fa6ee', '#2563c9': '#4d8eea', '#257de0': '#338ced',
    '#b5651d': '#e8913f', '#e08a3c': '#ef9a4c', '#b3261e': '#eb6263', '#8a5cc7': '#a98be8',
    '#5b3fc4': '#9887ef', '#6a4ce2': '#9887ef', '#008a17': '#0aac23', '#ee7fac': '#e24d8b',
    '#f47230': '#e76624', '#00b894': '#00a888', '#a9b4c4': '#56606e',
    '#0e9f6e': '#4be3a4', '#b8231b': '#e8402f',   # post 10's links: same wiring, unique wiring
    # post 01's drawings: label inks and pale shape fills
    '#556': '#b7c1ca', '#6e5420': '#e0b860', '#7a5a10': '#e0b860', '#b07a10': '#e0a830', '#2f7d4a': '#5fd08a',
    '#7a4a9a': '#c39be8', '#c0392b': '#eb6263', '#c8ccd6': '#4a5466', '#d9dde6': '#2e3644', '#eceef3': '#1c2230',
    '#eef3fa': '#0f1622', '#eef7f0': '#0f1a14', '#fff8e6': '#1a160c', '#f3e3b4': '#3a3018', '#f7f7f7': '#121722',
}
PER_FILE = {  # an ordinal blue ramp keeps "more" brightest on the dark ground
    '08-tenants.svg': {'#b6d5f8': '#0f4a96', '#6aabf1': '#1b64be', '#257de0': '#338ced', '#1b64be': '#6aabf1', '#0e3d7e': '#b6d5f8'},
}
COLOR = re.compile(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b|\b(?:white|black)\b')
def recolour(svg, extra=None):
    m = {**NEUTRAL, **SERIES, **(extra or {})}
    svg = re.sub(r"Georgia,\s*(?:'Times New Roman',\s*)?serif", 'system-ui,-apple-system,Segoe UI,Roboto,sans-serif', svg)
    return COLOR.sub(lambda c: m.get(c.group(0).lower(), c.group(0)), svg)
for f in (out / 'blog/img').glob('*.svg'):
    f.write_text(recolour(f.read_text(), PER_FILE.get(f.name)))
HEADER = ('<a class="skip" href="#main">Skip to content</a>\n<header class="site-header">\n<a class="brand" href="/">GitGalaxy</a>\n'
          '<nav aria-label="Site">\n<a href="/">Viewer</a>\n<a href="/blog/" aria-current="page">Blog</a>\n<a href="/about/">About</a>\n'
          '<a href="https://squid-protocol.github.io/gitgalaxy/">Docs</a>\n'
          '<a href="https://github.com/squid-protocol/gitgalaxy">GitHub</a>\n</nav>\n</header>\n<main id="main">\n'
          f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/blog/">Blog</a><a href="/blog/landmark-code/">Landmark software</a><a href="{BASE}">Apollo 11</a></nav>\n')
FOOTER = (f'</main>\n<footer class="site-footer"><a href="{BASE}">Apollo 11, read from its code</a> · a GitGalaxy series · draft<br>'
          'Apollo source: <a href="https://github.com/virtualagc/virtualagc">Virtual AGC</a> transcription, commit b2608ca · '
          f'<a href="{BASE}blog/how-this-was-made.html">How this series was made</a> · <a href="https://github.com/squid-protocol">github.com/squid-protocol</a></footer>\n')
# posts out of draft (owner 2026-12-18): no draft stamp, indexable (the server's X-Robots-Tag map lists the same pages)
PUBLISHED = {'06-the-fourth-astronaut.html', '09-computer-inside.html', '08-many-tenants.html', '15-every-bit-had-a-price.html', '16-math-against-the-clock.html', '04-program-alarm.html',
             '10-the-people-in-the-code.html', '00-introduction.html', '11-two-spacecraft-one-program.html'}
FINAL_VIEWERS = {'eggs'}   # viewers whose own bar no longer says draft (owner 2027-01-01)
INTERACTIVE = {'emulator', 'viewer', 'bugs', 'eggs', 'interpreter', 'lineage', 'memory'}

# reading order and tracks, from the landing page's series list
idx = (out / 'index.html').read_text()
series_part = idx.split('id="how-to-read-the-series"', 1)[1].split('id="try-it"', 1)[0]
ORDER, TRACK, track = [], {}, None
for m in re.finditer(r'<p><strong>([^<]+?)\.</strong>|<li><a href="(?:blog/)?([0-9][^"]+\.html)">(.*?)</a>', series_part, re.S):
    if m.group(1):
        track = m.group(1)
    elif m.group(2) not in TRACK:
        ORDER.append((m.group(2), ' '.join(re.sub(r'<[^>]+>', '', m.group(3)).split())))
        TRACK[m.group(2)] = track
slug = lambda name: 'track-' + re.sub(r'[^a-z]+', '-', name.lower()).strip('-')
idx = re.sub(r'<p><strong>([^<]+?)\.</strong>', lambda m: m.group(0) if m.group(1) == 'Draft' else f'<p id="{slug(m.group(1))}"><strong>{m.group(1)}.</strong>', idx)
(out / 'index.html').write_text(idx)

def pager(name):
    names = [n for n, _ in ORDER]
    if name not in names:
        return ''
    i = names.index(name)
    prev = f'<a class="prev" href="{ORDER[i - 1][0]}"><small>Previous</small>{ORDER[i - 1][1]}</a>' if i else f'<a class="prev" href="{BASE}"><small>Previous</small>The introduction</a>'
    nxt = f'<a class="next" href="{ORDER[i + 1][0]}"><small>Next</small>{ORDER[i + 1][1]}</a>' if i + 1 < len(ORDER) else '<span></span>'
    return (f'<nav class="pager" aria-label="Series">{prev}<a class="map" href="{BASE}#{slug(TRACK[name])}"><small>Series map</small>'
            f'{TRACK[name]}</a>{nxt}</nav>\n')

# interactive pages: a slim series bar when opened on their own (not when embedded in a post)
BAR = ('<div id="series-bar" hidden style="font:12px/1 ui-monospace,Menlo,Consolas,monospace;letter-spacing:1px;text-transform:uppercase;'
       'gap:18px;align-items:center;padding:12px 16px;background:#07080d;border-bottom:1px solid rgba(0,243,255,.25)">'
       '<a href="/" style="color:#00f3ff;text-decoration:none;font-weight:700;letter-spacing:2px">GitGalaxy</a>'
       f'<a href="{BASE}" style="color:#e8eef2;text-decoration:none">Apollo 11 series</a>'
       '<a id="series-back" href="" hidden style="color:#e8eef2;text-decoration:none">&larr; Back to the post</a>'
       '<span style="color:#8a97a3;margin-left:auto">draft</span></div>\n'
       '<script>(function(){if(window.top!==window.self)return;var b=document.getElementById("series-bar");b.hidden=false;b.style.display="flex";'
       'var r=document.referrer;if(r&&r.indexOf(location.origin+"' + BASE + 'blog/")===0){var a=document.getElementById("series-back");a.href=r;a.hidden=false;}})();</script>\n')

def tidy_figures(t):
    # the build-script note at the end of a caption belongs to the methods pages, not the reader
    t = re.sub(r'(<figcaption>.*?)\s*Drawn by\s*<code>tools/[^<]*</code>(?:[^<.]|<code>[^<]*</code>)*\.?(?=\s*</figcaption>|\s+[A-Z])',
               r'\1', t, flags=re.S)
    # alt text identical to the visible caption: screen readers would read it twice
    def alt(m):
        fig = m.group(0)
        cap = re.search(r'<figcaption>(.*?)</figcaption>', fig, re.S)
        a = re.search(r'alt="([^"]*)"', fig)
        if cap and a and html.unescape(re.sub(r'<[^>]+>', '', cap.group(1))).strip() == html.unescape(a.group(1)).strip():
            fig = fig.replace(a.group(0), 'alt=""', 1)
        return fig
    t = re.sub(r'<figure>.*?</figure>', alt, t, flags=re.S)
    # wide figures: a swipe hint on phones, and pictures open full size
    t = re.sub(r'(<div class="scroll-x[^"]*">)', r'<p class="swipe" aria-hidden="true">Wide figure: swipe sideways, or tap a picture to open it</p>\n\1', t)
    t = re.sub(r'(<div class="scroll-x[^"]*">\s*<figure>\s*)(<img [^>]*src="([^"]+)"[^>]*>)', r'\1<a href="\3">\2</a>', t)
    return t

def tidy_embeds(t):
    # every embedded viewer: lazy, wide screens only, with a link under it that opens the viewer full-page.
    # On phones the frame is hidden and the link is the way in, so the link must sit AFTER </iframe>:
    # anything between <iframe> and </iframe> is fallback content that browsers never show.
    def one(m):
        tag = m.group(1)
        src = re.search(r'src="([^"]+)"', tag).group(1)
        title = re.search(r'title="([^"]+)"', tag)
        head, _, tail = (title.group(1) if title else 'viewer').partition(':')
        name = tail.strip() if head.startswith('The ') and tail.strip() else head   # 'Open the The people...' reads wrong
        tag = tag.replace(f'src="{src}"', f'data-src="{src}"', 1).replace('<iframe', '<iframe loading="lazy"', 1)
        if 'class="wide-only"' not in tag:
            tag = tag.replace('<iframe', '<iframe class="wide-only"', 1)
        return tag + f'</iframe>\n<p class="open-viewer"><a href="{src}">Open the {name} on its own page &rarr;</a></p>'
    t = re.sub(r'(<iframe\b[^>]*>).*?</iframe>', one, t, flags=re.S)
    if 'data-src=' in t:
        t = t.replace('</body>', '<script>(function(){function go(){document.querySelectorAll("iframe[data-src]").forEach(function(f){'
                      'if(f.offsetParent!==null){f.src=f.getAttribute("data-src");f.removeAttribute("data-src");}});}'
                      'go();addEventListener("resize",go);})();</script>\n</body>', 1)
    return t

ORIGIN = 'https://gitgalaxy.io'
def share_meta(t, rel):
    # link-preview tags: title, one-line description, canonical URL, and a picture when blog/img/share/ has one
    if 'property="og:title"' in t: return t
    text = lambda s: ' '.join(html.unescape(re.sub(r'<[^>]+>', '', s)).split())
    title = re.search(r'<title>(.*?)</title>', t, re.S)
    desc = re.search(r'<p class="(?:lede|subtitle)"[^>]*>(.*?)</p>', t, re.S)
    if not title: return t
    esc = lambda s: html.escape(s, quote=True)
    d = text(desc.group(1)) if desc else ''
    if len(d) > 200: d = d[:197].rsplit(' ', 1)[0] + '...'
    url = ORIGIN + BASE + rel.as_posix()
    tags = [f'<link rel="canonical" href="{url}">', '<meta property="og:type" content="article">',
            '<meta property="og:site_name" content="Apollo 11, read from its code">',
            f'<meta property="og:title" content="{esc(text(title.group(1)))}">', f'<meta property="og:url" content="{url}">']
    if d:
        tags.append(f'<meta property="og:description" content="{esc(d)}">')
        if 'name="description"' not in t: tags.append(f'<meta name="description" content="{esc(d)}">')
    pic = 'blog/img/share/' + (rel.parts[0] if rel.parts[0] in INTERACTIVE else rel.stem) + '.png'
    if (out / pic).exists():
        tags += [f'<meta property="og:image" content="{ORIGIN + BASE + pic}">', '<meta name="twitter:card" content="summary_large_image">']
    else:
        tags.append('<meta name="twitter:card" content="summary">')
    return t.replace('</head>', '\n'.join(tags) + '\n</head>', 1)

for page in out.rglob('*.html'):
    rel = page.relative_to(out)
    t = page.read_text(errors='replace')
    if rel.parts[0] in INTERACTIVE:
        # their own dark palette (DSKY green), on the site's ground; no third-party font requests
        t = re.sub(r'<html([^>]*)>', lambda m: m.group(0) if 'data-theme' in m.group(1) else f'<html{m.group(1)} data-theme="dark">', t, count=1)
        t = re.sub(r'<link[^>]*fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*', '', t)
        t = t.replace('</head>', '<style>:root{color-scheme:dark;--bg:#010103!important;--paper:#07080d!important;--panel:#0b0f16!important;--panel2:#121722!important}</style>\n</head>', 1)
        t = re.sub(r'<body([^>]*)>', lambda m: f'<body{m.group(1)}>\n' + (BAR.replace('>draft</span>', '></span>') if rel.parts[0] in FINAL_VIEWERS else BAR), t, count=1)
        page.write_text(share_meta(t, rel)); continue
    if 'http-equiv="refresh"' in t: continue
    t = re.sub(r'<html([^>]*?)\slang="[^"]*"', r'<html\1 lang="en"', t, count=1)
    t = re.sub(r'\sxml:lang=""', ' xml:lang="en"', t, count=1)
    t = re.sub(r'<link rel="stylesheet" href="[^"]*article\.css"\s*/?>', f'<link rel="stylesheet" href="{BASE}apollo.css">', t)
    if 'apollo.css' not in t:
        t = t.replace('</head>', f'<link rel="stylesheet" href="{BASE}apollo.css">\n</head>', 1)
    t = t.replace('</head>', '<meta name="theme-color" content="#010103">\n</head>', 1)
    t = re.sub(r'<svg\b.*?</svg>', lambda m: recolour(m.group(0)), t, flags=re.S)
    t = re.sub(r'<colgroup>.*?</colgroup>\s*', '', t, flags=re.S)                     # pandoc's forced column widths
    t = re.sub(r'<blockquote>\s*<p><strong>Draft\.</strong>', '<blockquote class="draft">\n<p><strong>Draft.</strong>', t, count=1)
    if rel.parts[0] == 'blog':
        # on a post the Draft box is mostly sourcing notes: one line up front, the notes one tap away
        t = re.sub(r'<blockquote class="draft">\s*<p><strong>Draft\.</strong>\s*(.*?)</blockquote>',
                   lambda m: ('<details class="draft"><summary><strong>Draft</strong> Wording and pictures may still change; '
                              'the facts are checked against the sources.<span class="more">sources</span></summary>\n<p>'
                              + m.group(1).strip() + '</details>'), t, count=1, flags=re.S)
        # a published post's Sources box: the same notes, folded, without the draft styling
        t = re.sub(r'<blockquote>\s*<p><strong>Sources\.</strong>\s*(.*?)</blockquote>',
                   lambda m: ('<details class="source-note"><summary><strong>Sources</strong> Where the code quotes and numbers come from.'
                              '<span class="more">sources</span></summary>\n<p>' + m.group(1).strip() + '</details>'), t, count=1, flags=re.S)
        # stills and photos open full size when tapped
        t = re.sub(r'(<figure>\s*)(<img [^>]*src="(img/[^"]+\.(?:png|jpg))"[^>]*>)', r'\1<a href="\3">\2</a>', t)
    t = re.sub(r'<video\b(?![^>]*poster)', '<video poster="img/stills/phase-07.png"', t) if rel.parts[0] == 'blog' else t
    t = re.sub(r'<audio\b(?![^>]*aria-label)', '<audio aria-label="Play the podcast episode"', t)
    t = tidy_figures(t)
    t = tidy_embeds(t)
    if rel.parts[0] == 'blog' and len(rel.parts) == 2:
        name = rel.parts[1]
        credit = ('<aside class="made-with"><span>Initial data exploration</span> by <a href="https://github.com/squid-protocol/gitgalaxy">GitGalaxy</a>, '
                  'our code scanner. It mapped every routine, call and jump in the Apollo programs, and we read the code from there. '
                  '<a href="https://github.com/squid-protocol/gitgalaxy">github.com/squid-protocol/gitgalaxy</a></aside>\n')
        if name not in TRACK:
            t = re.sub(r'(<(?:section|aside)[^>]*class="footnotes)', lambda m: credit + m.group(1), t, count=1) if 'class="footnotes' in t else t.replace('</body>', credit + '</body>', 1)
        if name in TRACK:
            pg = credit + pager(name)
            t = re.sub(r'<p class="track">([^<]*)</p>', lambda m: f'<p class="track"><a href="{BASE}#{slug(TRACK[name])}">{m.group(1)}</a></p>', t, count=1)
            t = re.sub(r'(<(?:section|aside)[^>]*class="footnotes)', lambda m: pg + m.group(1), t, count=1) if 'class="footnotes' in t else t.replace('</body>', pg + '</body>', 1)
    t = re.sub(r'<body([^>]*)>', lambda m: f'<body{m.group(1)}>\n' + HEADER, t, count=1)
    t = t.replace('</body>', (FOOTER.replace(' · draft<br>', '<br>', 1) if rel.name in PUBLISHED else FOOTER) + '</body>', 1)
    page.write_text(share_meta(t, rel))

# call-graph PNGs (post 11): lightness flipped for the dark ground, hue kept; resized to 1600 px
try:
    import numpy as np
    from PIL import Image
    for f in list((out / 'figures').glob('*.png')):
        im = Image.open(f).convert('RGB')
        if im.width > 1600:
            im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
        a = np.asarray(im).astype(float) / 255
        mx, mn = a.max(2, keepdims=True), a.min(2, keepdims=True)
        light = (mx + mn) / 2
        new_light = 1 - light
        # keep each pixel's hue and saturation: shift its channels so the mid-lightness moves to new_light
        b = np.clip(a + (new_light - light), 0, 1)
        b = 0.027 + b * (0.93 - 0.027)                                                  # ground ~#07080d, ink ~#ededed
        Image.fromarray((b * 255).round().astype('uint8')).save(f, optimize=True)
except ImportError:
    print('numpy missing: figures/*.png left light')

# noindex on every page
for page in out.rglob('*.html'):
    t = page.read_text(errors='replace')
    if 'name="robots"' not in t and not (page.parent == out / 'blog' and page.name in PUBLISHED):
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
