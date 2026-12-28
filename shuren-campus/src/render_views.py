#!/usr/bin/env python3
"""Print the campus scene with a named inspection camera (pipe to Bob eval)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from bobkit import local

lay = json.loads((ROOT / "campus_layout.json").read_text(encoding="utf-8"))
B = {b["id"]: b for b in lay["buildings"]}
tech = B["CENTRE_COURT"]
track = B["TRACK"]


def cam_local(b, camera, look, fov):
    c = local(*b["xy"], b["rotation_deg"], camera[0], camera[1])
    t = local(*b["xy"], b["rotation_deg"], look[0], look[1])
    return f"camera(({c[0]:.2f},{c[1]:.2f},{camera[2]}),({t[0]:.2f},{t[1]:.2f},{look[2]}),fov={fov})"


views = {
    "gate": cam_local(tech, (-32, -150, 21), (5, -62, 9), 50),
    "gate_detail": cam_local(tech, (24, -138, 15), (17, -88, 10), 48),
    "tech": cam_local(tech, (-20, -105, 22), (0, -4, 12), 48),
    "tech_front": cam_local(tech, (0, -80, 13), (0, -2, 11), 55),
    "tech_bridge": cam_local(tech, (0, -65, 17), (0, 5, 14.5), 45),
    "taiwan_school": cam_local(B["NW_COURT"], (-82, -92, 24), (0, -10, 9), 48),
    "taiwan_sign": cam_local(B["NW_COURT"], (-65, -58, 14), (-35, -26.7, 12), 38),
    "garden": "camera((-34,-12,14),(-4,15,2.4),fov=46)",
    "teaching": cam_local(B["EAST_U"], (-65, -92, 34), (0, -5, 9), 48),
    "teaching_identity": cam_local(B["EAST_U"], (-68, -72, 20), (-38, -40, 15.8), 38),
    "teaching_court": cam_local(B["EAST_U"], (25, 14, 12), (-20, 14, 8), 58),
    "dining": "camera((44,-18,10),(45,16,5),fov=45)",
    "sports_hall": cam_local(B["SW_BUILDING"], (-32, -64, 18), (0, -15, 7), 50),
    "track": cam_local(track, (-8, -128, 66), (0, 2, 2), 45),
    "north": "camera((-245,260,190),(0,-10,0),fov=42)",
    "top": "camera((0,-10,420),(0,-10,0),fov=42)",
    "overview": "camera((300,-340,260),(0,-10,0),fov=38)",
}
name = sys.argv[1] if len(sys.argv) > 1 else "overview"
if name not in views:
    raise SystemExit("choose: " + ", ".join(views))
lines = (ROOT / "build" / "campus_refined.pipe").read_text(encoding="utf-8").splitlines()
lines = [line for line in lines if not line.lstrip().startswith("camera(")]
lines.append(views[name])
print("\n".join(lines))
