#!/usr/bin/env python3
"""Draw the Apollo 11 mission as a cartoon GIF: where the craft were, and what each computer was running.

Not to scale (distances, sizes, orbits, times). The program numbers are real: each one is checked
against the flown source (Comanche055 for the command module, Luminary099 for the lunar module).
Mission elapsed times are from the Apollo 11 Mission Report; Eastern times are derived from
range zero 13:32:00 GMT, 16 July 1969 (EDT = GMT - 4).

Usage: python3 -I tools/mission_gif.py <repo root>   -> blog/img/06-mission.gif (+ .mp4 if ffmpeg is present)
       Frames are drawn at K x the 960x600 layout and shrunk to OUT x (stills and video) and 1x (GIF).
       python3 -I tools/mission_gif.py <repo root> --stills   -> also blog/img/stills/phase-NN.png, one "you are here"
       frame per phase (mid-phase), plus phase-06-alarm.png with the alarm banner lit
"""
import datetime as dt, functools, math, os, pathlib, random, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
out_dir = root / 'blog' / 'img'
out_dir.mkdir(parents=True, exist_ok=True)

W, H = 960, 600                 # layout units; every frame is drawn at K times this and shrunk (antialiasing)
SKY_H = 360
K = 4                           # drawing scale
OUT = 2                         # stills and the video are saved at OUT times W x H, so text stays sharp on dense screens
EARTH = (150, 190, 88)          # x, y, r
MOON = (790, 180, 56)
FONT_DIR = pathlib.Path('/usr/share/fonts/truetype/noto')


@functools.lru_cache(None)
def F(size, bold=False):
    return ImageFont.truetype(str(FONT_DIR / ('NotoSans-Bold.ttf' if bold else 'NotoSans-Regular.ttf')), round(size * K))


@functools.lru_cache(None)
def MONO(size, bold=False):
    return ImageFont.truetype(str(FONT_DIR / ('NotoSansMono-Bold.ttf' if bold else 'NotoSansMono-Regular.ttf')), round(size * K))


def _k(v):
    if isinstance(v, (int, float)):
        return v * K
    return type(v)(_k(x) for x in v) if isinstance(v, tuple) else [_k(x) for x in v]


