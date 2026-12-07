"""Draw the one-image summary of Sunday 6 December 2026 world news.

Layout, top to bottom: a white masthead with a gold rule naming
the day, a strip of the day's big numbers, a region band with
story counts, three large scene cards for the lead stories (each
with an article paragraph, a WHY IT MATTERS line and a
verification badge), ten smaller scene cards in story order, the
remaining 19 stories as sourced briefs, then a bottom band with
a world map (numbered pins) beside the checked-and-excluded box,
a UTC timeline strip and a footer.

The map land comes from land_data.RINGS (Natural Earth 50m,
simplified and packed by build_land_data.py); everything else is
drawn with Pillow primitives in this file.
"""
from PIL import Image, ImageDraw, ImageFont

from day_data import BADGES, BIG_NUMBERS, BRIEFS, EXCLUDED, FOOTER, LEGEND, PINS, SHORT, STORIES, SUBTITLE, TIMELINE, WHY
from land_data import RINGS

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 32, 46)
MUTED = (96, 104, 112)
NAVY = (16, 36, 62)
GOLD = (201, 154, 39)
CARD = (255, 254, 249)
LINE = (203, 196, 178)
SEA = (206, 226, 238)
LAND = (238, 231, 199)

REGION_COLORS = {
    "EU": (196, 154, 44), "ME": (178, 84, 60), "AM": (84, 120, 178),
    "AP": (64, 148, 108), "AF": (196, 130, 40), "WD": (120, 110, 160),
}
BAND = [("EUROPE", "EU"), ("MIDDLE EAST", "ME"), ("AMERICAS", "AM"),
        ("ASIA-PACIFIC", "AP"), ("AFRICA", "AF"), ("WORLD", "WD")]
TAG_LABEL = {"EU": "EU", "ME": "ME", "AM": "AM", "AP": "APAC", "AF": "AFR", "WD": "WORLD"}
BY_NUM = {s[0]: s for s in STORIES}

FONT_DIR = "/usr/share/fonts/truetype/liberation/"


def bold(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSans-Bold.ttf", size)


def serif(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSerif-Bold.ttf", size)


def regular(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSans-Regular.ttf", size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, font, fill, width, leading, max_lines=None):
    lines = wrap(draw, text, font, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=font) > width:
            last = last[:-1]
        lines[-1] = last + "…"
    y = xy[1]
    for line in lines:
        draw.text((xy[0], y), line, font=font, fill=fill)
        y += leading
    return y


def badge(draw, x, y, label):
    f = bold(8)
    tw = draw.textlength(label, font=f)
    draw.rounded_rectangle([x, y, x + tw + 10, y + 12], 3, fill=NAVY)
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 226, 150))
    return tw + 10


# ---------------------------------------------------------------- scenes
def scene_base(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = 28
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        ya = y0 + (y1 - y0) * i // steps
        yb = y0 + (y1 - y0) * (i + 1) // steps
        draw.rectangle([x0, ya, x1, yb], fill=c)
    draw.rectangle(box, outline=(120, 120, 120))


def sc_mine(d, b):
    scene_base(d, b, (96, 74, 54), (168, 128, 84))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # terraced open pit
    for i, inset in enumerate((0.04, 0.16, 0.28)):
        yy = y0 + h * (0.34 + i * 0.18)
        d.polygon([(x0 + w * inset, yy), (x1 - w * inset, yy),
                   (x1 - w * (inset + 0.10), y1), (x0 + w * (inset + 0.10), y1)],
                  fill=(140 - i * 18, 106 - i * 12, 66 - i * 6))
    # camp tents
    for fx in (0.10, 0.22):
        cx, base = x0 + w * fx, y0 + h * 0.32
        d.polygon([(cx - w * 0.05, base), (cx + w * 0.05, base), (cx, base - h * 0.16)], fill=(226, 220, 200))
    # blast plume over the pit head
    ex, ey = x0 + w * 0.72, y0 + h * 0.26
    for r, c in ((13, (90, 84, 80)), (9, (150, 130, 110)), (5, (255, 170, 80))):
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=c)
    d.line([ex, ey, ex + 3, ey - h * 0.18], fill=(120, 110, 100), width=2)
    # haul truck silhouette
    tx, ty = x0 + w * 0.52, y1 - h * 0.20
    d.rectangle([tx, ty, tx + w * 0.16, ty + h * 0.10], fill=(52, 46, 40))
    for wx in (tx + 4, tx + w * 0.11):
        d.ellipse([wx, ty + h * 0.08, wx + 8, ty + h * 0.08 + 8], fill=(28, 26, 24))


def sc_strike(d, b):
    scene_base(d, b, (24, 30, 58), (96, 62, 66))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    for i, bx in enumerate(range(int(x0 + w * 0.06), int(x1 - w * 0.08), int(w * 0.13))):
        bh = h * (0.34 + 0.1 * (i % 3))
        d.rectangle([bx, y1 - bh, bx + w * 0.09, y1], fill=(38, 40, 52))
        for wy in range(int(y1 - bh + 4), int(y1 - 5), 7):
            d.point((bx + 3, wy), fill=(255, 214, 120))
    ex, ey = x0 + w * 0.66, y0 + h * 0.34
    for r in (13, 9, 5):
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 150, 60) if r > 8 else (255, 214, 120))
    d.line([x0 + w * 0.16, y0 + h * 0.10, ex - 8, ey - 3], fill=(255, 190, 120), width=2)
    d.line([x0 + w * 0.30, y0 + h * 0.06, ex - 4, ey - 8], fill=(230, 230, 230), width=1)
    d.rectangle([x0, y1 - 3, x1, y1], fill=(20, 20, 26))


