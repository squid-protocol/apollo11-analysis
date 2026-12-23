#!/usr/bin/env python3
"""Publish one Apollo 11 blog post to gitgalaxy.io/blog/apollo-11/, or say what publishing it would do.

This is the runbook that used to live in site_bundle.py's header, as a script. Taking a post out of
draft is five changes in three places, and missing any one of them leaves the post looking published
while it is not:
  1. blog/NN-slug.md          the "Draft." notice becomes a "Sources." notice
  2. tools/site_bundle.py     the page joins PUBLISHED, so the build drops its noindex meta,
                              drops "draft" from its footer and renders the sources box as a fold
  3. the built HTML           build_blog.py, then site_bundle.py for the public copy
  4. the droplet              rsync to gitgalaxy-io:/var/www/apollo11/
  5. the droplet's nginx      the page joins the $apollo_robots map, or it keeps serving
                              "X-Robots-Tag: noindex" however published the HTML says it is
Steps 1-3 are local and reversible with git. Steps 4 and 5 change a live public site, so they only
run with --yes, and 5 keeps a dated backup and rolls back if nginx rejects the config.

Idempotent: every step checks whether it has already been done, so running it twice is safe and the
second run reports "already".

  python3 -I tools/publish_post.py REPO "How Apollo 11's Computer Budgeted Its Time"        # plan only
  python3 -I tools/publish_post.py REPO "budgeted its time" --yes                           # do it
  python3 -I tools/publish_post.py REPO --list                                              # what can be published

A post is matched on its front-matter title or its file name; all the words you give must appear, so
a few words are enough. Ambiguous or unknown names fail without changing anything.
"""
import argparse
import datetime as dt
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HOST = "gitgalaxy-io"
WEBROOT = "/var/www/apollo11/"
NGINX = "/etc/nginx/sites-available/gitgalaxy"
BASEURL = "https://gitgalaxy.io/blog/apollo-11/blog/"
MAP_ANCHOR = "map $uri $apollo_robots {"

B, DIM, GRN, RED, YEL, R = "\033[1m", "\033[2m", "\033[32m", "\033[31m", "\033[33m", "\033[0m"


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=kw.pop("timeout", 180), **kw)


def ssh(script, timeout=90):
    return run(["ssh", HOST, script], timeout=timeout)


def posts(repo):
    """Every numbered blog post, as (path, title)."""
    out = []
    for p in sorted((repo / "blog").glob("[0-9]*.md")):
        head = p.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        m = re.search(r'^title:\s*"(.*)"', head, re.M)
        out.append((p, m.group(1) if m else p.stem))
    return out


def find(repo, name):
    """Match a post on its title or file name. Every word given must appear."""
    words = [w for w in re.findall(r"[a-z0-9']+", name.lower()) if w not in {"the", "a", "an", "to", "article", "post"}]
    if not words:
        sys.exit("give some words of the post's name")
    hits = [(p, t) for p, t in posts(repo) if all(w in f"{t} {p.stem}".lower() for w in words)]
    if not hits:
        sys.exit(f'no post matches "{name}". Try --list.')
    if len(hits) > 1:
        sys.exit('"%s" matches %d posts:\n  %s' % (
            name, len(hits), "\n  ".join(f"{t}   ({q.name})" for q, t in hits)))
    return hits[0]


