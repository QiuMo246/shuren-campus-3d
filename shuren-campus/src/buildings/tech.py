#!/usr/bin/env python3
"""Hero landmark: technology building and its south entrance axis."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bobkit import M, local
from templates.building_templates import wing

CANOPY = 'mat(color="#513930", roughness=0.78)'
JET = 'mat(color="#d7eff1", roughness=0.18, metallic=0.12)'
FLOWER = 'mat(color="#d7b64e", roughness=0.9)'


def _photo_facade(s, cx, cy, rot, h):
    """Overlay the broad glazed bays and terracotta screens seen in close photos."""
    recess, glass, fins, end_glass = [], [], [], []
    floors = max(2, round(h / 3.6))
    fh = h / floors
    for face in (-1, 1):
        for f in range(floors):
            z = .76 + f * fh
            for y in (-15, -7, 1, 9, 17):
                recess.append((face * 7.16, y, z))
                glass.append((face * 7.27, y, z + .12))
        for y in (-19, -11, -3, 5, 13, 21):
            fins.append((face * 7.40, y, 3.35))
    for f in range(floors):
        for x in (-5.15, 5.15):
            end_glass.append((x, -24.17, .85 + f * fh))
    s.boxes("tech_photo_recess", .16, 6.35, 2.48, recess, rot, M["dark"], cx, cy)
    s.boxes("tech_photo_glazing", .12, 5.95, 2.16, glass, rot, M["glass"], cx, cy)
    s.boxes("tech_photo_fin", .34, .40, h - 3.35, fins, rot, M["fin"], cx, cy)
    s.boxes("tech_corner_window", 1.08, .14, 1.95, end_glass, rot, M["glass"], cx, cy)


def tech_building(s, b):
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    # Photographs show two free-standing five-storey wings, not a solid court block.
    for side, label in ((-1, "B"), (1, "A")):
        x, y = local(cx, cy, rot, side * (w / 2 - 7), 4)
        wing(s, f"tech_{label.lower()}", x, y, 14, 48, h, rot, solar=True, fins=True)
        _photo_facade(s, x, y, rot, h)
        lx, ly = local(cx, cy, rot, side * (w / 2 - 7), -20.18)
        s.panel(f"tech_label_{label}", lx, ly, 4.6, 2.35, 16.7, rot,
                f"refs/generated/tech_{label.lower()}.png")
        # Strong white horizontal facade bands visible beneath the giant canopy.
        for z in (6.8, 10.4, 14.0, 17.6):
            px, py = local(cx, cy, rot, side * (w / 2 - 7), -20.28)
            s.box("tech_front_band", px, py, 14.3, .30, z, .30, rot, M["frame"])
    # Low glass atrium links the wings at the entrance, leaving the court open above.
    ax, ay = local(cx, cy, rot, 0, -24)
    s.box("atrium_floor", ax, ay, 30, 10, 0, 1.5, rot, M["base"])
    s.box("atrium_roof", ax, ay, 30.5, 10.5, 11.5, .40, rot, M["frame"])
    front_x, front_y = local(cx, cy, rot, 0, -29.08)
    s.box("atrium_front_glass", front_x, front_y, 30, .18, 1.5, 10, rot, M["glass_light"])
    for x in range(-15, 16, 3):
        px, py = local(cx, cy, rot, x, -29.22)
        s.box("atrium_mullion", px, py, .11, .16, 1.5, 10, rot, M["metal"])
    for z in (4.6, 7.9, 11.1):
        s.box("atrium_transom", front_x, front_y, 30, .18, z, .12, rot, M["metal"])
    for side in (-1, 1):
        px, py = local(cx, cy, rot, side * 15, -24)
        s.box("atrium_side_glass", px, py, .18, 10, 1.5, 10, rot, M["glass_light"])
    dx, dy = local(cx, cy, rot, 0, -29.25)
    s.box("atrium_entry_shadow", dx, dy, 5.2, .20, 1.5, 3.4, rot, M["dark"])
    s.box("atrium_entry_doors", dx, dy - .03, 4.5, .22, 1.5, 3.2, rot, M["glass"])
    s.box("atrium_door_stile", dx, dy - .08, .12, .24, 1.5, 3.2, rot, M["metal"])
    s.box("atrium_entry_canopy", *local(cx, cy, rot, 0, -30.2), 8, 3.0, 5.25, .28, rot, M["metal"])
    # Broad ceremonial stair and terraced green cheeks.
    for i in range(6):
        px, py = local(cx, cy, rot, 0, -34.6 + i * .88)
        s.box("tech_entry_step", px, py, 18, .95, 0, .25 * (i + 1), rot, M["concrete"])
    s.box("tech_entry_landing", *local(cx, cy, rot, 0, -29.9), 20, 2.0, 0, 1.5, rot, M["concrete"])
    flowers = []
    for side in (-1, 1):
        for i in range(3):
            px, py = local(cx, cy, rot, side * 10.8, -33.7 + i * 1.5)
            height = .36 + i * .34
            s.box("tech_planter_stone", px, py, 3.6, 2.0, 0, height, rot, M["stone"])
            s.box("tech_planter_hedge", px, py, 3.35, 1.75, height, .24, rot, M["hedge"])
            for dx in (-1.1, 0, 1.1):
                qx, qy = local(px, py, rot, dx, 0)
                flowers.append((qx, qy, height + .38))
        # Entrance railings follow the stair rise.
        pts = []
        for i in range(7):
            x, y = local(cx, cy, rot, side * 8.6, -35 + i * .9)
            pts.append((x, y, .9 + i * .23))
        s.tube("tech_stair_handrail", pts, .055, M["metal"])
    s.spheres("tech_planter_flowers", .22, flowers, FLOWER, subdiv=1)
    # Open courtyard and the high glazed bridge between the wings.
    s.box("tech_court", *local(cx, cy, rot, 0, 5), 28, 34, .02, .12, rot, M["concrete"])
    for side in (-1, 1):
        s.box("tech_court_garden", *local(cx, cy, rot, side * 10.5, 6), 5, 23, .14, .35, rot, M["hedge"])
    bx, by = local(cx, cy, rot, 0, 19)
    s.box("tech_skybridge", bx, by, 29.5, 4.0, 14.2, 2.5, rot, M["glass"])
    s.box("tech_bridge_floor", bx, by, 30, 4.2, 14.0, .28, rot, M["frame"])
    s.box("tech_bridge_roof", bx, by, 30, 4.2, 16.7, .25, rot, M["frame"])
    for x in range(-14, 15, 3):
        px, py = local(cx, cy, rot, x, 16.9)
        s.box("bridge_mullion", px, py, .10, .14, 14.3, 2.3, rot, M["metal"])
    # Giant dark-brown flat grille roof: rim, primary slats and lighter cross ties.
    cw, cd = w + 12, d + 10
    for dx, dy, ww, dd in [(0, cd / 2 - 1.5, cw, 3), (0, -cd / 2 + 1.5, cw, 3),
                           (cw / 2 - 1.5, 0, 3, cd), (-cw / 2 + 1.5, 0, 3, cd)]:
        px, py = local(cx, cy, rot, dx, dy)
        s.box("tech_canopy_rim", px, py, ww, dd, h + 2.6, 1.05, rot, CANOPY)
    # Opaque roof deck with a dense dark grille below; no bright see-through grid.
    s.box("tech_canopy_deck", cx, cy, cw - 2.8, cd - 2.8, h + 3.82, .18, rot, CANOPY)
    for i in range(37):
        x = -cw / 2 + 2.2 + i * (cw - 4.4) / 36
        px, py = local(cx, cy, rot, x, 0)
        s.box("tech_canopy_primary", px, py, .30, cd - 4, h + 3.50, .34, rot, CANOPY)
    for i in range(21):
        y = -cd / 2 + 3 + i * (cd - 6) / 20
        px, py = local(cx, cy, rot, 0, y)
        s.box("tech_canopy_cross_tie", px, py, cw - 4, .16, h + 3.32, .20, rot, CANOPY)
    for x in (-w / 2 + 3, w / 2 - 3):
        for y in (-d / 2 + 3, d / 2 - 3):
            px, py = local(cx, cy, rot, x, y)
            s.box("tech_canopy_column", px, py, .9, .9, h, 2.7, rot, M["dark"])


def fountain_axis(s, b):
    cx, cy = b["xy"]
    rot = b["rotation_deg"]
    px, py = local(cx, cy, rot, 0, -58)
    s.box("axis_plaza", px, py, 66, 52, 0, .18, rot, M["stone"])
    # Large rectangular fountain confirmed by the close-range photographs.
    fx, fy = local(cx, cy, rot, 0, -57)
    s.box("fountain_basin", fx, fy, 34, 16, .18, .52, rot, M["dark"])
    s.box("fountain_water", fx, fy, 32.8, 14.8, .55, .16, rot, M["water"])
    for dx, dy, ww, dd in [(0, 7.7, 34.6, .65), (0, -7.7, 34.6, .65),
                           (16.7, 0, .65, 15.4), (-16.7, 0, .65, 15.4)]:
        px, py = local(cx, cy, rot, dx, -57 + dy)
        s.box("fountain_coping", px, py, ww, dd, .62, .25, rot, M["concrete"])
    for x in range(-12, 13, 3):
        nozzle = local(cx, cy, rot, x, -57)
        s.cyl("fountain_nozzle", *nozzle, .10, .20, .70, M["metal"])
        pts = []
        for j in range(13):
            t = j / 12
            y = -57 - 3.4 + 6.8 * t
            z = .82 + 2.0 * (1 - (2 * t - 1) ** 2)
            px, py = local(cx, cy, rot, x, y)
            pts.append((px, py, z))
        s.tube("fountain_arc", pts, .045, JET)
    # Subtle paving joints give the large plaza a human scale.
    for x in range(-30, 31, 6):
        px, py = local(cx, cy, rot, x, -58)
        s.box("plaza_joint", px, py, .045, 50, .181, .012, rot, M["concrete"])
    for y in range(-80, -35, 6):
        px, py = local(cx, cy, rot, 0, y)
        s.box("plaza_joint", px, py, 64, .045, .181, .012, rot, M["concrete"])
