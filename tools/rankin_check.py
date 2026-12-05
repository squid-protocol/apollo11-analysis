"""Compare our line survival with Rankin (1972) Table 1 'new words' (added or changed since the antecedent release).

For a program X in the same chain as Apollo 11: Rankin's change between X and Apollo 11 = sum of new words of the
releases after the earlier of the two, up to and including the later. Ours = Apollo 11 code lines not present in X,
whole program, code lines on definition A (tools/code_lines.py; the code_lines/kept of line_survival.py's lines_*.json).
Also printed: the same count over code lines inside routines only (lines_*.json inside_routines), the count used
before 2026-12-03; it leaves out erasable assignments and tables, which hold no fixed-memory words. The study chart
(rankin_check/rankin_vs_ours.svg) uses definition A; the post's chart (blog/img/07-rankin.svg) uses inside routines.
usage: python3 -I tools/rankin_check.py <repo dir>   (prints markdown, writes rankin_check/comparison.csv and both charts)
"""
import csv, json, sys
from pathlib import Path
R = Path(sys.argv[1])
rows = list(csv.DictReader(open(R / 'rankin_check/rankin_table1.csv')))
chain = {'CM': ['Colossus237', 'Colossus249', 'Comanche045', 'Comanche055', 'Comanche067', 'Comanche072'],
         'LM': ['Sundance306ish', 'Luminary069', 'Luminary099', 'Luminary116', 'Luminary131', 'Luminary178']}
recon = {'Sundance306ish': 'reconstruction, checksums not confirmed', 'Comanche045': 'reconstruction, checksums match',
         'Comanche067': 'reconstruction, checksums match', 'Comanche072': 'reconstruction, checksums match',
         'Luminary178': 'reconstruction, checksums match'}
new = {r['virtual_agc_program']: int(r['new_words']) for r in rows if r['virtual_agc_program']}
rel = {r['virtual_agc_program']: (r['release'], r['apollo_mission']) for r in rows if r['virtual_agc_program']}
out = []
for craft, ch in chain.items():
    base = ch.index('Comanche055' if craft == 'CM' else 'Luminary099')
    for i, p in enumerate(ch):
        if i == base: continue
        lo, hi = sorted((i, base))
        rk = sum(new[q] for q in ch[lo + 1:hi + 1])
        d = 'earlier_missions' if i < base else 'later_missions'
        j = json.load(open(R / d / f'lines_{p}.json'))
        ours = j['code_lines'] - j['kept']
        ji = j['inside_routines']; ours_in = ji['code_lines'] - ji['kept']
        out.append(dict(craft=craft, apollo=rel[p][1], program=p, rankin_release=rel[p][0], source=recon.get(p, 'original listing'),
                        rankin_new_words_between=rk, ours_apollo11_lines_not_present=ours, ratio=round(ours / rk, 2),
                        ours_inside_routines=ours_in, ratio_inside_routines=round(ours_in / rk, 2)))
