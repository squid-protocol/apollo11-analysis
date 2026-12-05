#!/usr/bin/env python3
"""Draw post 04's sine-error chart: how far each recipe for sin(x) strays, 0 to 90 degrees.

Usage: python3 -I tools/sine_chart.py <repo root>  -> blog/img/15-sine-error.svg

Recipes (the same ones as the post's "why only three terms" table):
- 1 to 4 textbook (Taylor) terms of sin(pi*y/2), y = angle/90, ordinary 64-bit arithmetic;
- the AGC's three constants (FIXED-FIXED_CONSTANT_POOL.agc C1/2, C3/2, C5/2, doubled), 64-bit arithmetic;
- the same as the machine ran it: constants and every product cut to 14 bits (tools/post4/spsin_machine.py),
  on every input word below the overflow point (88.6 degrees).
Each curve is the worst error inside each 1-degree band, so the log scale never meets an exact zero.
The sine is odd, so -90..0 mirrors 0..90. The script stops if the worst errors drift from the post's table.
"""
import math, pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
STEP = 1 / 16384  # one step of a single word

def taylor(y, n):
    x = math.pi * y / 2
    return sum((-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1) for k in range(n))

def agc(y):
    c1, c3, c5 = .7853134, -.3216147, .0363551
    return 2 * (c1 * y + c3 * y ** 3 + c5 * y ** 5)

def tz(v, d):
    return int(v / d) if v >= 0 else -int(-v / d)

def machine():  # tools/post4/spsin_machine.py, input X scaled at pi (half-turns)
    C1, C3, C5 = 12867, -5269, 596
    out = []
    for X in range(0, 8192):
        t = 2 * X
        sq = tz(t * t, 16384)
        a = tz(sq * C5, 16384) + C3
        a = tz(a * sq, 16384) + C1
        r = tz(2 * a * t, 16384)
        if r >= 16384:
            continue  # overflow: the routine returns its largest value instead
        deg = X / 16384 * 180
        out.append((deg, abs(r / 16384 - math.sin(math.radians(deg)))))
    return out

def banded(points):
    w = {}
    for deg, e in points:
        b = min(int(deg), 89)
        w[b] = max(w.get(b, 0), e)
    return sorted((b + .5, e) for b, e in w.items())

grid = [i / 20000 for i in range(20001)]  # y from 0 to 1 (0 to 90 degrees)
series = []
for n in range(1, 5):
    pts = [(y * 90, abs(taylor(y, n) - math.sin(math.pi * y / 2))) for y in grid]
    series.append((f'{n} textbook term' + ('s' if n > 1 else ''), pts))
series.append(("3 terms, the AGC's constants", [(y * 90, abs(agc(y) - math.sin(math.pi * y / 2))) for y in grid]))
series.append(('the same, as the machine ran it', machine()))

# the post's table (worst error): stop if the chart would disagree with it
expect = [0.571, 0.0752, 0.00452, 0.000157, 0.000108, 0.000254]
for (name, pts), want in zip(series, expect):
    got = max(e for _, e in pts)
    assert abs(got - want) / want < 0.02, (name, got, want)

W, H = 940, 520
L, R, T, B = 90, 650, 80, 450
YMIN, YMAX = -6, 0  # log10 error

def px(deg): return L + deg / 90 * (R - L)
def py(e): return B - (math.log10(max(e, 10 ** YMIN)) - YMIN) / (YMAX - YMIN) * (B - T)

GREY, AGC = '#767676', '#5b3fc4'
style = [(GREY, '2', ''), (GREY, '2', ''), (GREY, '2', ''), (GREY, '2', ''), (AGC, '2.5', ''), (AGC, '2.5', '6 4')]
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia,serif" font-size="13" role="img" '
     f'aria-label="Worst error of each sine recipe by angle. Each textbook term cuts the error about tenfold or more; the AGC\'s three fitted terms beat four textbook terms and stay within about two steps of a word, about four as the machine ran them.">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>',
     '<text x="20" y="26" font-size="15" font-weight="bold" fill="#222">How far each recipe for the sine strays, 0 to 90 degrees</text>',
     '<text x="20" y="46" fill="#555">Worst error within each degree, on a log scale; each gridline is ten times the one below. Negative angles mirror these.</text>']
for k in range(YMIN, YMAX + 1):
    y = py(10 ** k)
    s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="#e6e6e6"/>')
    lab = {0: '1', -1: '0.1', -2: '0.01', -3: '0.001', -4: '0.0001', -5: '0.00001', -6: '0.000001'}[k]
    s.append(f'<text x="{L - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#777" font-size="12">{lab}</text>')
for d in range(0, 91, 15):
    s.append(f'<text x="{px(d):.1f}" y="{B + 20}" text-anchor="middle" fill="#777" font-size="12">{d}°</text>')
s.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="#999"/>')
s.append(f'<text x="{(L + R) / 2}" y="{B + 42}" text-anchor="middle" fill="#555" font-size="12">angle</text>')
s.append(f'<text x="22" y="{(T + B) / 2}" fill="#555" font-size="12" transform="rotate(-90 22 {(T + B) / 2})" text-anchor="middle">error</text>')
# one step of a word
ys = py(STEP)
s.append(f'<line x1="{L}" y1="{ys:.1f}" x2="{R}" y2="{ys:.1f}" stroke="#222" stroke-dasharray="2 3"/>')
ends = []
for (name, pts), (col, wid, dash) in zip(series, style):
    pts = banded(pts)
    d = ' '.join(f'{"M" if i == 0 else "L"}{px(a):.1f},{py(e):.1f}' for i, (a, e) in enumerate(pts))
    extra = f' stroke-dasharray="{dash}"' if dash else ''
    s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wid}" stroke-linejoin="round"{extra}/>')
    ends.append([py(pts[-1][1]), name, col, max(e for _, e in pts)])
# direct labels at the right, nudged apart
ends.sort()
for i in range(1, len(ends)):
    ends[i][0] = max(ends[i][0], ends[i - 1][0] + 30)
for y, name, col, worst in ends:
    bold = ' font-weight="bold"' if col == AGC else ''
    steps = float(f'{worst / STEP:.2g}')
    dash = ' stroke-dasharray="6 4"' if name.startswith('the same') else ''
    s.append(f'<line x1="{R + 10}" y1="{y:.1f}" x2="{R + 32}" y2="{y:.1f}" stroke="{col}" stroke-width="2.5"{dash}/>')
    s.append(f'<text x="{R + 40}" y="{y + 4:.1f}" fill="#222"{bold}>{name}</text>')
    s.append(f'<text x="{R + 40}" y="{y + 19:.1f}" fill="#666" font-size="12">worst {worst:.2g}, about {steps:,.0f} steps</text>')
s.append(f'<text x="20" y="{H - 14}" fill="#666" font-size="12">Errors under 0.000001 sit on the bottom line. The machine curve stops at 88.6°, where the routine catches the overflow and returns its largest value.</text>')
s.append(f'<text x="{L + 6}" y="{ys + 16:.1f}" fill="#222" font-size="12" stroke="#fff" stroke-width="4" paint-order="stroke">one step of a word (1/16,384)</text>')  # drawn last, over the curves
s.append('</svg>')
out = root / 'blog' / 'img' / '15-sine-error.svg'
out.write_text('\n'.join(s) + '\n')
print(out.relative_to(root))
