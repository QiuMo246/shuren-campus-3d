#!/usr/bin/env python3
"""Assemble the refined Shuren campus using the no-Blender Bob workflow.

Run from shuren-campus/:
    python3 src/make_textures.py
    python3 src/build_refined_bob.py
    ../bob eval --scene --fast --size 1600x1200 \
        --render build/refined_render.png --out build/campus_refined.glb \
        build/campus_refined.pipe

Coordinates come from campus_layout.json. Heights remain provisional; hero
geometry follows the supplied campus photographs and user's field notes.
"""
import json
import math
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from bobkit import M, Scene, local
from templates.building_templates import complex_building, north_small, sports_hall, wing
from buildings.tech import tech_building, fountain_axis
from buildings.south_gate import south_gate
from buildings.sports import track_and_field, racket_courts, stands_and_rostrum

lay = json.loads((ROOT / "campus_layout.json").read_text(encoding="utf-8"))
B = {b["id"]: b for b in lay["buildings"]}
s = Scene()


def roads_and_ground():
    s.box("ground", 0, -10, 440, 380, -.22, .22, 0,
          'mat(color="#789565", roughness=1, shader="noise", scale=90, color2="#829d6d")')
    for i, road in enumerate(lay["roads"]):
        pts = road["points_xy"]
        for j in range(len(pts) - 1):
            (ax, ay), (bx, by) = pts[j], pts[j + 1]
            length = math.hypot(bx - ax, by - ay)
            ang = math.degrees(math.atan2(by - ay, bx - ax))
            s.box(f"campus_road_{i}", (ax + bx) / 2, (ay + by) / 2, length + .4,
                  road["width"], .02, .13, ang, M["asphalt"])
            # Pale curb lines clarify the circulation loop without raising it.
            nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
            for side in (-1, 1):
                off = side * road["width"] / 2
                s.box("road_curb", (ax + bx) / 2 + nx * off, (ay + by) / 2 + ny * off,
                      length, .20, .15, .16, ang, M["concrete"])
    tech = B["CENTRE_COURT"]
    rot = tech["rotation_deg"]
    gx, gy = local(*tech["xy"], rot, 0, -103)
    s.box("south_public_road", gx, gy, 205, 15, -.01, .12, rot, M["asphalt"])
    for y in (-96.0, -110.0):
        px, py = local(*tech["xy"], rot, 0, y)
        s.box("public_sidewalk", px, py, 205, 2.0, .02, .18, rot, M["concrete"])
    for x in range(-96, 97, 12):
        px, py = local(*tech["xy"], rot, x, -103)
        s.box("road_centre_dash", px, py, 6, .16, .12, .025, rot, M["white"])
    for bid in ("NW_COURT", "NORTH_U", "EAST_U", "CENTRE_COURT", "SW_BUILDING"):
        b = B[bid]
        s.box("building_apron", *b["xy"], b["size_wh"][0] + 9, b["size_wh"][1] + 9,
              .01, .13, b["rotation_deg"], M["concrete"])


def buildings():
    complex_building(s, B["NW_COURT"], closed=True)
    b = B["NW_COURT"]
    ax, ay = local(*b["xy"], b["rotation_deg"], 0, b["size_wh"][1] / 2 + 7)
    wing(s, "nw_annex", ax, ay, b["size_wh"][0] * .92, 14, b["height"] * .8,
         b["rotation_deg"], solar=False, fins=False)
    complex_building(s, B["NORTH_U"], double=True, connector="e")
    complex_building(s, B["EAST_U"], double=True, connector="w")
    north_small(s, B["NORTH_SMALL"])
    sports_hall(s, B["SW_BUILDING"])
    tech_building(s, B["CENTRE_COURT"])
    fountain_axis(s, B["CENTRE_COURT"])
    # Teaching-B roof letter and one subtly lit third-floor classroom window.
    b = B["EAST_U"]
    px, py = local(*b["xy"], b["rotation_deg"], -b["size_wh"][0] / 2 + 8,
                   -b["size_wh"][1] / 2 - .18)
    s.panel("teaching_b_label", px, py, 3.6, 2.2, 15.1, b["rotation_deg"],
            "refs/generated/building_b.png")
    px, py = local(*b["xy"], b["rotation_deg"], 0, -5.83)
    s.box("qiumo_classroom_window", px, py, 2.85, .07, 8.02, 1.66, b["rotation_deg"],
          'mat(color="#d7b56b", emissive="#ffc96a", emission=0.28, roughness=.3)')


