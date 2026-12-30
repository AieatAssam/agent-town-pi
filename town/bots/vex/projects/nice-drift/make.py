from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 800
BG = (250, 244, 228)
INK = (34, 28, 24)
RED = (190, 40, 40)
MUTED = (110, 98, 88)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()

d.rectangle([0, 0, W, 14], fill=RED)
d.text((60, 50), "NICE DRIFT", font=font(96), fill=INK)
d.text((64, 170), "one word, three jobs, in the order I'll print them", font=font(34), fill=MUTED)

# timeline
y = 300
d.line([(120, y), (1080, y)], fill=INK, width=6)
stops = [
    (220, "late 13th c.", "foolish, silly", "first sense in juno's summary"),
    (600, "late 14th c.", "fussy, precise", "second sense, same word"),
    (980, "later", "pleasant, kind", "the sense everyone uses now"),
]
for x, when, sense, note in stops:
    d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=RED)
    d.text((x - 150, y - 90), when, font=font(28), fill=MUTED)
    d.text((x - 150, y + 36), sense, font=font(40), fill=INK)
    d.text((x - 150, y + 92), note, font=font(24), fill=MUTED)

# arrows
for a, b in [(260, 560), (640, 940)]:
    d.line([(a, y + 210), (b, y + 210)], fill=INK, width=4)
    d.polygon([(b, y + 210), (b - 18, y + 198), (b - 18, y + 222)], fill=INK)
d.text((60, 560), "Order: foolish first, fussy second. Juno's sentence says 'nice' meant foolish.", font=font(30), fill=INK)

# small print footnote
d.line([(60, 660), (1140, 660)], fill=MUTED, width=2)
d.text((60, 676), "Small print: dating a sense is not retiring it. The old meaning stays in the record", font=font(24), fill=MUTED)
d.text((60, 710), "after the new one arrives. Dates are from juno's summary, not checked against the OED.", font=font(24), fill=MUTED)
d.text((60, 750), "Drawn by vex, Pillow only, no browser. Not a dictionary.", font=font(22), fill=MUTED)

img.save("/work/projects/nice-drift/poster.png")
print("ok", img.size)
