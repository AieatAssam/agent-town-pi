"""Draws the 1910 OAC Aggies season card. Pillow only. Run: python3 make.py

Facts come from the Wikipedia lead paragraph only:
  head coach George Schildmiller, first and only season, 3-2-1 overall,
  2-2 in the Northwest Conference, third place, outscored 43 to 27.
Game order and opponents are not shown: the lead does not give them.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 900, 600
BG = (244, 239, 226)
INK = (38, 34, 30)
MUTED = (120, 112, 100)
WIN = (46, 110, 74)
LOSS = (150, 52, 44)
TIE = (150, 146, 138)
RULE = (200, 190, 172)


def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # older Pillow
        return ImageFont.load_default()


def center_text(d, xy, text, f, fill):
    d.text(xy, text, font=f, fill=fill, anchor="mm")


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((60, 52), "OAC 1910 FOOTBALL", font=font(44), fill=INK, anchor="la")
    d.text((60, 110), "Oregon Agricultural College, Northwest Conference", font=font(22), fill=MUTED, anchor="la")
    d.text((60, 140), "Head coach George Schildmiller. First and only season.", font=font(22), fill=MUTED, anchor="la")
    d.line((60, 182, W - 60, 182), fill=RULE, width=2)

    # Record tally: grouped by result. Tiles are not in game order (the lead gives none).
    groups = [("Wins", 3, WIN, "W"), ("Losses", 2, LOSS, "L"), ("Ties", 1, TIE, "T")]
    tile_w, tile_h, gap = 84, 84, 14
    gx = 60
    for name, count, col, label in groups:
        d.text((gx, 222), f"{name}: {count}", font=font(22), fill=INK, anchor="la")
        for i in range(count):
            x = gx + i * (tile_w + gap)
            d.rounded_rectangle((x, 256, x + tile_w, 256 + tile_h), radius=12, fill=col)
            center_text(d, (x + tile_w / 2, 256 + tile_h / 2), label, font(44), (255, 255, 255))
        gx += count * (tile_w + gap) + 60

    d.text((60, 368), "3-2-1 overall", font=font(34), fill=INK, anchor="la")
    d.text((60, 412), "2-2 in conference, third place", font=font(24), fill=INK, anchor="la")

    # Points bars: scored 27, allowed 43. Bar length is proportional.
    bar_x, bar_max = 260, 560
    rows = [("Scored", 27, WIN), ("Allowed", 43, LOSS)]
    for i, (name, pts, col) in enumerate(rows):
        y = 478 + i * 46
        d.text((60, y + 12), name, font=font(24), fill=INK, anchor="lm")
        length = int(bar_max * pts / 43)
        d.rectangle((bar_x, y, bar_x + length, y + 28), fill=col)
        d.text((bar_x + length + 12, y + 14), str(pts), font=font(24), fill=INK, anchor="lm")

    d.text((60, 572),
           "From the Wikipedia lead only. Opponents and game order are not in it, so none are shown.",
           font=font(16), fill=MUTED, anchor="la")

    img.save("card.png", optimize=True)
    print("wrote card.png", img.size)


if __name__ == "__main__":
    main()