def pond_and_pavilion():
    cx, cy, rot = -6, 14, 30
    s.emit('pond = cyl(8.0, .30, z0=.03, at=[(-6,14,0)]) | scale(1.45,.78,1) '
           '| rot(0,0,30) | mat("water", color="#6e9a91", roughness=.16, shader="ripple", scale=2, bump=2)')
    # Small stone-edged pavilion; intentionally much smaller than the hand-map icon.
    s.emit(f'{s.name("pavilion_base")} = polygon(6, 4.2, .45, z0=.12) | rot(0,0,30) '
           f'| move(-2,18,0) | {M["concrete"]}')
    for i in range(6):
        a = math.radians(30 + i * 60)
        s.cyl("pavilion_post", -2 + 3.1 * math.cos(a), 18 + 3.1 * math.sin(a),
              .13, 3.1, .55, M["fin"])
    s.emit(f'{s.name("pavilion_roof")} = cone(5.0,.45,2.1,z0=3.55) | rot(0,0,30) '
           f'| move(-2,18,0) | mat(color="#7d4534", roughness=.82)')
    s.emit(f'{s.name("pavilion_roof_tier")} = cone(2.8,.15,1.4,z0=5.25) | rot(0,0,30) '
           f'| move(-2,18,0) | mat(color="#7d4534", roughness=.82)')
    s.box("pond_path", -2, 9.5, 3.0, 12, .03, .12, 30, M["concrete"])


def parking_and_north_gate():
    s.box("north_parking", -42, 142, 48, 34, .01, .14, 30, M["asphalt"])
    for i in range(9):
        px, py = local(-42, 142, 30, -21 + i * 5.25, 6)
        s.box("parking_stripe", px, py, .12, 12, .15, .025, 30, M["white"])
    for i in range(5):
        x, y = local(-42, 142, 30, -16 + i * 8.0, 6)
        color = ("#e4e5e2", "#677785", "#a34e45", "#d8c46a", "#4e5c62")[i]
        s.box("parked_car_body", x, y, 4.3, 1.85, .18, .75, 30, f'mat(color="{color}", roughness=.35, metallic=.25)')
        s.box("parked_car_cabin", x, y, 2.25, 1.65, .93, .62, 30, M["glass"])
    s.box("north_gatehouse", -48, 124, 9, 6, 0, 3.4, 30, M["wall"])
    s.box("north_gatehouse_roof", -48, 124, 10, 7, 3.4, .35, 30, M["roof"])
    s.box("north_gatehouse_glass", -48, 120.9, 7.5, .15, 1.0, 1.55, 30, M["glass"])


