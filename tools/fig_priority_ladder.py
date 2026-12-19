#!/usr/bin/env python3
"""Math Against the Clock's second figure: the lunar module's priority ladder, with interrupts drawn above it.

Every rank is the one the post's table gives, each read from the code that asks the Executive for the job:
  32  reading the landing radar          SERVICER.agc:690
  30  handling the crew's keystrokes     PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428 ("OCT 30000")
  21  sending gyro corrections           IMU_COMPENSATION_PACKAGE.agc:111 ("PRIO GREATER THAN SERVICER")
  20  SERVICER, navigation and guidance  SERVICER.agc:106-109
  10  re-aiming a rendezvous burn        P40-P47.agc:524-528
   7  orbit figures for the display      R30.agc:275 ("LESS THAN LAMBERT")
Ranks sit high in the PRIORITY word, so rank n is n x 1000 octal (FIXED-FIXED_CONSTANT_POOL.agc:257).
The band above the ladder is not a rank: the autopilot ran in timer interrupts and Waitlist tasks such as READACCS
ran in place of whatever job held the processor, so both are above every job on the ladder, whatever its rank.
Deliberately NOT drawn: the full descent job list, which blog/04-program-alarm.md owns.
Type is 14 px or larger on a 720-wide drawing so it stays readable in the article column and in print.
Writes blog/img/16-priority-ladder.svg. Usage: python3 -I tools/fig_priority_ladder.py REPO_ROOT
"""
import sys
from pathlib import Path

W, L, R = 720, 112, 20
BAND_Y, BAND_H = 92, 60                  # the interrupt band above the ladder
TOP = 184                                # first rung
ROW, GAP = 38, 8
BLUE, INK, MUTED, GRID, BAND = '#2563c9', '#1f1f1f', '#5f5f5f', '#e4e4e4', '#eeeeee'

RUNGS = [
    (32, 'Reading the landing radar', ''),
    (30, 'Handling the crew\u2019s keystrokes', 'above navigation'),
    (21, 'Sending gyro corrections', ''),
    (20, 'SERVICER: navigation and guidance', 'a new one every two seconds'),
    (10, 'Re-aiming a rendezvous burn while it is under way', ''),
    (7, 'Orbit figures for the crew\u2019s display', ''),
]


def svg():
    bottom = TOP + len(RUNGS) * (ROW + GAP) - GAP
    H = bottom + 112
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui, sans-serif" '
         f'font-size="14" role="img" aria-labelledby="t d">',
         '<title id="t">The lunar module\u2019s priority ladder, with interrupts above every job</title>',
         '<desc id="d">A ladder of job priorities, highest at the top: 32 reading the landing radar, 30 handling the '
         'crew\u2019s keystrokes, 21 sending gyro corrections, 20 SERVICER doing navigation and guidance, 10 re-aiming '
         'a rendezvous burn while it is under way, and 7 orbit figures for the crew\u2019s display. The crew\u2019s '
         'keystrokes rank above navigation. Above the whole ladder, outside it, sit the things that interrupt any job '
         'whatever its rank: the autopilot, which held the spacecraft\u2019s attitude, and Waitlist tasks such as '
         'READACCS every two seconds.</desc>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="16" y="34" fill="{INK}" font-size="19" font-weight="700">Jobs took turns by rank. Interrupts '
         f'did not wait their turn.</text>',
         f'<text x="16" y="58" fill="{MUTED}" font-size="14">A few of the lunar module\u2019s job priorities, '
         f'highest first.</text>']

    # the interrupt band: outside the ladder, so drawn differently from a rung
    o.append(f'<rect x="16" y="{BAND_Y}" width="{W - 36}" height="{BAND_H}" rx="6" fill="{BAND}" stroke="{MUTED}" '
             f'stroke-dasharray="4 4"/>')
    o.append(f'<text x="32" y="{BAND_Y + 25}" fill="{INK}" font-size="14" font-weight="700">'
             f'Above every job, at any rank</text>')
    o.append(f'<text x="32" y="{BAND_Y + 45}" fill="{MUTED}" font-size="14">The autopilot, in timer interrupts, and '
             f'Waitlist tasks such as READACCS every two seconds</text>')

    # arrow: higher rank goes first
    o.append(f'<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" '
             f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTED}"/></marker></defs>')
    o.append(f'<line x1="26" x2="26" y1="{bottom}" y2="{TOP + 4}" stroke="{MUTED}" stroke-width="1.5" '
             f'marker-end="url(#a)"/>')
    o.append(f'<text x="18" y="{(TOP + bottom) / 2:.0f}" fill="{MUTED}" font-size="14" text-anchor="middle" '
             f'transform="rotate(-90 18 {(TOP + bottom) / 2:.0f})">goes first</text>')

    for i, (rank, job, note) in enumerate(RUNGS):
        y = TOP + i * (ROW + GAP)
        hot = rank == 20
        o.append(f'<rect x="{L}" y="{y}" width="{W - L - R}" height="{ROW}" rx="4" '
                 f'fill="{BLUE if hot else GRID}" fill-opacity="{0.14 if hot else 0.55}"/>')
        if hot:
            o.append(f'<rect x="{L}" y="{y}" width="4" height="{ROW}" fill="{BLUE}"/>')
        o.append(f'<text x="{L - 16}" y="{y + 26}" text-anchor="end" fill="{INK}" font-size="17" '
                 f'font-weight="700">{rank}</text>')
        o.append(f'<text x="{L + 16}" y="{y + 25}" fill="{INK}" font-size="14">{job}</text>')
        if note:
            o.append(f'<text x="{W - R - 14}" y="{y + 25}" text-anchor="end" fill="{MUTED}" '
                     f'font-size="14">{note}</text>')

    o.append(f'<text x="16" y="{bottom + 36}" fill="{MUTED}" font-size="14">Rank sits high in the job\u2019s priority '
             f'word: rank n is n \u00d7 1000 octal.</text>')
    o.append(f'<text x="16" y="{bottom + 58}" fill="{MUTED}" font-size="14">Sources (Luminary 099, Virtual AGC '
             f'b2608ca): SERVICER.agc:690 and 106-109;</text>')
    o.append(f'<text x="16" y="{bottom + 78}" fill="{MUTED}" font-size="14">'
             f'PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428; IMU_COMPENSATION_PACKAGE.agc:111;</text>')
    o.append(f'<text x="16" y="{bottom + 98}" fill="{MUTED}" font-size="14">P40-P47.agc:524-528; '
             f'R30.agc:275.</text>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]) / 'blog/img/16-priority-ladder.svg'
    out.write_text(svg() + '\n', encoding='utf-8')
    print(out)
