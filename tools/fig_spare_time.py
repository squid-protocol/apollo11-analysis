#!/usr/bin/env python3
"""Program Alarm's figure: how much of every two seconds the landing needed, against the 100% there was.

One line: the computer's work plus the rendezvous radar's drain, as a share of each two-second navigation pass.
Every value is a cited number from blog/04-program-alarm.md; nothing is modelled or interpolated:
  work         100% minus Eyles's spare time, which is a bound, not a measurement: spare over 15% in braking before
               landing-radar data, "perhaps 13%" after, "10% or less" with Verb 16 Noun 68 up, under 10% in P64.
  drain        the rendezvous radar's drain, about 13% (Eyles).
  needed       work + drain: under 98%, about 100%, 103% or more. Drawn as a level with an arrow for the direction of
               the bound. In P66 the load eased (Eyles) but no figure is given: no line is drawn, and the figure says so.
  events       Mission Report times (Table 5-I) as the post's timeline tables give them, shown in US Eastern time
               (mission time 102:33:00 = 4:05:00 PM EDT); the Noun 68 keying is approximate (Eyles).
Type is 14 px or larger on a 720-wide drawing so it stays readable in the article column and in print.
Writes blog/img/04-spare-time.svg. Usage: python3 -I tools/fig_spare_time.py REPO_ROOT
"""
import sys
from pathlib import Path

T0 = 102 * 3600 + 33 * 60  # 102:33:00 = 4:05:00 PM EDT
def t(s):  # "102:38:22" -> seconds after T0
    h, m, x = (int(v) for v in s.split(':'))
    return h * 3600 + m * 60 + x - T0

W, H, L, R = 720, 470, 62, 20
STRIP, TOP, BOT = 76, 122, 330          # phase strip top; plot top and bottom
LO, HI = 90, 108                        # y range, % of every two seconds
SPAN = t('102:46:10')
X = lambda s: L + (W - L - R) * s / SPAN
Y = lambda p: BOT - (BOT - TOP) * (p - LO) / (HI - LO)
BLUE, RED, INK, MUTED, GRID, BAND = '#2563c9', '#b3261e', '#1f1f1f', '#5f5f5f', '#e4e4e4', '#eeeeee'

NEED = [  # (start, end, level %, direction of the bound, tooltip)
    ('102:33:05', '102:37:51', 98, 'down', 'under 98%: work under 85%, radar drain about 13%'),
    ('102:37:51', '102:38:05', 100, None, 'about 100%: work about 87%, radar drain about 13%'),
    ('102:38:05', '102:43:22', 103, 'up', '103% or more: work 90% or more, radar drain about 13%'),
]
ALARMS = [('102:38:22', '1202'), ('102:39:02', '1202'), ('102:42:18', '1201'), ('102:42:43', '1202'), ('102:42:58', '1202')]
PHASES = [('102:33:05', '102:41:32', 'P63: braking'), ('102:41:32', '102:43:22', 'P64'),
          ('102:43:22', '102:45:40', 'P66: by hand')]
TICKS = [('102:34:00', '4:06'), ('102:36:00', '4:08'), ('102:38:00', '4:10'), ('102:40:00', '4:12'),
         ('102:42:00', '4:14'), ('102:44:00', '4:16 PM')]


