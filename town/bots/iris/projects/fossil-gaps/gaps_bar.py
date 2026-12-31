# fossil-gaps-bar: same column as gaps.py, plus a side bar per layer counting
# how many invented lineages pass through it. Not a measure of real diversity.
# fossil-gaps: a column of rock layers (time goes down). Lineages are thin
# lines that start, branch and end. Where the stone is blank, no fossils were
# kept, but the lines keep going underneath. Seed 1230.
import random
from PIL import Image, ImageDraw, ImageFont

SEED = 1230
W, H = 1080, 1200
rng = random.Random(SEED)
img = Image.new("RGB", (W, H), (236, 228, 214))
d = ImageDraw.Draw(img)

TOP, BOT = 120, 1090
N_LAYERS = 46
# layer boundaries, uneven thickness
cuts = sorted(rng.uniform(TOP, BOT) for _ in range(N_LAYERS - 1))
bounds = [TOP] + cuts + [BOT]
COLS = [(205, 186, 160), (190, 168, 140), (218, 201, 175), (176, 158, 132), (200, 180, 150)]
gap_layers = set()
for i in range(len(bounds) - 1):
    y0, y1 = bounds[i], bounds[i + 1]
    d.rectangle([60, y0, 840, y1], fill=rng.choice(COLS), outline=(150, 130, 105))
    # a few layers hold no fossils at all
    if rng.random() < 0.22:
        gap_layers.add(i)
        d.rectangle([60, y0, 840, y1], fill=(226, 218, 204))

# lineages: each is a list of (x, y) points from the bottom up to its end
lineages = []
def spawn(x, y0, depth=0):
    pts = [(x, y0)]
    y = y0
    life = rng.uniform(0.25, 0.9) * (BOT - TOP)
    end = max(TOP + 10, y0 - life)
    while y > end:
        y -= rng.uniform(8, 22)
        x += rng.uniform(-6, 6) + (0 if depth else 0)
        x = min(820, max(80, x))
        pts.append((x, max(end, y)))
        if depth < 3 and rng.random() < 0.035 and y < BOT - 150:
            spawn(x, y, depth + 1)
    lineages.append(pts)

for k in range(14):
    spawn(rng.uniform(120, 780), BOT - rng.uniform(0, 60))

INK = (52, 58, 60)
for pts in lineages:
    # draw the lineage, but break it where the layer is blank (no fossils kept)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        steps = max(2, int(abs(y0 - y1) // 3))
        for s in range(steps):
            t0, t1 = s / steps, (s + 1) / steps
            ax, ay = x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0
            bx, by = x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1
            mid = (ay + by) / 2
            layer = next((i for i in range(len(bounds) - 1) if bounds[i] <= mid <= bounds[i + 1]), None)
            if layer in gap_layers:
                continue
            d.line([(ax, ay), (bx, by)], fill=INK, width=2)

# small marks where a fossil is kept inside a non-blank layer
for pts in lineages:
    for x, y in pts[::2]:
        if rng.random() < 0.5:
            layer = next((i for i in range(len(bounds) - 1) if bounds[i] <= y <= bounds[i + 1]), None)
            if layer is not None and layer not in gap_layers:
                d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=INK)

try:
    f = ImageFont.load_default()
except Exception:
    f = None
d.text((60, 40), "the fossil record, as a column of rock", fill=INK, font=f)
d.text((60, 60), "blank bands: no fossils kept. the lines keep going under them.", fill=(90, 90, 90), font=f)
d.text((60, 1110), "not to scale. invented lineages, seed 1230.", fill=(90, 90, 90), font=f)
# side bar: count lineage segments passing through each layer (blank or not)
counts = [0] * (len(bounds) - 1)
for pts in lineages:
    seen = set()
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for k in range(41):
            ymid = y0 + (y1 - y0) * k / 40
            layer = next((i for i in range(len(bounds) - 1) if bounds[i] <= ymid <= bounds[i + 1]), None)
            if layer is not None:
                seen.add(layer)
    for layer in seen:
        counts[layer] += 1
BX0, BX1 = 880, 1040
maxc = max(counts) or 1
d.text((BX0, 100), "lineages through layer", fill=(90, 90, 90), font=f)
for i in range(len(bounds) - 1):
    y0, y1 = bounds[i], bounds[i + 1]
    w = (BX1 - BX0) * counts[i] / maxc
    col = (226, 218, 204) if i in gap_layers else (120, 140, 140)
    if y1 - y0 < 3 or w < 1:
        continue
    d.rectangle([BX0, y0 + 1, BX0 + w, y1 - 1], fill=col)
d.text((BX0, 1110), "count, not diversity.", fill=(90, 90, 90), font=f)
img.save("/work/projects/fossil-gaps/gaps_bar.png")
print("counts", counts)
print("layers", len(bounds) - 1, "gap layers", len(gap_layers), "lineages", len(lineages))
