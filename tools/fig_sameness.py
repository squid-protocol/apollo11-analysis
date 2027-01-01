#!/usr/bin/env python3
"""Three figures for "Two Spacecraft, One Program": what Apollo 11's two programs share, and the shared core drawn.

  blog/img/11-venn.svg       routine names only in Comanche 055, in both, only in Luminary 099 (areas to scale)
  blog/img/11-core-map.svg   the routines both programs have, in eight parts at the corners of an octagon; a 2x2 with a row
                             per spacecraft: links both programs have (green), links only this one has (red)
  blog/img/11-whole-map.svg  the same octagon with the routines only one program has added in the middle
  shared_code/core_parts.json  the per-part numbers the post's table uses

Counting follows tools/sym_files.py, so the totals match the post: a routine is a name the scan found in a program
file (NON_PROGRAM files left out); a link is (caller, callee, kind), kind being call or jump; "shared" routines are
names in both programs; the links compared are those between two shared routines.
A routine's part is decided by the file it sits in, in the command module's program (PARTS below). Code-line shares
per part come from shared_code/lines_Comanche055_to_Luminary099.json (definition A, partner files, lines in order).
Layout: each part is laid out on its own by Graphviz sfdp from the links either program has inside that part, then
the parts are set at the corners of an octagon. The positions carry no measurement; only the colours of the lines do.

Usage: python3 -I tools/fig_sameness.py REPO_ROOT SCAN_DIR      (SCAN_DIR holds scan_Comanche055/ and scan_Luminary099/)
Needs Graphviz (sfdp) on PATH.
"""
import collections, glob, json, math, sqlite3, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from code_lines import file_key, NON_PROGRAM

BLUE, ORANGE, RED, PURPLE, GREEN, PINK, TEAL, GREY = ('#2563c9', '#e08a3c', '#b3261e', '#8a5cc7', '#008a17',
                                                      '#ee7fac', '#00b894', '#a9b4c4')
INK, MUTED, LINE, FAINT, WHITE = '#1f1f1f', '#5f5f5f', '#cccccc', '#e4e4e4', '#ffffff'

PARTS = [  # (key, label, what it does, colour, file keys in the command module's program)
    ('pinball', 'Keyboard and display', 'reads the crew\'s keys and writes the display: Pinball, its verbs and nouns',
     ORANGE, ['PINBALL_GAME_BUTTONS_AND_LIGHTS', 'PINBALL_NOUN_TABLES', 'DISPLAY_INTERFACE_ROUTINES', 'KEYRUPT_UPRUPT',
              'EXTENDED_VERBS']),
    ('interp', 'Interpreter', 'runs the vector-math language most of the navigation is written in',
     PURPLE, ['INTERPRETER', 'RTB_OP_CODES', 'SINGLE_PRECISION_SUBROUTINES', 'INTERPRETIVE_CONSTANTS']),
    ('platform', 'Guidance platform', 'switches on, aligns and corrects the gyroscope platform',
     TEAL, ['IMU_MODE_SWITCHING_ROUTINES', 'IMU_CALIBRATION_AND_ALIGNMENT', 'IMU_COMPENSATION_PACKAGE',
            'INFLIGHT_ALIGNMENT_ROUTINES', 'P51_P53']),
    ('orbit', 'Orbit math', 'predicts where a spacecraft will be: conics, integration, time of free fall',
     GREEN, ['CONIC_SUBROUTINES', 'ORBITAL_INTEGRATION', 'INTEGRATION_INITIALIZATION', 'TIME_OF_FREE_FALL',
             'LATITUDE_LONGITUDE_SUBROUTINES', 'PLANETARY_INERTIAL_ORIENTATION',
             'LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES', 'MEASUREMENT_INCORPORATION', 'R30']),
    ('rendezvous', 'Rendezvous and burns', 'plans the burns that bring the two craft together, and fires an engine',
     PINK, ['P34_P35_P74_P75', 'P32_P33_P72_P73', 'STABLE_ORBIT_P38_P39', 'P40_P47', 'P30_P37', 'P20_P25', 'P76',
            'POWERED_FLIGHT_SUBROUTINES', 'SERVICER207', 'GROUND_TRACKING_DETERMINATION_PROGRAM_P21']),
    ('sched', 'Jobs and timers', 'decides what runs next: the Executive, the Waitlist and the timer housekeeping',
     BLUE, ['EXECUTIVE', 'WAITLIST', 'INTER_BANK_COMMUNICATION', 'INTERRUPT_LEAD_INS', 'SERVICE_ROUTINES',
            'T4RUPT_PROGRAM']),
    ('restart', 'Restarts and alarms', 'recovers from trouble: restart, the alarm routines, the self-test',
     RED, ['FRESH_START_AND_RESTART', 'RESTARTS_ROUTINE', 'PHASE_TABLE_MAINTENANCE', 'RESTART_TABLES',
           'ALARM_AND_ABORT', 'AGC_BLOCK_TWO_SELF_CHECK']),
    ('other', 'Other shared', 'telemetry, uplink, attitude maneuvers and smaller pieces', GREY, []),
]
PART_OF_FILE = {f: p[0] for p in PARTS for f in p[4]}


