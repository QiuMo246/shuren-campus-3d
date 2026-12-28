#!/usr/bin/env python3
"""Details anchored by the user's December 2026 field photographs."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bobkit import M, local

JOINT = 'mat(color="#bcb6aa", roughness=.96)'


def taiwan_school_details(s, b):
    """Vertical school name, narrow end windows and dark roof-edge grille."""
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    front = -d / 2 - .20
    # The sign sits on the blank short end of the track-facing wing.
    px, py = local(cx, cy, rot, -w / 2 - .38, -d / 2 + 5.75)
    s.panel("taiwan_school_vertical", px, py, 1.75, 7.0, h - 9.0, rot - 90,
            "refs/generated/taiwan_school_vertical.png")
    # Dark recessed roof well with reddish horizontal louvers and pale posts.
    for x, y, ww, dd, rr in ((0, front, w + .5, .28, rot),
                             (-w / 2 - .20, 0, .28, d + .4, rot)):
        s.box("taiwan_roof_shadow", x, y, ww, dd, h + .55, 1.35, rr, M["dark"])
    for z in (h + .76, h + 1.08, h + 1.40, h + 1.72):
        s.box("taiwan_roof_louver", *local(cx, cy, rot, 0, front - .05),
              w + .6, .18, z, .12, rot, M["fin"])
        s.box("taiwan_end_louver", *local(cx, cy, rot, -w / 2 - .25, 0),
              .18, d + .4, z, .12, rot, M["fin"])
    for x in range(-34, 35, 4):
        s.box("taiwan_roof_post", *local(cx, cy, rot, x, front - .10),
              .16, .22, h + .35, 1.75, rot, M["frame"])
    for y in range(-31, 32, 4):
        s.box("taiwan_end_roof_post", *local(cx, cy, rot, -w / 2 - .30, y),
              .22, .16, h + .35, 1.75, rot, M["frame"])
    s.box("taiwan_roof_toprail", *local(cx, cy, rot, 0, front),
          w + .9, .24, h + 2.08, .13, rot, M["metal"])
    s.box("taiwan_end_toprail", *local(cx, cy, rot, -w / 2 - .20, 0),
          .24, d + .7, h + 2.08, .13, rot, M["metal"])


def teaching_photo_details(s, b):
    """Separate A/B/C letters from the horizontal 教学楼 wordmark."""
    cx, cy = b["xy"]
    w, d = b["size_wh"]
    rot, h = b["rotation_deg"], b["height"]
    slab = 11.5
    bars = (("A", d / 2 - slab / 2, 180),
            ("C", 0, 0),
            ("B", -d / 2 + slab / 2, 0))
    for letter, y, turn in bars:
        face_y = y + (slab / 2 + .42 if turn else -slab / 2 - .42)
        px, py = local(cx, cy, rot, -w / 2 + 7.2, face_y)
        s.panel(f"teaching_{letter}_plain", px, py, 1.75, 1.75, h - 2.55,
                rot + turn, f"refs/generated/teaching_{letter.lower()}_plain.png")
    south_face = -d / 2 - .45
    px, py = local(cx, cy, rot, w / 2 - 13, south_face)
    s.panel("teaching_wordmark", px, py, 7.2, 1.45, h - 2.35, rot,
            "refs/generated/teaching_wordmark.png")
    # Slender roof rail, rather than a heavy solid parapet alone.
    for i in range(25):
        x = -w / 2 + i * w / 24
        s.box("teaching_roof_rail_post", *local(cx, cy, rot, x, south_face + .12),
              .075, .075, h + .55, 1.05, rot, M["metal"])
    for z in (h + 1.05, h + 1.55):
        s.box("teaching_roof_rail", *local(cx, cy, rot, 0, south_face + .12),
              w, .075, z, .075, rot, M["metal"])