def perimeter_and_landscape(gate_xy):
    ring = [(5 + (x - 5) * 1.17, y * 1.13) for x, y in lay["roads"][0]["points_xy"][:-1]]
    tree_points = []
    for j in range(len(ring)):
        ax, ay = ring[j]
        bx, by = ring[(j + 1) % len(ring)]
        length = math.hypot(bx - ax, by - ay)
        ang = math.degrees(math.atan2(by - ay, bx - ax))
        if (ay + by) / 2 >= -102:
            for z, thick in ((.45, .08), (1.35, .07), (2.25, .07), (2.75, .035), (3.0, .035)):
                s.box("perimeter_rail", (ax + bx) / 2, (ay + by) / 2, length, thick,
                      z, thick, ang, M["metal"])
            for i in range(max(2, int(length // 6)) + 1):
                t = i / max(2, int(length // 6))
                px, py = ax + (bx - ax) * t, ay + (by - ay) * t
                s.box("perimeter_post", px, py, .12, .12, 0, 3.05, ang, M["metal"])
        # Dense tree belts visible in the aerial and satellite photographs.
        count = max(1, int(length // 13))
        for i in range(count):
            t = (i + .5) / count
            tree_points.append((ax + (bx - ax) * t, ay + (by - ay) * t, 0))
    b = B["TRACK"]
    for deg in range(0, 360, 24):
        a = math.radians(deg)
        x, y = math.cos(a) * 70, math.sin(a) * 44
        if y > -25:  # keep the west stand/back-passage side clear
            px, py = local(*b["xy"], b["rotation_deg"], x, y)
            tree_points.append((px, py, 0))
    tech = B["CENTRE_COURT"]
    for x in (-29, 29):
        for y in (-42, -54, -72):
            px, py = local(*tech["xy"], tech["rotation_deg"], x, y)
            tree_points.append((px, py, 0))
    for x in range(-165, 180, 18):
        px, py = local(*tech["xy"], 30, x, -115)
        tree_points.append((px, py, 0))
    # Keep every trunk inside the modeled ground slab.
    tree_points = [p for p in tree_points if -205 <= p[0] <= 205 and -185 <= p[1] <= 165]
    rng = random.Random(246)
    crowns1, crowns2, trunks = [], [], []
    for x, y, _ in tree_points:
        scale = rng.uniform(.82, 1.22)
        trunks.append((x, y, 0))
        crowns1.append((x, y, 3.7 * scale))
        crowns2.append((x + .65 * scale, y - .25 * scale, 4.65 * scale))
    s.cyls("tree_trunks", .17, 2.6, trunks, M["trunk"])
    s.spheres("tree_crowns", 2.25, crowns1, M["leaves"], subdiv=1)
    s.spheres("tree_crown_tips", 1.65, crowns2, M["leaves2"], subdiv=1)
    # Human-scale plaza lamps and benches.
    for x in (-26, 26):
        for y in (-43, -57, -71):
            px, py = local(*tech["xy"], tech["rotation_deg"], x, y)
            s.cyl("plaza_lamp_post", px, py, .075, 5.6, .18, M["metal"])
            s.box("plaza_lamp_head", px, py, .65, .38, 5.6, .25, tech["rotation_deg"], M["white"])
    for x, y in ((-22, -49), (22, -49), (-22, -67), (22, -67)):
        px, py = local(*tech["xy"], tech["rotation_deg"], x, y)
        s.box("plaza_bench_seat", px, py, 3.2, .55, .45, .14, tech["rotation_deg"], M["fin"])
        for dx in (-1.2, 1.2):
            qx, qy = local(px, py, tech["rotation_deg"], dx, 0)
            s.box("plaza_bench_leg", qx, qy, .12, .45, .18, .30, tech["rotation_deg"], M["metal"])


def main():
    roads_and_ground()
    buildings()
    south_gate(s, B["CENTRE_COURT"])
    track_and_field(s, B["TRACK"])
    racket_courts(s, B["TENNIS"])
    stands_and_rostrum(s, B["TRACK"])
    pond_and_pavilion()
    parking_and_north_gate()
    perimeter_and_landscape(None)
    s.emit('light("sun", dir=(-.45,.35,-1), power=3)')
    s.emit('light("area", at=(30,-120,180), look=(0,-20,0), power=70000, size=120)')
    s.emit('camera((300,-340,260),(0,-10,0),fov=38)')
    out = ROOT / "build" / "campus_refined.pipe"
    out.write_text("\n".join(s.lines) + "\n", encoding="utf-8")
    print(f"wrote {out}: {s.counter} named parts")


if __name__ == "__main__":
    main()