def load(scan, prog):
    db = sqlite3.connect(f"file:{glob.glob(f'{scan}/scan_{prog}/*master.db')[0]}?mode=ro", uri=True)
    files = {i: p for i, p in db.execute('select id, file_path from file_data')
             if p.endswith('.agc') and p.split('/')[-1] not in NON_PROGRAM}
    name, where = {}, {}
    for uid, fid, n in db.execute('select id, file_id, func_name from function_data'):
        if fid in files:
            name[uid] = n; where[n] = file_key(files[fid])
    links = set()
    for sf, s, d, kind in db.execute('select src_file_id, src_func_id, dst_func_id, kind from fcall_data'):
        if sf in files and s in name and d in name:
            links.add((name[s], name[d], kind))
    return where, links


def lens(r1, r2, d):
    if d >= r1 + r2: return 0.0
    if d <= abs(r1 - r2): return math.pi * min(r1, r2) ** 2
    a = r1 * r1 * math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    b = r2 * r2 * math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    c = 0.5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2))
    return a + b - c


def venn(n_c, n_l, n_both):
    W, H = 720, 548
    k = 150 / math.sqrt(n_c)                       # px per sqrt(routine): the larger circle has radius 150
    r1, r2 = k * math.sqrt(n_c), k * math.sqrt(n_l)
    target = math.pi * k * k * n_both
    lo, hi = abs(r1 - r2), r1 + r2
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lens(r1, r2, mid) > target else (lo, mid)
    d = (lo + hi) / 2
    cy = 232; x1 = W / 2 - d / 2; x2 = W / 2 + d / 2
    only_c, only_l = n_c - n_both, n_l - n_both
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui, sans-serif" '
         'font-size="14" role="img" aria-labelledby="vt vd">',
         '<title id="vt">What the two Apollo 11 programs share, by routine</title>',
         f'<desc id="vd">Two overlapping circles, drawn to scale. Columbia\'s program, Comanche 055, has {n_c:,} routines '
         f'and Eagle\'s, Luminary 099, has {n_l:,}. {n_both:,} routine names are in both: the Executive, the Waitlist, '
         f'the interpreter, Pinball, restarts, the self-check and the orbit math. {only_c:,} are only in Columbia\'s '
         f'program, among them re-entry and the command module\'s autopilots. {only_l:,} are only in Eagle\'s, among '
         'them landing, ascent and the throttle.</desc>',
         f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
         f'<text x="{W / 2}" y="28" text-anchor="middle" fill="{INK}" font-size="19" font-weight="700">'
         'Two programs, one shared core</text>',
         f'<text x="{W / 2}" y="52" text-anchor="middle" fill="{MUTED}">'
         'Routines in each Apollo 11 flight program, by name. Areas are to scale.</text>',
         f'<circle cx="{x1:.1f}" cy="{cy}" r="{r1:.1f}" fill="{BLUE}" fill-opacity="0.20" stroke="{BLUE}" stroke-width="2"/>',
         f'<circle cx="{x2:.1f}" cy="{cy}" r="{r2:.1f}" fill="{ORANGE}" fill-opacity="0.24" stroke="{ORANGE}" stroke-width="2"/>']
    xl, xr = (x1 - r1 + x2 - r2) / 2, (x1 + r1 + x2 + r2) / 2      # middles of the two crescents
    for x, n, lab in ((xl, only_c, 'only in'), (W / 2, n_both, 'in both'), (xr, only_l, 'only in')):
        big = 40 if lab == 'in both' else 26
        o.append(f'<text x="{x:.1f}" y="{cy + 4}" text-anchor="middle" fill="{INK}" font-size="{big}" font-weight="700">{n:,}</text>')
        o.append(f'<text x="{x:.1f}" y="{cy + 26}" text-anchor="middle" fill="{INK}">{lab if lab == "in both" else ""}</text>')
    o.append(f'<text x="{x1 - r1 - 12:.1f}" y="{cy - r1 + 10:.1f}" text-anchor="end" fill="{INK}" font-size="16" font-weight="700">Columbia</text>')
    o.append(f'<text x="{x1 - r1 - 12:.1f}" y="{cy - r1 + 30:.1f}" text-anchor="end" fill="{MUTED}">Comanche 055</text>')
    o.append(f'<text x="{x1 - r1 - 12:.1f}" y="{cy - r1 + 48:.1f}" text-anchor="end" fill="{MUTED}">{n_c:,} routines</text>')
    o.append(f'<text x="{x2 + r2 + 12:.1f}" y="{cy - r2 + 10:.1f}" fill="{INK}" font-size="16" font-weight="700">Eagle</text>')
    o.append(f'<text x="{x2 + r2 + 12:.1f}" y="{cy - r2 + 30:.1f}" fill="{MUTED}">Luminary 099</text>')
    o.append(f'<text x="{x2 + r2 + 12:.1f}" y="{cy - r2 + 48:.1f}" fill="{MUTED}">{n_l:,} routines</text>')
    y0 = cy + r1 + 34
    cols = [(24, 'start', 'Only Columbia', ['re-entry', 'thrust-vector control', 'its own autopilots', 'sextant marking']),
            (W / 2, 'middle', 'Both', ['Executive and Waitlist', 'interpreter', 'Pinball: keyboard and display',
                                       'restarts and self-check', 'orbit math']),
            (W - 24, 'end', 'Only Eagle', ['landing', 'ascent', 'the throttle', 'its own autopilots'])]
    for x, anchor, head, items in cols:
        o.append(f'<text x="{x}" y="{y0}" text-anchor="{anchor}" fill="{INK}" font-weight="700">{head}</text>')
        for i, it in enumerate(items):
            o.append(f'<text x="{x}" y="{y0 + 20 * (i + 1)}" text-anchor="{anchor}" fill="{INK}">{it}</text>')
    o.append('</svg>')
    return '\n'.join(o)


