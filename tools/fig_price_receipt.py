#!/usr/bin/env python3
"""Math Against the Clock's hero figure: the conic routines' own price list, against the two-second beat.

Every number is a routine's own header comment in Luminary 099, quoted in the post's price table; nothing here
is measured or modelled. The comments all say "approximately", and they price computing time on an otherwise
idle machine, not clock time:
  Kepler        .061 s + .083 s per try + .065 s   CONIC_SUBROUTINES.agc:95-96
  Lambert       .105 s + .205 s per try + .069 s   CONIC_SUBROUTINES.agc:192-193
  time-theta    .292 s                             CONIC_SUBROUTINES.agc:311
  time-radius   .363 s                             CONIC_SUBROUTINES.agc:420
  apsides       .103 s                             CONIC_SUBROUTINES.agc:537
Try counts drawn: Kepler at 1 and at its own cap of 20 (ITERCTR set at :612-615); Lambert at 1, at the 5 it gets
when SERVICER's beat is running and at the 20 it gets when the beat is off (SETITCTR, ORBITAL_INTEGRATION.agc:866-874).
The vertical line is the two-second navigation beat, READACCS booking itself again every 200 centiseconds
(SERVICER.agc:82, 106-109). That line is clock time, not computing time: the post's text makes the distinction.
Only one bar crosses it, and it is drawn in red for that reason.
Type is 14 px or larger on a 720-wide drawing so it stays readable in the article column and in print.
Writes blog/img/16-price-receipt.svg. Usage: python3 -I tools/fig_price_receipt.py REPO_ROOT
"""
import sys
from pathlib import Path

W, L, R = 720, 196, 76
TOP = 108                                # first bar's top
BAR, GAP, GROUP = 24, 10, 16             # bar height, gap between bars, extra gap between groups
BEAT = 2.0                               # seconds of clock time between READACCS passes
XMAX = 4.6                               # seconds, axis top
BLUE, RED, INK, MUTED, GRID = '#2563c9', '#b3261e', '#1f1f1f', '#5f5f5f', '#e4e4e4'

KEP_IN, KEP_TRY, KEP_OUT = 0.061, 0.083, 0.065
LAM_IN, LAM_TRY, LAM_OUT = 0.105, 0.205, 0.069
kep = lambda n: KEP_IN + n * KEP_TRY + KEP_OUT
lam = lambda n: LAM_IN + n * LAM_TRY + LAM_OUT

# (group, label, seconds, note shown on hover)
ROWS = [
    ('One price, every time', 'Apsides', 0.103, 'How high and how low does this orbit go?'),
    ('One price, every time', 'Time-theta', 0.292, 'How long to travel this far around the orbit?'),
    ('One price, every time', 'Time-radius', 0.363, 'How long to reach this distance from the center?'),
    ('A price for each try', 'Kepler, 1 try', kep(1), 'Where will the spacecraft be after this much time?'),
    ('A price for each try', 'Kepler, 20 tries', kep(20), 'Kepler\u2019s own cap: it takes what it has and stops'),
    ('A price for each try', 'Lambert, 1 try', lam(1), 'What velocity gets me there in this much time?'),
    ('A price for each try', 'Lambert, 5 tries', lam(5), 'The cap while SERVICER\u2019s two-second beat is running'),
    ('A price for each try', 'Lambert, 20 tries', lam(20), 'The cap with the beat off, and the promise in the header'),
]


def svg():
    ys, y, last = [], TOP, None
    for g, *_ in ROWS:
        if last is not None and g != last:
            y += GROUP
        ys.append(y)
        y += BAR + GAP
        last = g
    axis = y - GAP + 12
    H = axis + 86
    X = lambda s: L + (W - L - R) * s / XMAX

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui, sans-serif" '
         f'font-size="14" role="img" aria-labelledby="t d">',
         '<title id="t">What each orbit routine cost, in seconds of computing</title>',
         '<desc id="d">Horizontal bars of the prices the routines state in their own header comments. Apsides costs '
         '0.10 seconds, time-theta 0.29 and time-radius 0.36, each a single fixed price. Kepler costs 0.21 seconds for '
         'one try and 1.79 seconds at its cap of twenty. Lambert costs 0.38 seconds for one try, 1.20 seconds at the '
         'five tries it gets while the navigation beat is running, and 4.27 seconds at the twenty it gets when the beat '
         'is off. A line marks the two seconds of clock time between navigation passes. Only Lambert at twenty tries '
         'crosses it, at more than twice the beat.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="16" y="34" fill="{INK}" font-size="19" font-weight="700">The routines priced themselves, '
         f'in seconds</text>',
         f'<text x="16" y="58" fill="{MUTED}" font-size="14">Each price is the routine\u2019s own header comment. '
         f'One costs more than twice the beat it shared.</text>']

    # beat line, drawn under the bars
    xb = X(BEAT)
    o.append(f'<line x1="{xb:.1f}" x2="{xb:.1f}" y1="{TOP - 30}" y2="{axis}" stroke="{INK}" stroke-width="1.5" '
             f'stroke-dasharray="3 4"/>')
    o.append(f'<text x="{xb + 6:.1f}" y="{TOP - 36}" fill="{INK}" font-size="14" font-weight="700">'
             f'one navigation beat</text>')
    o.append(f'<text x="{xb + 6:.1f}" y="{TOP - 18}" fill="{MUTED}" font-size="14">2 s of clock time</text>')

    seen = set()
    for (g, lab, sec, note), yy in zip(ROWS, ys):
        if g not in seen:
            seen.add(g)
            o.append(f'<text x="16" y="{yy - 8}" fill="{MUTED}" font-size="14">{g}</text>')
        colour = RED if sec > BEAT else BLUE
        o.append(f'<text x="{L - 12}" y="{yy + BAR - 7}" text-anchor="end" fill="{INK}" font-size="14">{lab}</text>')
        o.append(f'<rect x="{L}" y="{yy}" width="{X(sec) - L:.1f}" height="{BAR}" rx="3" fill="{colour}">'
                 f'<title>{lab}: {sec:.3f} s \u2014 {note}</title></rect>')
        o.append(f'<text x="{X(sec) + 8:.1f}" y="{yy + BAR - 7}" fill="{INK}" font-size="14" '
                 f'font-weight="{"700" if sec > BEAT else "400"}" stroke="#ffffff" stroke-width="4" '
                 f'paint-order="stroke" stroke-linejoin="round">{sec:.2f} s</text>')

    o.append(f'<line x1="{L}" x2="{W - R}" y1="{axis}" y2="{axis}" stroke="{GRID}"/>')
    for s in (0, 1, 2, 3, 4):
        x = X(s)
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{axis}" y2="{axis + 6}" stroke="{MUTED}"/>'
                 f'<text x="{x:.1f}" y="{axis + 24}" text-anchor="middle" fill="{MUTED}" font-size="14">'
                 f'{s} s</text>')
    o.append(f'<text x="16" y="{axis + 54}" fill="{MUTED}" font-size="14">Computing time on an otherwise idle '
             f'machine. Every price in the code says \u201capproximately\u201d.</text>')
    o.append(f'<text x="16" y="{axis + 74}" fill="{MUTED}" font-size="14">Source: the header comments of '
             f'CONIC_SUBROUTINES.agc in Luminary 099 (Virtual AGC b2608ca).</text>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]) / 'blog/img/16-price-receipt.svg'
    out.write_text(svg() + '\n', encoding='utf-8')
    print(out)
