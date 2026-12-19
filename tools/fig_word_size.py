#!/usr/bin/env python3
"""Blog 08's early explainer: what one 'word' of the AGC's memory is, and how many there were to share.

Numbers, not modelled:
  Word length: 16 bits total. 15 are the value (the first of those is the sign, in the AGC's one's-complement
  scheme); the 16th is a parity bit the hardware checks on every read, not stored as part of the number. This
  is the same 15-bit value word_figures.py takes apart for post 09 (WORD = 0o63545); this figure stops at the
  bit count, the detail of what the bits mean is post 09's job.
  Bytes per word: 16 bits = 2 bytes, so 2,048 words = 4,096 bytes = 4 KB. ("A very small hotel" cites both the
  2,048 words and the 4 KB; this figure derives the second number from the first instead of repeating it.)
  Banks: eight banks of 256 words each, 8 x 256 = 2,048 (post text, "A very small hotel").
Usage: python3 -I tools/fig_word_size.py <repo dir>   (writes blog/img/08-word-size.svg)
"""
import sys
from pathlib import Path

WORD_BITS, PARITY_BITS = 15, 1
BANKS, PER_BANK = 8, 256
assert BANKS * PER_BANK == 2048
TOTAL_WORDS = BANKS * PER_BANK
BYTES_PER_WORD = (WORD_BITS + PARITY_BITS) // 8
TOTAL_BYTES = TOTAL_WORDS * BYTES_PER_WORD
assert TOTAL_BYTES == 4096

W = 720
INK, MUTED, GRID = '#1f1f1f', '#5f5f5f', '#e4e4e4'
SIGN, DATA, PARITY = '#9a9a9a', '#b6d5f8', '#b3261e'
BANK_FILL = '#6aabf1'


def svg():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 352" font-family="Georgia,serif" '
         f'font-size="13" role="img" aria-labelledby="t d">',
         '<title id="t">What one word of the AGC\u2019s memory is, and how many there were</title>',
         '<desc id="d">A word is 16 bits: 15 for the value, drawn as light boxes with the sign bit in grey, plus '
         'one parity bit in red that the hardware checks and does not count as part of the number. 16 bits is 2 '
         'bytes. The computer had 2,048 of these words, in eight banks of 256, which is 4,096 bytes, 4 kilobytes, '
         'of magnetic core.</desc>',
         f'<rect width="{W}" height="352" fill="#ffffff"/>',
         f'<text x="16" y="30" fill="{INK}" font-size="17" font-weight="bold">What one word is</text>',
         f'<text x="16" y="52" fill="{MUTED}">Every count in this post is a count of these. One word, 16 bits:</text>']

    # row of 16 bit boxes: 1 sign + 14 data + 1 parity, with a gap before parity
    box, gap, pgap = 34, 3, 16
    x0 = 16
    y0 = 68
    xs = []
    x = x0
    for i in range(WORD_BITS):
        xs.append(x)
        x += box + gap
    parity_x = x + pgap - gap
    for i, bx in enumerate(xs):
        fill = SIGN if i == 0 else DATA
        o.append(f'<rect x="{bx:.1f}" y="{y0}" width="{box}" height="{box}" rx="3" fill="{fill}" '
                  f'stroke="{INK}" stroke-width="0.75"/>')
    o.append(f'<rect x="{parity_x:.1f}" y="{y0}" width="{box}" height="{box}" rx="3" fill="{PARITY}" '
              f'stroke="{INK}" stroke-width="0.75"/>')
    o.append(f'<text x="{xs[0] + box / 2:.1f}" y="{y0 + box + 16}" text-anchor="middle" fill="{MUTED}" '
              f'font-size="11">sign</text>')
    mid = xs[7] + box / 2
    o.append(f'<text x="{mid:.1f}" y="{y0 + box + 16}" text-anchor="middle" fill="{MUTED}" font-size="11">'
              f'14 more bits of value</text>')
    o.append(f'<text x="{parity_x + box / 2:.1f}" y="{y0 + box + 16}" text-anchor="middle" fill="{MUTED}" '
              f'font-size="11">parity</text>')
    brace_y = y0 + box + 34
    o.append(f'<text x="{x0}" y="{brace_y}" fill="{INK}">'
              f'15 bits of value (the first is the sign) + 1 parity bit the hardware checks = '
              f'<tspan font-weight="bold">16 bits = 2 bytes</tspan>, one word.</text>')

    y1 = brace_y + 34
    o.append(f'<line x1="16" x2="{W - 16}" y1="{y1}" y2="{y1}" stroke="{GRID}"/>')
    y2 = y1 + 36
    o.append(f'<text x="16" y="{y2}" fill="{INK}" font-size="15" font-weight="bold">'
              f'How many of them the computer had</text>')

    bar_y = y2 + 20
    bar_h = 30
    bar_x0, bar_x1 = 16, W - 16
    seg_w = (bar_x1 - bar_x0) / BANKS
    for b in range(BANKS):
        bx = bar_x0 + b * seg_w
        o.append(f'<rect x="{bx:.1f}" y="{bar_y}" width="{seg_w - 2:.1f}" height="{bar_h}" fill="{BANK_FILL}">'
                  f'<title>Bank E{b}: 256 words</title></rect>')
        o.append(f'<text x="{bx + seg_w / 2 - 1:.1f}" y="{bar_y + bar_h / 2 + 5:.1f}" text-anchor="middle" '
                  f'fill="#0b2545" font-size="12">E{b}</text>')
    o.append(f'<text x="16" y="{bar_y + bar_h + 20}" fill="{MUTED}" font-size="12">'
              f'Eight banks of 256 words each, 8 \u00d7 256 = {TOTAL_WORDS:,} words in all.</text>')
    o.append(f'<text x="16" y="{bar_y + bar_h + 42}" fill="{INK}" font-size="14" font-weight="bold">'
              f'{TOTAL_WORDS:,} words \u00d7 2 bytes = {TOTAL_BYTES:,} bytes = {TOTAL_BYTES // 1024} KB of '
              f'magnetic core.</text>')
    o.append(f'<text x="16" y="{bar_y + bar_h + 64}" fill="{MUTED}" font-size="12">'
              f'That whole budget is what the rest of this post divides up.</text>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]) / 'blog/img/08-word-size.svg'
    out.write_text(svg() + '\n', encoding='utf-8')
    print(out)