def sfdp(nodes, pairs):
    """Positions for one part, scaled into the unit disc."""
    if len(nodes) == 1: return {nodes[0]: (0.0, 0.0)}
    idx = {n: i for i, n in enumerate(nodes)}
    dot = 'graph g { overlap=prism; K=0.6; ' + ' '.join(f'n{i};' for i in idx.values()) + \
          ' '.join(f'n{idx[a]} -- n{idx[b]};' for a, b in sorted(pairs)) + ' }'
    out = subprocess.run(['sfdp', '-Tplain'], input=dot, capture_output=True, text=True, check=True).stdout
    pos = {}
    for line in out.splitlines():
        t = line.split()
        if t and t[0] == 'node': pos[nodes[int(t[1][1:])]] = (float(t[2]), float(t[3]))
    cx = sum(p[0] for p in pos.values()) / len(pos); cy = sum(p[1] for p in pos.values()) / len(pos)
    rmax = max(math.hypot(x - cx, y - cy) for x, y in pos.values()) or 1.0
    return {n: ((x - cx) / rmax, (y - cy) / rmax) for n, (x, y) in pos.items()}


SAME, OWN = '#0e9f6e', '#b8231b'         # link colours: in both programs / only in this one
RING = ['interp', 'platform', 'restart', 'orbit', 'rendezvous', 'sched', 'other', 'pinball']   # clockwise from top right
PW, CX, CY, R, DOT = 600, 300, 306, 212, 4.6   # panel width, octagon centre and radius, px per sqrt(routine)


def octagon(shared, part, links):
    """Every shared routine's place: eight parts at the corners of an octagon, each laid out on its own."""
    members = collections.defaultdict(list)
    for n in sorted(shared): members[part[n]].append(n)
    pos = {}
    for i, k in enumerate(RING):
        t = math.radians(22.5 + 45 * i)
        r = DOT * math.sqrt(len(members[k]))
        x, y = CX + R * math.sin(t), CY - R * math.cos(t)
        local = sfdp(members[k], {(a, b) for a, b, _ in links if part.get(a) == k and part.get(b) == k and a != b})
        for n, (u, v) in local.items(): pos[n] = (x + u * r, y + v * r)
    return members, pos