with open(R / 'rankin_check/comparison.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print('| Craft | Apollo | Program (Rankin release) | Source | Rankin: words added or changed between it and Apollo 11 | Ours: Apollo 11 code lines not present | ours / Rankin | inside routines only: ours, ours / Rankin |')
print('|---|---|---|---|---|---|---|---|')
for o in out:
    print(f"| {o['craft']} | {o['apollo']} | {o['program']} ({o['rankin_release']}) | {o['source']} | {o['rankin_new_words_between']:,} | {o['ours_apollo11_lines_not_present']:,} | {o['ratio']} | {o['ours_inside_routines']:,}, {o['ratio_inside_routines']} |")

# charts: ours vs Rankin, log-log, one dot per program, y = x reference line.
# rankin_check/rankin_vs_ours.svg plots whole-program lines (definition A); blog/img/07-rankin.svg, the post's chart,
# plots code lines inside routines, the count post 12 reports. Comanche 045 (rebuilt from Apollo 11's program) and
# Sundance (unconfirmed reconstruction) are left out of the check, as the post says: drawn grey, labeled, not in the band.
import math
LEFT_OUT = {'Comanche045': 'left out: rebuilt from Apollo 11', 'Sundance306ish': 'left out: unconfirmed reconstruction'}


def chart(key, ylabel, path, offsets=None):
    W, H, x0, x1, y0, y1 = 640, 490, 80, 600, 76, 416
    lo, hi = 80, 20000
    P = lambda v, a, b: a + (b - a) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    X = lambda v: P(v, x0, x1); Y = lambda v: P(v, y1, y0)
    col = {'CM': '#2a6db0', 'LM': '#b5651d'}
    kept = [o for o in out if o['program'] not in LEFT_OUT]
    rlo = min(o[key] / o['rankin_new_words_between'] for o in kept)
    rhi = max(o[key] / o['rankin_new_words_between'] for o in kept)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" font-size="12">',
           f'<rect width="{W}" height="{H}" fill="#fff"/>',
           '<text x="20" y="24" font-size="15" font-weight="bold" fill="#222">Our count vs MIT\'s own 1972 count</text>',
           '<text x="20" y="42" fill="#666">Change between each program and Apollo 11. Dashed line = equal counts (y = x); the units differ</text>',
           f'<text x="20" y="58" fill="#666">(lines vs words), so the test is the same size. Shaded: {rlo:.2f} to {rhi:.2f} times, the programs checked.</text>']
    for v in (100, 300, 1000, 3000, 10000):
        svg.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{y0}" y2="{y1}" stroke="#eee"/><text x="{X(v):.1f}" y="{y1 + 16}" text-anchor="middle" fill="#777">{v:,}</text>')
        svg.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#eee"/><text x="{x0 - 6}" y="{Y(v) + 4:.1f}" text-anchor="end" fill="#777">{v:,}</text>')
    # band between y = rlo * x and y = rhi * x, clipped to the plot box
    band = [(v, v * rlo) for v in (lo, hi / rlo)] + [(v, v * rhi) for v in (hi / rhi, lo)]
    pts = ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in band)
    svg.append(f'<clipPath id="plot"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath>')
    svg.append(f'<polygon points="{pts}" fill="#e8e8e8" clip-path="url(#plot)"/>')
    svg.append(f'<line x1="{X(lo):.1f}" y1="{Y(lo):.1f}" x2="{X(hi):.1f}" y2="{Y(hi):.1f}" stroke="#999" stroke-dasharray="5 4"/>')
    svg.append(f'<text x="{(x0 + x1) / 2}" y="{y1 + 36}" text-anchor="middle" fill="#444">Rankin 1972: words added or changed between the release and Apollo 11 (log scale)</text>')
    svg.append(f'<text transform="translate(22 {(y0 + y1) / 2}) rotate(-90)" text-anchor="middle" fill="#444">{ylabel} (log scale)</text>')
    lab_off = {'Colossus237': (8, -6), 'Colossus249': (-10, 20), 'Comanche045': (10, 4), 'Comanche067': (10, 14), 'Comanche072': (10, 4),
               'Sundance306ish': (-10, 22), 'Luminary069': (10, 20), 'Luminary116': (10, 12), 'Luminary131': (-8, -8), 'Luminary178': (-8, -8)} | (offsets or {})
    for o in out:
        x, y = X(o['rankin_new_words_between']), Y(o[key])
        rec = o['source'] != 'original listing'; dx, dy = lab_off.get(o['program'], (8, 4))
        out_ = LEFT_OUT.get(o['program'])
        stroke = '#aaa' if out_ else col[o['craft']]
        fill = '#fff' if (rec or out_) else col[o['craft']]
        name = f'{o["program"].replace("306ish", " 306")} (A{o["apollo"]})'
        if out_:   # reason on a second line
            name += f'<tspan x="{x + dx:.1f}" dy="13">{out_}</tspan>'
        svg.append(f'<g><title>{o["program"]} (Apollo {o["apollo"]}): Rankin {o["rankin_new_words_between"]:,}, ours {o[key]:,}{"; " + out_ if out_ else ""}</title>'
                   f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{fill}" stroke="{stroke}" stroke-width="2"{" stroke-dasharray=\"2 2\"" if out_ else ""}/>'
                   f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{"end" if dx < 0 else "start"}" fill="{"#888" if out_ else "#222"}" font-size="11">{name}</text></g>')
    ly = H - 14
    svg.append(f'<rect x="{x0}" y="{ly - 10}" width="11" height="11" fill="{col["CM"]}"/><text x="{x0 + 16}" y="{ly}" fill="#222">Command module</text>')
    svg.append(f'<rect x="{x0 + 130}" y="{ly - 10}" width="11" height="11" fill="{col["LM"]}"/><text x="{x0 + 146}" y="{ly}" fill="#222">Lunar module</text>')
    svg.append(f'<circle cx="{x0 + 255}" cy="{ly - 4}" r="5" fill="#fff" stroke="#444" stroke-width="2"/><text x="{x0 + 266}" y="{ly}" fill="#222">hollow: reconstructed source</text>')
    svg.append(f'<circle cx="{x0 + 445}" cy="{ly - 4}" r="5" fill="#fff" stroke="#aaa" stroke-width="2" stroke-dasharray="2 2"/><text x="{x0 + 456}" y="{ly}" fill="#888">grey: left out</text>')
    svg.append('</svg>')
    path.write_text('\n'.join(svg))


chart('ours_apollo11_lines_not_present', 'Ours: Apollo 11 code lines not present', R / 'rankin_check/rankin_vs_ours.svg',
      offsets={'Comanche045': (8, 22), 'Comanche067': (10, 4)})
chart('ours_inside_routines', 'Ours: Apollo 11 code lines inside routines not present', R / 'blog/img/07-rankin.svg')