def sc_tanker(d, b):
    scene_base(d, b, (30, 62, 104), (120, 90, 66))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    sy = y1 - h * 0.36
    # two tanker hulls side by side, one alight
    for off, alight in ((0.06, False), (0.46, True)):
        hx = x0 + w * off
        d.polygon([(hx, sy), (hx + w * 0.34, sy), (hx + w * 0.29, sy + h * 0.15), (hx + w * 0.05, sy + h * 0.15)], fill=(52, 56, 62))
        d.rectangle([hx + w * 0.04, sy - h * 0.10, hx + w * 0.30, sy], fill=(96, 100, 106))
        d.rectangle([hx + w * 0.24, sy - h * 0.22, hx + w * 0.30, sy - h * 0.10], fill=(210, 214, 218))
        if alight:
            for r, c in ((10, (214, 84, 30)), (7, (240, 130, 40)), (4, (255, 200, 90))):
                fx = hx + w * 0.14
                d.polygon([(fx - r, sy - h * 0.10), (fx + r, sy - h * 0.10), (fx, sy - h * 0.10 - r * 2.2)], fill=c)
            d.ellipse([hx + w * 0.06, sy - h * 0.52, hx + w * 0.24, sy - h * 0.28], fill=(110, 104, 100))
    for row in range(2):
        yy = y1 - h * (0.18 - row * 0.08)
        for xx in range(int(x0 + 3), int(x1 - 8), 15):
            d.arc([xx, yy - 4, xx + 13, yy + 4], 0, 180, fill=(220, 240, 250), width=2)


def sc_jet(d, b):
    scene_base(d, b, (52, 96, 150), (150, 178, 200))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # jet silhouette, nose down, with a smoke trail
    jx, jy = x0 + w * 0.26, y0 + h * 0.22
    d.polygon([(jx, jy + h * 0.22), (jx + w * 0.28, jy), (jx + w * 0.36, jy + h * 0.07),
               (jx + w * 0.14, jy + h * 0.17)], fill=(44, 52, 62))
    d.polygon([(jx + w * 0.03, jy + h * 0.14), (jx - w * 0.08, jy + h * 0.30), (jx + w * 0.11, jy + h * 0.22)], fill=(44, 52, 62))
    d.polygon([(jx + w * 0.20, jy + h * 0.05), (jx + w * 0.30, jy - h * 0.10), (jx + w * 0.34, jy + h * 0.04)], fill=(44, 52, 62))
    for i in range(4):
        sx, sy2 = jx + w * (0.26 + i * 0.09), jy - h * (0.02 + i * 0.05)
        r = 3 + i * 2
        d.ellipse([sx - r, sy2 - r, sx + r, sy2 + r], fill=(196, 200, 204))
    # sea and the uncrewed rescue boat
    d.rectangle([x0, y1 - h * 0.26, x1, y1], fill=(36, 92, 140))
    bx, by = x0 + w * 0.58, y1 - h * 0.26
    d.polygon([(bx, by), (bx + w * 0.22, by), (bx + w * 0.18, by + h * 0.09), (bx + w * 0.04, by + h * 0.09)], fill=(240, 150, 50))
    d.rectangle([bx + w * 0.07, by - h * 0.07, bx + w * 0.13, by], fill=(240, 240, 240))
    # pilot dot in the water, circled
    px, py = x0 + w * 0.44, y1 - h * 0.13
    d.ellipse([px - 7, py - 7, px + 7, py + 7], outline=(255, 214, 90), width=2)
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 214, 90))


