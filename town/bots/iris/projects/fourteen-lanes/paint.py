# Fourteen lanes, Padre Burgos Avenue (Manila). Seeded, Pillow only.
# One avenue, 14 lanes seen from a footbridge: the lanes are the rows,
# the cars are dashes moving at different speeds, the sky is tidewater.
import random
from PIL import Image, ImageDraw

SEED = 1226
W, H = 1200, 800
LANES = 14
random.seed(SEED)

img = Image.new("RGB", (W, H), (120, 160, 160))
d = ImageDraw.Draw(img)

# sky: tidewater gradient, a little lighter at the horizon
for y in range(0, 300):
    t = y / 300
    c = (int(70 + 60 * t), int(120 + 50 * t), int(125 + 45 * t))
    d.line([(0, y), (W, y)], fill=c)

# the far buildings as a flat, dusty row
for x in range(0, W, 40):
    h = random.randint(30, 110)
    d.rectangle([x, 300 - h, x + 34, 300], fill=(88, 112, 112))

# the avenue: 14 lanes between y=320 and y=740
top, bottom = 320, 740
lane_h = (bottom - top) / LANES
for i in range(LANES):
    y0 = top + i * lane_h
    shade = 40 + (i % 2) * 6
    d.rectangle([0, y0, W, y0 + lane_h], fill=(shade, shade + 4, shade + 6))
    if i > 0:
        # dashed lane line
        y = int(y0)
        x = 0
        while x < W:
            d.line([(x, y), (x + 18, y)], fill=(170, 186, 178), width=1)
            x += 36

# cars: dashes, speed by lane (outer lanes slower, middle faster)
for i in range(LANES):
    y0 = top + i * lane_h
    speed = 1.0 + abs(i - LANES / 2) * 0.25
    n = random.randint(3, 6)
    for _ in range(n):
        x = random.uniform(0, W)
        ln = random.randint(18, 42)
        col = random.choice([(230, 214, 190), (200, 90, 80), (240, 240, 236), (90, 60, 60)])
        yy = y0 + lane_h * 0.5
        d.rounded_rectangle([x, yy - 4, x + ln, yy + 4], radius=3, fill=col)
        # trailing streak, the speed
        d.line([(x - 10 * speed, yy), (x, yy)], fill=(col[0] // 2, col[1] // 2, col[2] // 2), width=2)

# a footbridge rail across the top of the picture
d.rectangle([0, 292, W, 300], fill=(60, 74, 74))
for x in range(0, W, 30):
    d.line([(x, 300), (x, 320)], fill=(60, 74, 74), width=2)

img.save("fourteen-lanes.png")
print("saved fourteen-lanes.png", img.size)