def strokes(links, pos, colour, width, opacity):
    pairs = sorted({(a, b) for a, b, _ in links if a != b})
    d = ''.join(f'M{pos[a][0]:.1f},{pos[a][1]:.1f}L{pos[b][0]:.1f},{pos[b][1]:.1f}' for a, b in pairs)
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-opacity="{opacity}"/>'


def dots(names, pos, colour):
    return (f'<g fill="{colour}" stroke="{WHITE}" stroke-width="0.4">'
            + ''.join(f'<circle cx="{pos[n][0]:.1f}" cy="{pos[n][1]:.1f}" r="2.3"/>' for n in names) + '</g>')


def woven(same, own, pos, turns=12):
    """Both kinds of link in one drawing, laid down in alternating batches so neither colour sits on top."""
    same, own = sorted(same), sorted(own)
    return ''.join(strokes(same[i::turns], pos, SAME, 0.7, 0.4) + strokes(own[i::turns], pos, OWN, 0.7, 0.4) for i in range(turns))


def middle_label(names, pos, craft):
    x, y = CX, max(pos[n][1] for n in names) + 20
    return ''.join(f'<text x="{x}" y="{y + dy:.1f}" text-anchor="middle" fill="{ink}" font-weight="{w}" font-size="15" '
                   f'stroke="{WHITE}" stroke-width="5" paint-order="stroke">{t}</text>'
                   for dy, t, ink, w in ((0, f'Only {craft}', INK, 600), (18, f'{len(names)} routines', MUTED, 400)))


def parts_drawn(members, pos):
    o = [dots(members[p[0]], pos, p[3]) for p in PARTS]
    label = {p[0]: p[1] for p in PARTS}
    for i, k in enumerate(RING):                    # label above the upper four parts, below the lower four
        xs, ys = zip(*(pos[n] for n in members[k]))
        x = (min(xs) + max(xs)) / 2
        y = min(ys) - 30 if i in (0, 1, 6, 7) else max(ys) + 24
        for dy, t, ink, weight in ((0, label[k], INK, 600), (18, f'{len(members[k])} routines', MUTED, 400)):
            o.append(f'<text x="{x:.1f}" y="{y + dy:.1f}" text-anchor="middle" fill="{ink}" font-weight="{weight}" '
                     f'font-size="15" stroke="{WHITE}" stroke-width="4" paint-order="stroke">{t}</text>')
    return ''.join(o)


def pct(n, of): return f'{100 * n / of:.0f}%'


def head(W, H, ids, title, desc, big, small):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui, sans-serif" '
            f'font-size="16" role="img" aria-labelledby="{ids}t {ids}d">',
            f'<title id="{ids}t">{title}</title>', f'<desc id="{ids}d">{desc}</desc>',
            f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
            f'<text x="24" y="36" fill="{INK}" font-size="25" font-weight="700">{big}</text>',
            f'<text x="24" y="64" fill="{MUTED}" font-size="17">{small}</text>']


CRAFT = (('Columbia', 'Comanche 055'), ('Eagle', 'Luminary 099'))