class SD:
    """ImageDraw in layout units: scales every coordinate and width by K."""
    def __init__(self, im):
        self.d = ImageDraw.Draw(im)

    def point(self, xy, fill, r=0.6):
        x, y = xy
        self.d.ellipse(_k([x - r, y - r, x + r, y + r]), fill=fill)

    def line(self, xy, fill=None, width=1):
        self.d.line(_k(xy), fill=fill, width=max(1, round(width * K)), joint='curve')

    def polygon(self, xy, fill=None, outline=None, width=1):
        self.d.polygon(_k(xy), fill=fill, outline=outline, width=max(1, round(width * K)))

    def ellipse(self, xy, fill=None, outline=None, width=1):
        self.d.ellipse(_k(xy), fill=fill, outline=outline, width=max(1, round(width * K)))

    def arc(self, xy, start, end, fill=None, width=1):
        self.d.arc(_k(xy), start, end, fill=fill, width=max(1, round(width * K)))

    def pieslice(self, xy, start, end, fill=None):
        self.d.pieslice(_k(xy), start, end, fill=fill)

    def rectangle(self, xy, fill=None, outline=None, width=1):
        self.d.rectangle(_k(xy), fill=fill, outline=outline, width=max(1, round(width * K)))

    def rounded_rectangle(self, xy, radius=0, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(_k(xy), radius=radius * K, fill=fill, outline=outline, width=max(1, round(width * K)))

    def text(self, xy, text, fill=None, font=None, anchor=None):
        self.d.text(_k(xy), text, fill=fill, font=font, anchor=anchor)

    def textlength(self, text, font=None):
        return self.d.textlength(text, font=font) / K


def canvas(w, h, colour):
    im = Image.new('RGB', (w * K, h * K), colour)
    return im, SD(im)


def shrink(im, scale):
    return im.resize((im.width * scale // K, im.height * scale // K), Image.LANCZOS)

NAVY, STAR, WHITE, GREY = (11, 16, 38), (190, 200, 230), (245, 245, 245), (150, 158, 180)
GOLD, CMCOL, LMCOL, DIM = (214, 170, 60), (120, 190, 255), (255, 196, 90), (95, 102, 125)
PANEL, PANEL_EDGE, ALARM = (20, 26, 52), (60, 70, 110), (255, 90, 80)

RANGE_ZERO = dt.datetime(1969, 7, 16, 13, 32, 0)   # GMT


def met(h, m, s=0):
    return dt.timedelta(hours=h, minutes=m, seconds=s)


def edt(t):
    d = RANGE_ZERO + t - dt.timedelta(hours=4)
    return d.strftime('%a %d %b, ') + d.strftime('%I:%M %p').lstrip('0')


def fmt_met(t):
    s = int(t.total_seconds())
    return f'{s // 3600:03d}:{s % 3600 // 60:02d}:{s % 60:02d}'


# ---------------------------------------------------------------- paths (all cartoon geometry)
def lerp(a, b, u):
    return a + (b - a) * u


def bez(p0, p1, p2, p3, u):
    v = 1 - u
    return (v**3 * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u**3 * p3[0],
            v**3 * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u**3 * p3[1])


def orbit(c, r, ang):
    return (c[0] + r * math.cos(ang), c[1] + r * math.sin(ang))


E_ORB, M_ORB = EARTH[2] + 22, MOON[2] + 26
LAND = (MOON[0] - 18, MOON[1] - MOON[2] + 3)     # landing site on the Moon's limb (cartoon)
SC = 1.4                                           # sprite scale
WIDE = dict(EARTH=EARTH, MOON=MOON, M_ORB=M_ORB, LAND=LAND, SC=1.4)
_mr = 104                                          # close-up Moon: small enough that the whole orbit stays above the panel
ZOOM = dict(EARTH=(70, 300, 26), MOON=(560, 206, _mr), M_ORB=_mr + 36, SC=2.2)
LAND_ANG = -math.pi / 2 - 0.3                      # landing site, as an angle on the close-up Moon's limb


def set_scene(name):
    globals().update(ZOOM if name == 'moon' else WIDE)


def landed():
    """Where the lunar module stands: footpads on the limb, upright along the local vertical."""
    return (*orbit(MOON, MOON[2] + 11.8 * SC, LAND_ANG), LAND_ANG)


def p_launch(u):     # surface -> parking orbit
    a = -math.pi / 2 + u * 0.9
    return orbit(EARTH, lerp(EARTH[2], E_ORB, min(1, u * 1.6)), a)


def p_parking(u):    # 1.5 revolutions of Earth orbit
    return orbit(EARTH, E_ORB, -math.pi / 2 + 0.9 + u * 3 * math.pi)


TLI_START = p_parking(1.0)
OUT_END = orbit(MOON, M_ORB, math.pi * 0.75)
RET_START = orbit(MOON, M_ORB, math.pi * 0.3)
ENTRY = orbit(EARTH, EARTH[2] + 6, math.pi * 0.25)


def p_outbound(u):
    return bez(TLI_START, (330, -40), (600, -30), OUT_END, u)


def p_lunar(u, start=math.pi * 0.75, turns=1.0, r=M_ORB):
    return orbit(MOON, r, start + u * turns * 2 * math.pi)


def p_return(u):
    return bez(RET_START, (640, 370), (330, 360), ENTRY, u)


# ---------------------------------------------------------------- sprites
def heading(path, u, eps=0.01):
    a, b = path(max(0, u - eps)), path(min(1, u + eps))
    return math.atan2(b[1] - a[1], b[0] - a[0])


def poly(d, pts, x, y, ang, fill, outline=None):
    c, s = math.cos(ang) * SC, math.sin(ang) * SC
    d.polygon([(x + px * c - py * s, y + px * s + py * c) for px, py in pts], fill=fill, outline=outline, width=0.5)


def draw_saturn(d, x, y, ang):
    poly(d, [(-26, -5), (14, -5), (14, 5), (-26, 5)], x, y, ang, WHITE)
    poly(d, [(14, -4), (24, 0), (14, 4)], x, y, ang, GREY)
    poly(d, [(-30, -7), (-26, -5), (-26, 5), (-30, 7)], x, y, ang, (70, 70, 70))
    poly(d, [(-42, -3), (-30, 0), (-42, 3)], x, y, ang, (255, 150, 40))


def draw_csm(d, x, y, ang, scale=1.0):
    k = scale
    poly(d, [(-12 * k, -4 * k), (4 * k, -4 * k), (4 * k, 4 * k), (-12 * k, 4 * k)], x, y, ang, (205, 205, 215))
    poly(d, [(4 * k, -4 * k), (11 * k, 0), (4 * k, 4 * k)], x, y, ang, (230, 230, 240))
    poly(d, [(-15 * k, -2 * k), (-12 * k, -2 * k), (-12 * k, 2 * k), (-15 * k, 2 * k)], x, y, ang, (80, 80, 90))


LM_GOLD, LM_GOLD_DK, LM_FOIL = (222, 176, 62), (150, 112, 30), (240, 206, 110)
LM_CABIN, LM_CABIN_DK, LM_WINDOW, LM_LEG = (206, 210, 222), (120, 126, 142), (28, 34, 58), (176, 180, 190)


def draw_lm(d, x, y, ang, legs=True, ascent_only=False, descent_only=False, flame=False):
    """The lunar module, side on: gold descent stage with four splayed legs (two seen), grey ascent cabin on top."""
    if not ascent_only:
        if flame:
            poly(d, [(-8, -2.6), (-21, 0), (-8, 2.6)], x, y, ang, (255, 160, 60))
            poly(d, [(-8, -1.3), (-15, 0), (-8, 1.3)], x, y, ang, (255, 226, 150))
        poly(d, [(-6, -2.2), (-9, -3.4), (-9, 3.4), (-6, 2.2)], x, y, ang, (88, 92, 104))          # descent engine bell
        if legs:
            for sg in (-1, 1):
                poly(d, [(2, 6.2 * sg), (3, 7.2 * sg), (-11.2, 12.4 * sg), (-11.8, 11.4 * sg)], x, y, ang, LM_LEG)   # main strut
                poly(d, [(-5, 6.6 * sg), (-5.4, 7.6 * sg), (-11.6, 12.2 * sg), (-11.2, 11.2 * sg)], x, y, ang, LM_LEG)  # lower strut
                poly(d, [(-11.4, 9.6 * sg), (-12.6, 10.2 * sg), (-12.6, 14.2 * sg), (-11.4, 14.6 * sg)], x, y, ang, LM_LEG)  # footpad
        poly(d, [(-6, -5.6), (-4.4, -7), (3, -7), (4, -5.8), (4, 5.8), (3, 7), (-4.4, 7), (-6, 5.6)], x, y, ang, LM_GOLD,
             outline=LM_GOLD_DK)
        poly(d, [(-3.4, -7), (-2.4, -7), (-2.4, 7), (-3.4, 7)], x, y, ang, LM_GOLD_DK)            # foil seam
        poly(d, [(0.6, -5.4), (2.6, -5.4), (2.6, -2.6), (0.6, -2.6)], x, y, ang, LM_FOIL)          # foil highlight
    if descent_only:
        return
    if flame and ascent_only:
        poly(d, [(4, -1.8), (-6, 0), (4, 1.8)], x, y, ang, (255, 160, 60))
    poly(d, [(4, -5.4), (9.6, -6.6), (12.8, -4.2), (13.4, 2.6), (11.4, 5.8), (4, 5.8)], x, y, ang, LM_CABIN, outline=LM_CABIN_DK)
    poly(d, [(8.6, -5.4), (11.6, -3.6), (8.6, -2.2)], x, y, ang, LM_WINDOW)                     # forward window
    poly(d, [(13.4, -1.4), (15, -1.4), (15, 1.4), (13.4, 1.4)], x, y, ang, LM_CABIN_DK)          # docking hatch
    poly(d, [(6.4, 5.8), (8.6, 5.8), (8.6, 7.4), (6.4, 7.4)], x, y, ang, LM_CABIN_DK)            # thruster quad


def draw_stack(d, x, y, ang):   # CSM nose-docked to LM
    draw_csm(d, x, y, ang)
    c, s = math.cos(ang), math.sin(ang)
    draw_lm(d, x + 26 * SC * c, y + 26 * SC * s, ang + math.pi, legs=True)


def draw_capsule(d, x, y, chutes=False):
    d.polygon([(x - 7, y + 5), (x + 7, y + 5), (x, y - 6)], fill=(200, 200, 210))
    if chutes:
        for dx in (-9, 0, 9):
            d.pieslice([x + dx - 7, y - 30, x + dx + 7, y - 16], 180, 360, fill=(240, 110, 90))
            d.line([(x + dx, y - 23), (x, y - 5)], fill=GREY)


# ---------------------------------------------------------------- phases
# Each phase: title, MET, line for the CM computer, line for the LM computer, frames, draw(d, u)
PH = []


def phase(title, t, cm, lm, n=30, alarm=None, scene='wide', clock=None):
    def wrap(fn):
        PH.append(dict(title=title, t=t, cm=cm, lm=lm, n=n, draw=fn, alarm=alarm, scene=scene, clock=clock))
        return fn
    return wrap


@phase('1. Launch', met(0, 0), 'P11  Earth orbit insertion monitor  (the Saturn V has its own computer, which flies)', 'off: folded inside the rocket, behind the CSM', n=26)
def _(d, u):
    x, y = p_launch(u)
    draw_saturn(d, x, y, heading(p_launch, u))


@phase('2. Earth orbit, then the push to the Moon (TLI)', met(2, 44, 16), 'navigating and watching; the Saturn\'s computer fires the TLI burn', 'off', n=32)
def _(d, u):
    if u < 0.55:
        uu = u / 0.55
        x, y = p_parking(uu)
        draw_saturn(d, x, y, heading(p_parking, uu))
    else:
        uu = (u - 0.55) / 0.45 * 0.12
        x, y = p_outbound(uu)
        draw_saturn(d, x, y, heading(p_outbound, uu))


@phase('3. Three days coasting out', met(3, 17), 'P23 star sightings  ·  P52 platform realign  ·  one P40 course correction', 'off (powered up briefly on day 3 for checks)', n=40, clock=('coasting', 'days 1-3 (timeline position approximate)'))
def _(d, u):
    uu = 0.12 + u * 0.88
    x, y = p_outbound(uu)
    draw_stack(d, x, y, heading(p_outbound, uu))


@phase('4. Braking into lunar orbit (LOI)', met(75, 49, 50), 'P40  service engine burn, behind the Moon, out of radio contact', 'off', n=28, scene='moon')
def _(d, u):
    x, y = p_lunar(u, turns=0.9)
    a = heading(lambda v: p_lunar(v, turns=0.9), u)
    draw_stack(d, x, y, a)
    if u < 0.4:
        c, s = math.cos(a) * SC, math.sin(a) * SC
        d.polygon([(x - 15 * c, y - 15 * s), (x - 25 * c - 3 * s, y - 25 * s + 3 * c), (x - 25 * c + 3 * s, y - 25 * s - 3 * c)], fill=(255, 160, 60))


@phase('5. Undocking: Eagle and Columbia split up', met(100, 12), 'P20/P22  tracking  ·  Collins flies on alone', 'wakes up: P52 align  ·  P40 descent-engine burn (DOI)', n=30, scene='moon')
def _(d, u):
    ang = math.pi * 1.55 + u * 1.2
    x, y = orbit(MOON, M_ORB, ang)
    draw_csm(d, x, y, ang + math.pi / 2)
    x2, y2 = orbit(MOON, M_ORB - 4 - u * 10, ang - 0.25 - u * 0.25)
    draw_lm(d, x2, y2, ang + math.pi / 2)


@phase('6. Powered descent: 12 minutes to the surface', met(102, 33, 5), 'alone in orbit, out of the loop', 'P63 braking  →  P64 approach  →  P66 rate of descent', n=48, alarm=(0.30, 0.75), scene='moon')
def _(d, u):
    x, y = orbit(MOON, M_ORB, -0.9 + u * 2.0)
    draw_csm(d, x, y, -0.9 + math.pi / 2 + u * 2.0)
    lx, ly, la = landed()
    start = orbit(MOON, M_ORB - 10, math.pi * 1.2)
    p = bez(start, (MOON[0] - 1.25 * MOON[2], MOON[1] - 1.45 * MOON[2]), (lx - 14, ly - 0.45 * MOON[2]), (lx, ly), u)
    draw_lm(d, p[0], p[1], la - (1 - u) * 1.0, flame=u < 0.98)


@phase('7. "The Eagle has landed"', met(102, 45, 40), 'Collins on relay; P22 will search for Eagle on the next pass', 'P68 landing confirmed  ·  P57 align on the surface  ·  then P00 idle', n=36, scene='moon')
def _(d, u):
    x, y = orbit(MOON, M_ORB, -1.6 + u * 2.4)
    draw_csm(d, x, y, -1.6 + u * 2.4 + math.pi / 2)
    draw_lm(d, *landed())
    # No flag: it went up on the moonwalk, hours after touchdown, and Aldrin saw the ascent exhaust knock it
    # over at liftoff, so neither phase 7 nor phase 8 draws one.


@phase('8. Liftoff from the Moon', met(124, 22), 'P20  tracking  ·  P72-P75 check Eagle\'s burns', 'P12  powered ascent: one engine, no backup engine', n=30, scene='moon')
def _(d, u):
    lx, ly, la = landed()
    draw_lm(d, lx, ly, la, descent_only=True)                       # the descent stage stays behind as a launch pad
    up = orbit((lx, ly), 0.45 * MOON[2], la)
    p = bez((lx, ly), up, (MOON[0] - 1.5 * MOON[2], MOON[1] - 0.5 * MOON[2]), orbit(MOON, M_ORB - 10, math.pi * 1.0), u)
    draw_lm(d, p[0], p[1], la - u * 1.2, ascent_only=True, flame=u < 0.85)
    x, y = orbit(MOON, M_ORB, -2.2 + u * 2.0)
    draw_csm(d, x, y, -2.2 + math.pi / 2 + u * 2.0)


def smooth(a, b, u):
    t = min(1.0, max(0.0, (u - a) / (b - a)))
    return t * t * (3 - 2 * t)


A8 = -2.2 + 2.0                   # where phase 8 leaves the CSM (orbit angle)
A9 = A8 + 1.7                      # where phase 9 leaves the docked pair
A10 = math.pi * 0.3 + 2 * math.pi  # matches RET_START, where the wide-view return path begins


def docked_lm_pos(x, y, h):
    return x + 26 * SC * math.cos(h), y + 26 * SC * math.sin(h)


@phase('9. Rendezvous and docking', met(128, 3), 'P20  tracking  ·  P72-P75 check Eagle\'s burns', 'P20 radar  ·  P32 CSI  ·  P33 CDH  ·  P34 TPI  ·  P35', n=40, scene='moon')
def _(d, u):
    c = A8 + 1.7 * u
    x, y = orbit(MOON, M_ORB, c)
    h = c + math.pi / 2
    e = smooth(0, 0.8, u)                      # Eagle, lower and faster, gains a full lap on Columbia
    lx, ly = orbit(MOON, M_ORB - 10 * (1 - e), lerp(math.pi, A9 + 2 * math.pi + 26 * SC / M_ORB, e))
    dx, dy = docked_lm_pos(x, y, h)
    k = smooth(0.55, 0.8, u)
    lx, ly = lerp(lx, dx, k), lerp(ly, dy, k)
    end_ang = A9 + math.pi / 2 + math.pi - 4 * math.pi       # docked: nose to nose with the CSM
    draw_csm(d, x, y, h)
    draw_lm(d, lx, ly, lerp(-math.pi / 2 - 1.2, end_ang, e), ascent_only=True)
    if u > 0.85:
        d.text((x, y - 34), 'docked', fill=GOLD, font=F(13, True), anchor='mm')


def scene10(u):
    return 'moon' if u < 0.5 else 'wide'


@phase('10. Heading home (TEI)', met(135, 23, 42), 'P40  service engine burn, behind the Moon again', 'ascent stage cast off; left in lunar orbit', n=44, scene=scene10)
def _(d, u):
    if u < 0.5:
        v = u / 0.5
        c = lerp(A9, A10, v)
        r = M_ORB + 90 * smooth(0.6, 1.0, v) ** 2
        x, y = orbit(MOON, r, c)
        h = c + math.pi / 2 - 0.5 * smooth(0.6, 1.0, v)
        draw_csm(d, x, y, h)
        dx, dy = docked_lm_pos(x, y, h)
        sep = smooth(0.2, 0.55, v)
        out = c   # drift outward/backward from the CSM after jettison
        lx = dx + sep * (-60 * math.cos(h) + 25 * math.cos(out))
        ly = dy + sep * (-60 * math.sin(h) + 25 * math.sin(out))
        if v < 0.2:
            draw_lm(d, dx, dy, h + math.pi, ascent_only=True)
        else:
            la = A9 + 0.6 * (v - 0.2)
            lx2, ly2 = orbit(MOON, M_ORB - 6, la + 0.2)
            q = smooth(0.2, 0.6, v)
            draw_lm(d, lerp(dx, lx2, q), lerp(dy, ly2, q), h + math.pi + q * 0.8, ascent_only=True)
            if v < 0.6:
                d.text((lerp(dx, lx2, q), lerp(dy, ly2, q) + 30), 'ascent stage cast off', fill=GREY, font=F(12), anchor='mm')
        if v > 0.6:
            cs, sn = math.cos(h) * SC, math.sin(h) * SC
            d.polygon([(x - 15 * cs, y - 15 * sn), (x - 28 * cs - 3 * sn, y - 28 * sn + 3 * cs), (x - 28 * cs + 3 * sn, y - 28 * sn - 3 * cs)], fill=(255, 160, 60))
    else:
        w = (u - 0.5) / 0.5
        uu = 0.25 * w
        x, y = p_return(uu)
        draw_csm(d, x, y, heading(p_return, max(0.001, uu)))
        xm, ym = p_lunar(w, start=A10 - 1.9, turns=0.3, r=M_ORB - 8)
        draw_lm(d, xm, ym, A10 - 1.9 + w * 0.6 * math.pi + math.pi / 2, ascent_only=True)


@phase('11. Coasting home', met(150, 0), 'P23 star sightings  ·  P52 realign  ·  one small P41 thruster correction', '—', n=36, clock=('coasting', 'days 6-8 (timeline position approximate)'))
def _(d, u):
    uu = 0.25 + u * 0.73
    x, y = p_return(uu)
    draw_csm(d, x, y, heading(p_return, uu))


@phase('12. Entry and splashdown', met(195, 3, 6), 'P61 prepare  ·  P62 drop the service module  ·  P63-P67 entry guidance', '—', n=40)
def _(d, u):
    if u < 0.55:
        uu = 0.98 + u / 0.55 * 0.02
        x, y = p_return(min(uu, 1))
        x, y = lerp(x, ENTRY[0], u / 0.55), lerp(y, ENTRY[1], u / 0.55)
        draw_capsule(d, x, y)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], outline=(255, 140, 60), width=2)
    else:
        v = (u - 0.55) / 0.45
        x, y = lerp(ENTRY[0], EARTH[0] + 60, v), lerp(ENTRY[1], EARTH[1] + EARTH[2] - 16, v)
        draw_capsule(d, x, y, chutes=True)


SPLASH = met(195, 18, 35)

# ---------------------------------------------------------------- static layers
random.seed(11)
STARS = [(random.randrange(W), random.randrange(SKY_H), random.random()) for _ in range(140)]


def background(frame):
    im, d = canvas(W, H, NAVY)
    for x, y, b in STARS:
        tw = 0.6 + 0.4 * math.sin(frame * 0.3 + x)
        c = tuple(int(v * (0.35 + 0.65 * b * tw)) for v in STAR)
        d.point((x, y), fill=c, r=0.45 + 0.5 * b)
    ex, ey, er = EARTH
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(40, 100, 190))
    k = er / 88
    for bx, by, br in ((-30, -20, 34), (25, 30, 26), (10, -50, 18)):
        bx, by, br = bx * k, by * k, br * k
        d.ellipse([ex + bx - br, ey + by - br, ex + bx + br, ey + by + br], fill=(60, 140, 80))
    d.arc([ex - er, ey - er, ex + er, ey + er], 0, 360, fill=(150, 200, 255), width=2)
    mx, my, mr = MOON
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(170, 170, 165))
    for cx, cy, cr in ((-20, 10, 10), (15, -18, 7), (22, 20, 12), (-8, -30, 5)):
        d.ellipse([mx + cx - cr, my + cy - cr, mx + cx + cr, my + cy + cr], fill=(140, 140, 136))
    # faint trajectory guide
    for path in ((p_outbound, p_return) if mr < 100 else ()):
        pts = [path(i / 60) for i in range(61)]
        for a, b in zip(pts[::2], pts[1::2]):
            d.line([a, b], fill=(52, 64, 104), width=1.2)
    d.text((ex, ey + er + 15), 'Earth', fill=GREY, font=F(14), anchor='mm')
    d.text((mx, min(my + mr + 15, SKY_H - 12)), 'Moon', fill=GREY, font=F(14), anchor='mm')
    d.text((W - 14, 14), 'NOT TO SCALE', fill=DIM, font=F(12, True), anchor='ra')
    d.text((14, 12), 'Apollo 11: what the computers were doing', fill=WHITE, font=F(17, True))
    if mr > 100:
        d.text((14, 38), 'close-up at the Moon', fill=GOLD, font=F(14))
    return im, d


