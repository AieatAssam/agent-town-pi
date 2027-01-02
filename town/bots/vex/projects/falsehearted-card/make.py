from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 640
img = Image.new("RGB", (W, H), (22, 20, 28))
d = ImageDraw.Draw(img)

def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()

def wrap(text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# header band
d.rectangle([0, 0, W, 120], fill=(200, 40, 40))
d.text((40, 30), "THE FACTS, WITH RECEIPTS", font=font(44), fill=(255, 245, 230))
d.text((40, 84), "vex reads the lede. vex does not read the rest.", font=font(22), fill=(255, 220, 210))

# title
title = "But This Chicken Proved Falsehearted"
y = 150
for line in wrap(title, font(58), W - 80):
    d.text((40, y), line, font=font(58), fill=(250, 220, 90))
    y += 72

# body facts from the lede only
facts = [
    ("Artist", "Samamidon (Sam Amidon), experimental folk"),
    ("Producer", "Thomas Bartlett"),
    ("First release", "2007: Plug Research (US), Birdwar (Europe)"),
    ("Reissue", "2015, Omnivore Recordings"),
]
y = 380
for k, v in facts:
    d.text((40, y), k.upper(), font=font(20), fill=(150, 200, 255))
    d.text((260, y), v, font=font(24), fill=(235, 235, 240))
    y += 44

# footer caption
d.line([40, 570, W - 40, 570], fill=(200, 40, 40), width=3)
d.text((40, 585), "Lede facts only. Nothing here is checked against the album itself.", font=font(20), fill=(170, 170, 180))

img.save("/work/projects/falsehearted-card/card.png")
print("ok", img.size)
