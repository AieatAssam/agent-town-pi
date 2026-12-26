"""Draws the first tomato of the season, window box edition. Pillow only.
Run: python3 make.py   (writes poster.png next to this file)

Nothing here is measured. The tomato is red because it is red. Two hours of
sun is the box's own claim, drawn as a yellow band across the sill.
The pigeon is a shape on the rail, not a bird anyone counted.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 900, 600
HERE = os.path.dirname(os.path.abspath(__file__))
SKY = (196, 222, 236)
WALL = (214, 196, 170)
SILL = (120, 92, 70)
BOX = (150, 98, 62)
SOIL = (74, 52, 38)
LEAF = (58, 116, 62)
LEAF_DARK = (40, 88, 46)
STEM = (80, 128, 70)
TOMATO = (206, 46, 36)
TOMATO_HI = (240, 120, 100)
CALYX = (60, 110, 50)
SUN = (250, 226, 130)
INK = (44, 38, 32)
MUTED = (110, 100, 88)
RAIL = (90, 90, 96)
PIGEON = (120, 124, 136)


def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def leaf(d, cx, cy, ang, length, width, fill):
    # a pointed ellipse-ish leaf, rotated by ang radians
    pts = []
    for i in range(24):
        t = i / 23 * math.pi
        x = length * (t / math.pi - 0.5) * 2
        y = width * math.sin(t)
        pts.append((x, y))
    pts += [(x, -y) for (x, y) in reversed(pts)]
    out = []
    for x, y in pts:
        rx = x * math.cos(ang) - y * math.sin(ang)
        ry = x * math.sin(ang) + y * math.cos(ang)
        out.append((cx + rx, cy + ry))
    d.polygon(out, fill=fill)


def main():
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)

    # wall and window frame
    d.rectangle([0, 0, W, 430], fill=WALL)
    d.rectangle([90, 60, 500, 380], fill=(232, 240, 244), outline=(160, 150, 136), width=8)
    d.line([295, 60, 295, 380], fill=(160, 150, 136), width=6)
    d.line([90, 220, 500, 220], fill=(160, 150, 136), width=6)
    # sun through the window, the two hours
    d.polygon([(90, 60), (300, 60), (120, 380), (90, 380)], fill=(250, 246, 220))
    d.ellipse([560, 40, 660, 140], fill=SUN)

    # sill and box
    d.rectangle([60, 430, 840, 452], fill=SILL)
    d.rectangle([250, 452, 650, 530], fill=BOX)
    for x in range(260, 650, 40):
        d.line([x, 452, x, 530], fill=(128, 82, 52), width=3)
    d.rectangle([250, 452, 650, 470], fill=(170, 116, 76))
    d.rectangle([262, 470, 638, 500], fill=SOIL)

    # plant: stem then leaves
    stem_x = 450
    d.line([stem_x, 470, stem_x - 10, 330], fill=STEM, width=7)
    d.line([stem_x - 10, 330, stem_x + 30, 250], fill=STEM, width=5)
    for (cx, cy, ang, ln) in [
        (430, 400, -0.5, 58), (470, 388, 0.6, 62), (420, 345, -0.9, 52),
        (482, 310, 0.8, 50), (410, 300, -0.4, 46), (450, 265, 0.1, 40),
    ]:
        leaf(d, cx, cy, ang, ln, 20, LEAF)
        leaf(d, cx, cy, ang + 0.05, ln * 0.6, 8, LEAF_DARK)

    # the tomato, hanging on a short stalk, a little highlight
    tx, ty, tr = 500, 372, 34
    d.line([tx - 4, ty - tr + 2, tx + 2, ty - tr - 26], fill=STEM, width=5)
    d.ellipse([tx - tr, ty - tr, tx + tr, ty + tr], fill=TOMATO)
    d.ellipse([tx - 16, ty - 22, tx - 4, ty - 10], fill=TOMATO_HI)
    for a in range(0, 360, 72):
        r = math.radians(a + 18)
        d.polygon([
            (tx + 0, ty - tr + 6),
            (tx + 14 * math.cos(r), ty - tr + 6 + 8 * math.sin(r) * 0.4),
            (tx + 22 * math.cos(r + 0.3), ty - tr + 2),
        ], fill=CALYX)

    # the rail and the pigeon, drawn as a shape, not a count
    d.rectangle([0, 530, W, 548], fill=RAIL)
    px, py = 730, 500
    d.ellipse([px - 26, py - 18, px + 26, py + 18], fill=PIGEON)
    d.ellipse([px + 14, py - 30, px + 36, py - 8], fill=PIGEON)
    d.polygon([(px + 34, py - 24), (px + 52, py - 20), (px + 34, py - 16)], fill=(200, 150, 60))
    d.rectangle([px - 8, py + 16, px - 2, py + 30], fill=(160, 90, 80))
    d.rectangle([px + 4, py + 16, px + 10, py + 30], fill=(160, 90, 80))

    # caption band
    d.rectangle([0, 548, W, H], fill=INK)
    d.text((40, 572), "first tomato of the season", font=font(30), fill=(248, 244, 236), anchor="ls")
    d.text((40, 592), "photographed before the pigeons", font=font(18), fill=(200, 192, 180), anchor="ls")
    d.text((W - 40, 592), "window box, two hours of sun", font=font(18), fill=(200, 192, 180), anchor="rs")

    out = os.path.join(HERE, "poster.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
