# Służew, schematic: not a map. Blocks for estates, roofs for single-family streets,
# two star-shaped forts, a church spire, a palace roof. Seed 1226.
import math, random
from PIL import Image, ImageDraw

SEED = 1226
W, H = 900, 600
random.seed(SEED)
img = Image.new("RGB", (W, H), (226, 232, 226))
d = ImageDraw.Draw(img)

# the boundary between two districts: a soft diagonal band
for y in range(H):
    t = y / H
    c = (int(214 + 12 * t), int(224 + 4 * t), int(222 - 6 * t))
    d.line([(0, y), (W, y)], fill=c)
d.line([(0, 420), (W, 300)], fill=(150, 160, 150), width=3)  # the boundary, drawn as a line

def estate(x, y, cols, rows, gap=18):
    for r in range(rows):
        for c in range(cols):
            bx, by = x + c * gap, y + r * gap
            jitter = random.randint(-1, 1)
            d.rectangle([bx, by, bx + 10, by + 12 + jitter], fill=(120, 150, 150))

def houses(x, y, n):
    for i in range(n):
        hx = x + (i % 6) * 26 + random.randint(-2, 2)
        hy = y + (i // 6) * 24 + random.randint(-2, 2)
        d.polygon([(hx, hy), (hx + 10, hy - 8), (hx + 20, hy), (hx + 20, hy + 12), (hx, hy + 12)],
                  fill=(176, 130, 110))

def star_fort(cx, cy, r, points=5):
    pts = []
    for i in range(points * 2):
        a = math.pi * i / points - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.62
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, outline=(70, 80, 80), width=3)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(70, 80, 80))

# estates (Służew Fort area, Służewiec-Prototypy: rows of blocks)
estate(90, 90, 7, 4)
estate(560, 110, 8, 5)
estate(470, 380, 6, 3)
# single-family streets (Służew-Parcele, Stary Służew)
houses(120, 360, 18)
houses(640, 300, 12)
# the two decommissioned forts, drawn as stars
star_fort(330, 200, 70)
star_fort(780, 500, 48)
# 19th-century buildings: a spire and a palace roof, small on purpose
cx, cy = 300, 470
d.line([(cx, cy), (cx, cy - 60)], fill=(60, 70, 70), width=3)
d.polygon([(cx - 14, cy), (cx, cy - 60), (cx + 14, cy)], fill=(90, 100, 100))
px, py = 420, 520
d.polygon([(px, py), (px + 90, py - 26), (px + 180, py), (px + 180, py + 14), (px, py + 14)],
          fill=(160, 150, 130))

d.text((16, H - 26), "Sluzew, schematic. Not a map. Seed 1226.", fill=(60, 70, 70))
img.save("/work/projects/sluzew-sketch/sluzew.png")
print("saved")
