#!/usr/bin/env python3
"""Photo-checked pond, red-railed bridge and grey tiled Chinese pavilion."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bobkit import M, local

RED = 'mat(color="#763c31", roughness=.82)'
ROOF = 'mat(color="#555b5b", roughness=.94)'
RIDGE = 'mat(color="#3f4748", roughness=.90)'
ROCK = 'mat(color="#a9aaa3", roughness=1, shader="noise", scale=4, color2="#c0c0b8")'
POND = 'mat("water", color="#638a76", roughness=.15, shader="ripple", scale=2, bump=2)'


def _rail(s, cx, cy, rot, a, b, z=.55, height=1.05):
    distance = math.hypot(b[0] - a[0], b[1] - a[1])
    for level in (.18, height):
        s.beam("pavilion_red_rail", (*local(cx, cy, rot, *a), z + level),
               (*local(cx, cy, rot, *b), z + level), .065, RED)
    count = max(1, round(distance / .85))
    for i in range(count + 1):
        t = i / count
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        px, py = local(cx, cy, rot, x, y)
        s.box("pavilion_baluster", px, py, .10, .10, z, height, rot, RED)


def pond_and_pavilion(s):
    pcx, pcy, rot = -6, 14, 30
    s.box("pond_stone_basin", pcx, pcy, 21, 15, .01, .24, rot, M["base"])
    s.box("pond_water_rect", pcx, pcy, 19.8, 13.8, .24, .12, rot, POND)
    for dx, dy, w, d in ((0, 7.2, 21.4, .65), (0, -7.2, 21.4, .65),
                         (10.2, 0, .65, 14), (-10.2, 0, .65, 14)):
        s.box("pond_stone_coping", *local(pcx, pcy, rot, dx, dy), w, d,
              .25, .25, rot, M["concrete"])
    rocks = [(-15.5, 9.0, .65, 1.2, .8, 1.1), (-14.5, 11.2, .55, .8, 1.1, .9),
             (-13.2, 8.2, .40, 1.0, .7, .8), (-14.8, 19.8, .60, 1.1, .8, 1.2),
             (-12.9, 20.7, .45, .8, 1.0, .7), (2.0, 7.0, .55, 1.2, .7, .9),
             (3.1, 8.3, .38, .7, .9, .8), (-1.0, 7.1, .42, .9, .7, 1.1)]
    for i, (x, y, z, sx, sy, sz) in enumerate(rocks):
        s.emit(f'{s.name("pond_taihu_rock")} = icosphere(.9, subdiv=0) '
               f'| scale({sx},{sy},{sz}) | rot(12,18,{i * 37}) | move({x},{y},{z}) | {ROCK}')

    cx, cy = -2, 18
    s.box("pavilion_lower_base", cx, cy, 10, 10, .02, .22, rot, M["base"])
    s.box("pavilion_stone_platform", cx, cy, 9.5, 9.5, .24, .34, rot, M["concrete"])
    for x in (-3.25, 3.25):
        for y in (-3.25, 3.25):
            px, py = local(cx, cy, rot, x, y)
            s.cyl("pavilion_red_column", px, py, .15, 3.35, .56, RED)
            s.cyl("pavilion_column_foot", px, py, .24, .18, .54, M["stone"])
    for a, b in (((-3.4, -3.4), (3.4, -3.4)), ((-3.4, 3.4), (3.4, 3.4)),
                 ((-3.4, -3.4), (-3.4, 3.4)), ((3.4, -3.4), (3.4, 3.4))):
        s.beam("pavilion_frieze", (*local(cx, cy, rot, *a), 3.55),
               (*local(cx, cy, rot, *b), 3.55), .13, RED)
    _rail(s, cx, cy, rot, (-4.15, 4.15), (4.15, 4.15))
    _rail(s, cx, cy, rot, (-4.15, -4.15), (-4.15, 4.15))
    _rail(s, cx, cy, rot, (4.15, -4.15), (4.15, 4.15))
    _rail(s, cx, cy, rot, (-4.15, -4.15), (-1.3, -4.15))
    _rail(s, cx, cy, rot, (1.3, -4.15), (4.15, -4.15))

    s.emit(f'{s.name("pavilion_grey_hip_roof")} = load("refs/generated/pavilion_roof.obj") '
           f'| rot(0,0,{rot}) | move({cx},{cy},3.72) | {ROOF}')
    corners = [(-5, -5, 1.05), (5, -5, 1.05), (5, 5, 1.05), (-5, 5, 1.05)]
    mids = [(0, -5, 0), (5, 0, 0), (0, 5, 0), (-5, 0, 0)]
    for i, mid in enumerate(mids):
        c1, c2 = corners[i], corners[(i + 1) % 4]
        pts = [(*local(cx, cy, rot, p[0], p[1]), 3.75 + p[2]) for p in (c1, mid, c2)]
        s.tube("pavilion_lifted_eave", pts, .085, RIDGE)
        s.beam("pavilion_hip_ridge", (cx, cy, 5.76), pts[0], .075, RIDGE)
        for t in (.25, .5, .75):
            if t <= .5:
                u = t * 2
                p = tuple(c1[j] + (mid[j] - c1[j]) * u for j in range(3))
            else:
                u = (t - .5) * 2
                p = tuple(mid[j] + (c2[j] - mid[j]) * u for j in range(3))
            end = (*local(cx, cy, rot, p[0], p[1]), 3.75 + p[2])
            s.beam("pavilion_tile_channel", (cx, cy, 5.75), end, .027, RIDGE)

    # Stone bridge leaves a real opening in the south railing.
    bx, by = local(cx, cy, rot, 0, -8)
    s.box("pavilion_bridge_deck", bx, by, 2.6, 7.2, .22, .28, rot, M["concrete"])
    _rail(s, cx, cy, rot, (-1.25, -4.5), (-1.25, -11.5), z=.48, height=.95)
    _rail(s, cx, cy, rot, (1.25, -4.5), (1.25, -11.5), z=.48, height=.95)
    s.box("pond_access_path", *local(cx, cy, rot, 0, -13), 3.0, 4.0, .03, .16, rot, M["concrete"])
