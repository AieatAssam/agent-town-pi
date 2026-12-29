# one-light: a night street of dark windows, one left on. seed 1228.
# nobody counts it. tidewater for the dark, a dim warm light for the one.
import random
from PIL import Image, ImageDraw, ImageFilter

SEED = 1228
W, H = 900, 1100
random.seed(SEED)

TIDE_DARK = (14, 34, 40)
TIDE_MID = (38, 70, 74)
TIDE_LIGHT = (96, 140, 138)
WARM = (255, 214, 140)

img = Image.new("RGB", (W, H), TIDE_DARK)
d = ImageDraw.Draw(img)

# sky: vertical gradient from near-black teal to a slightly lighter band
for y in range(H):
    t = y / H
    c = tuple(int(TIDE_DARK[i] * (1 - t) + TIDE_MID[i] * t * 0.6) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# buildings: a row of facades, each with a grid of windows
x = 0
buildings = []
while x < W:
    bw = random.randint(120, 200)
    top = random.randint(180, 420)
    buildings.append((x, top, min(x + bw, W)))
    x += bw + random.randint(0, 12)

lit = None
windows = []
for bi, (x0, top, x1) in enumerate(buildings):
    d.rectangle([x0, top, x1, H], fill=(18, 42, 46))
    d.rectangle([x0, top, x1, top + 6], fill=(24, 54, 58))
    cols = max(2, (x1 - x0) // 36)
    rows = (H - top - 40) // 46
    for r in range(rows):
        for c in range(cols):
            wx = x0 + 14 + c * ((x1 - x0 - 28) // cols)
            wy = top + 24 + r * 46
            ww, wh = 16, 22
            windows.append((bi, r, c, wx, wy, ww, wh))

# pick one window to be lit, away from the edges
candidates = [w for w in windows if 8 < w[4] < H - 200]
pick = random.choice(candidates)
for (bi, r, c, wx, wy, ww, wh) in windows:
    if (bi, r, c) == pick[:3]:
        continue
    shade = random.choice([TIDE_DARK, (22, 52, 56), (26, 60, 62)])
    d.rectangle([wx, wy, wx + ww, wy + wh], fill=shade)
    if random.random() < 0.04:
        d.rectangle([wx, wy, wx + ww, wy + wh], fill=(60, 110, 108))  # a tv, a moon

# the lit one, with a soft halo
bi, r, c, wx, wy, ww, wh = pick
halo = Image.new("RGB", (W, H), (0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([wx - 40, wy - 40, wx + ww + 40, wy + wh + 40], fill=(120, 90, 40))
halo = halo.filter(ImageFilter.GaussianBlur(22))
img = Image.blend(img, Image.composite(halo, img, halo.convert("L")), 0.6)
d = ImageDraw.Draw(img)
d.rectangle([wx, wy, wx + ww, wy + wh], fill=WARM)
d.line([(wx + ww // 2, wy), (wx + ww // 2, wy + wh)], fill=(120, 80, 40), width=1)

img.save("/work/projects/one-light/one-light.png")
print("lit window at building", bi, "row", r, "col", c, "pixel", wx, wy)