def svg():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui, sans-serif" '
         f'font-size="14" role="img" aria-labelledby="t d">',
         '<title id="t">Apollo 11 landing: the time the computer needed, against the time it had</title>',
         '<desc id="d">The computer\'s work plus the rendezvous radar\'s drain, as a share of every two seconds. From '
         'ignition at 4:05 PM Eastern the two needed under 98%. After landing-radar data at 4:09:51 PM they needed '
         'about 100%. From about 4:10:05 PM, when Aldrin called up his radar display, they needed 103% or more, and '
         'stayed there through the approach program, P64. Five alarms fell inside that stretch: 1202 at 4:10:22 and '
         '4:11:02, 1201 at 4:14:18, 1202 at 4:14:43 and 4:14:58. In P66 from 4:15:22 PM, with Armstrong flying, the '
         'load eased and no alarm followed. Landing at 4:17:40 PM.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    # title and what the line is
    o.append(f'<text x="{L}" y="28" fill="{INK}" font-size="19" font-weight="700">'
             'By 4:10 PM the landing needed more time than there was</text>')
    o.append(f'<text x="{L}" y="52" fill="{MUTED}" font-size="14">'
             'The computer\'s work plus the radar\'s drain, as a share of every two seconds</text>')
    # phase strip
    for i, (a, b, lab) in enumerate(PHASES):
        xa, xb = X(t(a)), X(t(b))
        o.append(f'<rect x="{xa + 1:.1f}" y="{STRIP}" width="{xb - xa - 2:.1f}" height="26" rx="4" fill="{BAND}"/>'
                 f'<text x="{(xa + xb) / 2:.1f}" y="{STRIP + 18}" text-anchor="middle" fill="{INK}" font-size="14">{lab}</text>')
    # grid
    for p in (90, 95, 100, 105):
        if p != 100:
            o.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(p):.1f}" y2="{Y(p):.1f}" stroke="{GRID}"/>')
        o.append(f'<text x="{L - 8}" y="{Y(p) + 5:.1f}" text-anchor="end" fill="{MUTED}" font-size="14"'
                 f'{" font-weight=\"700\"" if p == 100 else ""}>{p}%</text>')
    # overload: the part of the need above 100%
    x1, x2 = X(t('102:38:05')), X(t('102:43:22'))
    o.append(f'<rect x="{x1:.1f}" y="{Y(103):.1f}" width="{x2 - x1:.1f}" height="{Y(100) - Y(103):.1f}" fill="{RED}" opacity="0.16"/>')
    o.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{(Y(103) + Y(100)) / 2 + 5:.1f}" text-anchor="middle" fill="{INK}" '
             'font-size="14" font-weight="600">overload: more work than time</text>')
    # the 100% line
    o.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(100):.1f}" y2="{Y(100):.1f}" stroke="{INK}" stroke-width="2">'
             '<title>100%: all the time there is in two seconds</title></line>')
    o.append(f'<text x="{L + 6}" y="{Y(100) - 8:.1f}" fill="{INK}" font-size="14">100%: all the time there is</text>')
    # the need, as a step line
    pts = []
    for a, b, p, _, _ in NEED:
        pts += [(X(t(a)), Y(p)), (X(t(b)), Y(p))]
    o.append('<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{BLUE}" '
             'stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>')
    for a, b, p, arrow, tip in NEED:
        xa, xb = X(t(a)), X(t(b))
        o.append(f'<rect x="{xa:.1f}" y="{Y(p) - 10:.1f}" width="{max(xb - xa, 8):.1f}" height="20" fill="#ffffff" '
                 f'opacity="0"><title>{tip} (Eyles\'s estimates)</title></rect>')
        if arrow:
            xm, d = xa + 26, (1 if arrow == 'down' else -1)
            o.append(f'<path d="M{xm - 6:.1f},{Y(p) + d * 6:.1f} L{xm:.1f},{Y(p) + d * 16:.1f} L{xm + 6:.1f},{Y(p) + d * 6:.1f}" '
                     f'fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<text x="{X(t("102:33:05")) + 44:.1f}" y="{Y(98) + 22:.1f}" fill="{INK}" font-size="15" font-weight="600">under 98%</text>')
    o.append(f'<text x="{x1 + 44:.1f}" y="{Y(103) - 12:.1f}" fill="{INK}" font-size="15" font-weight="600">103% or more</text>')
    # what pushed it over
    o.append(f'<circle cx="{x1:.1f}" cy="{Y(103):.1f}" r="5.5" fill="#ffffff" stroke="{BLUE}" stroke-width="2.5">'
             '<title>About 4:10:05 PM: Aldrin keys Verb 16 Noun 68 (time approximate, Eyles)</title></circle>')
    o.append(f'<text x="{x1 - 10:.1f}" y="{Y(105.6):.1f}" text-anchor="end" fill="{INK}" font-size="14">Aldrin calls up</text>')
    o.append(f'<text x="{x1 - 10:.1f}" y="{Y(105.6) + 18:.1f}" text-anchor="end" fill="{INK}" font-size="14">his radar display</text>')
    # P66: no figure
    xp = X(t('102:43:22'))
    for i, line in enumerate(('load eased,', 'no figure', 'given;', 'no alarms')):
        o.append(f'<text x="{xp + 8:.1f}" y="{Y(97.5) + 18 * i:.1f}" fill="{MUTED}" font-size="14">{line}</text>')
    # alarms: one tick each, one label per cluster
    for tm, code in ALARMS:
        x = X(t(tm))
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{Y(100):.1f}" y2="{BOT + 12}" stroke="{RED}" stroke-width="2.5">'
                 f'<title>{tm}: program alarm {code}</title></line>'
                 f'<circle cx="{x:.1f}" cy="{BOT + 12}" r="4" fill="{RED}"/>')
    o.append(f'<text x="{L}" y="{BOT + 40}" fill="{INK}" font-size="14" font-weight="700">Alarms</text>')
    ca = (X(t('102:38:22')) + X(t('102:39:02'))) / 2
    cb = X(t('102:42:43'))
    o.append(f'<text x="{ca:.1f}" y="{BOT + 40}" text-anchor="middle" fill="{INK}" font-size="15" font-weight="700">1202, 1202</text>')
    o.append(f'<text x="{cb:.1f}" y="{BOT + 40}" text-anchor="middle" fill="{INK}" font-size="15" font-weight="700">1201, 1202, 1202</text>')
    # clock
    o.append(f'<line x1="{L}" x2="{W - R}" y1="{BOT + 58}" y2="{BOT + 58}" stroke="{GRID}"/>')
    for tm, lab in TICKS:
        x = X(t(tm))
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{BOT + 58}" y2="{BOT + 64}" stroke="{MUTED}"/>'
                 f'<text x="{x:.1f}" y="{BOT + 82}" text-anchor="middle" fill="{MUTED}" font-size="14">{lab}</text>')
    xl = X(t('102:45:40'))
    o.append(f'<line x1="{xl:.1f}" x2="{xl:.1f}" y1="{STRIP}" y2="{BOT + 64}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 4"/>'
             f'<text x="{xl:.1f}" y="{BOT + 82}" text-anchor="middle" fill="{INK}" font-size="14" font-weight="700">4:17:40</text>'
             f'<text x="{xl:.1f}" y="{BOT + 100}" text-anchor="middle" fill="{INK}" font-size="14" font-weight="700">landing</text>')
    o.append(f'<text x="{L}" y="{H - 12}" fill="{MUTED}" font-size="14">'
             'US Eastern time, Sunday 20 July 1969. Levels are Don Eyles\'s estimates, drawn as bounds.</text>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]) / 'blog/img/04-spare-time.svg'
    out.write_text(svg() + '\n', encoding='utf-8')
    print(out)