def wrap_text(d, text, font, width):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    lines.append(cur)
    return lines


def panel(d, i, ph, u, frame):
    y0 = SKY_H
    d.rectangle([0, y0, W, H], fill=PANEL)
    d.line([(0, y0), (W, y0)], fill=PANEL_EDGE, width=2)
    # timeline
    tx0, tx1, ty = 30, W - 30, y0 + 24
    d.line([(tx0, ty), (tx1, ty)], fill=DIM, width=3)
    total = SPLASH.total_seconds()
    for j, p in enumerate(PH):
        x = tx0 + (tx1 - tx0) * p['t'].total_seconds() / total
        col = WHITE if j == i else (DIM if j > i else GREY)
        d.ellipse([x - 4.5, ty - 4.5, x + 4.5, ty + 4.5], fill=col)
    nxt = PH[i + 1]['t'] if i + 1 < len(PH) else SPLASH
    tnow = ph['t'] + (nxt - ph['t']) * u
    xn = tx0 + (tx1 - tx0) * tnow.total_seconds() / total
    d.polygon([(xn - 7, ty - 14), (xn + 7, ty - 14), (xn, ty - 6)], fill=GOLD)
    d.text((tx0, ty + 10), 'launch', fill=GREY, font=F(12))
    d.text((tx1, ty + 10), 'splashdown, day 8', fill=GREY, font=F(12), anchor='ra')
    # title + clock (clock shows the phase's own start time)
    d.text((30, y0 + 52), ph['title'], fill=WHITE, font=F(23, True))
    big, small = ph['clock'] or (f"MET {fmt_met(ph['t'])}", edt(ph['t']) + ' EDT')
    d.text((W - 30, y0 + 54), big, fill=GOLD, font=MONO(19, True), anchor='ra')
    d.text((W - 30, y0 + 80), small, fill=GREY, font=F(14), anchor='ra')
    # computers
    for k, (label, key, col) in enumerate((('Command module computer (Comanche 055)', 'cm', CMCOL),
                                           ('Lunar module computer (Luminary 099)', 'lm', LMCOL))):
        y = y0 + 112 + k * 62
        d.rectangle([30, y + 4, 42, y + 16], fill=col)
        d.text((52, y), label, fill=col, font=F(15, True))
        for m, line in enumerate(wrap_text(d, ph[key], MONO(15), W - 90)[:2]):
            d.text((52, y + 22 + m * 19), line, fill=WHITE if ph[key] not in ('off', '—') else DIM, font=MONO(15))
    if ph['alarm'] and ph['alarm'][0] <= u <= ph['alarm'][1] and (frame // 3) % 2 == 0:
        d.rounded_rectangle([W - 340, 40, W - 14, 76], radius=7, fill=ALARM)
        d.text((W - 177, 58), ph.get('alarm_text', 'PROGRAM ALARM 1202 / 1201  ·  "GO"'), fill=WHITE, font=F(15, True), anchor='mm')


STILLS = '--stills' in sys.argv[2:]
still_dir = out_dir / 'stills'
vid_dir = out_dir / '_frames'
if vid_dir.exists():
    shutil.rmtree(vid_dir)
vid_dir.mkdir()
FRAME_MS = 90
gif_frames, durations, frame, vk = [], [], 0, 0
FADE = 7                                             # cross-fade frames at every cut (phase change or scene change)


def dissolve(a, b, t):
    """Fade the sky between two frames; the caption panel swaps at the midpoint so its text never double-exposes."""
    out = Image.blend(a, b, t)
    y = SKY_H * OUT
    out.paste((a if t < 0.5 else b).crop((0, y, a.width, a.height)), (0, y))
    return out
def emit(img, ms):
    """One frame into the video (repeated to fill ms) and the GIF."""
    global vk
    first = vid_dir / f'{vk:05d}.png'
    img.save(first, compress_level=1)
    for r in range(1, max(1, round(ms / FRAME_MS))):
        os.link(first, vid_dir / f'{vk + r:05d}.png')
    vk += max(1, round(ms / FRAME_MS))
    gif_frames.append(img.resize((W, H), Image.LANCZOS).convert('P', palette=Image.Palette.ADAPTIVE, colors=64))
    durations.append(ms)


prev_im, prev_scene, first_im = None, None, None
for i, ph in enumerate(PH):
    n = ph['n']
    for f in range(n):
        u = f / (n - 1)
        scene = ph['scene'](u) if callable(ph['scene']) else ph['scene']
        set_scene(scene)
        big, d = background(frame)
        ph['draw'](d, u)
        panel(d, i, ph, u, frame)
        im = shrink(big, OUT)
        if prev_im is not None and (f == 0 or scene != prev_scene):
            for k in range(1, FADE + 1):                 # dissolve instead of a jump cut
                emit(dissolve(prev_im, im, k / (FADE + 1)), FRAME_MS)
        emit(im, 1400 if f == 0 else FRAME_MS)          # pause on each new title
        prev_im, prev_scene = im, scene
        first_im = first_im or im
        if STILLS:
            mid = f == n // 2
            lit = ph['alarm'] and ph['alarm'][0] <= u <= ph['alarm'][1] and (frame // 3) % 2 == 0
            if mid and not (ph['alarm'] and ph['alarm'][0] <= u <= ph['alarm'][1]):
                still_dir.mkdir(exist_ok=True); im.save(still_dir / f'phase-{i + 1:02d}.png', optimize=True)
            if lit and not (still_dir / f'phase-{i + 1:02d}-alarm.png').exists():
                still_dir.mkdir(exist_ok=True); im.save(still_dir / f'phase-{i + 1:02d}-alarm.png', optimize=True)
            if ph['alarm'] and f == max(0, int(ph['alarm'][0] * (n - 1)) - 2):
                still_dir.mkdir(exist_ok=True); im.save(still_dir / f'phase-{i + 1:02d}.png', optimize=True)
        frame += 1
durations[-1] = 3000
for r in range(round(3000 / FRAME_MS) - 1):
    os.link(vid_dir / f'{vk - 1:05d}.png', vid_dir / f'{vk + r:05d}.png')
vk += round(3000 / FRAME_MS) - 1
for k in range(1, 2 * FADE + 1):                      # the video loops: dissolve back to the launch
    emit(dissolve(prev_im, first_im, k / (2 * FADE + 1)), FRAME_MS)

gif = out_dir / '06-mission.gif'
gif_frames[0].save(gif, save_all=True, append_images=gif_frames[1:], duration=durations, loop=0, optimize=True, disposal=1)
print(gif.relative_to(root), f'{gif.stat().st_size / 1024:.0f} KB', len(gif_frames), 'frames')

if shutil.which('ffmpeg'):
    mp4 = out_dir / '06-mission.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(round(1000 / FRAME_MS)), '-i', str(vid_dir / '%05d.png'),
                    '-pix_fmt', 'yuv420p', '-vcodec', 'libx264', '-crf', os.environ.get('MISSION_CRF', '24'), '-tune', 'animation',
                    '-movflags', '+faststart', str(mp4)], check=True)
    print(mp4.relative_to(root), f'{mp4.stat().st_size:,} bytes', f'{W * OUT}x{H * OUT}')
