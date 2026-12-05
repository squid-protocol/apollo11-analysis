#!/usr/bin/env python3
"""Draw figures/4_file_overlap.png from figures/4_file_overlap_chart.json (written by tools/chart_gen.py).

The JSON holds a chart component; this reads its data rows ({file, pct, c, l}) and draws the same bar chart
as a PNG with matplotlib, so the picture and the data cannot drift apart again.

Usage: python3 -I tools/fig4_png.py <repo root>
"""
import pathlib, re, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
src = (root / 'figures' / '4_file_overlap_chart.json').read_text()
rows = [(f, int(p), int(c), int(l)) for f, p, c, l in
        re.findall(r"\{file:'([^']*)', pct:(\d+), c:(\d+), l:(\d+)\}", src)]
if not rows:
    sys.exit('no data rows found in 4_file_overlap_chart.json')
high = sum(1 for r in rows if r[1] >= 90)

BLUE, GREY, TEXT, SUB = '#2b7bd6', '#c4c4b8', '#222222', '#666666'
fig, ax = plt.subplots(figsize=(10, 0.25 * len(rows) + 1.6), dpi=130)
y = range(len(rows))
ax.barh(list(y), [r[1] for r in rows], color=[BLUE if r[1] >= 90 else GREY for r in rows], height=0.78)
for i, (f, p, c, l) in enumerate(rows):
    ax.text(max(p, 0.4) + 1, i, f'{p}%  ({c} / {l})', va='center', fontsize=9, color=SUB)
ax.set_yticks(list(y)); ax.set_yticklabels([r[0] for r in rows], fontsize=9, color=TEXT)
ax.set_ylim(len(rows) - 0.4, -0.6)
ax.set_xlim(0, 125); ax.set_xticks([0, 50, 100]); ax.set_xticklabels(['0%', '50%', '100%'], color=SUB)
ax.xaxis.tick_top(); ax.tick_params(length=0)
ax.grid(axis='x', color='#e6e6e6'); ax.set_axisbelow(True)
for s in ax.spines.values():
    s.set_visible(False)
big = [r for r in rows if r[0] in ('P20-P25', 'P30, P37', 'P40-P47', 'P51-P53')]
fig.suptitle(f'{high} of {len(rows)} files share 90% or more of their routine names', x=0.01, ha='left', fontsize=13, color=TEXT)
fig.text(0.01, 0.955, f'Comanche055 vs Luminary099, each file both contain. Four mission-program files (P20-P25, P30/P37, P40-P47, P51-P53) '
         f'share {min(r[1] for r in big)}% to {max(r[1] for r in big)}%.', ha='left', fontsize=9.5, color=SUB)
fig.text(0.01, 0.017, 'Share = routine names in both programs / routine names in either. Blue: 90% or more. '
         'In brackets: routines in Comanche / Luminary.', fontsize=8.5, color=SUB)
fig.text(0.01, 0.004, 'Source: Virtual AGC b2608ca, GitGalaxy fbe02c1647.', fontsize=8.5, color=SUB)
fig.tight_layout(rect=(0, 0.03, 1, 0.95))
out = root / 'figures' / '4_file_overlap.png'
fig.savefig(out)
print(out.relative_to(root), len(rows), 'files,', high, 'at >= 90%')
