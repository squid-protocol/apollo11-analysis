#!/usr/bin/env python3
"""Program Alarm's figure: the computer's spare time against the rendezvous radar's drain, along the landing clock.

Every value is a cited number from blog/04-program-alarm.md; nothing is modelled or interpolated:
  spare time   Eyles's margins, which are bounds, not measurements: over 15% in braking before landing-radar data,
               "perhaps 13%" after, "10% or less" with Verb 16 Noun 68 up, under 10% in P64. Drawn as a level with an
               arrow for the direction of the bound. In P66 the load eased (Eyles) but no figure is given: drawn as a
               gap, labelled.
  drain        the rendezvous radar's drain, about 13% (Eyles), dashed.
  events       Mission Report times (Table 5-I) as the post's timeline tables give them; the two Noun 68 keyings are
               approximate (Eyles), drawn hollow.
Writes blog/img/04-spare-time.svg. Usage: python3 -I tools/fig_spare_time.py REPO_ROOT
"""
import sys
from pathlib import Path

T0 = 102 * 3600 + 33 * 60  # 102:33:00
def t(s):  # "102:38:22" -> seconds after T0
    h, m, x = (int(v) for v in s.split(':'))
    return h * 3600 + m * 60 + x - T0

W, H, L, R, TOP, BOT = 900, 400, 60, 30, 70, 300
SPAN = t('102:46:10')
X = lambda s: L + (W - L - R) * s / SPAN
Y = lambda p: BOT - (BOT - TOP) * p / 20
BLUE, RED, INK, MUTED, GRID = '#2563c9', '#b3261e', '#1f1f1f', '#5f5f5f', '#e4e4e4'

SPARE = [  # (start, end, level %, bound arrow, label)
    ('102:33:05', '102:37:51', 15, 'up', 'over 15%'),
    ('102:37:51', '102:38:05', 13, None, 'about 13%'),
    ('102:38:05', '102:41:32', 10, 'down', '10% or less (Noun 68 up)'),
    ('102:41:32', '102:43:22', 10, 'down', 'under 10% (P64)'),
]
ALARMS = [('102:38:22', '1202'), ('102:39:02', '1202'), ('102:42:18', '1201'), ('102:42:43', '1202'), ('102:42:58', '1202')]
N68 = ['102:38:05', '102:38:47']
PHASES = [('102:33:05', 'P63 braking'), ('102:41:32', 'P64 approach'), ('102:43:22', 'P66 Armstrong'), ('102:45:40', 'landing')]


