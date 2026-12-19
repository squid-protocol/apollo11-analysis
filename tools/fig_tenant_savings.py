#!/usr/bin/env python3
"""Blog 08's closing figure: what sharing bought, in words, against the whole 2,048-word budget.

Numbers computed here, from memory/summary.json's own tenants_hist (nothing re-measured):
  words used, with sharing      = cells_used (the post's own "1,737 the lunar module's code uses by name", etc.)
  separate variables wanting a word = sum(tenants * count) over tenants_hist; each count of words with k tenants
    is k separate names that would each need their own word if nothing were shared, so this sum is the demand
    with sharing switched off. Cross-checked two ways: it also equals cells_used + sum((tenants-1) * count), the
    extra words sharing avoided.
  words saved = that sum minus cells_used.
  TOTAL_WORDS = 2,048, the whole erasable memory (same constant as fig_word_size.py; both computers have their
    own separate 2,048-word memory, so each is measured against that one budget, not a combined one).
Usage: python3 -I tools/fig_tenant_savings.py <repo dir>   (reads memory/summary.json, writes
  blog/img/08-tenant-savings.svg)
"""
import json
import sys
from pathlib import Path

TOTAL_WORDS = 2048
W = 720
L, R = 230, 60
BAR, GAP, GROUP = 26, 10, 30
INK, MUTED, GRID = '#1f1f1f', '#5f5f5f', '#e4e4e4'
USED, NEEDED = '#257de0', '#b3261e'

ROWS = [('Luminary099', 'Lunar module (Luminary 099)'), ('Comanche055', 'Command module (Comanche 055)')]


def demand(hist):
    h = {int(k): v for k, v in hist.items()}
    return sum(k * v for k, v in h.items())


def svg(summary):
    data = []
    for pid, lab in ROWS:
        s = summary[pid]
        used = s['cells_used']
        need = demand(s['tenants_hist'])
        saved = need - used
        assert used == s['cells_used'] and need - used == sum((k - 1) * v for k, v in
                                                                {int(a): b for a, b in s['tenants_hist'].items()}.items())
        data.append((lab, used, need, saved))

    xmax = max(TOTAL_WORDS, max(n for _, _, n, _ in data)) * 1.08
    Xf = lambda v: L + (W - L - R) * v / xmax

    ys, y = [], 118
    for _ in data:
        ys.append(y)
        y += 2 * BAR + GAP + GROUP
    axis_bottom = y - GROUP + 4
    H = axis_bottom + 90

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" '
         f'font-size="13" role="img" aria-labelledby="t d">',
         '<title id="t">What sharing bought, in words of erasable memory</title>',
         f'<desc id="d">For each computer, two bars against a dashed line at the full {TOTAL_WORDS:,}-word '
         f'budget: the words actually used by name, with sharing, and the words that would be needed with one '
         f'word per variable and no sharing at all, which exceeds the whole budget for both computers.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="16" y="30" fill="{INK}" font-size="18" font-weight="bold">What sharing bought, in words</text>',
         f'<text x="16" y="52" fill="{MUTED}">Against the whole {TOTAL_WORDS:,}-word erasable memory each '
         f'computer had \u2014 4 KB, the budget from the top of this post.</text>']

    xb = Xf(TOTAL_WORDS)
    o.append(f'<line x1="{xb:.1f}" x2="{xb:.1f}" y1="84" y2="{axis_bottom}" stroke="{INK}" stroke-width="1.5" '
              f'stroke-dasharray="3 4"/>')
    o.append(f'<text x="{xb:.1f}" y="76" text-anchor="middle" fill="{INK}" font-size="13" font-weight="bold">'
              f'all {TOTAL_WORDS:,} words there were</text>')

    for (lab, used, need, saved), yy in zip(data, ys):
        o.append(f'<text x="{L - 12}" y="{yy + BAR + 5}" text-anchor="end" fill="{INK}" font-size="13" '
                  f'font-weight="bold">{lab}</text>')
        # bar 1: needed without sharing (drawn first, behind/above)
        wneed = Xf(need) - L
        o.append(f'<text x="{L - 12}" y="{yy + BAR - 6}" text-anchor="end" fill="{MUTED}" font-size="11">'
                  f'one word per variable</text>')
        o.append(f'<rect x="{L}" y="{yy}" width="{wneed:.1f}" height="{BAR}" rx="3" fill="{NEEDED}">'
                  f'<title>{lab}: {need:,} words needed with no sharing at all</title></rect>')
        o.append(f'<text x="{Xf(need) + 8:.1f}" y="{yy + BAR - 7}" fill="{INK}" font-size="13" font-weight="bold">'
                  f'{need:,} words needed</text>')
        y2 = yy + BAR + GAP
        wused = Xf(used) - L
        o.append(f'<text x="{L - 12}" y="{y2 + BAR - 6}" text-anchor="end" fill="{MUTED}" font-size="11">'
                  f'actually used, shared</text>')
        o.append(f'<rect x="{L}" y="{y2}" width="{wused:.1f}" height="{BAR}" rx="3" fill="{USED}">'
                  f'<title>{lab}: {used:,} words used by name, with sharing ({saved:,} saved)</title></rect>')
        o.append(f'<text x="{Xf(used) + 8:.1f}" y="{y2 + BAR - 7}" fill="{INK}" font-size="13" font-weight="bold">'
                  f'{used:,} words used</text>')
        o.append(f'<text x="{Xf(used) + 8:.1f}" y="{y2 + BAR + 12}" fill="{MUTED}" font-size="11">'
                  f'{saved:,} words saved ({100 * saved / need:.0f}% of the demand, '
                  f'{100 * saved / TOTAL_WORDS:.0f}% of the whole budget)</text>')

    o.append(f'<line x1="{L}" x2="{W - R}" y1="{axis_bottom}" y2="{axis_bottom}" stroke="{GRID}"/>')
    for v in (0, 1000, 2000, 2048, 2800):
        if v == 2048:
            continue
        x = Xf(v)
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{axis_bottom}" y2="{axis_bottom + 6}" stroke="{MUTED}"/>'
                  f'<text x="{x:.1f}" y="{axis_bottom + 22}" text-anchor="middle" fill="{MUTED}" font-size="11">'
                  f'{v:,}</text>')
    o.append(f'<text x="16" y="{axis_bottom + 46}" fill="{MUTED}" font-size="12">'
              f'"One word per variable" counts every name that would need a cell of its own: a word shared by '
              f'three tenants counts as three.</text>')
    o.append(f'<text x="16" y="{axis_bottom + 64}" fill="{MUTED}" font-size="12">'
              f'Both bars pass {TOTAL_WORDS:,} for both computers without sharing \u2014 the named variables alone '
              f'would not have fit in the memory that flew.</text>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    repo = Path(sys.argv[1])
    summary = json.loads((repo / 'memory' / 'summary.json').read_text())
    out = repo / 'blog/img/08-tenant-savings.svg'
    out.write_text(svg(summary) + '\n', encoding='utf-8')
    print(out)