def sc_tunnel(d, b):
    scene_base(d, b, (40, 40, 46), (84, 70, 62))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # tunnel mouth arch
    d.pieslice([x0 + w * 0.16, y0 + h * 0.10, x0 + w * 0.84, y0 + h * 0.86], 180, 360, fill=(18, 18, 22))
    d.rectangle([x0 + w * 0.16, y0 + h * 0.48, x0 + w * 0.84, y1 - h * 0.10], fill=(18, 18, 22))
    d.rectangle([x0, y1 - h * 0.10, x1, y1], fill=(52, 48, 44))
    # bus silhouette inside
    bx, by = x0 + w * 0.30, y1 - h * 0.38
    d.rounded_rectangle([bx, by, bx + w * 0.40, by + h * 0.22], 3, fill=(120, 128, 140))
    for i in range(4):
        d.rectangle([bx + 5 + i * 13, by + 4, bx + 14 + i * 13, by + 12], fill=(230, 220, 170))
    # flames at the tunnel mouth
    for fx in (0.20, 0.76):
        cx, base = x0 + w * fx, y1 - h * 0.10
        for r, c in ((11, (214, 84, 30)), (7, (240, 130, 40)), (4, (255, 200, 90))):
            d.polygon([(cx - r, base), (cx + r, base), (cx, base - r * 2.4)], fill=c)
    for i in range(3):
        sx = x0 + w * (0.36 + i * 0.12)
        d.ellipse([sx - 6, y0 + h * 0.06, sx + 8, y0 + h * 0.24], fill=(104, 100, 98))


def sc_dawn_wall(d, b):
    scene_base(d, b, (58, 62, 92), (226, 164, 110))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # long prison wall at dawn, a watchtower, no figures
    wy0, wy1 = y1 - h * 0.48, y1 - h * 0.14
    d.rectangle([x0 + w * 0.05, wy0, x0 + w * 0.95, wy1], fill=(104, 96, 88))
    for row in range(3):  # brick courses
        yy = wy0 + (wy1 - wy0) * row / 3
        d.line([x0 + w * 0.05, yy, x0 + w * 0.95, yy], fill=(84, 76, 70), width=1)
        for i in range(5):
            xx = x0 + w * (0.14 + i * 0.17 + (0.06 if row % 2 else 0.0))
            d.line([xx, yy, xx, yy + (wy1 - wy0) / 3], fill=(84, 76, 70), width=1)
    d.rectangle([x0 + w * 0.05, wy0 - 3, x0 + w * 0.95, wy0], fill=(70, 64, 58))  # coping stones
    # watchtower with a lit window and a searchlight housing
    d.rectangle([x0 + w * 0.71, y0 + h * 0.18, x0 + w * 0.83, y1 - h * 0.14], fill=(88, 80, 74))
    d.rectangle([x0 + w * 0.735, y0 + h * 0.24, x0 + w * 0.805, y0 + h * 0.36], fill=(255, 214, 120))
    d.polygon([(x0 + w * 0.68, y0 + h * 0.18), (x0 + w * 0.86, y0 + h * 0.18), (x0 + w * 0.77, y0 + h * 0.05)], fill=(64, 58, 54))
    d.ellipse([x0 + w * 0.745, y0 + h * 0.40, x0 + w * 0.775, y0 + h * 0.40 + (h * 0.05)], fill=(230, 230, 220))
    # fence posts and wire in front of the wall
    for i in range(7):
        xx = x0 + w * (0.07 + i * 0.14)
        d.line([xx, y1 - h * 0.20, xx, y1 - h * 0.05], fill=(52, 48, 44), width=2)
    d.line([x0 + w * 0.05, y1 - h * 0.185, x0 + w * 0.95, y1 - h * 0.185], fill=(52, 48, 44), width=1)
    d.rectangle([x0, y1 - h * 0.05, x1, y1], fill=(66, 60, 54))
    # dawn sun and two birds
    d.ellipse([x0 + w * 0.09, y0 + h * 0.07, x0 + w * 0.25, y0 + h * 0.32], fill=(255, 206, 120))
    for bx, by in ((0.42, 0.16), (0.52, 0.11)):
        cx, cy = x0 + w * bx, y0 + h * by
        d.arc([cx - 6, cy - 3, cx, cy + 3], 300, 60, fill=(60, 56, 66), width=1)
        d.arc([cx, cy - 3, cx + 6, cy + 3], 120, 240, fill=(60, 56, 66), width=1)


