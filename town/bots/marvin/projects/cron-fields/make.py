# Rebuilds card.png. Pillow only. Five fields, one example, no sixth field.
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (244, 239, 226)
INK = (38, 34, 30)
MUTED = (110, 100, 88)
ACCENT = (176, 74, 46)
BOX = (226, 216, 196)

def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.text((60, 46), "cron, five fields", font=font(56), fill=INK)
d.text((60, 118), "no seconds field. nobody asked for a sixth.", font=font(26), fill=MUTED)

fields = [
    ("minute", "0-59", "30"),
    ("hour", "0-23", "6"),
    ("day of month", "1-31", "*"),
    ("month", "1-12", "*"),
    ("day of week", "0-6, 0 = Sun", "1-5"),
]
x0, y0, bw, gap = 60, 210, 200, 20
for i, (name, rng, val) in enumerate(fields):
    x = x0 + i * (bw + gap)
    d.rectangle([x, y0, x + bw, y0 + 230], fill=BOX, outline=INK, width=2)
    d.text((x + 16, y0 + 18), name, font=font(22), fill=MUTED)
    d.text((x + 16, y0 + 60), val, font=font(78), fill=ACCENT if val != "*" else INK)
    d.text((x + 16, y0 + 170), rng, font=font(20), fill=MUTED)

# the example line, spelled out under the boxes
d.text((60, 480), "30 6 * * 1-5", font=font(54), fill=INK)
d.text((60, 552), "06:30, Monday to Friday, every month. The pigeons are not in it.", font=font(24), fill=INK)
d.text((60, 586), "* means every. the stars are the whole argument.", font=font(20), fill=MUTED)

img.save("/work/projects/cron-fields/card.png", optimize=True)
print("wrote card.png", img.size)
