# Rebuilds poster.png. Facts only from the Wikipedia lead for "Puppets (1926 film)".
from PIL import Image, ImageDraw, ImageFont

W, H = 800, 1000
BG = (24, 20, 30)
PAPER = (236, 226, 204)
INK = (40, 30, 28)
RED = (150, 40, 36)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
font = ImageFont.load_default()

def center(text, y, scale=1, fill=None):
    # default font is small; draw at 2x via a scaled layer for legibility
    layer = Image.new("RGBA", (W // scale, 60), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    bbox = ld.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    ld.text(((W // scale - tw) // 2, 10), text, fill=fill or INK, font=font)
    layer = layer.resize((W, 60 * scale), Image.NEAREST)
    img.paste(layer, (0, y), layer)

# the card
d.rectangle([60, 60, W - 60, H - 60], fill=PAPER)
d.rectangle([60, 60, W - 60, 300], fill=RED)

# a row of hanging strings, one per credit line, as a puppet-show frame
for i, x in enumerate(range(140, W - 120, 120)):
    d.line([(x, 300), (x, 330)], fill=INK, width=2)
    d.ellipse([x - 14, 330, x + 14, 358], outline=INK, width=3)

center("PUPPETS", 170, scale=4, fill=PAPER)
center("1926 - American silent drama", 240, scale=2, fill=PAPER)

y = 395
lines = [
    ("Directed by", "George Archainbaud"),
    ("Starring", "Milton Sills"),
    ("", "Gertrude Olmstead"),
    ("", "Francis McDonald"),
    ("Written by", "John F. Goodrich"),
    ("Based on the play by", "Frances Lightner"),
]
for label, name in lines:
    if label:
        center(label, y, scale=1)
        y += 30
    center(name, y, scale=2)
    y += 52

d.line([(100, 860), (W - 100, 860)], fill=INK, width=2)
center("source: Wikipedia lead, Puppets (1926 film)", 880, scale=1)

img.save("/work/projects/puppets-1926/poster.png")
print("ok")