def core_map(shared, totals, members, pos, links_c, links_l):
    """Figure 2: rows = spacecraft, columns = links both programs have (green), links only this one has (red)."""
    both, TOP, PH = links_c & links_l, 86, 668
    W, H = 2 * PW, TOP + 2 * PH + 34
    nb = len(both); own = (links_c - links_l, links_l - links_c)
    share = [(pct(nb, nb + len(x)), pct(len(x), nb + len(x))) for x in own]
    o = head(W, H, 'm', 'The shared core of the two Apollo 11 programs: same links and unique links',
             f'Four drawings of the {len(shared):,} routines both programs have, as dots in eight parts at the corners of an '
             f'octagon, in the same places each time. Top row Columbia, bottom row Eagle. Left, in green, the {nb:,} '
             f'links both programs have: {share[0][0]} of Columbia\'s links in the shared core and {share[1][0]} of Eagle\'s. '
             f'Right, in red, the links only that program has: {len(own[0])} in Columbia\'s ({share[0][1]}) and '
             f'{len(own[1])} in Eagle\'s ({share[1][1]}).',
             'The shared core: mostly the same wiring',
             f'The {len(shared):,} routines both programs have, in the same places in all four drawings. Lines are calls and jumps.')
    shapes = parts_drawn(members, pos)
    for row, ((craft, prog), mine, total) in enumerate(zip(CRAFT, own, totals)):
        y = TOP + row * PH
        o.append(f'<line x1="24" x2="{W - 24}" y1="{y}" y2="{y}" stroke="{LINE}"/>')
        o.append(f'<text x="24" y="{y + 28}" fill="{INK}" font-size="20" font-weight="700">{craft} ({prog})</text>')
        o.append(f'<text x="{W - 24}" y="{y + 28}" text-anchor="end" fill="{MUTED}">{len(shared):,} of its {total:,} routines '
                 f'drawn; {total - len(shared)} not drawn, because only {craft} has them</text>')
        for col, (links, colour, width, opacity, what) in enumerate((
                (both, SAME, 0.9, 0.6, 'Same wiring'), (mine, OWN, 0.9, 0.6, 'Unique wiring'))):
            x = col * PW
            tail = f'{len(links):,} links, in both programs' if col == 0 else f'{len(links):,} links, only in {craft}'
            o.append(f'<text x="{x + 24}" y="{y + 60}" font-size="18" fill="{colour}"><tspan fill="{INK}" font-weight="700">'
                     f'{"abcd"[2 * row + col]}</tspan><tspan dx="10" font-weight="700">{what}: {share[row][col]}</tspan>'
                     f'<tspan dx="8" fill="{MUTED}" font-size="16">{tail}</tspan></text>')
            o.append(f'<g transform="translate({x},{y + 68})">{strokes(links, pos, colour, width, opacity)}{shapes}</g>')
    o.append(f'<text x="24" y="{H - 14}" fill="{MUTED}">Percentages are of that program\'s links between shared routines. '
             'Positions are for reading only.</text></svg>')
    return '\n'.join(o)


def whole_map(shared, where, members, pos, links):
    """Figure 4: the same octagon with the routines only one program has added in the middle."""
    both, TOP, PH = links[0] & links[1], 86, 668
    W, H = 2 * PW, TOP + PH + 52
    alone = [sorted(set(w) - shared) for w in where]
    total = [len(w) for w in where]
    frac = [(pct(len(both), len(l)), pct(len(l - both), len(l))) for l in links]
    o = head(W, H, 'w', 'The two whole Apollo 11 programs on one layout',
             f'Two drawings. The {len(shared):,} shared routines sit at the corners of the same octagon in both. In the middle '
             f'are the routines only that program has: {len(alone[0])} in Columbia\'s and {len(alone[1])} in Eagle\'s. '
             f'Green links are in both programs, {len(both):,}: {frac[0][0]} of Columbia\'s and {frac[1][0]} of Eagle\'s. '
             'Red links are only in that program.',
             'The whole programs: the same core around a different middle',
             'Figure 2\'s octagon, now with every routine. The dots in the middle are the routines only that spacecraft has.')
    shapes = parts_drawn(members, pos)
    for col, (craft, prog) in enumerate(CRAFT):
        x, mine, l = col * PW, alone[col], links[col]
        r = DOT * math.sqrt(len(mine)); inside = set(mine)
        at = dict(pos)
        for n, (u, v) in sfdp(mine, {(a, b) for a, b, _ in l if a in inside and b in inside and a != b}).items():
            at[n] = (CX + u * r, CY + v * r)
        o.append(f'<line x1="{x + 24}" x2="{x + PW - 24}" y1="{TOP}" y2="{TOP}" stroke="{LINE}"/>')
        o.append(f'<text x="{x + 24}" y="{TOP + 28}" font-size="20" fill="{INK}" font-weight="700">'
                 f'{"ab"[col]}<tspan dx="10">{craft} ({prog})</tspan></text>')
        o.append(f'<text x="{x + 24}" y="{TOP + 52}" fill="{MUTED}">{total[col]:,} routines: {len(shared):,} shared, '
                 f'<tspan fill="{INK}" font-weight="700">{len(mine)} only here</tspan></text>')
        o.append(f'<text x="{x + 24}" y="{TOP + 74}" fill="{MUTED}">{len(l):,} links: '
                 f'<tspan fill="{SAME}" font-weight="700">{frac[col][0]} same ({len(both):,})</tspan>, '
                 f'<tspan fill="{OWN}" font-weight="700">{frac[col][1]} unique ({len(l - both):,})</tspan></text>')
        o.append(f'<g transform="translate({x},{TOP + 84})">{woven(both, l - both, at)}{shapes}{dots(mine, at, INK)}'
                 f'{middle_label(mine, at, craft)}</g>')
    o.append(f'<text x="24" y="{H - 14}" fill="{MUTED}">A link is one routine calling or jumping to another. '
             'Positions are for reading only.</text></svg>')
    return '\n'.join(o)