def svg():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui, sans-serif" '
         f'font-size="13" role="img" aria-labelledby="t d">',
         '<title id="t">Apollo 11 landing: spare computer time against the rendezvous radar drain</title>',
         '<desc id="d">From ignition at 102:33:05 the lunar module computer had over 15% of its time spare. After '
         'landing-radar data at 102:37:51 it had about 13%; with Verb 16 Noun 68 up from about 102:38:05, 10% or less; '
         'in P64 from 102:41:32, under 10%. The rendezvous radar drained about 13% throughout, more than the spare time '
         'from 102:38:05 on. Five alarms fell inside that stretch: 1202 at 102:38:22 and 102:39:02, 1201 at 102:42:18, '
         '1202 at 102:42:43 and 102:42:58. In P66 from 102:43:22 the load eased and no alarm followed. Landing 102:45:40.'
         '</desc>', f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    for p in (0, 5, 10, 15, 20):
        o.append(f'<line x1="{L}" x2="{W-R}" y1="{Y(p):.1f}" y2="{Y(p):.1f}" stroke="{GRID}"/>'
                 f'<text x="{L-8}" y="{Y(p)+4:.1f}" text-anchor="end" fill="{MUTED}">{p}%</text>')
    # overload zone: spare below the drain
    x1, x2 = X(t('102:38:05')), X(t('102:43:22'))
    o.append(f'<rect x="{x1:.1f}" y="{Y(13):.1f}" width="{x2-x1:.1f}" height="{Y(10)-Y(13):.1f}" fill="{RED}" opacity="0.12"/>')
    o.append(f'<text x="{(x1+x2)/2:.1f}" y="{Y(11.2):.1f}" text-anchor="middle" fill="{RED}" font-size="12">'
             'more work than time: the overload</text>')
    # drain
    o.append(f'<line x1="{X(0):.1f}" x2="{X(t("102:43:22")):.1f}" y1="{Y(13):.1f}" y2="{Y(13):.1f}" stroke="{INK}" '
             f'stroke-width="2" stroke-dasharray="6 4"><title>Rendezvous radar drain: about 13% (Eyles)</title></line>')
    o.append(f'<text x="{X(t("102:43:22"))+6:.1f}" y="{Y(13)+4:.1f}" fill="{INK}">radar drain ~13%</text>')
    # spare-time levels
    for a, b, p, arrow, lab in SPARE:
        xa, xb = X(t(a)), X(t(b))
        o.append(f'<line x1="{xa:.1f}" x2="{xb:.1f}" y1="{Y(p):.1f}" y2="{Y(p):.1f}" stroke="{BLUE}" stroke-width="3" '
                 f'stroke-linecap="round"><title>{a} to {b}: spare time {lab} (Eyles)</title></line>')
        if arrow:
            xm, d = (xa + xb) / 2, (-1 if arrow == 'up' else 1)
            o.append(f'<path d="M{xm-5:.1f},{Y(p)+d*4:.1f} L{xm:.1f},{Y(p)+d*13:.1f} L{xm+5:.1f},{Y(p)+d*4:.1f}" '
                     f'fill="none" stroke="{BLUE}" stroke-width="2"/>' if arrow == 'down' else
                     f'<path d="M{xm-5:.1f},{Y(p)-4:.1f} L{xm:.1f},{Y(p)-13:.1f} L{xm+5:.1f},{Y(p)-4:.1f}" '
                     f'fill="none" stroke="{BLUE}" stroke-width="2"/>')
    o.append(f'<text x="{X(t("102:35:30")):.1f}" y="{Y(15)-20:.1f}" text-anchor="middle" fill="{INK}">spare time: over 15%</text>')
    o.append(f'<text x="{X(t("102:37:51"))+4:.1f}" y="{Y(13)-8:.1f}" text-anchor="end" fill="{INK}" font-size="12">~13%</text>')
    o.append(f'<text x="{X(t("102:40:00")):.1f}" y="{Y(10)+30:.1f}" text-anchor="middle" fill="{INK}" font-size="12">10% or less, Noun 68 up</text>')
    o.append(f'<text x="{X(t("102:42:27")):.1f}" y="{Y(10)+30:.1f}" text-anchor="middle" fill="{INK}" font-size="12">under 10%, P64</text>')
    xp = X(t('102:43:22'))
    for i, line in enumerate(('load eased,', 'no figure given;', 'no more alarms')):
        o.append(f'<text x="{xp+6:.1f}" y="{Y(17)+15*i:.1f}" fill="{MUTED}" font-size="12">{line}</text>')
    # alarms
    for i, (tm, code) in enumerate(ALARMS):
        x = X(t(tm))
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{BOT}" y2="{BOT+16}" stroke="{RED}" stroke-width="2">'
                 f'<title>{tm}: program alarm {code}</title></line>'
                 f'<text x="{x:.1f}" y="{BOT+30+(i%2)*14}" text-anchor="middle" fill="{INK}" font-size="12" '
                 f'font-weight="600">{code}</text>')
    o.append(f'<text x="{L}" y="{BOT+30}" fill="{RED}" font-size="12">alarms</text>')
    # Noun 68 keyings (approximate)
    for tm in N68:
        x = X(t(tm))
        o.append(f'<circle cx="{x:.1f}" cy="{Y(19):.1f}" r="5" fill="#ffffff" stroke="{INK}" stroke-width="2">'
                 f'<title>~{tm}: Aldrin keys Verb 16 Noun 68 (time approximate, Eyles)</title></circle>')
    o.append(f'<text x="{X(t("102:38:47"))+10:.1f}" y="{Y(19)+4:.1f}" fill="{INK}" font-size="12">Aldrin keys Verb 16 Noun 68 (times approximate)</text>')
    # phase marks along the clock
    for tm, lab in PHASES:
        x = X(t(tm))
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{TOP-6}" y2="{BOT}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="2 3"/>'
                 f'<text x="{x+4 if lab != "landing" else x:.1f}" y="{TOP-12}" text-anchor="{"middle" if lab == "landing" else "start"}" fill="{MUTED}" font-size="12">{lab}</text>')
    for tm in ('102:34:00', '102:36:00', '102:38:00', '102:40:00', '102:42:00', '102:44:00', '102:46:00'):
        x = X(t(tm))
        o.append(f'<text x="{x:.1f}" y="{H-20}" text-anchor="middle" fill="{MUTED}" font-size="12">{tm[:-3]}</text>')
    o.append(f'<text x="{(L+W-R)/2:.1f}" y="{H-4}" text-anchor="middle" fill="{MUTED}" font-size="12">'
             'mission elapsed time, 20 July 1969 (102:33 = 4:05 PM Eastern)</text>')
    o.append(f'<text x="{L}" y="22" fill="{INK}" font-size="15" font-weight="600">Spare computer time during the landing, '
             'against the radar\'s drain</text>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]) / 'blog/img/04-spare-time.svg'
    out.write_text(svg() + '\n', encoding='utf-8')
    print(out)
