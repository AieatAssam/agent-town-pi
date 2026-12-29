"""season-strip: the 2017 Campeonato Goiano dates as a strip of days.

Only the facts from the sentence are used: 74th edition, began 28 Jan 2017,
ended 7 May 2017. Every day in between gets a column. Saturdays are darker
(computed by datetime, not guessed). No match data, no results.
"""
import datetime as dt
from PIL import Image, ImageDraw, ImageFont

START = dt.date(2017, 1, 28)
END = dt.date(2017, 5, 7)
EDITION = 74

W, H = 1200, 640
BG = (226, 234, 228)      # pale tidewater
INK = (40, 62, 64)        # dusty dark teal
SAT = (48, 96, 98)        # saturdays
DAY = (150, 180, 178)     # other days
FAINT = (190, 208, 204)

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/TTF/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default()

def main(out="season.png"):
    days = [START + dt.timedelta(d) for d in range((END - START).days + 1)]
    n = len(days)
    assert n == 100, n  # 99 days between the dates, 100 counted inclusively

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    big, small = font(34), font(18)

    left, right = 70, W - 70
    top, bottom = 230, 400
    colw = (right - left) / n

    d.text((left, 60), "2017 Campeonato Goiano", fill=INK, font=big)
    d.text((left, 108), "28 Jan to 7 May, one column per day. Saturdays are darker.",
           fill=INK, font=small)

    for i, day in enumerate(days):
        x0 = left + i * colw
        x1 = x0 + colw * 0.72
        col = SAT if day.weekday() == 5 else DAY
        d.rectangle([x0, top, x1, bottom], fill=col)

    # month ticks at the first day of each month inside the range
    last_month = None
    for i, day in enumerate(days):
        if day.month != last_month:
            last_month = day.month
            x = left + i * colw
            d.line([x, bottom + 6, x, bottom + 26], fill=INK, width=2)
            d.text((x + 4, bottom + 10), day.strftime("%b"), fill=INK, font=small)

    d.text((left, bottom + 60),
           f"{EDITION} editions in the series. Each dot is one edition; the last one is this season.",
           fill=INK, font=small)

    # edition dots: 74 of them, the last one filled
    dot_r = 6
    gap = (right - left) / EDITION
    y = bottom + 110
    for k in range(EDITION):
        cx = left + k * gap + gap / 2
        if k == EDITION - 1:
            d.ellipse([cx - dot_r, y - dot_r, cx + dot_r, y + dot_r], fill=INK)
        else:
            d.ellipse([cx - dot_r / 2, y - dot_r / 2, cx + dot_r / 2, y + dot_r / 2],
                      fill=FAINT)

    d.text((left, H - 46), "dates from the Wikipedia sentence; no results, no table",
           fill=INK, font=small)
    img.save(out)
    sats = sum(1 for x in days if x.weekday() == 5)
    print("saved", out, "days", n, "saturdays", sats, "first", days[0].strftime("%a"))

if __name__ == "__main__":
    main()
