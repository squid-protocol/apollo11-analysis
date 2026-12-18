"""Two small explainer figures, our own drawing, numbers computed here and checked against the posts' text.
  blog/img/09-word-63545.svg  post 09 (A Computer Inside the Computer): the interpretive word 63545 taken apart.
  blog/img/15-step-ruler.svg  post 15 (Every Bit Had a Price): range against precision, and the smallest step at each scale.
usage: python3 -I tools/word_figures.py <repo dir>
Sources: word 63545 = KEPLOOP DLOAD DSQ, Luminary099/CONIC_SUBROUTINES.agc:711 (also 5 times in Luminary099.binsource,
one per DLOAD DSQ line); opcodes DLOAD 031, DSQ 060 (yaYUL/Pass.c interpretive table); unpacking in INTERPRETER.agc
NEWOPS (low 7 bits = first op, EDOP = second). Scales: INTEGRATION_INITIALIZATION.agc:120-133, SERVICER.agc:1065."""
import sys
from pathlib import Path

R = Path(sys.argv[1])
FONT = 'font-family="Georgia,serif"'
INK, SOFT, FAINT = '#222', '#555', '#777'
SIGN, HI, LO = '#9a9a9a', '#00b894', '#8a5cc7'   # neutral sign bit; two field hues that are neither CM blue nor LM orange


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def text(x, y, s, size=13, fill=INK, anchor='start', bold=False, family=None):
    b = ' font-weight="bold"' if bold else ''
    f = f' font-family="{family}"' if family else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{b}{f}>{s}</text>'


def sup(base, exp):
    return f'{esc(base)}<tspan font-size="0.72em" dy="-6">{exp}</tspan><tspan dy="6"> </tspan>'


MONO = 'DejaVu Sans Mono,Menlo,Consolas,monospace'

# ---------------------------------------------------------------- figure 1: the word 63545
WORD = 0o63545
bits = [(WORD >> (14 - i)) & 1 for i in range(15)]            # bit 15 (sign) first
flip = [1 - b for b in bits]
comp = (~WORD) & 0o77777
assert comp == 0o14232
hi_field, lo_field = (comp >> 7) & 0o177, comp & 0o177
assert (hi_field, lo_field) == (0o61, 0o32)
assert (hi_field - 1, lo_field - 1) == (0o60, 0o31)            # DSQ, DLOAD (yaYUL Pass.c)

W, B, G = 760, 34, 4          # width, bit box size, gap between boxes
x0 = 130
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 616" {FONT} font-size="13" role="img" '
     'aria-label="The word 63545 taken apart into DLOAD and DSQ">', f'<rect width="{W}" height="616" fill="#fff"/>',
     text(20, 26, 'One word, two instructions: taking 63545 apart', 15, bold=True),
     text(20, 46, 'KEPLOOP  DLOAD  DSQ, the first line of the Kepler loop (Luminary 099, CONIC_SUBROUTINES.agc, line 711)', 13, SOFT)]


def step_label(n, y, line1, line2=''):
    o.append(f'<circle cx="34" cy="{y - 5}" r="12" fill="{INK}"/>')
    o.append(text(34, y, str(n), 13, '#fff', 'middle', True))
    o.append(text(54, y, line1, 13, INK, bold=True))
    if line2:
        o.append(text(54, y + 18, line2, 13, SOFT))


def row(y, bs, xs, colors, digit_groups=None, digit_y=None):
    for b, x, c in zip(bs, xs, colors):
        o.append(f'<rect x="{x}" y="{y}" width="{B}" height="{B}" rx="3" fill="{c}" stroke="#bbb"/>')
        ink = '#fff' if c not in ('#fff', '#f4f4f4') else INK
        o.append(text(x + B / 2, y + B / 2 + 6, str(b), 17, ink, 'middle', family=MONO))
    if digit_groups:
        for d, (a, z) in digit_groups:
            o.append(f'<path d="M{xs[a]} {digit_y + 8} V{digit_y + 12} H{xs[z] + B} V{digit_y + 8}" fill="none" stroke="#999"/>')
            o.append(text((xs[a] + xs[z] + B) / 2, digit_y, d, 20, INK, 'middle', True, MONO))


