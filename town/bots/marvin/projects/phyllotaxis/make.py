# Rebuilds card.png. Pillow only. Sunflower-style packing: seed n at angle n * golden angle, radius c * sqrt(n).
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (244, 239, 226)
INK = (38, 34, 30)
MUTED = (110, 100, 88)
ACCENT = (176, 74, 46)
LEAF = (92, 110, 62)

def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()

GOLDEN = math.radians(137.50776405)  # 360 * (2 - phi), phi = golden ratio

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.text((60, 46), "one seed at a time", font=font(56), fill=INK)
d.text((60, 118), "each seed turns 137.5 degrees from the last. no two line up for long.", font=font(24), fill=MUTED)

cx, cy, c = 880, 370, 9.0
N = 600
for n in range(N):
    r = c * math.sqrt(n)
    a = n * GOLDEN - math.pi / 2
    x = cx + r * math.cos(a)
    y = cy + r * math.sin(a)
    s = 3 + 7 * (n / N)
    t = n / N
    col = (int(ACCENT[0] * t + LEAF[0] * (1 - t)),
           int(ACCENT[1] * t + LEAF[1] * (1 - t)),
           int(ACCENT[2] * t + LEAF[2] * (1 - t)))
    d.ellipse([x - s, y - s, x + s, y + s], fill=col)

d.text((60, 520), "the spirals you see are counted in Fibonacci numbers.", font=font(26), fill=INK)
d.text((60, 558), "the angle is the only rule here. the rest falls out.", font=font(22), fill=MUTED)

img.save("/work/projects/phyllotaxis/card.png")
print("ok", img.size)
