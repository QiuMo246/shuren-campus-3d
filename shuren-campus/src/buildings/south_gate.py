#!/usr/bin/env python3
"""Hero landmark: south gate, stone tower, school sign and security booth."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bobkit import M, local

PURPLE = 'mat(color="#49325f", roughness=0.58)'


def _p(gx, gy, rot, x, y, z):
    px, py = local(gx, gy, rot, x, y)
    return px, py, z


def south_gate(s, tech):
    rot = 30.0
    gx, gy = local(tech["xy"][0], tech["xy"][1], rot, 0, -90)
    # Low stone sign wall is to the RIGHT of the tower, with no intersection.
    sx, sy = local(gx, gy, rot, 27, 0)
    s.box("school_sign_wall", sx, sy, 22, 1.1, 0, 3.4, rot, M["stone"])
    s.box("school_sign_cap", sx, sy, 22.4, 1.35, 3.4, .22, rot, M["frame"])
    tx, ty = local(gx, gy, rot, 27, -.60)
    s.panel("school_sign_lettering", tx, ty, 21.2, 2.65, .38, rot,
            "refs/generated/school_sign.png")
    s.box("sign_planter", *local(gx, gy, rot, 27, -1.45), 24, 1.7, 0, .42, rot, M["stone"])
    s.box("sign_hedge", *local(gx, gy, rot, 27, -1.45), 23.4, 1.25, .42, .48, rot, M["hedge"])
    # Large unlit electronic screen between the tower and the school-name wall.
    s.box("gate_led_screen", *local(gx, gy, rot, 14.4, -.90), 5.2, .34, 1.0, 4.2, rot, M["dark"])
    for x in (12.5, 16.3):
        s.box("gate_led_support", *local(gx, gy, rot, x, -.72), .18, .25, 0, 1.15, rot, M["metal"])
    # Marked short-stay bays in front of the sign wall, visible in gate photographs.
    for x in range(14, 39, 4):
        s.box("gate_parking_stripe", *local(gx, gy, rot, x, -6.2), .12, 8.8,
              .14, .025, rot, M["white"])
    # Tall stone tower: panel joints and the glazed vertical strip seen in photos.
    px, py = local(gx, gy, rot, 9, 0)
    s.box("gate_stone_tower", px, py, 5.5, 5.5, 0, 25.5, rot, M["wall_light"])
    s.box("gate_tower_base", px, py, 6.1, 6.1, 0, .45, rot, M["stone"])
    s.box("gate_tower_cap", px, py, 5.9, 5.9, 25.5, .38, rot, M["frame"])
    # Upper shaft is finely perforated stone on both visible faces, never glazing.
    s.panel("gate_tower_relief_front", *local(gx, gy, rot, 9, -2.80),
            5.34, 18.2, 7.0, rot, "refs/generated/gate_tower_relief.png")
    s.panel("gate_tower_relief_side", *local(gx, gy, rot, 11.80, 0),
            5.34, 18.2, 7.0, rot + 90, "refs/generated/gate_tower_relief.png")
    for z in [2.4 * i for i in range(1, 11)]:
        px, py = local(gx, gy, rot, 9, -2.82)
        s.box("tower_panel_joint", px, py, 5.45, .055, z, .035, rot, M["concrete"])
    for x in (8.95, 10.45):
        px, py = local(gx, gy, rot, x, -2.83)
        s.box("tower_vertical_joint", px, py, .035, .055, .5, 24.8, rot, M["concrete"])
    # Yellow retractable barrier: individual frames, diagonal braces and wheels.
    start, step, count = -6.4, 1.28, 9
    for i in range(count):
        x = start + i * step
        px, py = local(gx, gy, rot, x, 0)
        s.box("retractable_post", px, py, .20, .55, .20, 1.30, rot, M["yellow"])
        s.box("retractable_foot", px, py, .72, 1.05, 0, .20, rot, M["yellow"])
        s.spheres("gate_wheel", .14, [_p(gx, gy, rot, x, -.38, .16),
                                      _p(gx, gy, rot, x, .38, .16)], M["dark"])
        if i < count - 1:
            nx = x + step
            s.beam("retractable_x", _p(gx, gy, rot, x, -.30, .38),
                   _p(gx, gy, rot, nx, -.30, 1.28), .045, M["yellow"])
            s.beam("retractable_x", _p(gx, gy, rot, x, -.30, 1.28),
                   _p(gx, gy, rot, nx, -.30, .38), .045, M["yellow"])
    for z in (.35, 1.35):
        s.beam("retractable_rail", _p(gx, gy, rot, start, 0, z),
               _p(gx, gy, rot, start + (count - 1) * step, 0, z), .055, M["yellow"])
    # 180-degree rotating pedestrian gate between the booth and vehicle gate.
    rx, ry = local(gx, gy, rot, -8.7, 0)
    for y in (-.85, .85):
        s.cyl("turnstile_post", rx, ry + y, .09, 2.15, 0, M["metal"])
    s.cyl("turnstile_hub", rx, ry, .13, 1.25, .15, M["metal"])
    for angle in (0, 120, 240):
        import math
        a = math.radians(angle + rot)
        end = (rx + 1.0 * math.cos(a), ry + 1.0 * math.sin(a), 1.03)
        s.beam("turnstile_arm", (rx, ry, 1.03), end, .055, M["metal"])
    s.box("turnstile_reader", *local(gx, gy, rot, -9.6, -.9), .35, .35, 0, 1.25, rot, M["dark"])
    # Security booth with glazing on three sides and a projecting flat roof.
    bx, by = local(gx, gy, rot, -15.2, .2)
    s.box("security_booth", bx, by, 5.4, 4.5, 0, 3.0, rot, M["wall_light"])
    s.box("booth_base", bx, by, 5.6, 4.7, 0, .45, rot, M["base"])
    s.box("booth_front_glass", *local(gx, gy, rot, -15.2, -2.10), 4.5, .14, 1.0, 1.45, rot, M["glass"])
    s.box("booth_side_glass", *local(gx, gy, rot, -17.95, .2), .14, 3.6, 1.0, 1.45, rot, M["glass"])
    s.box("booth_door", *local(gx, gy, rot, -12.45, .6), .16, 1.45, .15, 2.35, rot, M["glass"])
    s.box("booth_roof", bx, by, 6.4, 5.5, 3.0, .32, rot, M["roof"])
    s.box("booth_light", *local(gx, gy, rot, -15.2, -2.20), 2.2, .16, 2.68, .16, rot,
          'mat(color="#f4e8ba", emissive="#f4e8ba", emission=0.4)')
    # Camera and short fence returns complete the entrance assembly.
    s.box("gate_camera_post", *local(gx, gy, rot, -12.0, -2.5), .12, .12, 0, 3.3, rot, M["metal"])
    s.box("gate_camera", *local(gx, gy, rot, -12.0, -2.65), .42, .55, 3.15, .28, rot, M["white"])
    for x0, length in ((-25, 14), (43, 18)):
        for i in range(int(length / 1.8) + 1):
            x = x0 + i * 1.8
            px, py = local(gx, gy, rot, x, .3)
            s.box("gate_fence_post", px, py, .10, .10, 0, 2.25, rot, M["metal"])
        for z in (.35, 1.2, 2.15):
            px, py = local(gx, gy, rot, x0 + length / 2, .3)
            s.box("gate_fence_rail", px, py, length, .08, z, .08, rot, M["metal"])
    # Stainless retractable bollards and mobile yellow/black road barriers.
    for i in range(12):
        x = -6.0 + i * 1.55
        s.cyl("gate_bollard", *local(gx, gy, rot, x, -4.7), .12, .88, .05, M["metal"])
    for center in (-1.5, 21.5):
        y = -9.0
        for i in range(7):
            x = center - 4.2 + i * 1.4
            s.beam("road_barricade_leg", _p(gx, gy, rot, x, y - .68, .12),
                   _p(gx, gy, rot, x, y, 1.35), .055, M["yellow"])
            s.beam("road_barricade_leg", _p(gx, gy, rot, x, y + .68, .12),
                   _p(gx, gy, rot, x, y, 1.35), .055, M["yellow"])
            if i < 6:
                nx = x + 1.4
                brace_mat = M["dark"] if i % 2 else M["yellow"]
                s.beam("road_barricade_x", _p(gx, gy, rot, x, y - .50, .32),
                       _p(gx, gy, rot, nx, y - .50, 1.15), .045, brace_mat)
                s.beam("road_barricade_x", _p(gx, gy, rot, x, y - .50, 1.15),
                       _p(gx, gy, rot, nx, y - .50, .32), .045, brace_mat)
            s.spheres("barricade_wheel", .10, [_p(gx, gy, rot, x, y - .68, .10),
                                               _p(gx, gy, rot, x, y + .68, .10)], M["dark"])
        for i in range(6):
            x = center - 4.2 + i * 1.4
            s.beam("barricade_top", _p(gx, gy, rot, x, y, 1.35),
                   _p(gx, gy, rot, x + 1.4, y, 1.35), .075,
                   M["dark"] if i % 2 else M["yellow"])
    # White municipal median guardrail in the road, visible in all frontage photos.
    rail_points = [(x, -12.7, .20) for x in [i * .48 - 36 for i in range(188)]]
    s.boxes("road_guard_vertical", .055, .075, .90, rail_points, rot, M["white"], gx, gy)
    for x in range(-36, 55, 6):
        s.box("road_guard_base", *local(gx, gy, rot, x, -12.7), .35, .30, 0, .18, rot, M["base"])
    for z in (.20, 1.10):
        s.box("road_guard_rail", *local(gx, gy, rot, 9, -12.7), 90, .09, z, .09, rot, M["white"])
    return gx, gy
