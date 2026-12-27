#!/usr/bin/env python3
"""Reusable standard academic/dormitory building templates."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bobkit import M, local


def wing(s, prefix, cx, cy, w, d, height, rot, solar=True, fins=True):
    """Beige teaching-block wing with grouped windows and solar roof."""
    s.box(prefix, cx, cy, w, d, 0, height, rot, M["wall"])
    s.box("stone_base", cx, cy, w + .25, d + .25, 0, 3.35, rot, M["base"])
    floors = max(2, round(height / 3.6))
    fh = height / floors
    long_x = w >= d
    length, depth = (w, d) if long_x else (d, w)
    n = max(2, int((length - 4) // 4.7))
    glass, recess, mullions, bases = [], [], [], []
    for f in range(floors):
        z = f * fh + .82
        for i in range(n):
            t = -length / 2 + 2.8 + i * (length - 5.6) / max(1, n - 1)
            for side in (-1, 1):
                p = (t, side * (depth / 2 + .055), z) if long_x else (side * (depth / 2 + .055), t, z)
                recess.append(p)
                glass.append((p[0], p[1] + (side * .055 if long_x else 0),
                              p[2] if long_x else p[2])) if long_x else glass.append((p[0] + side * .055, p[1], p[2]))
                for q in (-.48, .48):
                    mullions.append((t + q, side * (depth / 2 + .15), z) if long_x
                                    else (side * (depth / 2 + .15), t + q, z))
                if f == 0:
                    bases.append(p)
    rw, rd = (3.25, .10) if long_x else (.10, 3.25)
    gw, gd = (2.90, .12) if long_x else (.12, 2.90)
    s.boxes("window_recess", rw, rd, 2.00, recess, rot, M["dark"], cx, cy)
    s.boxes("window_glass", gw, gd, 1.68, glass, rot, M["glass"], cx, cy)
    s.boxes("window_mullion", .075, .14, 1.68, mullions, rot, M["frame"], cx, cy)
    # Short end elevations: paired narrow windows and a full-height stair slot.
    end_windows = []
    for f in range(floors):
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
                fin_pts.append((t, side * (depth / 2 + .18), 3.35) if long_x
                               else (side * (depth / 2 + .18), t, 3.35))
        fw, fd = (.48, .30) if long_x else (.30, .48)
        s.boxes("terracotta_fins", fw, fd, height - 3.35, fin_pts, rot, M["fin"], cx, cy)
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
        panels, grid = [], []
        rows = 2 if depth > 9 else 1
        count = max(2, int(length // 6.2))
        for r in range(rows):
            v = (r - (rows - 1) / 2) * depth * .38
            for i in range(count):
                u = -length / 2 + 3.3 + i * (length - 6.6) / max(1, count - 1)
                panels.append((u, v, height + .35) if long_x else (v, u, height + .35))
        pw, pd = (5.35, depth * .28) if long_x else (depth * .28, 5.35)
        s.boxes("solar_modules", pw, pd, .16, panels, rot, M["solar"], cx, cy)


def complex_building(s, b, double=False, connector="e", closed=False):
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
        wing(s, f'{b["id"].lower()}_{i}', x, y, ww, dd, height, rot)
    # Courtyard paving is below all wing footprints and does not fill the void.
    s.box("court_paving", cx, cy, max(1, w - 2 * slab), max(1, d - 2 * slab),
          .02, .12, rot, M["concrete"])


def north_small(s, b):
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    wing(s, "north_small", cx, cy, w, d, h, rot, solar=True, fins=False)
    # Aerial photograph: tall narrow vertical strips on the gym-like end facade.
    pts = [(-w / 2 + 4 + i * (w - 8) / 15, -d / 2 - .12, 3.6) for i in range(16)]
    s.boxes("north_vertical_slits", .72, .16, h - 5.0, pts, rot, M["glass"], cx, cy)


def sports_hall(s, b):
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    s.box("sports_hall", cx, cy, w, d, 0, h, rot, M["wall_light"])
    s.box("sports_base", cx, cy, w + .3, d + .3, 0, 2.8, rot, M["base"])
    for f in range(3):
        pts = [(x, side * (d / 2 + .08), 3.3 + f * 3.6)
               for x in range(-22, 23, 5) for side in (-1, 1)]
        s.boxes(f"hall_side_windows_{f}", 1.15, .15, 2.1, pts, rot, M["glass"], cx, cy)
    # White portal frames on the entrance end, with recessed glazing behind.
    for x in (-19, -6.3, 6.3, 19):
        px, py = local(cx, cy, rot, x, -d / 2 - 1.0)
        s.box("hall_portal_column", px, py, .75, 2.1, 0, 11.8, rot, M["frame"])
    for z in (3.0, 11.3):
        px, py = local(cx, cy, rot, 0, -d / 2 - 1.0)
        s.box("hall_portal_beam", px, py, w - 5, 2.1, z, .75, rot, M["frame"])
    px, py = local(cx, cy, rot, 0, -d / 2 - .12)
    s.box("hall_entry_glass", px, py, w - 8, .18, .5, 10.4, rot, M["glass"])
    for i in range(4):
        px, py = local(cx, cy, rot, 0, -d / 2 - 2.0 - i * .75)
        s.box("hall_entry_step", px, py, 22, .8, 0, .22 * (4 - i), rot, M["concrete"])
    s.box("hall_roof", cx, cy, w + .8, d + .8, h, .4, rot, M["roof"])
    gx, gy = local(cx, cy, rot, 0, -3)
    s.box("hall_skylight", gx, gy, w * .62, d * .48, h + .4, .6, rot, M["glass_light"])
    for x in range(-15, 16, 5):
        px, py = local(cx, cy, rot, x, -3)
        s.box("skylight_rafter", px, py, .22, d * .5, h + .96, .18, rot, M["frame"])
    for side in (-1, 1):
        pts = [(x, side * d * .37, h + .42) for x in range(-21, 22, 7)]
        s.boxes("hall_solar", 5.6, d * .18, .16, pts, rot, M["solar"], cx, cy)
