#!/usr/bin/env python3
"""Reusable standard academic/dormitory building templates."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bobkit import M, local


def wing(s, prefix, cx, cy, w, d, height, rot, solar=True, fins=True, arcade=False):
    """Academic wing; arcade mode follows the confirmed teaching-court photo."""
    s.box(prefix, cx, cy, w, d, 0, height, rot, M["wall_light"] if arcade else M["wall"])
    floors = max(2, round(height / 3.6))
    fh = height / floors
    long_x = w >= d
    length, depth = (w, d) if long_x else (d, w)
    n = max(2, int((length - 4) // (6.0 if arcade else 4.7)))
    glass, recess, mullions, shades = [], [], [], []
    ground_glass, columns = [], []
    if arcade:
        s.box("arcade_shadow", cx, cy, w - .8, d - .8, 0, 3.35, rot, M["dark"])
    else:
        s.box("stone_base", cx, cy, w + .25, d + .25, 0, 3.35, rot, M["base"])
    for f in range(floors):
        z = f * fh + .82
        for i in range(n):
            t = -length / 2 + 2.8 + i * (length - 5.6) / max(1, n - 1)
            for side in (-1, 1):
                p = (t, side * (depth / 2 + .055), z) if long_x else (side * (depth / 2 + .055), t, z)
                if arcade and f == 0:
                    ground_glass.append(p)
                    continue
                recess.append(p)
                glass.append((p[0], p[1] + side * .055, p[2]) if long_x
                             else (p[0] + side * .055, p[1], p[2]))
                for q in ((-1.25, 0, 1.25) if arcade else (-.48, .48)):
                    mullions.append((t + q, side * (depth / 2 + .15), z) if long_x
                                    else (side * (depth / 2 + .15), t + q, z))
                if arcade:
                    shades.append((t, side * (depth / 2 + .28), z + 2.30) if long_x
                                  else (side * (depth / 2 + .28), t, z + 2.30))
    if arcade:
        for i in range(n + 1):
            t = -length / 2 + .65 + i * (length - 1.3) / n
            for side in (-1, 1):
                columns.append((t, side * (depth / 2 + .12), 0) if long_x
                               else (side * (depth / 2 + .12), t, 0))
        gw0, gd0 = (4.15, .12) if long_x else (.12, 4.15)
        cw, cd = (.48, .65) if long_x else (.65, .48)
        s.boxes("arcade_ground_glass", gw0, gd0, 2.55, ground_glass, rot, M["glass"], cx, cy)
        s.boxes("arcade_pilotis", cw, cd, 3.35, columns, rot, M["frame"], cx, cy)
    rw, rd = ((4.50, .10) if long_x else (.10, 4.50)) if arcade else ((3.25, .10) if long_x else (.10, 3.25))
    gw, gd = ((4.12, .12) if long_x else (.12, 4.12)) if arcade else ((2.90, .12) if long_x else (.12, 2.90))
    s.boxes("window_recess", rw, rd, 2.45 if arcade else 2.00, recess, rot, M["dark"], cx, cy)
    s.boxes("window_glass", gw, gd, 2.10 if arcade else 1.68, glass, rot, M["glass"], cx, cy)
    s.boxes("window_mullion", .075, .14, 2.10 if arcade else 1.68, mullions, rot, M["frame"], cx, cy)
    if arcade:
        sw, sd = (4.55, .62) if long_x else (.62, 4.55)
        s.boxes("window_sunshade", sw, sd, .16, shades, rot, M["frame"], cx, cy)
    # Short end elevations: paired narrow windows and a full-height stair slot.
    end_windows = []
    for f in range(floors):
        if arcade and f == 0:
            continue
        z = f * fh + .85
        for side in (-1, 1):
            for t in (-depth * .23, depth * .23):
                end_windows.append((side * (w / 2 + .08), t, z) if long_x
                                   else (t, side * (d / 2 + .08), z))
    ew, ed = (.12, 1.25) if long_x else (1.25, .12)
    s.boxes("end_windows", ew, ed, 1.75, end_windows, rot, M["glass"], cx, cy)
    if fins:
        fin_pts = []
        for i in range(n + 1):
            t = -length / 2 + .65 + i * (length - 1.3) / n
            for side in (-1, 1):
                for q in ((-.28, 0, .28) if arcade else (0,)):
                    fin_pts.append((t + q, side * (depth / 2 + .18), 3.35) if long_x
                                   else (side * (depth / 2 + .18), t + q, 3.35))
        fw, fd = ((.16, .36) if long_x else (.36, .16)) if arcade else ((.48, .30) if long_x else (.30, .48))
        s.boxes("terracotta_fins", fw, fd, height - 3.35, fin_pts, rot,
                M["fin_orange"] if arcade else M["fin"], cx, cy)
    for f in range(1, floors + 1):
        z = f * fh - .14 if f < floors else height - .14
        s.box("floor_ledge", cx, cy, w + .48, d + .48, z, .28, rot, M["frame"])
    s.box("roof_slab", cx, cy, w + .55, d + .55, height, .32, rot, M["concrete"])
    # Roof parapet and accessible stair head.
    for dx, dy, ww, dd in [(0, d / 2, w + .7, .25), (0, -d / 2, w + .7, .25),
                           (w / 2, 0, .25, d), (-w / 2, 0, .25, d)]:
        x, y = local(cx, cy, rot, dx, dy)
        s.box("parapet", x, y, ww, dd, height + .3, .65, rot, M["frame"])
    ax, ay = local(cx, cy, rot, -length * .25, 0)
    s.box("roof_access", ax, ay, 4.2, 3.4, height + .32, 2.1, rot, M["wall_light"])
    if solar:
        panels = []
        rows = 2 if depth > 9 else 1
        count = max(2, int(length // 6.2))
        for r in range(rows):
            v = (r - (rows - 1) / 2) * depth * .38
            for i in range(count):
                u = -length / 2 + 3.3 + i * (length - 6.6) / max(1, count - 1)
                panels.append((u, v, height + .35) if long_x else (v, u, height + .35))
        pw, pd = (5.35, depth * .28) if long_x else (depth * .28, 5.35)
        s.boxes("solar_modules", pw, pd, .16, panels, rot, M["solar"], cx, cy)


def complex_building(s, b, double=False, connector="e", closed=False, arcade=False):
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, height = b["rotation_deg"], b["height"]
    slab = 11.5
    if double:
        parts = [(0, d / 2 - slab / 2, w, slab), (0, 0, w, slab),
                 (0, -d / 2 + slab / 2, w, slab)]
        xoff = (w / 2 - slab / 2) * (1 if connector == "e" else -1)
        parts.append((xoff, 0, slab, d))
    else:
        parts = [(0, d / 2 - slab / 2, w, slab), (0, -d / 2 + slab / 2, w, slab),
                 (w / 2 - slab / 2, 0, slab, d - 2 * slab)]
        if closed:
            parts.append((-w / 2 + slab / 2, 0, slab, d - 2 * slab))
    for i, (dx, dy, ww, dd) in enumerate(parts):
        x, y = local(cx, cy, rot, dx, dy)
        wing(s, f'{b["id"].lower()}_{i}', x, y, ww, dd, height, rot, arcade=arcade)
    if arcade:
        # Glazed corridor bands on the existing connector, as in the inner-court photo.
        if double:
            conn_x = xoff
            inner_x = conn_x + (-slab / 2 if connector == "e" else slab / 2)
            court_ys = (-d / 4, d / 4)
            span = d / 2 - slab - 2
        else:
            conn_x = w / 2 - slab / 2
            inner_x = conn_x - slab / 2
            court_ys = (0,)
            span = d - 2 * slab - 2
        for court_y in court_ys:
            px, py = local(cx, cy, rot, inner_x + .10, court_y)
            s.box("court_connector_glazing", px, py, .16, span, 6.15, 2.35, rot, M["glass_light"])
            for z in (5.95, 8.50):
                px, py = local(cx, cy, rot, inner_x + .16, court_y)
                s.box("court_connector_band", px, py, .30, span + .4, z, .26, rot, M["frame"])
            for dy in range(-int(span / 2) + 2, int(span / 2), 3):
                px, py = local(cx, cy, rot, inner_x + .20, court_y + dy)
                s.box("court_connector_mullion", px, py, .12, .10, 6.15, 2.35, rot, M["metal"])
    # Courtyard paving is below all wing footprints and does not fill the void.
    s.box("court_paving", cx, cy, max(1, w - 2 * slab), max(1, d - 2 * slab),
          .02, .12, rot, M["concrete"])
    iw, id_ = w - 2 * slab - 3, d - 2 * slab - 3
    if iw > 12 and id_ > 12:
        s.box("court_lawn", cx, cy, iw, id_, .14, .06, rot, M["grass"])
        s.box("court_cross_path", cx, cy, iw, 2.2, .20, .06, rot, M["stone"])
        s.box("court_cross_path", cx, cy, 2.2, id_, .20, .06, rot, M["stone"])
        trunks, crowns = [], []
        for dx in (-iw * .27, iw * .27):
            for dy in (-id_ * .27, id_ * .27):
                x, y = local(cx, cy, rot, dx, dy)
                trunks.append((x, y, .20))
                crowns.append((x, y, 3.05))
        s.cyls("court_tree_trunk", .13, 2.2, trunks, M["trunk"])
        s.spheres("court_tree_crown", 1.65, crowns, M["leaves2"], subdiv=1)


def north_small(s, b):
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    wing(s, "north_small", cx, cy, w, d, h, rot, solar=True, fins=False)
    # Aerial photograph: tall narrow vertical strips on the gym-like end facade.
    pts = [(-w / 2 + 4 + i * (w - 8) / 15, -d / 2 - .12, 3.6) for i in range(16)]
    s.boxes("north_vertical_slits", .72, .16, h - 5.0, pts, rot, M["glass"], cx, cy)


def dining_entry(s, b):
    """Confirmed student-canteen sign, glass canopy and dormitory stair bay."""
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    front = -d / 2 - .18
    entry_x = -w * .22
    px, py = local(cx, cy, rot, entry_x, front - 3.6)
    s.box("dining_entry_apron", px, py, 31, 10.5, .01, .16, rot, M["concrete"])
    px, py = local(cx, cy, rot, entry_x, front)
    s.box("dining_fascia", px, py, 27, .65, 3.45, 1.55, rot, M["wall_light"])
    px, py = local(cx, cy, rot, entry_x, front - .38)
    s.panel("dining_sign", px, py, 10.5, 1.18, 3.64, rot, "refs/generated/dining_sign.png")
    px, py = local(cx, cy, rot, entry_x, front - 3.45)
    s.box("dining_glass_canopy", px, py, 27, 6.7, 3.12, .18, rot, M["glass_light"])
    for dx in range(-13, 14, 3):
        px, py = local(cx, cy, rot, entry_x + dx, front - 3.45)
        s.box("dining_canopy_rafter", px, py, .16, 6.9, 3.02, .25, rot, M["metal"])
    for dy in (-.15, -6.75):
        px, py = local(cx, cy, rot, entry_x, front + dy)
        s.box("dining_canopy_edge", px, py, 27.3, .18, 3.00, .28, rot, M["metal"])
    for dx in (-12, 0, 12):
        px, py = local(cx, cy, rot, entry_x + dx, front - 6.35)
        s.box("dining_canopy_column", px, py, .24, .24, 0, 3.12, rot, M["metal"])
    px, py = local(cx, cy, rot, entry_x, front - .36)
    s.box("dining_entry_glazing", px, py, 23.5, .16, .20, 2.85, rot, M["glass"])
    for dx in range(-11, 12, 3):
        px, py = local(cx, cy, rot, entry_x + dx, front - .46)
        s.box("dining_door_mullion", px, py, .09, .18, .20, 2.85, rot, M["metal"])
    px, py = local(cx, cy, rot, entry_x, front - 7.05)
    s.box("dining_entry_step", px, py, 28, 1.35, 0, .20, rot, M["concrete"])
    # Tall red-and-glass stair strip and the dormitory number in the same photograph.
    bay_x = w / 2 - 10
    px, py = local(cx, cy, rot, bay_x, front - .10)
    s.box("dorm_stair_recess", px, py, 6.2, .20, 3.35, h - 3.35, rot, M["fin_orange"])
    for f in range(1, max(2, round(h / 3.6)) + 1):
        z = 3.35 + (f - 1) * 3.6 + .45
        if z + 2.35 > h:
            break
        for dx in (-1.45, 1.45):
            px, py = local(cx, cy, rot, bay_x + dx, front - .24)
            s.box("dorm_stair_glazing", px, py, 2.05, .16, z, 2.35, rot, M["glass"])
            s.box("dorm_stair_mullion", px, py, .09, .20, z, 2.35, rot, M["frame"])
    for dx in (-3.35, 3.35):
        px, py = local(cx, cy, rot, bay_x + dx, front - .18)
        s.box("dorm_bay_white_edge", px, py, .45, .32, 3.35, h - 3.35, rot, M["frame"])
    px, py = local(cx, cy, rot, w / 2 - 3.5, front - .25)
    s.panel("dormitory_2_label", px, py, 1.35, 1.35, h - 2.25, rot, "refs/generated/dorm_2.png")


def sports_hall(s, b):
    """Culture and sports centre with deep portal, balconies and side louvers."""
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    s.box("sports_hall", cx, cy, w, d, 0, h, rot, M["wall_light"])
    s.box("sports_base", cx, cy, w + .3, d + .3, 0, 2.8, rot, M["base"])
    for f in range(3):
        pts = [(x, side * (d / 2 + .08), 3.3 + f * 3.6)
               for x in range(-22, 23, 5) for side in (-1, 1)]
        s.boxes(f"hall_side_windows_{f}", 1.15, .15, 2.1, pts, rot, M["glass"], cx, cy)
    # The entrance is a deep shaded loggia, not one flat sheet of glazing.
    px, py = local(cx, cy, rot, 0, -d / 2 - .12)
    s.box("hall_loggia_shadow", px, py, w - 7, .18, .45, 10.75, rot, M["dark"])
    for z in (3.15, 6.55, 9.95):
        px, py = local(cx, cy, rot, -2.5, -d / 2 - .65)
        s.box("hall_loggia_balcony", px, py, w - 12, 2.5, z, .28, rot, M["frame"])
        px, py = local(cx, cy, rot, -2.5, -d / 2 - 1.88)
        s.box("hall_balcony_rail", px, py, w - 12, .10, z + .85, .12, rot, M["metal"])
        for x in range(-19, 16, 4):
            px, py = local(cx, cy, rot, x, -d / 2 - 1.88)
            s.box("hall_balcony_baluster", px, py, .08, .10, z + .25, .72, rot, M["metal"])
    for x in (-19, -6.3, 6.3, 19):
        px, py = local(cx, cy, rot, x, -d / 2 - 1.0)
        s.box("hall_portal_column", px, py, .75, 2.1, 0, 11.8, rot, M["frame"])
    for z in (3.0, 11.3):
        px, py = local(cx, cy, rot, 0, -d / 2 - 1.0)
        s.box("hall_portal_beam", px, py, w - 5, 2.1, z, .75, rot, M["frame"])
    px, py = local(cx, cy, rot, -7, -d / 2 - .25)
    s.box("hall_entry_glass", px, py, 17, .18, .35, 2.6, rot, M["glass"])
    for z in (3.65, 7.05):
        for x in (-14, -7, 0, 7):
            px, py = local(cx, cy, rot, x, -d / 2 - .24)
            s.box("hall_inner_window", px, py, 4.8, .16, z, 2.05, rot, M["glass"])
    px, py = local(cx, cy, rot, 15.2, -d / 2 - 1.84)
    s.box("hall_louver_shadow", px, py, 7.2, .18, .55, 9.9, rot, M["glass"])
    for x in (12.2, 13.2, 14.2, 15.2, 16.2, 17.2, 18.2):
        px, py = local(cx, cy, rot, x, -d / 2 - 1.98)
        s.box("hall_vertical_louver", px, py, .13, .20, .55, 9.9, rot, M["metal"])
    px, py = local(cx, cy, rot, -13.5, -d / 2 - .18)
    s.panel("sports_center_sign", px, py, 10.5, 1.25, 12.45, rot, "refs/generated/sports_center_sign.png")
    for i in range(4):
        px, py = local(cx, cy, rot, 0, -d / 2 - 2.0 - i * .75)
        s.box("hall_entry_step", px, py, 22, .8, 0, .22 * (4 - i), rot, M["concrete"])
    s.box("hall_roof", cx, cy, w + .8, d + .8, h, .4, rot, M["roof_light"])
    gx, gy = local(cx, cy, rot, 0, -3)
    s.box("hall_skylight", gx, gy, w * .62, d * .48, h + .4, .6, rot, M["glass_light"])
    for x in range(-15, 16, 5):
        px, py = local(cx, cy, rot, x, -3)
        s.box("skylight_rafter", px, py, .22, d * .5, h + .96, .18, rot, M["frame"])
    for side in (-1, 1):
        pts = [(x, side * d * .37, h + .42) for x in range(-21, 22, 7)]
        s.boxes("hall_solar", 5.6, d * .18, .16, pts, rot, M["solar"], cx, cy)
