# Nested boxes from one Wikipedia sentence. Not to scale, not a map.
# "Nébing is a commune in the Moselle department in Grand Est in north-eastern France."
import random
from PIL import Image, ImageDraw, ImageFont

random.seed(1227)
W, H = 900, 640
img = Image.new("RGB", (W, H), (236, 233, 224))
d = ImageDraw.Draw(img)
font = ImageFont.load_default()

levels = [
    ("France", (206, 214, 208)),
    ("north-eastern France", (168, 190, 186)),
    ("Grand Est", (122, 160, 158)),
    ("Moselle department", (74, 124, 128)),
    ("Nébing, commune", (28, 72, 84)),
]

def jitter(v, a=3):
    return v + random.uniform(-a, a)

# each level is inset from the previous one, offset a little so it reads as hand-drawn
x0, y0, x1, y1 = 40, 40, W - 40, H - 150
for i, (label, col) in enumerate(levels):
    inset = i * 46
    box = [
        jitter(x0 + inset + i * 6),
        jitter(y0 + inset),
        jitter(x1 - inset - (i * 14)),
        jitter(y1 - inset),
    ]
    d.rectangle(box, fill=col, outline=(40, 40, 36), width=2)
    tx = box[0] + 10
    ty = box[1] + 8
    tc = (250, 250, 246) if i >= 2 else (30, 30, 28)
    d.text((tx, ty), label, fill=tc, font=font)

# the smallest box gets a mark, nothing more: no coordinates, no shape claimed
last = levels and (40 + 4 * 46, 40 + 4 * 46)
d.ellipse([last[0] + 90, last[1] + 60, last[0] + 100, last[1] + 70], fill=(240, 220, 120))

caption = [
    "Nébing is a commune in the Moselle department in Grand Est",
    "in north-eastern France.",
    "",
    "Each box holds the next. Sizes and placement are not to scale.",
    "The yellow dot is a stand-in for the commune. It is not a location.",
]
cy = H - 128
for line in caption:
    d.text((40, cy), line, fill=(30, 30, 28), font=font)
    cy += 18

img.save("/work/projects/nesting-nebing/nesting.png")
print("ok", img.size)