shutil.rmtree(vid_dir)


# ---------------------------------------------------------------- extra figures (with --stills)
# Apollo 8 still for "Never Would Happen" (post 9): Lovell's P01 selection on the way home.
# Times: Apollo 8 range zero 12:51:00 GMT, 21 Dec 1968 (EST = GMT - 5); event MET 106:27:28 and
# splashdown MET 147:00:42 from the Apollo 8 Flight Journal, as cited in the post.
def apollo8_still():
    set_scene('wide')
    im, d = background(0)
    d.rectangle([0, 0, 560, 34], fill=NAVY)
    d.text((14, 12), 'Apollo 8: what the computer was doing', fill=WHITE, font=F(17, True))
    uu = 0.55
    x, y = p_return(uu)
    draw_csm(d, x, y, heading(p_return, uu))
    y0 = SKY_H
    d.rectangle([0, y0, W, H], fill=PANEL)
    d.line([(0, y0), (W, y0)], fill=PANEL_EDGE, width=2)
    tx0, tx1, ty = 30, W - 30, y0 + 24
    d.line([(tx0, ty), (tx1, ty)], fill=DIM, width=3)
    ev, spl = met(106, 27, 28), met(147, 0, 42)
    xn = tx0 + (tx1 - tx0) * ev.total_seconds() / spl.total_seconds()
    d.polygon([(xn - 7, ty - 14), (xn + 7, ty - 14), (xn, ty - 6)], fill=GOLD)
    d.text((tx0, ty + 10), 'launch', fill=GREY, font=F(12))
    d.text((tx1, ty + 10), 'splashdown, day 7', fill=GREY, font=F(12), anchor='ra')
    d.text((30, y0 + 52), 'Apollo 8, coasting home: P01 by mistake', fill=WHITE, font=F(23, True))
    t = dt.datetime(1968, 12, 21, 12, 51, 0) + ev - dt.timedelta(hours=5)
    d.text((W - 30, y0 + 54), f'MET {fmt_met(ev)}', fill=GOLD, font=MONO(19, True), anchor='ra')
    d.text((W - 30, y0 + 80), t.strftime('%a %d %b %Y, ') + t.strftime('%I:%M %p').lstrip('0') + ' EST', fill=GREY, font=F(14), anchor='ra')
    rows = (('Command module computer (Colossus 237)', CMCOL,
             'Lovell keys a star number where a program number belongs  ·  P01 (prelaunch) starts  ·  platform alignment lost; the crew realigns on the stars', WHITE),
            ('Lunar module', LMCOL, 'none: Apollo 8 flew without one', DIM))
    for k, (label, col, text, tc) in enumerate(rows):
        yy = y0 + 112 + k * 70
        d.rectangle([30, yy + 4, 42, yy + 16], fill=col)
        d.text((52, yy), label, fill=col, font=F(15, True))
        for m, line in enumerate(wrap_text(d, text, MONO(15), W - 90)[:2]):
            d.text((52, yy + 22 + m * 19), line, fill=tc, font=MONO(15))
    return shrink(im, OUT)
    return im