# steps 1 and 2: octal digits over groups of three bits
plain_x = [x0 + i * (B + G) + (i // 3) * 10 for i in range(15)]
groups = [(0, 2), (3, 5), (6, 8), (9, 11), (12, 14)]
step_label(1, 84, 'The word as the listing prints it, in octal: each digit stands for three bits (0 or 1)')
o.append(text(x0 - 12, 148, '63545', 13, SOFT, 'end'))
o.append(text(x0 - 12, 164, 'as printed', 12, FAINT, 'end'))
row(130, bits, plain_x, ['#f4f4f4'] * 15, list(zip('63545', groups)), 118)
o.append(text(plain_x[0] + B / 2, 184, 'sign 1: negative,', 12, SOFT, 'middle'))
o.append(text(plain_x[0] + B / 2, 198, 'a pair of operations', 12, SOFT, 'middle'))

step_label(2, 232, 'Flip every bit: each 0 becomes 1 and each 1 becomes 0')
o.append(text(x0 - 12, 296, '14232', 13, SOFT, 'end'))
o.append(text(x0 - 12, 312, 'flipped', 12, FAINT, 'end'))
row(278, flip, plain_x, ['#f4f4f4'] * 15, list(zip(f'{comp:05o}', groups)), 266)

# step 3: regroup as sign + 7 + 7
split_x = [plain_x[0]] + [plain_x[0] + B + 26 + i * (B + G) for i in range(7)] + \
          [plain_x[0] + B + 26 + 7 * (B + G) + 22 + i * (B + G) for i in range(7)]
cols = [SIGN] + [HI] * 7 + [LO] * 7
step_label(3, 352, 'Split the 15 bits: the sign, then two fields of 7 bits each')
row(370, flip, split_x, cols)
hx, lx = (split_x[1] + split_x[7] + B) / 2, (split_x[8] + split_x[14] + B) / 2
o.append(text(split_x[0] + B / 2, 424, 'sign', 12, SOFT, 'middle'))
o.append(text(hx, 424, f'{hi_field:03o} in octal', 14, INK, 'middle', True))
o.append(text(lx, 424, f'{lo_field:03o} in octal', 14, INK, 'middle', True))
for cx, v in ((hx, hi_field), (lx, lo_field)):
    b7 = f'{v:07b}'
    o.append(text(cx, 442, f'read in threes from the right: {b7[0]} | {b7[1:4]} | {b7[4:]}', 12, SOFT, 'middle'))

# step 4: minus one, names
step_label(4, 486, 'Subtract one from each field (codes are stored plus one, so that 000 is free to mean EXIT)')
for cx, val, name, what, when, col in ((hx, hi_field - 1, 'DSQ', 'square it', 'runs second', HI),
                                       (lx, lo_field - 1, 'DLOAD', 'load X', 'runs first', LO)):
    o.append(f'<rect x="{cx - 118}" y="508" width="236" height="86" rx="6" fill="#fff" stroke="{col}" stroke-width="3"/>')
    o.append(text(cx, 540, f'{val:03o}  =  {name}', 20, INK, 'middle', True))
    o.append(text(cx, 562, what, 14, INK, 'middle'))
    o.append(text(cx, 582, f'{when} (the {"left" if col == HI else "right"}-hand field)', 12, SOFT, 'middle'))
o.append('</svg>')
out1 = R / 'blog' / 'img' / '09-word-63545.svg'
out1.write_text('\n'.join(o) + '\n')
print(out1)

# ---------------------------------------------------------------- figure 2: the ruler of steps
import math

# (scale exponent k in meters, bits for the size, the post's wording of the step, what it is, range wording)
MARKS = [
    (18, 28, 'about 1 mm', 'drift from the ellipse, near the Moon', None),
    (24, 28, 'about 6 cm', 'landing position, two words', 'about 16,800 km'),
    (27, 28, '0.5 m', 'position near the Moon, two words', 'about 134,000 km'),
    (29, 28, '2 m', 'position near the Earth, two words', 'about 537,000 km'),
    (24, 14, '1,024 m', 'landing position in one word', 'about 16,800 km'),
]
# check each against the post's numbers: step = scale / 2^bits; range = scale
steps = [2 ** k / 2 ** n for k, n, *_ in MARKS]
assert abs(steps[0] - 0.001) < 0.00005 and steps[1] == 0.0625 and steps[2] == 0.5 and steps[3] == 2 and steps[4] == 1024
assert steps[2] / steps[0] == 512
assert round(2 ** 18 / 1e3) == 262                              # the drift's range, in the left arrow's example
assert round(2 ** 24 / 1e5) * 100 == 16800 and round(2 ** 27 / 1e6) * 1000 == 134000 and round(2 ** 29 / 1e6) * 1000 == 537000

DY = 96                      # room above the ruler for the scale-versus-precision arrows
W, H = 900, 412 + DY
L0, L1, AX = -3.5, 3.5, 236 + DY
px0, px1 = 70, 860


def X(v):
    return px0 + (math.log10(v) - L0) / (L1 - L0) * (px1 - px0)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" {FONT} font-size="13" role="img" '
     'aria-label="Range against precision: the smallest step one number can take at each scale">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
     text(20, 26, 'Range or precision: the same bits cannot buy both', 15, bold=True),
     text(20, 46, 'Each mark below is one stored quantity; its step is the scale divided by 2 to the number of bits for its size '
          '(14 in one word, 28 in two)', 13, SOFT)]
# the tug of war: one centre, two arrows pulling apart, an example under each
cx, ay = (px0 + px1) / 2, 92
o.append('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">'
         f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>')
o.append(f'<line x1="{cx - 14:.1f}" y1="{ay}" x2="{px0 + 4}" y2="{ay}" stroke="{INK}" stroke-width="2.5" marker-end="url(#ah)"/>')
o.append(f'<line x1="{cx + 14:.1f}" y1="{ay}" x2="{px1 - 4}" y2="{ay}" stroke="{INK}" stroke-width="2.5" marker-end="url(#ah)"/>')
o.append(f'<circle cx="{cx:.1f}" cy="{ay}" r="9" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
o.append(text(cx, ay - 18, 'the same 28 bits', 13, SOFT, 'middle'))
o.append(text(px0, ay - 14, 'Smaller scale: more precision, less range', 14, INK, 'start', True))
o.append(text(px0, ay + 24, 'drift near the Moon: 1 mm steps, but nothing past 262 km', 13, SOFT))
o.append(text(px1, ay - 14, 'Bigger scale: more range, less precision', 14, INK, 'end', True))
o.append(text(px1, ay + 24, 'position near the Earth: 537,000 km of room, in 2 m steps', 13, SOFT, 'end'))
o.append(f'<line x1="20" y1="{ay + 46}" x2="{W - 20}" y2="{ay + 46}" stroke="#ddd"/>')
# axis
o.append(f'<line x1="{px0}" y1="{AX}" x2="{px1}" y2="{AX}" stroke="{INK}" stroke-width="2"/>')
for v, lab in ((1e-3, '1 mm'), (1e-2, '1 cm'), (1e-1, '10 cm'), (1, '1 m'), (10, '10 m'), (100, '100 m'), (1000, '1 km')):
    o.append(f'<line x1="{X(v):.1f}" y1="{AX - 6}" x2="{X(v):.1f}" y2="{AX + 6}" stroke="{INK}"/>')
    o.append(text(X(v), AX + 22, lab, 12, FAINT, 'middle'))
o.append(text(px0, AX + 40, 'finer', 12, FAINT))
o.append(text(px1, AX + 40, 'coarser; each tick is ten times the last', 12, FAINT, 'end'))

# label placement: (tier y for first line, anchor, side) -- tiers chosen so no two labels overlap
PLACE = [(ty + DY, anc, side) for ty, anc, side in
         [(150, 'start', -1), (290, 'middle', 1), (82, 'middle', -1), (352, 'start', 1), (150, 'end', -1)]]
for (k, n, word, what, rng), s, (ty, anc, side) in zip(MARKS, steps, PLACE):
    x = X(s)
    one = n == 14
    col = '#555' if not one else '#222'
    # leader from the axis to the label block
    end = ty + 40 if side < 0 else ty - 18
    o.append(f'<line x1="{x:.1f}" y1="{AX}" x2="{x:.1f}" y2="{end}" stroke="#999"/>')
    if one:
        o.append(f'<rect x="{x - 7:.1f}" y="{AX - 7}" width="14" height="14" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    else:
        o.append(f'<circle cx="{x:.1f}" cy="{AX}" r="7" fill="{col}" stroke="#fff" stroke-width="2"/>')
    tx = x - 4 if anc == 'start' else (x + 4 if anc == 'end' else x)
    o.append(text(tx, ty, word, 15, INK, anc, True))
    o.append(text(tx, ty + 17, what, 13, INK, anc))
    scl = f'scale {sup("2", k)}m' + (f', range {rng}' if rng else '')
    o.append(text(tx, ty + 34, scl, 12, SOFT, anc))

# the 512x bracket between the drift and the whole position near the Moon
a, b = X(steps[0]), X(steps[2])
o.append(f'<path d="M{a:.1f} {AX - 16} V{AX - 22} H{b:.1f} V{AX - 16}" fill="none" stroke="{INK}"/>')
o.append(text((a + b) / 2 + 40, AX - 28, '512 times finer', 13, INK, 'middle', True))
# legend for marks
o.append(f'<circle cx="610" cy="{AX + 70}" r="6" fill="#555"/>')
o.append(text(622, AX + 75, 'two words (double precision)', 12, SOFT))
o.append(f'<rect x="604" y="{AX + 84}" width="12" height="12" fill="#fff" stroke="{INK}" stroke-width="2"/>')
o.append(text(622, AX + 95, 'one word', 12, SOFT))

o.append('</svg>')
out2 = R / 'blog' / 'img' / '15-step-ruler.svg'
out2.write_text('\n'.join(o) + '\n')
print(out2)
