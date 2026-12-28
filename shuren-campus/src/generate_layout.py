#!/usr/bin/env python3
"""Traced pixel boxes (refs/satellite_z18.png, grid overlay) -> campus_layout.json.

Phase 1 draft 2026-12-27: building names are positional placeholders,
heights are provisional (shadow/floor guess) - both await 秋末 confirmation
at the Phase 1 gate. Centres/sizes/rotations traced from satellite grid.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
meta = json.load(open(os.path.join(ROOT, "refs/basemap_meta.json"), encoding="utf-8"))
CX, CY = meta["centre_px"]
MPP = meta["meters_per_px"]


def xy(px, py):
    return [round((px - CX) * MPP, 1), round((CY - py) * MPP, 1)]


# id, short_name, cat, tier, centre_px, size_m [along rot, across], rot_deg, height_m, notes
BUILDINGS = [
    ("NW_COURT", "台商子女学校", "teach", "standard", (525, 412), [70, 65], 30, 18,
     "四合院式围合楼，内院中空；名称与操场侧立面已由用户现场照片确认"),
    ("NORTH_SMALL", "北小楼", "teach", "standard", (630, 308), [56, 28], 30, 15,
     "北侧独立小楼；待确认"),
    ("NORTH_U", "宿舍楼/餐厅", "teach", "standard", (698, 422), [86, 71], 30, 18,
     "U形楼群（两条板楼+东侧连廊围合内院）；待确认"),
    ("EAST_U", "教学楼B", "teach", "standard", (825, 560), [96, 81], 30, 18,
     "U形楼群；待确认"),
    ("CENTRE_COURT", "科技楼", "land", "hero", (632, 605), [57, 65], 32, 18,
     "A/B五层双翼、玻璃中庭、开放连桥与通透深棕格栅屋顶；由用户现场照片确认"),
    ("SW_BUILDING", "文体楼", "land", "hero", (530, 758), [54, 57], 37, 15,
     "屋顶有光伏/玻璃顶；疑似食堂/体育馆/游泳馆，待确认"),
    ("TRACK", "田径场", "sport", "hero", (425, 560), [132, 76], -53, 0.5,
     "跑道+足球场；长轴约118m，非标准400m跑道（尺度已按卫星mpp核）"),
    ("TENNIS", "网球场", "sport", "prop", (431.4, 424.1), [50, 12], -53, 0.3,
     "蓝色网球场2片；精修阶段按跑道外侧无碰撞占地校正"),
    ("STAND", "看台棚", "sport", "prop", (340, 595), [60, 15], -53, 6,
     "操场西侧白色棚顶看台"),
    ("MAIN_GATE", "南门", "land", "hero", (770, 700), [24, 6], 30, 6,
     "南侧校门，临金穗路，校门广场南缘有门卫/雨棚结构；是否主校门待确认"),
    ("NORTH_GATE", "北门?", "land", "prop", (565, 285), [20, 5], 30, 5,
     "北侧临宁乌线铺装入口，秋末不确定、看着像门，先按北门标"),
]

ROADS_PX = [
    ("CampusRing", 8, [(285, 455), (610, 255), (960, 615), (545, 875), (285, 455)]),
    ("SouthGateRoad", 10, [(800, 700), (740, 665), (650, 700)]),
]

PLAZAS = [
    ("GatePlaza", "校门广场", (740, 665), [70, 50]),
]


def main():
    buildings = []
    for bid, name, cat, tier, (px, py), size, rot, height, notes in BUILDINGS:
        buildings.append({
            "id": bid, "name": name, "short_name": name, "cat": cat, "tier": tier,
            "xy": xy(px, py), "size_wh": size, "height": height, "ground_z": 0.0,
            "rotation_deg": rot, "notes": notes,
        })
    layout = {
        "project_name": "南京书人实验学校_桥林校区",
        "origin_note": "Metric right-handed: +X East, +Y North, +Z Up. Origin at OSM school centre.",
        "bounds_m": {"x_min": -220, "x_max": 220, "y_min": -200, "y_max": 180,
                     "z_min": 0.0, "z_max": 25.0},
        "scale_anchor": {
            "description": "Esri World Imagery z18, Web Mercator mpp; track outer ~145m (not 400m standard)",
            "map_image": "refs/satellite_z18.png",
            "origin_px": [CX, CY],
            "meters_per_px": MPP,
        },
        "roads": [{"name": n, "width": w, "ground_z": 0.05,
                   "points_xy": [xy(px, py) for px, py in pts]}
                  for n, w, pts in ROADS_PX],
        "plazas": [{"name": n, "short_name": sn, "xy": xy(*c), "size_wh": s,
                    "ground_z": 0.08} for n, sn, c, s in PLAZAS],
        "buildings": buildings,
        "surrounding_roads": "北:宁乌线(G347/浦乌中路) 东:步月路 南:金穗路 (OSM z18)",
        "status": "Phase1 draft - awaiting gate confirmation of names/heights/scope",
    }
    out = os.path.join(ROOT, "campus_layout.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(layout, f, ensure_ascii=False, indent=2)
    print("wrote", out, len(buildings), "buildings")


if __name__ == "__main__":
    main()