# Mission strip for Part 4: which surviving program flew on each mission, Apollo 8 to Apollo-Soyuz.
# Program-to-flight table as in tools/lineage_data.py (PROGS); Apollo 14's command module source is lost.
STRIP = [  # mission, launch, CM program, LM program, reached Moon, landed
    ('Apollo 8', 'Dec 1968', 'Colossus 237', None, True, False),
    ('Apollo 9', 'Mar 1969', 'Colossus 249', 'Sundance*', False, False),
    ('Apollo 10', 'May 1969', 'Comanche 045*', 'Luminary 069', True, False),
    ('Apollo 11', 'Jul 1969', 'Comanche 055', 'Luminary 099', True, True),
    ('Apollo 12', 'Nov 1969', 'Comanche 067*', 'Luminary 116', True, True),
    ('Apollo 13', 'Apr 1970', 'Comanche 072*', 'Luminary 131', True, False),
    ('Apollo 14', 'Jan 1971', 'lost', 'Luminary 178*', True, True),
    ('Apollo 15', 'Jul 1971', 'Artemis 072', 'Luminary 210', True, True),
    ('Apollo 16', 'Apr 1972', 'Artemis 072', 'Luminary 210', True, True),
    ('Apollo 17', 'Dec 1972', 'Artemis 072', 'Luminary 210', True, True),
    ('Skylab 2-4', '1973', 'Skylark 048*', None, False, False),
    ('Apollo-Soyuz', 'Jul 1975', 'Skylark 048*', None, False, False),
]


