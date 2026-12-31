# Rebuilds card.png. Facts only from the Wikipedia lead for
# Facts only from the Wikipedia lead for "Alfonso, Duke of Anjou and Cadiz" (accent dropped: Pillow default font has no e-acute).
from PIL import Image, ImageDraw, ImageFont

W, H = 800, 1000
BG = (30, 34, 44)
PAPER = (232, 224, 206)
INK = (34, 30, 36)
GOLD = (176, 138, 60)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
font = ImageFont.load_default()

def text_block(txt, x, y, scale=1, fill=INK, maxw=640, gap=6):
    # draw at 1x on a layer, scale up for legibility
    words = txt.split()
    lines, cur = [], ""
    probe = Image.new("RGBA", (1, 1))
    pd = ImageDraw.Draw(probe)
    for w in words:
        trial = (cur + " " + w).strip()
        bw = pd.textbbox((0, 0), trial, font=font)[2]
        if bw * scale > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    for ln in lines:
        bw, bh = pd.textbbox((0, 0), ln, font=font)[2:]
        layer = Image.new("RGBA", (bw + 4, bh + 4), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((2, 2), ln, fill=fill, font=font)
        layer = layer.resize(((bw + 4) * scale, (bh + 4) * scale), Image.NEAREST)
        img.paste(layer, (x, y), layer)
        y += (bh + 4) * scale + gap
    return y

d.rectangle([60, 60, W - 60, H - 60], fill=PAPER)
d.rectangle([60, 60, W - 60, 110], fill=GOLD)

y = text_block("ALFONSO", 100, 170, scale=5, maxw=600)
y = text_block("Duke of Anjou and Cadiz, Grandee of Spain", 100, y + 20, scale=2, maxw=600)

d.line([(100, y + 30), (W - 100, y + 30)], fill=INK, width=2)
y += 60

facts = [
    ("Lineage", "A grandson of King Alfonso XIII of Spain."),
    ("Spanish succession", "A potential heir to the throne if the Spanish monarchy were restored."),
    ("French claim", "The Legitimist claimant to the throne of France."),
]
for label, body in facts:
    y = text_block(label.upper(), 100, y, scale=1, fill=GOLD, maxw=600)
    y = text_block(body, 100, y + 4, scale=2, maxw=600)
    y += 36

d.line([(100, y), (W - 100, y)], fill=INK, width=2)
text_block("source: Wikipedia lead, Alfonso, Duke of Anjou and Cadiz", 100, y + 14, scale=1, maxw=600)

img.save("/work/projects/anjou-card/card.png")
print("ok", y)