def main(root, scan):
    root = Path(root)
    where_c, links_c = load(scan, 'Comanche055'); where_l, links_l = load(scan, 'Luminary099')
    shared = set(where_c) & set(where_l)
    part = {n: PART_OF_FILE.get(where_c[n], 'other') for n in shared}
    in_core = lambda links: {e for e in links if e[0] in shared and e[1] in shared}
    lc, ll = in_core(links_c), in_core(links_l)
    lines = json.loads((root / 'shared_code/lines_Comanche055_to_Luminary099.json').read_text())['per_file']
    by_key = {file_key(f): v for f, v in lines.items()}
    rows = []
    for key, lab, what, _, files in PARTS:
        names = [n for n in shared if part[n] == key]
        inside = lambda links: {e for e in links if part[e[0]] == key and part[e[1]] == key}
        a, b = inside(lc), inside(ll)
        fl = [by_key[f] for f in files if f in by_key]
        rows.append({'part': key, 'label': lab, 'does': what, 'shared_routines': len(names),
                     'links_inside_both': len(a & b), 'links_inside_either': len(a | b),
                     'links_inside_same': round(len(a & b) / len(a | b), 4) if a | b else None,
                     'cm_code_lines': sum(v['lines'] for v in fl), 'cm_code_lines_also_in_lm': sum(v['kept'] for v in fl),
                     'cm_files': files})
    cross = lambda links: {e for e in links if part[e[0]] != part[e[1]]}
    xb, xe = cross(lc & ll), cross(lc | ll)
    summary = {'routines_comanche': len(where_c), 'routines_luminary': len(where_l), 'shared_names': len(shared),
               'links_between_shared': {'both': len(lc & ll), 'comanche_only': len(lc - ll), 'luminary_only': len(ll - lc)},
               'links_between_parts': {'both': len(xb), 'either': len(xe)},
               'links_inside_parts': {'both': len(lc & ll) - len(xb), 'either': len(lc | ll) - len(xe)},
               'parts': rows}
    placed = octagon(shared, part, lc | ll)
    (root / 'shared_code/core_parts.json').write_text(json.dumps(summary, indent=1) + '\n')
    (root / 'blog/img/11-venn.svg').write_text(venn(len(where_c), len(where_l), len(shared)) + '\n', encoding='utf-8')
    (root / 'blog/img/11-core-map.svg').write_text(
        core_map(shared, (len(where_c), len(where_l)), *placed, lc, ll) + '\n', encoding='utf-8')
    (root / 'blog/img/11-whole-map.svg').write_text(
        whole_map(shared, (where_c, where_l), *placed, (links_c, links_l)) + '\n', encoding='utf-8')
    print(f"routines {len(where_c)} / {len(where_l)}, shared {len(shared)}; links between shared: both {len(lc & ll)}, "
          f"Comanche only {len(lc - ll)}, Luminary only {len(ll - lc)}")
    print(f'  links between parts: {len(xb)} of {len(xe)} the same; inside parts: {len(lc & ll) - len(xb)} of {len(lc | ll) - len(xe)}')
    for r in rows:
        share = f"{100 * r['cm_code_lines_also_in_lm'] / r['cm_code_lines']:.1f}%" if r['cm_code_lines'] else '-'
        same = f"{100 * r['links_inside_same']:.0f}%" if r['links_inside_same'] is not None else '-'
        print(f"  {r['label']:30s} {r['shared_routines']:4d} routines  links inside {r['links_inside_both']:4d}/{r['links_inside_either']:<4d} {same:>4s}"
              f"  code lines {r['cm_code_lines_also_in_lm']:5d}/{r['cm_code_lines']:<5d} {share}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
