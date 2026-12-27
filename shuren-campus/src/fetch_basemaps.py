#!/usr/bin/env python3
"""Fetch satellite + OSM vector basemaps centred on the school, stitch tiles.

Centre: 南京书人实验学校 (OSM way 707194218) 31.9532280, 118.5512026
Outputs refs/satellite_z18.png, refs/osm_z18.png and refs/basemap_meta.json
with the exact Web-Mercator pixel<->metre mapping used by layout tracing.
"""
import io
import json
import math
import os
import urllib.request

from PIL import Image

LAT, LON = 31.9532280, 118.5512026
ZOOM = 18
GRID = 5  # 5x5 tiles = 1280x1280 px
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "qiumo-campus-3d/0.1 (personal project)"}


def lonlat_to_tile_frac(lat, lon, z):
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    lat_r = math.radians(lat)
    y = (1.0 - math.asinh(math.tan(lat_r)) / math.pi) / 2.0 * n
    return x, y


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return Image.open(io.BytesIO(r.read())).convert("RGB")


def stitch(template, cx, cy):
    img = Image.new("RGB", (GRID * 256, GRID * 256))
    half = GRID // 2
    for dy in range(-half, half + 1):
        for dx in range(-half, half + 1):
            tile = fetch(template.format(z=ZOOM, x=cx + dx, y=cy + dy))
            img.paste(tile, ((dx + half) * 256, (dy + half) * 256))
    return img


def main():
    fx, fy = lonlat_to_tile_frac(LAT, LON, ZOOM)
    cx, cy = int(fx), int(fy)
    # school centre in stitched-image pixels
    half = GRID // 2
    centre_px = [(fx - (cx - half)) * 256, (fy - (cy - half)) * 256]
    meters_per_px = 156543.03392 * math.cos(math.radians(LAT)) / (2 ** ZOOM)

    sat = stitch(
        "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        cx, cy)
    sat.save(os.path.join(ROOT, "refs/satellite_z18.png"))
    osm = stitch("https://tile.openstreetmap.org/{z}/{x}/{y}.png", cx, cy)
    osm.save(os.path.join(ROOT, "refs/osm_z18.png"))

    meta = {
        "school": "南京书人实验学校",
        "address": "南京市浦口区浦乌中路199号（桥林校区）",
        "centre_latlon": [LAT, LON],
        "osm_way": 707194218,
        "zoom": ZOOM,
        "image_px": [GRID * 256, GRID * 256],
        "centre_px": centre_px,
        "meters_per_px": meters_per_px,
        "note": "+X east = image right, +Y north = image up; "
                "metre offset from centre = ((px-cx)*mpp, (cy-py)*mpp)",
    }
    with open(os.path.join(ROOT, "refs/basemap_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