def main():
    ap = argparse.ArgumentParser(description="Publish one Apollo 11 blog post to gitgalaxy.io.")
    ap.add_argument("repo", type=pathlib.Path)
    ap.add_argument("name", nargs="?", help="words from the post's title or file name")
    ap.add_argument("--yes", action="store_true", help="actually publish (without this, only say what would happen)")
    ap.add_argument("--list", action="store_true", help="list the posts and whether each is published")
    a = ap.parse_args()
    repo = a.repo.resolve()
    bundle_py = repo / "tools" / "site_bundle.py"
    if not bundle_py.is_file():
        sys.exit(f"not an apollo11-analysis checkout: {repo}")
    published = set(re.search(r"PUBLISHED = \{(.*?)\}", bundle_py.read_text(), re.S).group(1).replace("'", "").split(", "))

    if a.list or not a.name:
        print(f"{B}Posts{R}  ({len(published)} published)")
        for p, t in posts(repo):
            mark = f"{GRN}live{R}" if p.with_suffix(".html").name in published else f"{DIM}draft{R}"
            print(f"  {mark:16} {t}   {DIM}{p.name}{R}")
        return 0

    path, title = find(repo, a.name)
    page = path.with_suffix(".html").name
    url = BASEURL + page
    md = path.read_text(encoding="utf-8")
    todo, done = [], []
    (done if "> **Sources.**" in md else todo).append("draft notice -> Sources notice")
    (done if page in published else todo).append(f"add {page} to PUBLISHED in tools/site_bundle.py")

    print(f'{B}{title}{R}\n  {DIM}{path.relative_to(repo)}  ->  {url}{R}\n')
    opens = len(re.findall(r"^- \[ \] ", md, re.M))
    if opens:
        print(f'  {YEL}note{R} {opens} unticked item(s) in "Before publishing" (they do not block; the public copy drops that section)')

    # the live page's current robots header, so the plan can say whether step 5 is still owed
    hdr = run(["curl", "-sSI", "--max-time", "20", url], timeout=40).stdout
    indexed = "x-robots-tag" not in hdr.lower()
    live = " 200 " in hdr.split("\n")[0] if hdr else False
    (done if indexed else todo).append("add the page to the droplet's $apollo_robots map, and reload nginx")
    if not live:
        print(f"  {YEL}note{R} {url} did not answer 200; it may not be deployed yet")

    for d in done:
        print(f"  {GRN}done{R}  {d}")
    for t in todo:
        print(f"  {YEL}todo{R}  {t}")
    print(f"  {YEL}todo{R}  rebuild (build_blog.py, site_bundle.py) and rsync to {HOST}:{WEBROOT}")

    if not a.yes:
        print(f'\n{DIM}Nothing changed. To publish, from the repo:{R}\n'
              f'  python3 -I tools/publish_post.py . "{a.name}" --yes')
        return 0

    # ---- 1. the draft notice -------------------------------------------------
    if "> **Sources.**" not in md:
        if "> **Draft.**" not in md:
            sys.exit("no '> **Draft.**' or '> **Sources.**' notice found; publish this one by hand")
        path.write_text(md.replace("> **Draft.**", "> **Sources.**", 1), encoding="utf-8")
        print(f"\n{GRN}1{R} draft notice -> Sources notice")
    else:
        print(f"\n{DIM}1 draft notice already says Sources{R}")

    # ---- 2. PUBLISHED --------------------------------------------------------
    s = bundle_py.read_text()
    if page not in published:
        m = re.search(r"PUBLISHED = \{.*?\}", s, re.S)
        bundle_py.write_text(s[:m.end() - 1] + f", '{page}'" + s[m.end() - 1:])
        print(f"{GRN}2{R} {page} added to PUBLISHED")
    else:
        print(f"{DIM}2 {page} already in PUBLISHED{R}")

    # ---- 3. build ------------------------------------------------------------
    out = pathlib.Path(tempfile.mkdtemp(prefix="apollo11-site-"))
    for step in (["python3", "-I", "tools/build_blog.py", str(repo)],
                 ["python3", "-I", "tools/site_bundle.py", str(repo), str(out)]):
        r = run(step, cwd=repo, timeout=600)
        if r.returncode:
            shutil.rmtree(out, ignore_errors=True)
            sys.exit(f"{RED}{step[2]} failed{R}\n{r.stdout[-2000:]}{r.stderr[-2000:]}")
    pub = out / "blog" / page
    if not pub.is_file():
        shutil.rmtree(out, ignore_errors=True)
        sys.exit(f"{RED}{page} is not in the built bundle{R}")
    body = pub.read_text(encoding="utf-8", errors="replace")
    if "noindex" in body or "GitGalaxy series · draft" in body:
        shutil.rmtree(out, ignore_errors=True)
        sys.exit(f"{RED}the built page still carries a noindex meta or a draft footer; not deploying{R}")
    print(f"{GRN}3{R} rebuilt; the public copy has no noindex meta and no draft footer")

    # ---- 4. deploy -----------------------------------------------------------
    rs = ["rsync", "-az", "--delete", "--chmod=D755,F644", f"{out}/", f"{HOST}:{WEBROOT}"]
    dry = run(rs + ["--dry-run", "--itemize-changes"], timeout=300)
    if dry.returncode:
        shutil.rmtree(out, ignore_errors=True)
        sys.exit(f"{RED}rsync dry run failed{R}\n{dry.stderr[-2000:]}")
    gone = [l for l in dry.stdout.splitlines() if l.startswith("*deleting")]
    if gone:
        print(f"  {YEL}this deploy would delete {len(gone)} file(s):{R}")
        for l in gone[:10]:
            print(f"    {l}")
    r = run(rs, timeout=600)
    shutil.rmtree(out, ignore_errors=True)
    if r.returncode:
        sys.exit(f"{RED}rsync failed{R}\n{r.stderr[-2000:]}")
    print(f"{GRN}4{R} deployed to {HOST}:{WEBROOT}")

    # ---- 5. the robots map ---------------------------------------------------
    entry = f'    /blog/apollo-11/blog/{page} \\"\\";'   # \\" because this lands inside an awk string
    stamp = dt.date.today().isoformat()
    script = f"""set -e
T=$(mktemp)
if grep -q '/blog/apollo-11/blog/{page}' {NGINX}; then echo ALREADY; exit 0; fi
cp -a {NGINX} {NGINX}.bak-{stamp}-{page}
awk '/^map \\$uri \\$apollo_robots/{{print; print "{entry}"; next}} 1' {NGINX} > "$T" \
  && cat "$T" > {NGINX} && rm -f "$T"
if nginx -t >/dev/null 2>&1; then systemctl reload nginx && echo RELOADED; \
else cp -a {NGINX}.bak-{stamp}-{page} {NGINX}; echo ROLLEDBACK; nginx -t 2>&1 | tail -3; exit 1; fi
"""
    r = ssh(script)
    tag = (r.stdout or "").strip().splitlines()[-1] if r.stdout.strip() else ""
    if r.returncode or tag == "ROLLEDBACK":
        sys.exit(f"{RED}5 nginx rejected the change and was rolled back{R}\n{r.stdout}{r.stderr}")
    print(f"{DIM}5 already in the robots map{R}" if tag == "ALREADY" else f"{GRN}5{R} added to the robots map; nginx reloaded")

    # ---- verify against the live server -------------------------------------
    hdr = run(["curl", "-sSI", "--max-time", "20", url], timeout=40).stdout
    page_body = run(["curl", "-sS", "--max-time", "30", url], timeout=60).stdout
    ok_hdr = "x-robots-tag" not in hdr.lower() and " 200 " in hdr.split("\n")[0]
    ok_body = "GitGalaxy series · draft" not in page_body and len(page_body) > 2000
    print(f"\n{B}Live check{R}  {url}")
    print(f"  {GRN+'ok  '+R if ok_hdr else RED+'FAIL'+R} 200 and no X-Robots-Tag (indexable)")
    print(f"  {GRN+'ok  '+R if ok_body else RED+'FAIL'+R} page served, no draft footer")
    print(f"\n{DIM}Not done for you: list the post in site/blog/catalog.yml in the gitgalaxy repo (landing page, feed, sitemap).{R}")
    print(f"\n{DIM}Not done for you: git add/commit/push. Review the diff, then commit:{R}\n"
          f'  git add -A blog tools && git commit -m "Publish: {title}"')
    return 0 if (ok_hdr and ok_body) else 1


if __name__ == "__main__":
    sys.exit(main())
