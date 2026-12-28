#!/usr/bin/env python3
"""Generate clean Chinese signage textures used by the Bob campus model."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "refs" / "generated"
OUT.mkdir(exist_ok=True)
FONT_DIRS = [Path("/usr/share/fonts/opentype/noto"), Path("/usr/share/fonts/truetype/noto")]


def font(size, serif=False, bold=True):
    names = []
    if serif:
        names.append("NotoSerifCJK-Bold.ttc" if bold else "NotoSerifCJK-Regular.ttc")
    names += ["NotoSansCJK-Bold.ttc" if bold else "NotoSansCJK-Regular.ttc",
              "NotoSansCJK-Regular.ttc"]
    for directory in FONT_DIRS:
        for name in names:
            path = directory / name
            if path.exists():
                return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def fit(draw, text, max_width, start, serif=False):
    size = start
    while size > 12:
        f = font(size, serif)
        if draw.textbbox((0, 0), text, font=f)[2] <= max_width:
            return f
        size -= 2
    return font(12, serif)


def centered(draw, box, text, f, fill):
    x0, y0, x1, y1 = box
    bb = draw.textbbox((0, 0), text, font=f)
    x = x0 + (x1 - x0 - (bb[2] - bb[0])) / 2
    y = y0 + (y1 - y0 - (bb[3] - bb[1])) / 2 - bb[1]
    draw.text((x, y), text, font=f, fill=fill)


def school_sign():
    im = Image.new("RGB", (2400, 600), "#ddd5c4")
    d = ImageDraw.Draw(im)
    # Fine stone cladding joints, kept subtle behind the lettering.
    for x in range(0, 2401, 240):
        d.line((x, 0, x, 600), fill="#c8c0b2", width=3)
    for y in (200, 400):
        d.line((0, y, 2400, y), fill="#c8c0b2", width=3)
    # Purple and gold school shield, redrawn as a clean model texture.
    shield = [(90, 120), (310, 120), (330, 180), (310, 365), (200, 455), (90, 365), (70, 180)]
    d.polygon(shield, fill="#b28a45")
    inner = [(100, 140), (295, 140), (310, 185), (290, 345), (200, 420), (110, 345), (90, 185)]
    d.polygon(inner, fill="#49325f")
    d.arc((105, 300, 295, 510), 195, 345, fill="#d5ad4e", width=18)
    centered(d, (100, 165, 300, 340), "SR", font(100, serif=True), "#d5ad4e")
    chinese = "南京書人實驗學校"
    f = fit(d, chinese, 1900, 210, serif=True)
    centered(d, (390, 40, 2320, 340), chinese, f, "#8b6b38")
    english = "Nanjing Shuren Experimental Academy"
    f2 = fit(d, english, 1800, 92)
    centered(d, (420, 345, 2300, 535), english, f2, "#725c3d")
    im.save(OUT / "school_sign.png")


def simple_labels():
    for letter in ("a", "b"):
        im = Image.new("RGB", (512, 512), "#d9d2bd")
        d = ImageDraw.Draw(im)
        centered(d, (20, 25, 492, 150), "科技楼", font(82, serif=True), "#8b754e")
        centered(d, (20, 145, 492, 490), letter.upper(), font(255, serif=True), "#8b754e")
        im.save(OUT / f"tech_{letter}.png")
    for name, text in (("equipment", "体育器械室"), ("broadcast", "广播室")):
        im = Image.new("RGB", (768, 160), "#ece8dc")
        d = ImageDraw.Draw(im)
        d.rectangle((4, 4, 763, 155), outline="#8a867c", width=5)
        centered(d, (20, 10, 748, 150), text, fit(d, text, 690, 100), "#40484b")
        im.save(OUT / f"{name}.png")
    for name, text, size, color in (
            ("dining_sign", "学生餐厅", (1400, 240), "#612824"),
            ("sports_center_sign", "文体中心", (1200, 240), "#3f2f1f")):
        im = Image.new("RGB", size, "#ece8dc")
        d = ImageDraw.Draw(im)
        centered(d, (20, 12, size[0] - 20, size[1] - 12), text,
                 fit(d, text, size[0] - 100, 170, serif=True), color)
        im.save(OUT / f"{name}.png")
    im = Image.new("RGB", (256, 256), "#ece8dc")
    d = ImageDraw.Draw(im)
    centered(d, (15, 15, 241, 241), "2", font(190, serif=True), "#77746c")
    im.save(OUT / "dorm_2.png")
    im = Image.new("RGB", (2048, 160), "#17191a")
    d = ImageDraw.Draw(im)
    text = "南京书人实验学校初中部体育节"
    centered(d, (20, 10, 2028, 150), text, fit(d, text, 1960, 112), "#e84b3c")
    im.save(OUT / "led.png")
    im = Image.new("RGB", (512, 512), "#d9d2bd")
    d = ImageDraw.Draw(im)
    centered(d, (20, 20, 492, 150), "教学楼", font(80, serif=True), "#8b754e")
    centered(d, (20, 145, 492, 490), "B", font(255, serif=True), "#8b754e")
    im.save(OUT / "building_b.png")


def field_photo_labels():
    """Signage and stone relief read directly from the user's field photographs."""
    for letter in ("A", "B", "C"):
        im = Image.new("RGB", (384, 384), "#e2dccb")
        d = ImageDraw.Draw(im)
        centered(d, (20, 20, 364, 364), letter, font(245, serif=True), "#6d6052")
        im.save(OUT / f"teaching_{letter.lower()}_plain.png")
    im = Image.new("RGB", (1000, 260), "#e2dccb")
    d = ImageDraw.Draw(im)
    centered(d, (20, 15, 980, 245), "教学楼", font(160, serif=True), "#6d4f3e")
    im.save(OUT / "teaching_wordmark.png")
    im = Image.new("RGB", (260, 1400), "#dfdacb")
    d = ImageDraw.Draw(im)
    text = "台商子女学校"
    for i, char in enumerate(text):
        centered(d, (10, 15 + i * 230, 250, 215 + i * 230), char,
                 font(142, serif=True), "#2f251c")
    im.save(OUT / "taiwan_school_vertical.png")
    # The gate tower is clad in finely perforated stone, not a vertical glass strip.
    im = Image.new("RGB", (640, 1600), "#bdbab1")
    d = ImageDraw.Draw(im)
    for y in range(0, 1601, 200):
        d.line((0, y, 640, y), fill="#8f908b", width=4)
    for x in (0, 213, 426, 639):
        d.line((x, 0, x, 1600), fill="#969790", width=4)
    for y in range(10, 1600, 12):
        for x in range(10 + ((y // 12) % 2) * 6, 640, 12):
            d.line((x, y, x + 5, y), fill="#a5a59e", width=2)
            d.line((x, y + 2, x + 5, y + 2), fill="#d2cfc5", width=1)
    im.save(OUT / "gate_tower_relief.png")


if __name__ == "__main__":
    school_sign()
    simple_labels()
    field_photo_labels()
    print("generated signage textures in", OUT)