def mission_strip(mark='Apollo 11'):
    SW, SH = 1100, 300
    im, d = canvas(SW, SH, PANEL)
    for x, y, b in STARS[:60]:
        d.point((x * SW // W, y * 70 // SKY_H), fill=tuple(int(v * (0.3 + 0.5 * b)) for v in STAR), r=0.5 + 0.4 * b)
    d.text((16, 12), 'Apollo 8 to Skylab: the program each computer flew', fill=WHITE, font=F(16, True))
    d.text((SW - 16, 14), '15 surviving programs', fill=DIM, font=F(11, True), anchor='ra')
    n = len(STRIP)
    x0, x1, ty = 118, SW - 62, 92
    d.line([(x0, ty), (x1, ty)], fill=DIM, width=3)
    for j, (mis, when, cm, lm, moon, landed) in enumerate(STRIP):
        x = x0 + (x1 - x0) * j / (n - 1)
        hot = mis == mark
        if moon:
            d.ellipse([x - 6, ty - 6, x + 6, ty + 6], fill=WHITE if hot else GREY)
        else:
            d.ellipse([x - 6, ty - 6, x + 6, ty + 6], outline=GREY, width=2, fill=PANEL)
        if landed:
            d.line([(x, ty - 8), (x, ty - 24)], fill=GREY, width=2)
            d.polygon([(x, ty - 24), (x + 10, ty - 20), (x, ty - 16)], fill=ALARM)
        if hot:
            d.polygon([(x - 8, ty - 40), (x + 8, ty - 40), (x, ty - 30)], fill=GOLD)
        d.text((x, ty + 16), mis, fill=GOLD if hot else WHITE, font=F(12, True), anchor='ma')
        d.text((x, ty + 32), when, fill=GREY, font=F(10), anchor='ma')
        for k, (prog, col) in enumerate(((cm, CMCOL), (lm, LMCOL))):
            yy = ty + 62 + k * 46
            if prog is None:
                d.text((x, yy + 6), '—', fill=DIM, font=MONO(13), anchor='ma')
                continue
            name, _, num = prog.partition(' ')
            dim = prog == 'lost'
            d.text((x, yy), name, fill=DIM if dim else col, font=MONO(12), anchor='ma')
            if num:
                d.text((x, yy + 15), num, fill=WHITE if not hot else GOLD, font=MONO(12), anchor='ma')
    for k, (label, col) in enumerate((('CM', CMCOL), ('LM', LMCOL))):
        yy = ty + 62 + k * 46
        d.rectangle([16, yy + 3, 26, yy + 13], fill=col)
        d.text((30, yy), label, fill=col, font=F(12, True))
    d.text((16, SH - 22), 'filled dot: reached the Moon   hollow dot: did not   flag: landed   * reconstruction (Sundance unconfirmed; Skylark disassembled from flown ropes)   lost: no surviving source',
           fill=GREY, font=F(11))
    return shrink(im, OUT)


def alarm_still():
    # Phase 6 with the alarm banner lit, stamped at the first 1202 (MET 102:38:22, Mission Report), not the phase start.
    i = next(k for k, p in enumerate(PH) if p['alarm'])
    ph = dict(PH[i])
    first = met(102, 38, 22)
    ph['clock'] = (f'MET {fmt_met(first)}', edt(first) + ' EDT  ·  first 1202')
    ph["alarm_text"] = "PROGRAM ALARM 1202"    # no "GO" yet: Houston's Go came 31 s later; the first 1201 came later, at 102:42:18
    nxt = PH[i + 1]['t']
    u = (first - ph['t']).total_seconds() / (nxt - ph['t']).total_seconds()
    set_scene(ph['scene'](u) if callable(ph['scene']) else ph['scene'])
    im, d = background(0)
    ph['draw'](d, u)
    panel(d, i, ph, u, 0)
    return shrink(im, OUT)


if STILLS:
    alarm_still().save(still_dir / f'phase-{next(k for k, p in enumerate(PH) if p["alarm"]) + 1:02d}-alarm.png', optimize=True)
    apollo8_still().save(still_dir / 'apollo8-p01.png', optimize=True)
    mission_strip().save(still_dir / 'mission-strip.png', optimize=True)
    print('stills:', ', '.join(sorted(p.name for p in still_dir.glob('*.png'))))