def sc_capitol(d, b):
    scene_base(d, b, (70, 92, 140), (168, 182, 200))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # the Capitol: dome, drum and a columned block
    cx = x0 + w * 0.50
    base = y1 - h * 0.10
    d.rectangle([x0 + w * 0.14, base - h * 0.30, x1 - w * 0.14, base], fill=(226, 224, 216))
    for i in range(7):
        xx = x0 + w * (0.20 + i * 0.10)
        d.rectangle([xx, base - h * 0.30, xx + 3, base], fill=(178, 176, 168))
    d.rectangle([x0 + w * 0.10, base - h * 0.34, x1 - w * 0.10, base - h * 0.30], fill=(206, 204, 196))
    d.rectangle([cx - w * 0.13, base - h * 0.52, cx + w * 0.13, base - h * 0.34], fill=(226, 224, 216))
    d.pieslice([cx - w * 0.15, base - h * 0.78, cx + w * 0.15, base - h * 0.40], 180, 360, fill=(150, 168, 190))
    d.rectangle([cx - 1, base - h * 0.82, cx + 1, base - h * 0.72], fill=(90, 100, 116))
    d.rectangle([x0, base, x1, y1], fill=(96, 110, 84))


def sc_nuclear(d, b):
    scene_base(d, b, (64, 84, 108), (168, 178, 188))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    tx = x0 + w * 0.24
    d.polygon([(tx, y1 - h * 0.12), (tx + w * 0.10, y1 - h * 0.12),
               (tx + w * 0.07, y0 + h * 0.30), (tx + w * 0.03, y0 + h * 0.30)], fill=(196, 200, 204))
    d.ellipse([tx + w * 0.015, y0 + h * 0.24, tx + w * 0.085, y0 + h * 0.34], fill=(214, 218, 222))
    d.rectangle([x0 + w * 0.50, y1 - h * 0.42, x0 + w * 0.80, y1 - h * 0.12], fill=(120, 128, 138))
    # restored power line: pylons and a live, glowing cable
    for i, pxf in enumerate((0.58, 0.78, 0.94)):
        px = x0 + w * pxf
        d.line([px, y1 - h * 0.12, px, y0 + h * 0.30], fill=(70, 76, 84), width=2)
        d.line([px - 6, y0 + h * 0.36, px + 6, y0 + h * 0.36], fill=(70, 76, 84), width=2)
    d.line([x0 + w * 0.58, y0 + h * 0.33, x0 + w * 0.97, y0 + h * 0.33], fill=(250, 200, 40), width=2)
    cx, cy, r = x0 + w * 0.65, y1 - h * 0.27, 8
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(250, 200, 40), width=2)
    d.polygon([(cx, cy), (cx - r, cy - r // 2), (cx - r // 3, cy + r // 4)], fill=(250, 200, 40))
    d.polygon([(cx, cy), (cx + r // 3, cy + r // 4), (cx + r, cy - r // 2)], fill=(250, 200, 40))
    d.polygon([(cx, cy), (cx - r // 3, cy + r), (cx + r // 3, cy + r)], fill=(250, 200, 40))


def sc_search(d, b):
    scene_base(d, b, (24, 70, 120), (70, 130, 170))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # search vessel with sonar fan over a dark sea
    sx, sy = x0 + w * 0.10, y0 + h * 0.34
    d.polygon([(sx, sy), (sx + w * 0.34, sy), (sx + w * 0.28, sy + h * 0.13), (sx + w * 0.06, sy + h * 0.13)], fill=(52, 56, 62))
    d.rectangle([sx + w * 0.09, sy - h * 0.13, sx + w * 0.23, sy], fill=(226, 228, 230))
    d.rectangle([sx + w * 0.13, sy - h * 0.22, sx + w * 0.18, sy - h * 0.13], fill=(226, 228, 230))
    # sonar rings sweeping down from the hull
    for r in (16, 28, 40):
        d.arc([sx + w * 0.26 - r, sy + h * 0.10 - r // 2, sx + w * 0.26 + r, sy + h * 0.10 + r // 2],
              20, 160, fill=(255, 214, 90), width=1)
    d.line([sx + w * 0.26, sy + h * 0.11, x0 + w * 0.62, y1 - h * 0.16], fill=(255, 214, 90), width=1)
    d.line([sx + w * 0.26, sy + h * 0.11, x0 + w * 0.86, y1 - h * 0.32], fill=(255, 214, 90), width=1)
    # a broken tail fin on the seabed, lit inside the sonar fan
    fx, fy = x0 + w * 0.64, y1 - h * 0.12
    d.polygon([(fx, fy), (fx + w * 0.06, fy - h * 0.26), (fx + w * 0.13, fy)], fill=(170, 192, 214))
    d.polygon([(fx + w * 0.02, fy - h * 0.06), (fx + w * 0.06, fy - h * 0.26), (fx + w * 0.10, fy - h * 0.06)], fill=(52, 110, 170))
    d.rectangle([x0, y1 - h * 0.10, x1, y1], fill=(30, 58, 88))
    for row in range(2):
        yy = y0 + h * (0.52 + row * 0.12)
        for xx in range(int(x0 + 3), int(x1 - 8), 16):
            d.arc([xx, yy - 4, xx + 14, yy + 4], 0, 180, fill=(190, 224, 244), width=1)


def sc_marbles(d, b):
    scene_base(d, b, (226, 214, 178), (196, 178, 138))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # three voting drums, red blue green, with marbles dropping in
    for i, col in enumerate(((198, 40, 40), (30, 110, 180), (22, 138, 90))):
        cx = x0 + w * (0.20 + i * 0.30)
        base = y1 - h * 0.14
        d.rectangle([cx - w * 0.10, base - h * 0.42, cx + w * 0.10, base], fill=col)
        d.ellipse([cx - w * 0.10, base - h * 0.50, cx + w * 0.10, base - h * 0.34], fill=tuple(min(255, c + 30) for c in col))
        d.ellipse([cx - 4, base - h * 0.62, cx + 4, base - h * 0.62 + 8], fill=(250, 250, 250), outline=(120, 120, 120))
    d.rectangle([x0, y1 - h * 0.14, x1, y1], fill=(150, 132, 100))


def sc_heat(d, b):
    scene_base(d, b, (240, 170, 80), (214, 92, 44))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.ellipse([x0 + w * 0.60, y0 + h * 0.06, x0 + w * 0.92, y0 + h * 0.42], fill=(255, 224, 130))
    for i in range(6):
        import math
        ax = x0 + w * 0.76 + 26 * math.cos(i * 1.047)
        ay = y0 + h * 0.24 + 14 * math.sin(i * 1.047)
        d.line([x0 + w * 0.76, y0 + h * 0.24, ax, ay], fill=(255, 200, 90), width=2)
    # cracked red earth
    d.rectangle([x0, y1 - h * 0.30, x1, y1], fill=(168, 74, 40))
    for i in range(5):
        xx = x0 + w * (0.08 + i * 0.19)
        d.line([xx, y1 - h * 0.28, xx + 8, y1 - h * 0.16, xx - 4, y1 - h * 0.04], fill=(110, 44, 24), width=2)
    # thermometer
    tx = x0 + w * 0.12
    d.rounded_rectangle([tx, y0 + h * 0.12, tx + 9, y1 - h * 0.36], 4, outline=(255, 255, 255), width=2)
    d.rectangle([tx + 2, y0 + h * 0.20, tx + 7, y1 - h * 0.38], fill=(255, 240, 220))
    d.ellipse([tx - 4, y1 - h * 0.44, tx + 13, y1 - h * 0.26], fill=(255, 240, 220))
    d.text((x0 + w * 0.30, y0 + h * 0.14), "43°", font=bold(int(h * 0.30)), fill=(255, 244, 214))


def sc_spy(d, b):
    scene_base(d, b, (22, 28, 44), (44, 56, 84))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # an eye over circuit traces
    cx, cy = x0 + w * 0.46, y0 + h * 0.46
    d.ellipse([cx - w * 0.30, cy - h * 0.20, cx + w * 0.30, cy + h * 0.20], outline=(200, 220, 245), width=2)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(140, 190, 235))
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(10, 14, 22))
    for i in range(4):
        xx = x0 + w * (0.08 + i * 0.24)
        d.line([xx, y1 - h * 0.10, xx, y1 - h * 0.22, xx + 10, y1 - h * 0.22], fill=(90, 140, 190), width=1)
        d.ellipse([xx + 8, y1 - h * 0.25, xx + 12, y1 - h * 0.25 + 4], fill=(90, 140, 190))
    d.text((x0 + w * 0.70, y0 + h * 0.10), "MI6", font=bold(int(h * 0.20)), fill=(200, 220, 245))


def sc_gaza(d, b):
    scene_base(d, b, (16, 22, 44), (52, 48, 62))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # night skyline: blocks, a minaret, one building lit by a strike glow
    base = y1 - h * 0.08
    blocks = [(0.02, 0.34), (0.16, 0.52), (0.32, 0.40), (0.62, 0.46), (0.78, 0.36), (0.90, 0.28)]
    for fx, fh in blocks:
        d.rectangle([x0 + w * fx, base - h * fh, x0 + w * (fx + 0.12), base], fill=(30, 32, 44))
    mx = x0 + w * 0.52
    d.rectangle([mx, base - h * 0.62, mx + w * 0.035, base], fill=(30, 32, 44))
    d.polygon([(mx - w * 0.01, base - h * 0.62), (mx + w * 0.045, base - h * 0.62), (mx + w * 0.017, base - h * 0.74)], fill=(30, 32, 44))
    for fx, fy in ((0.20, 0.30), (0.66, 0.26), (0.82, 0.18)):
        d.rectangle([x0 + w * fx, base - h * fy, x0 + w * fx + 3, base - h * fy + 4], fill=(255, 214, 120))
    # the glow: layered ellipses low over the rooftops
    gx, gy = x0 + w * 0.40, base - h * 0.30
    for r, c in ((26, (150, 70, 40)), (18, (220, 120, 50)), (10, (255, 190, 90)), (5, (255, 230, 170))):
        d.ellipse([gx - r, gy - r * 0.6, gx + r, gy + r * 0.6], fill=c)
    d.rectangle([x0, base, x1, y1], fill=(20, 20, 28))


def sc_lock(d, b):
    scene_base(d, b, (16, 30, 52), (30, 58, 92))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # padlock with a circuit-board body
    cx = x0 + w * 0.42
    d.arc([cx - w * 0.13, y0 + h * 0.08, cx + w * 0.13, y0 + h * 0.46], 180, 360, fill=(255, 214, 90), width=4)
    d.rectangle([cx - w * 0.17, y0 + h * 0.26, cx + w * 0.17, y1 - h * 0.12], fill=(201, 154, 39))
    d.ellipse([cx - 5, y0 + h * 0.42, cx + 5, y0 + h * 0.42 + 10], fill=(16, 36, 62))
    d.rectangle([cx - 2, y0 + h * 0.48, cx + 2, y1 - h * 0.22], fill=(16, 36, 62))
    for i in range(3):
        xx = x0 + w * (0.66 + i * 0.10)
        d.line([xx, y0 + h * 0.20, xx, y1 - h * 0.20], fill=(90, 160, 200), width=1)
        d.ellipse([xx - 2, y0 + h * 0.16, xx + 2, y0 + h * 0.16 + 4], fill=(90, 160, 200))
    d.text((x0 + w * 0.62, y1 - h * 0.30), "AI?", font=bold(int(h * 0.18)), fill=(255, 190, 160))


def sc_snooker(d, b):
    scene_base(d, b, (18, 84, 52), (24, 110, 66))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # table from above: green baize, pockets, scattered balls
    d.rectangle([x0 + 4, y0 + 5, x1 - 4, y1 - 5], fill=(30, 128, 76), outline=(110, 74, 40), width=3)
    for px, py in ((x0 + 7, y0 + 8), (x1 - 13, y0 + 8), (x0 + 7, y1 - 14), (x1 - 13, y1 - 14), (x0 + w // 2 - 3, y0 + 8), (x0 + w // 2 - 3, y1 - 14)):
        d.ellipse([px, py, px + 6, py + 6], fill=(12, 12, 12))
    balls = [(0.24, 0.40, (238, 40, 40)), (0.34, 0.55, (250, 210, 40)), (0.46, 0.38, (40, 90, 220)),
             (0.58, 0.58, (240, 140, 180)), (0.70, 0.42, (30, 30, 30)), (0.80, 0.60, (250, 250, 250))]
    for fx, fy, col in balls:
        cx, cy = x0 + w * fx, y0 + h * fy
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=col)
    d.line([x0 + w * 0.80, y0 + h * 0.60, x0 + w * 0.97, y0 + h * 0.18], fill=(196, 150, 90), width=3)


SCENES = [sc_mine, sc_strike, sc_tanker, sc_jet, sc_tunnel, sc_capitol,
          sc_nuclear, sc_gaza, sc_marbles, sc_heat, sc_spy, sc_search, sc_snooker]


# ---------------------------------------------------------------- layout
def card_frame(d, box):
    d.rounded_rectangle(box, 4, fill=CARD, outline=LINE, width=1)


def lead_card(d, num, y):
    n, region, head, detail, src = BY_NUM[num][:5]
    x0, x1 = 14, 1010
    card_frame(d, [x0, y, x1, y + 70])
    SCENES[num - 1](d, [x0 + 6, y + 6, x0 + 150, y + 64])
    tx = x0 + 162
    d.text((tx, y + 4), f"{num}. {head}", font=bold(15), fill=INK)
    d.text((tx + d.textlength(f"{num}. {head}", font=bold(15)) + 8, y + 7),
           TAG_LABEL[region], font=bold(8), fill=REGION_COLORS[region])
    draw_wrapped(d, (tx, y + 22), detail, regular(9), (52, 58, 66), x1 - tx - 10, 11, max_lines=3)
    d.text((tx, y + 57), WHY[num], font=bold(8), fill=(150, 90, 10))
    bw = badge(d, x1 - 92, y + 56, BADGES[num])
    d.text((x1 - 98 - d.textlength(src, font=regular(8)), y + 58), src, font=regular(8), fill=MUTED)


def mid_card(d, num, x, y, w):
    n, region, head, detail, src = BY_NUM[num][:5]
    card_frame(d, [x, y, x + w, y + 88])
    SCENES[num - 1](d, [x + 4, y + 4, x + w - 4, y + 34])
    d.text((x + 5, y + 37), f"{num}.", font=bold(10), fill=REGION_COLORS[region])
    draw_wrapped(d, (x + 24, y + 37), head, bold(9), INK, w - 28, 10, max_lines=2)
    draw_wrapped(d, (x + 5, y + 58), SHORT[num], regular(7), (70, 76, 84), w - 10, 9, max_lines=2)
    d.text((x + 5, y + 77), src, font=regular(7), fill=MUTED)
    badge(d, x + w - 76, y + 76, BADGES[num])


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    px = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    py = y0 + (82.0 - lat) / 130.0 * (y1 - y0)
    return px, py


def draw_map(d, box):
    import math

    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SEA, outline=LINE)
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    for ring in RINGS:
        pts = []
        for i in range(0, len(ring), 4):
            gx = digits.index(ring[i]) * 36 + digits.index(ring[i + 1])
            gy = digits.index(ring[i + 2]) * 36 + digits.index(ring[i + 3])
            lon = gx / 2.0 - 180.0
            lat = 85.0 - gy / 2.0
            pts.append(project(lon, lat, box))
        if len(pts) >= 3:
            d.polygon(pts, fill=LAND, outline=(168, 156, 120))

    # Placement first, drawing second: every pin gets a numbered
    # disc; a disc may step aside along a leader line when its home
    # point is crowded, but discs are drawn last, opaque, so no
    # marker or line can ever sit on top of a number.
    placed = []          # (x, y, r) of discs already placed
    spots = {}           # num -> (cx, cy, lx, ly, r, big)
    for num in range(1, 33):
        lon, lat, _place = PINS[num]
        cx, cy = project(lon, lat, box)
        big = num <= 13
        r = 9 if big else 7
        best = None
        for rad in (0, 11, 17, 24, 33, 44, 58):
            for ang in range(0, 360, 30):
                nx = cx + rad * math.cos(math.radians(ang))
                ny = cy + rad * math.sin(math.radians(ang)) * 0.72
                if not (x0 + r <= nx <= x1 - r and y0 + r <= ny <= y1 - r):
                    continue
                hits = sum(1 for px, py, pr in placed
                           if abs(nx - px) < (r + pr + 1) and abs(ny - py) < (r + pr + 1))
                score = (hits, rad)
                if best is None or score < best[0]:
                    best = (score, nx, ny)
                if hits == 0 and rad > 0:
                    break
            if best and best[0][0] == 0:
                break
        _score, lx, ly = best
        spots[num] = (cx, cy, lx, ly, r, big)
        placed.append((lx, ly, r))
    # Leader lines and the exact point, both UNDER the discs.
    for num, (cx, cy, lx, ly, r, big) in spots.items():
        if (lx, ly) != (cx, cy):
            d.line([cx, cy, lx, ly], fill=(120, 90, 20), width=1)
        d.ellipse([cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5], fill=(150, 40, 30))
    # Small discs first, big discs on top; numbers last of all.
    for want_big in (False, True):
        for num, (cx, cy, lx, ly, r, big) in spots.items():
            if big != want_big:
                continue
            d.ellipse([lx - r, ly - r, lx + r, ly + r],
                      fill=NAVY if big else (88, 94, 102),
                      outline=(255, 214, 90) if big else (235, 235, 235),
                      width=2 if big else 1)
            label = str(num)
            f = bold(9 if big else 7)
            tw = d.textlength(label, font=f)
            d.text((lx - tw / 2, ly - (5 if big else 4)), label, font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead: white ground, navy serif title, gold rule
    d.rectangle([0, 0, W, 62], fill=(255, 254, 249))
    d.text((18, 12), "THE WORLD IN ONE DAY", font=serif(36), fill=NAVY)
    d.text((1010, 8), "SUNDAY", font=bold(15), fill=(150, 90, 10), anchor="ra")
    d.text((1010, 28), "6 DECEMBER 2026", font=bold(20), fill=NAVY, anchor="ra")
    d.rectangle([0, 62, W, 80], fill=GOLD)
    d.text((18, 66), SUBTITLE.replace("-", "·"),
           font=bold(12), fill=NAVY)
    d.text((1010, 66), "ONE IMAGE · THE WHOLE DAY", font=bold(12), fill=NAVY, anchor="ra")

    # big numbers
    y = 88
    d.text((16, y + 8), "THE DAY\nIN NUMBERS", font=bold(10), fill=NAVY)
    x = 96
    for value, caption in BIG_NUMBERS:
        d.text((x, y), value, font=serif(30), fill=(150, 26, 30))
        draw_wrapped(d, (x, y + 34), caption, regular(8), MUTED, 132, 10, max_lines=2)
        x += 152

    # region band
    y = 146
    counts = {}
    for s in STORIES:
        counts[s[1]] = counts.get(s[1], 0) + 1
    for b in BRIEFS:
        counts[b[1]] = counts.get(b[1], 0) + 1
    x = 14
    for name, code in BAND:
        label = f"{name} {counts.get(code, 0)}"
        tw = d.textlength(label, font=bold(10))
        d.rounded_rectangle([x, y, x + tw + 16, y + 18], 4, fill=REGION_COLORS[code])
        d.text((x + 8, y + 4), label, font=bold(10), fill=(255, 255, 255))
        x += tw + 24

    # lead cards
    y = 170
    for num in (1, 2, 3):
        lead_card(d, num, y)
        y += 76

    # mid cards: 4-13, two rows of five
    y = 404
    for row in range(2):
        for col in range(5):
            num = 4 + row * 5 + col
            mid_card(d, num, 14 + col * 200, y, 192)
        y += 94

    # briefs 14-32: three columns, region tag + source on each
    y = 598
    d.text((14, y), "THE REST OF THE DAY — IN BRIEF", font=bold(12), fill=NAVY)
    y += 18
    col_w = 332
    for i, (num, tag, text, src) in enumerate(BRIEFS):
        col, row = divmod(i, 7)
        bx = 14 + col * col_w
        by = y + row * 21
        d.text((bx, by), f"{num}.", font=bold(9), fill=REGION_COLORS[tag])
        tagw = d.textlength(TAG_LABEL[tag], font=bold(7))
        d.text((bx + 20, by + 1), TAG_LABEL[tag], font=bold(7), fill=REGION_COLORS[tag])
        draw_wrapped(d, (bx + 24 + tagw, by), text + f" ({src})", regular(8), (52, 58, 66),
                     col_w - 28 - tagw, 10, max_lines=2)

    # map + excluded
    y = 778
    draw_map(d, [14, y, 742, y + 168])
    d.text((18, y + 4), "WHERE IT HAPPENED — PINS 1-32", font=bold(9), fill=NAVY)
    ex = [754, y, 1010, y + 168]
    d.rounded_rectangle(ex, 4, fill=(255, 250, 232), outline=GOLD, width=1)
    d.text((764, y + 6), "CHECKED & LEFT OUT", font=bold(10), fill=(150, 90, 10))
    yy = y + 22
    for item in EXCLUDED:
        yy = draw_wrapped(d, (764, yy), "· " + item, regular(8), (70, 64, 44), 236, 10) + 3
    draw_wrapped(d, (764, yy + 2),
                 "Date discipline: every story above was reported on 6 Dec 2026, or first surfaced in that day's cycle.",
                 bold(8), (150, 90, 10), 236, 10)

    # timeline
    y = 954
    d.line([24, y + 8, 1000, y + 8], fill=LINE, width=2)
    for i, (hh, label) in enumerate(TIMELINE):
        cx = 40 + i * 136
        d.ellipse([cx - 3, y + 5, cx + 3, y + 11], fill=NAVY)
        if hh:
            d.text((cx, y + 14), hh, font=bold(8), fill=NAVY, anchor="ma")
        lx = min(max(cx - 62, 6), W - 130)
        draw_wrapped(d, (lx, y + 26), label, regular(7), MUTED, 124, 9, max_lines=2)

    leg1 = "BADGES: CONFIRMED = 2+ independent outlets  |  OFFICIAL = an official body's statement  |  CLAIM = one side's claim, unconfirmed"
    leg2 = "REPORTED = a single outlet  |  DATA = official statistics  |  TODAY = scheduled for the day   ·   " + FOOTER
    d.text((14, 992), leg1, font=bold(8), fill=NAVY)
    d.text((14, 1006), leg2, font=regular(8), fill=MUTED)
    img.save("entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
