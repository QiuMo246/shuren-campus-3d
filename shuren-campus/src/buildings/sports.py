#!/usr/bin/env python3
"""Sports precinct: track, football, racket courts, stands and rostrum."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bobkit import M, local

SEAT_RED = 'mat(color="#92534f", roughness=0.92)'
SEAT_BLUE = 'mat(color="#526d7c", roughness=0.92)'
SAND = 'mat(color="#d8c28b", roughness=1)'
FITNESS_PURPLE = 'mat(color="#49365f", roughness=.65)'
FITNESS_ORANGE = 'mat(color="#d89235", roughness=.55)'


def capsule(length, width, z, n=24):
    r, straight = width / 2, length - width
    pts = []
    for i in range(n + 1):
        a = math.radians(-90 + 180 * i / n)
        pts.append((straight / 2 + r * math.cos(a), r * math.sin(a), z))
    for i in range(n + 1):
        a = math.radians(90 + 180 * i / n)
        pts.append((-straight / 2 + r * math.cos(a), r * math.sin(a), z))
    return pts


def world(points, cx, cy, rot):
    return [(*local(cx, cy, rot, x, y), z) for x, y, z in points]


def capsule_solid(s, prefix, cx, cy, rot, length, width, z0, z1, mat):
    pts = ", ".join(f"({x:.2f}, {y:.2f})" for x, y, _ in capsule(length, width, z0))
    s.emit(f"{s.name(prefix)} = extrude2d([{pts}], {z0:.3f}, {z1:.3f}) "
           f"| rot(0, 0, {rot:.2f}) | move({cx:.3f}, {cy:.3f}, 0) | {mat}")


def line_box(s, prefix, cx, cy, rot, x, y, w, d, z=.64, mat=None):
    px, py = local(cx, cy, rot, x, y)
    s.box(prefix, px, py, w, d, z, .025, rot, mat or M["white"])


def track_and_field(s, b):
    cx, cy = b["xy"]
    length, width = b["size_wh"]
    rot = b["rotation_deg"]
    capsule_solid(s, "track_outer", cx, cy, rot, length, width, .02, .52, M["track"])
    capsule_solid(s, "grass_infield", cx, cy, rot, length - 14, width - 14, .50, .58,
                  'mat(color="#4d8a4b", roughness=1)')
    straight = length - width
    for i in range(7):
        lane_w = width - 1.0 - i * 1.16
        pts = world(capsule(straight + lane_w, lane_w, .57), cx, cy, rot)
        s.tube("continuous_lane", pts, .067, M["white"], closed=True)
    # A true rectangular association-football pitch fits inside the capsule infield.
    fw, fd = 86.0, 50.0
    for i in range(10):
        px, py = local(cx, cy, rot, -fw / 2 + (i + .5) * fw / 10, 0)
        color = "#4c914b" if i % 2 else "#5a9c52"
        s.box("mowing_stripe", px, py, fw / 10, fd, .58, .055, rot,
              f'mat(color="{color}", roughness=1)')
    for x, y, w, d in [(0, fd / 2, fw, .14), (0, -fd / 2, fw, .14),
                        (fw / 2, 0, .14, fd), (-fw / 2, 0, .14, fd), (0, 0, .14, fd)]:
        line_box(s, "pitch_marking", cx, cy, rot, x, y, w, d)
    pts = [(*local(cx, cy, rot, 9.15 * math.cos(2 * math.pi * i / 48),
                   9.15 * math.sin(2 * math.pi * i / 48)), .66) for i in range(49)]
    s.tube("football_centre_circle", pts, .065, M["white"])
    px, py = local(cx, cy, rot, 0, 0)
    s.cyl("centre_spot", px, py, .15, .025, .63, M["white"])
    for side in (-1, 1):
        # Penalty and six-yard boxes, drawn as three-sided rectangles.
        for depth, box_w in ((16.5, 40), (6.5, 22)):
            end = side * fw / 2
            inner = side * (fw / 2 - depth)
            line_box(s, "penalty_box", cx, cy, rot, (end + inner) / 2, box_w / 2,
                     depth, .13)
            line_box(s, "penalty_box", cx, cy, rot, (end + inner) / 2, -box_w / 2,
                     depth, .13)
            line_box(s, "penalty_box", cx, cy, rot, inner, 0, .13, box_w)
        # White goal frame and a shallow net cage.
        x = side * fw / 2
        for y in (-3.66, 3.66):
            s.beam("goal_post", (*local(cx, cy, rot, x, y), .64),
                   (*local(cx, cy, rot, x, y), 3.08), .065, M["white"])
            s.beam("goal_net_stay", (*local(cx, cy, rot, x, y), 3.08),
                   (*local(cx, cy, rot, x + side * 2, y), .64), .04, M["metal"])
        s.beam("goal_crossbar", (*local(cx, cy, rot, x, -3.66), 3.08),
               (*local(cx, cy, rot, x, 3.66), 3.08), .065, M["white"])
        # Full white net grid on the sloping back and floor, as in the field photos.
        for i in range(13):
            y = -3.60 + i * .60
            s.beam("goal_net_vertical", (*local(cx, cy, rot, x, y), 3.04),
                   (*local(cx, cy, rot, x + side * 2, y), .68), .014, M["white"])
            s.beam("goal_net_floor", (*local(cx, cy, rot, x, y), .68),
                   (*local(cx, cy, rot, x + side * 2, y), .68), .014, M["white"])
        for j in range(1, 8):
            t = j / 8
            xx = x + side * 2 * t
            z = 3.08 + (.64 - 3.08) * t
            s.beam("goal_net_horizontal", (*local(cx, cy, rot, xx, -3.66), z),
                   (*local(cx, cy, rot, xx, 3.66), z), .014, M["white"])
        for y in (-3.66, 3.66):
            for j in range(1, 6):
                z = .64 + j * .40
                t = (3.08 - z) / (3.08 - .64)
                xx = x + side * 2 * t
                s.beam("goal_side_net", (*local(cx, cy, rot, x, y), z),
                       (*local(cx, cy, rot, xx, y), z), .012, M["white"])
    # Long-jump runway and sand pit at the southern straight, clear of the pitch.
    line_box(s, "long_jump_runway", cx, cy, rot, -8, -33, 30, 1.15, .56, M["concrete"])
    line_box(s, "long_jump_pit", cx, cy, rot, -25, -33, 8, 3.0, .57, SAND)


def _court_lines(s, cx, cy, rot, w, d, z=.44):
    for x, y, ww, dd in [(0, d / 2, w, .10), (0, -d / 2, w, .10),
                          (w / 2, 0, .10, d), (-w / 2, 0, .10, d)]:
        line_box(s, "court_line", cx, cy, rot, x, y, ww, dd, z)


def racket_courts(s, b):
    cx, cy = b["xy"]
    total_w, total_d = b["size_wh"]
    rot = b["rotation_deg"]
    s.box("tennis_surround", cx, cy, total_w, total_d, .02, .35, rot, M["court_blue"])
    for offset in (-12.65, 12.65):
        tx, ty = local(cx, cy, rot, offset, 0)
        s.box("tennis_playing_surface", tx, ty, 24, 10.98, .36, .05, rot,
              'mat(color="#39799b", roughness=.92)')
        _court_lines(s, tx, ty, rot, 23.8, 10.97)
        for y in (-1.37, 1.37):
            line_box(s, "tennis_service", tx, ty, rot, 0, y, 12.8, .08, .45)
        for x in (-6.4, 6.4):
            line_box(s, "tennis_service", tx, ty, rot, x, 0, .08, 10.97, .45)
        line_box(s, "tennis_centre", tx, ty, rot, 0, 0, 12.8, .08, .45)
        for y in (-5.5, 5.5):
            px, py = local(tx, ty, rot, 0, y)
            s.cyl("tennis_net_post", px, py, .055, 1.25, .4, M["metal"])
        for z in (.65, .85, 1.05, 1.25, 1.45):
            s.beam("tennis_net_cord", (*local(tx, ty, rot, 0, -5.5), z),
                   (*local(tx, ty, rot, 0, 5.5), z), .015, M["metal"])
    # Basketball court remains in its separately confirmed open space.
    bx, by = local(-68, 54, rot, 42, 0)
    s.box("basketball_surround", bx, by, 33, 23, .02, .35, rot, M["court_green"])
    s.box("basketball_surface", bx, by, 28, 15, .36, .06, rot, M["court_green"])
    _court_lines(s, bx, by, rot, 28, 15, .44)
    line_box(s, "basket_centre", bx, by, rot, 0, 0, .10, 15, .44)
    pts = [(*local(bx, by, rot, 1.8 * math.cos(2 * math.pi * i / 32),
                   1.8 * math.sin(2 * math.pi * i / 32)), .46) for i in range(33)]
    s.tube("basket_centre_circle", pts, .045, M["white"])
    for side in (-1, 1):
        s.box("basket_key", *local(bx, by, rot, side * 11, 0), 6, 5, .43, .025, rot, M["court_red"])
        for y in (-2.5, 2.5):
            line_box(s, "basket_key_line", bx, by, rot, side * 11, y, 6, .09, .47)
        line_box(s, "basket_free_throw", bx, by, rot, side * 8, 0, .09, 5, .47)
        px, py = local(bx, by, rot, side * 13.2, 0)
        s.box("basket_pole", px, py, .18, .18, .4, 3.5, rot, M["dark"])
        px, py = local(bx, by, rot, side * 12.4, 0)
        s.box("basket_backboard", px, py, .12, 1.8, 3.0, 1.05, rot, M["white"])
        px, py = local(bx, by, rot, side * 11.95, 0)
        s.emit(f"{s.name('basket_rim')} = torus(.23, .028) | move({px:.2f}, {py:.2f}, 3.42) | {M['court_red']}")
    # Outdoor fitness strip documented beside the basketball courts.
    s.box("fitness_green_pad", *local(bx, by, rot, 0, -18), 30, 6, .02, .32, rot, M["court_green"])
    for i, x in enumerate((-12, -6, 0, 6, 12)):
        bar_z = 2.65 if i % 2 else 2.35
        for y in (-18.75, -17.25):
            px, py = local(bx, by, rot, x, y)
            s.cyl("fitness_purple_post", px, py, .075, bar_z - .3, .32, FITNESS_PURPLE)
        s.beam("fitness_orange_bar", (*local(bx, by, rot, x, -18.9), bar_z),
               (*local(bx, by, rot, x, -17.1), bar_z), .045, FITNESS_ORANGE)
    for x in (-9, 9):
        for dx in (-.65, .65):
            for y in (-20.1, -16.2):
                px, py = local(bx, by, rot, x + dx, y)
                s.cyl("parallel_bar_post", px, py, .055, 1.0, .32, FITNESS_PURPLE)
            s.beam("parallel_orange_bar", (*local(bx, by, rot, x + dx, -20.2), 1.35),
                   (*local(bx, by, rot, x + dx, -16.1), 1.35), .045, FITNESS_ORANGE)
    # Ball-stop fencing around the narrow two-court tennis slab.
    for side in (-1, 1):
        for i in range(15):
            px, py = local(cx, cy, rot, -24.5 + i * 49 / 14, side * (total_d / 2 - .1))
            s.cyl("tennis_fence_post", px, py, .045, 3.8, .35, M["metal"])
        for z in (1.2, 2.4, 3.8):
            s.beam("tennis_fence_rail", (*local(cx, cy, rot, -24.5, side * (total_d / 2 - .1)), z),
                   (*local(cx, cy, rot, 24.5, side * (total_d / 2 - .1)), z), .025, M["metal"])


def stands_and_rostrum(s, b):
    cx, cy = b["xy"]
    length, width = b["size_wh"]
    rot = b["rotation_deg"]
    # Two concrete seating banks, separated by the central rostrum/passage.
    for center in (-38, 38):
        for tier in range(7):
            y = -width / 2 - 1.6 - tier * 1.35
            px, py = local(cx, cy, rot, center, y)
            s.box("bleacher_tier", px, py, 38, 1.42, tier * .44, .44, rot, M["concrete"])
            px, py = local(cx, cy, rot, center, y + .20)
            s.box("bleacher_seat", px, py, 37.5, .52, tier * .44 + .44, .12, rot,
                  SEAT_RED if (tier + (center > 0)) % 3 else SEAT_BLUE)
        for x in (center - 18.5, center + 18.5):
            pts = []
            for tier in range(8):
                y = -width / 2 - 1.2 - tier * 1.35
                px, py = local(cx, cy, rot, x, y)
                pts.append((px, py, 1.0 + tier * .44))
            s.tube("bleacher_aisle_rail", pts, .045, M["metal"])
    # Ground-floor rooms flank an open passage to the permanently closed back gate.
    ry = -width / 2 - 11.0
    for side, tex in ((-1, "equipment"), (1, "broadcast")):
        rx, ry_world = local(cx, cy, rot, side * 9.2, ry)
        s.box("rostrum_side_room", rx, ry_world, 12.2, 10, 0, 3.2, rot, M["wall_light"])
        s.box("rostrum_room_door", *local(cx, cy, rot, side * 9.2, ry + 5.08), 2.2, .16, .1, 2.45, rot, M["glass"])
        s.panel("room_sign", *local(cx, cy, rot, side * 9.2, ry + 5.18), 3.4, .52, 2.55,
                rot, f"refs/generated/{tex}.png")
    s.box("rostrum_upper_floor", *local(cx, cy, rot, 0, ry), 30.5, 10.2, 3.15, .40, rot, M["concrete"])
    s.box("rostrum_upper_room", *local(cx, cy, rot, 0, ry - .6), 29, 8.2, 3.55, 2.75, rot, M["wall_light"])
    s.box("rostrum_front_glass", *local(cx, cy, rot, 0, ry + 4.35), 27, .18, 3.8, 1.9, rot, M["glass"])
    s.box("rostrum_led_band", *local(cx, cy, rot, 0, ry + 4.55), 30, .28, 5.75, .85, rot, M["dark"])
    s.panel("rostrum_led_text", *local(cx, cy, rot, 0, ry + 4.72), 28, .65, 5.84, rot,
            "refs/generated/led.png")
    s.box("rostrum_roof_deck", *local(cx, cy, rot, 0, ry), 31, 10.5, 6.35, .30, rot, M["concrete"])
    for x in range(-14, 15, 2):
        s.cyl("rostrum_roof_rail", *local(cx, cy, rot, x, ry + 5.0), .035, 1.05, 6.65, M["metal"])
    s.beam("rostrum_roof_top_rail", (*local(cx, cy, rot, -15, ry + 5), 7.65),
           (*local(cx, cy, rot, 15, ry + 5), 7.65), .045, M["metal"])
    # Continuous barrel-vault membrane, thickened as a real sheet rather than slats.
    rows = []
    for x in (-17.5, -8.75, 0, 8.75, 17.5):
        row = []
        for i in range(19):
            v = -6.7 + i * 13.4 / 18
            z = 10.0 + 2.0 * (1 - (v / 6.8) ** 2)
            px, py = local(cx, cy, rot, x, ry + v)
            row.append((px, py, z))
        rows.append(row)
    rows_text = "[" + ", ".join("[" + ", ".join(f"({x:.3f},{y:.3f},{z:.3f})" for x, y, z in row) + "]" for row in rows) + "]"
    s.emit(f"{s.name('membrane_continuous')} = sheet(rows={rows_text}, t=.12) | {M['white']}")
    for x in (-16.5, 0, 16.5):
        pts = []
        for i in range(19):
            v = -6.7 + i * 13.4 / 18
            z = 9.8 + 2.0 * (1 - (v / 6.8) ** 2)
            px, py = local(cx, cy, rot, x, ry + v)
            pts.append((px, py, z))
        s.tube("membrane_arch_truss", pts, .10, M["metal"])
    for x in (-16.5, 16.5):
        for v in (-6.3, 6.3):
            px, py = local(cx, cy, rot, x, ry + v)
            s.cyl("membrane_support", px, py, .11, 4.4, 6.4, M["metal"])
    # Open passage remains clear; the rear gate is visibly railed and sealed.
    s.box("back_passage", *local(cx, cy, rot, 0, ry - 8), 5.8, 17, .03, .14, rot, M["concrete"])
    for x in range(-3, 4):
        px, py = local(cx, cy, rot, x, ry - 16)
        s.box("closed_back_gate_bar", px, py, .10, .12, 0, 2.7, rot, M["metal"])
    for z in (.3, 1.4, 2.6, 2.95, 3.2):
        s.box("closed_back_gate_rail", *local(cx, cy, rot, 0, ry - 16), 7, .10, z, .08, rot, M["metal"])
