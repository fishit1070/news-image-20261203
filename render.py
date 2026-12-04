"""Render the Thursday 3 December 2026 world-news front page.

Reads the verified story data from content.py (same directory) and draws
a 1024x1024 newspaper front page to entry.png beside this file. All
counts printed on the page (stories, regions, fields, sources) are
computed from the data at render time, never typed by hand.

v5f layout: ONE dominant Kyiv hero (scene left, text right), three big
support cards (climate, Rajya Sabha, Nepal), eight grid cards spread
across eight regions, an ALSO table beside a real map panel, and a
compact DATE CHECK strip. Every card scene is drawn as the concrete
scene of its own story. The masthead cutoff is the fixed label of the
last event on the page (21:00 UTC), so two runs print identical bytes.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from PIL import Image, ImageDraw, ImageFont

import content as C

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/liberation"
SERIF_B = f"{FD}/LiberationSerif-Bold.ttf"
SERIF_I = f"{FD}/LiberationSerif-Italic.ttf"
SANS = f"{FD}/LiberationSans-Regular.ttf"
SANS_B = f"{FD}/LiberationSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- colors
PAPER = (246, 241, 227)
INK = (18, 32, 56)
NAVY = (20, 38, 66)
RED = (178, 32, 40)
DARKRED = (140, 24, 30)
GRAY = (92, 92, 88)
LIGHT = (232, 224, 203)
CARD_BG = (252, 249, 240)
SKY = (203, 218, 238)

W, H = 1024, 1024
M = 14  # page margin

# The last event printed on the page is the 21:00 UTC Wall Street
# close; the masthead cutoff label names that hour, not the render
# clock, so the page never contradicts its own timeline.
CUTOFF = "21:00"


# ---------------------------------------------------------------- helpers
def tw(d, text, font):
    return d.textlength(text, font=font)


def fit(d, text, path, size, maxw, min_size=8):
    """Largest font size <= size whose text fits maxw."""
    while size > min_size:
        f = F(path, size)
        if tw(d, text, f) <= maxw:
            return f
        size -= 1
    return F(path, min_size)


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if tw(d, trial, font) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, font, maxw, lh, fill=INK, max_lines=None):
    lines = wrap(d, text, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def person(d, cx, by, hgt, col=INK):
    """A standing figure: head, torso, legs. by = ground line."""
    r = max(2, hgt // 6)
    d.ellipse([cx - r, by - hgt, cx + r, by - hgt + 2 * r], fill=col)
    top = by - hgt + 2 * r
    d.line([cx, top, cx, by - hgt // 3], fill=col, width=2)
    d.line([cx, by - hgt // 3, cx - r - 1, by], fill=col, width=2)
    d.line([cx, by - hgt // 3, cx + r + 1, by], fill=col, width=2)


# ---------------------------------------------------------------- hero art
def art_hero_mall(d, x, y, w, h):
    # The Oasis mall in Obolon: a three-storey shopping centre, its roof
    # burst open by the strike, smoke rising, a fire engine below.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for bx0, bw0 in ((4, 44), (w - 58, 40)):  # distant blocks
        d.rectangle([x + bx0, y + 58, x + bx0 + bw0, y + h - 20],
                    fill=(172, 192, 216))
        for r in range(4):
            for i in range(3):
                d.rectangle([x + bx0 + 6 + i * 13, y + 66 + r * 13,
                             x + bx0 + 12 + i * 13, y + 73 + r * 13],
                            fill=(210, 224, 240))
    gy = y + h - 20  # ground line
    d.rectangle([x, gy, x + w, y + h], fill=(118, 118, 124))
    d.line([x, gy, x + w, gy], fill=(90, 90, 96), width=2)
    bx, bw2 = x + 82, 330
    top = y + 36
    d.rectangle([bx, top + 12, bx + bw2, gy], fill=(250, 248, 240),
                outline=NAVY, width=2)
    for r in range(2):  # upper window rows
        for i in range(9):
            wx = bx + 12 + i * 36
            col = (96, 96, 102) if (r == 0 and i in (6, 7)) else \
                (165, 195, 225)
            d.rectangle([wx, top + 26 + r * 26, wx + 22,
                         top + 42 + r * 26], fill=col)
    for i in range(5):  # ground-floor storefronts
        wx = bx + 10 + i * 64
        d.rectangle([wx, top + 84, wx + 52, gy - 2], fill=(150, 185, 220),
                    outline=NAVY, width=1)
    d.polygon([(bx + 138, top + 84), (bx + 192, top + 84), (bx + 182,
               top + 76), (bx + 148, top + 76)], fill=NAVY)  # canopy
    d.rectangle([bx - 6, top - 8, bx + bw2 + 6, top], fill=NAVY)  # roof
    d.rectangle([bx, top, bx + bw2, top + 12], fill=(238, 236, 228),
                outline=NAVY, width=1)  # sign band, unlettered
    ex, ey = bx + 232, top - 2  # the burst on the roof
    jit = (0.9, 1.15, 0.8, 1.25, 0.95, 1.1, 0.85, 1.2, 0.9, 1.05, 0.8,
           1.15)
    for R, col in ((31, (232, 90, 30)), (21, (246, 132, 34)),
                   (11, (255, 216, 120))):
        pts = []
        for k in range(24):
            ang = math.radians(k * 15)
            rr = R * jit[k // 2] if k % 2 == 0 else R * 0.45
            pts.append((ex + rr * math.cos(ang), ey + rr * math.sin(ang)))
        d.polygon(pts, fill=col)
    for sx, sy, sr in ((ex + 22, ey - 12, 9), (ex + 42, ey - 20, 12),
                       (ex + 66, ey - 27, 15), (ex + 94, ey - 33, 18)):
        d.ellipse([sx - sr, sy - sr * 0.65, sx + sr, sy + sr * 0.65],
                  fill=(148, 148, 154))
    d.line([ex - 120, top - 6, ex - 60, top - 2, ex - 18, top - 7],
           fill=INK, width=2)  # cracked roof line
    for ddx, ddy in ((30, 16), (52, 26), (74, 12)):  # falling debris
        d.polygon([(ex + ddx, ey + ddy), (ex + ddx + 7, ey + ddy + 3),
                   (ex + ddx + 2, ey + ddy + 8)], fill=(90, 90, 96))
    mx, my = x + w - 12, y + 4  # the missile streak
    d.line([mx, my, ex + 16, ey - 10], fill=RED, width=3)
    d.polygon([(mx, my), (mx - 15, my + 4), (mx - 4, my + 13)], fill=INK)
    # fire engine, bottom left
    fx0, fy = x + 14, gy
    d.rectangle([fx0, fy - 15, fx0 + 46, fy - 3], fill=RED)
    d.polygon([(fx0 + 46, fy - 12), (fx0 + 60, fy - 12), (fx0 + 60, fy - 3),
               (fx0 + 46, fy - 3)], fill=DARKRED)
    d.rectangle([fx0 + 48, fy - 11, fx0 + 56, fy - 6], fill=(200, 225, 245))
    d.line([fx0 + 4, fy - 18, fx0 + 42, fy - 15], fill=GRAY, width=2)
    d.rectangle([fx0 + 4, fy - 9, fx0 + 42, fy - 6], fill=(255, 255, 255))
    for wx in (fx0 + 10, fx0 + 48):
        d.ellipse([wx - 4, fy - 5, wx + 4, fy + 2], fill=INK)
    # ambulance, bottom right
    ax0 = x + w - 92
    d.rectangle([ax0, fy - 16, ax0 + 52, fy - 3], fill=(252, 252, 250),
                outline=GRAY, width=1)
    d.rectangle([ax0 + 20, fy - 13, ax0 + 24, fy - 7], fill=RED)
    d.rectangle([ax0 + 17, fy - 11, ax0 + 27, fy - 9], fill=RED)
    for wx in (ax0 + 9, ax0 + 42):
        d.ellipse([wx - 4, fy - 5, wx + 4, fy + 2], fill=INK)
    person(d, bx + 30, gy, 24)  # shoppers clear of the entrance
    person(d, bx + 56, gy, 23)
    person(d, bx + 300, gy, 24)


# ------------------------------------------------- support-card scenes
def art_climate2(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(243, 233, 208))
    d.ellipse([x + 13, y + 5, x + 35, y + 27], fill=(250, 180, 60))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([x + 24 + 13 * math.cos(a), y + 16 + 13 * math.sin(a),
                x + 24 + 18 * math.cos(a), y + 16 + 18 * math.sin(a)],
               fill=(250, 180, 60), width=2)
    base = y + h - 5
    heights = [0.35, 0.45, 0.55, 0.7, 0.85, 1.0]
    bw2 = (w - 150) / len(heights)
    for i, hf in enumerate(heights):
        bx = x + 52 + i * bw2
        col = RED if i == len(heights) - 1 else (90, 130, 190)
        d.rectangle([bx, base - hf * (h - 12), bx + bw2 - 5, base],
                    fill=col)
    tx = x + w - 52
    d.rounded_rectangle([tx, y + 3, tx + 12, y + h - 13], radius=6,
                        outline=INK, width=2)
    d.rectangle([tx + 3, y + 6, tx + 9, y + h - 15], fill=RED)
    d.ellipse([tx - 4, y + h - 20, tx + 16, y + h - 1], fill=RED)


def art_parliament2(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    cx = x + w // 2
    base = y + h - 4
    d.rectangle([x + 58, base - 4, x + w - 58, base], fill=NAVY)
    for i in range(7):
        px = x + 78 + i * ((w - 156) // 6)
        d.rectangle([px, base - 20, px + 8, base - 4],
                    fill=(250, 248, 240))
    d.rectangle([x + 66, base - 24, x + w - 66, base - 20], fill=NAVY)
    d.pieslice([cx - 36, base - 46, cx + 36, base - 2], start=180, end=360,
               fill=NAVY)
    d.line([cx, base - 44, cx, base - 52], fill=INK, width=2)
    for j, col in enumerate(((240, 150, 60), (252, 252, 250),
                             (60, 150, 80))):
        d.rectangle([cx + 1, base - 52 + j * 3, cx + 15,
                     base - 49 + j * 3], fill=col)


def art_flood2(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 210, 224))
    d.polygon([(x, y + h * 0.6), (x + w * 0.3, y + 2), (x + w * 0.58,
              y + h * 0.6)], fill=(110, 125, 145))
    d.polygon([(x + w * 0.45, y + h * 0.6), (x + w * 0.75, y + 5),
               (x + w, y + h * 0.6)], fill=(90, 105, 128))
    for hx in (x + 34, x + 138, x + 238):
        d.rectangle([hx, y + h - 24, hx + 34, y + h - 8],
                    fill=(238, 228, 200))
        d.polygon([(hx - 4, y + h - 24), (hx + 17, y + h - 36),
                   (hx + 38, y + h - 24)], fill=(150, 60, 50))
        d.rectangle([hx + 13, y + h - 18, hx + 21, y + h - 8], fill=NAVY)
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=(70, 120, 190))
    for wy in (0.72, 0.86):
        d.line([x + 8, y + h * wy, x + w - 8, y + h * wy],
               fill=(170, 205, 235), width=2)
    for rx in range(16, int(w), 34):  # rain
        d.line([x + rx, y + 2, x + rx - 4, y + 10], fill=(150, 175, 205),
               width=1)


SUPPORT_ART = {"climate": art_climate2, "parliament": art_parliament2,
               "flood": art_flood2}


# ------------------------------------------------- grid scene bands
def _scene_bg(d, x, y, w, h, col):
    d.rectangle([x, y, x + w, y + h], fill=col)


def sc_jobless(d, x, y, w, h):
    # The jobs office, and a short queue outside it: claims are down.
    _scene_bg(d, x, y, w, h, (232, 222, 196))
    d.rectangle([x + 10, y + 3, x + 66, y + h - 3], fill=(250, 248, 240),
                outline=NAVY, width=1)
    for r in range(3):
        for i in range(3):
            d.rectangle([x + 16 + i * 16, y + 7 + r * 9, x + 26 + i * 16,
                         y + 13 + r * 9], fill=(160, 190, 220))
    d.rectangle([x + 30, y + h - 13, x + 44, y + h - 3], fill=NAVY)
    for qx in (x + 92, x + 118, x + 144):  # three people, briefcases
        person(d, qx, y + h - 3, 19)
        d.rectangle([qx + 5, y + h - 13, qx + 13, y + h - 6], fill=INK)
    d.line([x + 172, y + 7, x + 200, y + 18], fill=RED, width=3)
    d.polygon([(x + 200, y + 18), (x + 190, y + 17), (x + 195, y + 8)],
              fill=RED)


def sc_tents2(d, x, y, w, h):
    _scene_bg(d, x, y, w, h, (205, 218, 235))
    for rx in range(10, int(w), 26):
        d.line([x + rx, y + 1, x + rx - 3, y + 8], fill=(150, 175, 205),
               width=1)
    for tx, tw2, col in ((x + 14, 66, (200, 120, 50)),
                         (x + 90, 66, (170, 95, 40)),
                         (x + 166, 56, (200, 120, 50))):
        d.polygon([(tx, y + h - 9), (tx + tw2 / 2, y + 5),
                   (tx + tw2, y + h - 9)], fill=col)
        d.line([tx + tw2 / 2, y + 5, tx + tw2 / 2, y + h - 9],
               fill=(120, 75, 40), width=1)
        d.polygon([(tx + tw2 / 2 - 7, y + h - 9), (tx + tw2 / 2, y + 16),
                   (tx + tw2 / 2 + 7, y + h - 9)], fill=(90, 60, 35))
        d.line([tx + 2, y + h - 12, tx + tw2 / 2 - 2, y + 8],
               fill=(120, 75, 40), width=1)
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(70, 120, 190))
    d.line([x + 6, y + h - 5, x + w - 6, y + h - 5], fill=(170, 205, 235),
           width=2)


def sc_train2(d, x, y, w, h):
    _scene_bg(d, x, y, w, h, (226, 216, 190))
    by = y + h - 7
    d.rounded_rectangle([x + 10, by - 19, x + 128, by - 2], radius=3,
                        fill=(62, 125, 58))
    d.rounded_rectangle([x + 132, by - 19, x + 196, by - 2], radius=3,
                        fill=(70, 135, 66))
    d.polygon([(x + 196, by - 19), (x + 214, by - 10), (x + 196, by - 2)],
              fill=(46, 96, 44))
    for bx0 in (x + 10, x + 132):
        for i in range(5):
            wx = bx0 + 8 + i * 21
            d.rectangle([wx, by - 15, wx + 12, by - 8],
                        fill=(250, 248, 240))
    d.rectangle([x + 200, by - 15, x + 210, by - 8], fill=(250, 248, 240))
    for wx in (x + 24, x + 62, x + 100, x + 146, x + 180, x + 202):
        d.ellipse([wx - 4, by - 4, wx + 4, by + 2], fill=INK)
    d.ellipse([x + 16, by - 30, x + 34, by - 21], fill=(200, 200, 200))
    d.line([x + 4, by + 2, x + w - 8, by + 2], fill=GRAY, width=2)
    d.line([x + 20, by - 19, x + 20, by - 27], fill=INK, width=1)
    d.rectangle([x + 20, by - 27, x + 30, by - 24], fill=RED)
    d.rectangle([x + 20, by - 22, x + 30, by - 20], fill=(70, 110, 190))


def sc_space2(d, x, y, w, h):
    _scene_bg(d, x, y, w, h, (26, 30, 50))
    for sx, sy in ((14, 5), (44, 12), (78, 4), (112, 10), (150, 5),
                   (186, 12), (210, 4), (30, 18), (96, 17), (168, 19),
                   (58, 8), (130, 15)):
        d.rectangle([x + sx, y + sy, x + sx + 1, y + sy + 1],
                    fill=(255, 255, 255))
    d.ellipse([x + w - 62, y + h - 24, x + w - 2, y + h + 10],
              fill=(70, 130, 200))
    d.ellipse([x + w - 48, y + h - 19, x + w - 24, y + h - 5],
              fill=(90, 170, 90))
    px, py = x + 58, y + 13
    d.rectangle([px, py, px + 22, py + 10], fill=(240, 240, 240))
    for gx in (px - 20, px + 26):
        d.rectangle([gx, py + 1, gx + 16, py + 9], fill=(120, 160, 220))
        d.line([gx + 5, py + 1, gx + 5, py + 9], fill=(70, 100, 160),
               width=1)
        d.line([gx + 11, py + 1, gx + 11, py + 9], fill=(70, 100, 160),
               width=1)
    d.ellipse([px + 16, py + 2, px + 21, py + 7], fill=(250, 170, 40))
    for t in range(6):  # dashed flight path toward Earth
        d.line([px + 30 + t * 13, py + 9 + t * 2.4, px + 36 + t * 13,
                py + 10 + t * 2.4], fill=(200, 200, 210), width=1)


def sc_sensex(d, x, y, w, h):
    _scene_bg(d, x, y, w, h, (240, 232, 210))
    d.polygon([(x + 12, y + 10), (x + 52, y + 2), (x + 92, y + 10)],
              fill=NAVY)
    for i in range(4):
        px = x + 18 + i * 19
        d.rectangle([px, y + 12, px + 8, y + h - 8], fill=(250, 248, 240),
                    outline=GRAY, width=1)
    d.rectangle([x + 10, y + h - 7, x + 94, y + h - 3], fill=NAVY)
    d.rectangle([x + 116, y + 4, x + w - 8, y + h - 5], fill=(28, 38, 58))
    pts = [(x + 124, y + 10), (x + 152, y + 14), (x + 172, y + 12),
           (x + 196, y + 22), (x + w - 16, y + h - 11)]
    d.line(pts, fill=(255, 90, 80), width=2, joint="curve")
    ex, ey = pts[-1]
    d.polygon([(ex, ey), (ex - 9, ey - 2), (ex - 3, ey - 9)],
              fill=(255, 90, 80))


def sc_pill2(d, x, y, w, h):
    _scene_bg(d, x, y, w, h, (240, 232, 210))
    d.rounded_rectangle([x + 14, y + 9, x + 108, y + 25], radius=8,
                        outline=RED, width=2)
    d.rectangle([x + 61, y + 10, x + 107, y + 24], fill=RED)
    d.rounded_rectangle([x + 88, y + 28, x + 124, y + 35], radius=3,
                        outline=NAVY, width=2)
    d.rectangle([x + 106, y + 29, x + 123, y + 34], fill=NAVY)
    bx = x + 146  # the syringe
    d.rectangle([bx, y + 12, bx + 44, y + 21], outline=INK, width=2)
    d.rectangle([bx + 6, y + 14, bx + 30, y + 19], fill=(170, 200, 230))
    d.line([bx + 44, y + 16, bx + 66, y + 16], fill=INK, width=2)
    d.rectangle([bx - 6, y + 10, bx - 2, y + 23], fill=INK)
    d.line([bx - 14, y + 16, bx - 2, y + 16], fill=INK, width=2)
    d.rectangle([bx + 34, y + 8, bx + 38, y + 25], outline=INK, width=1)


def sc_boxing(d, x, y, w, h):
    _scene_bg(d, x, y, w, h, SKY)
    rx0, rx1 = x + 26, x + w - 26
    for j, col in enumerate((RED, (250, 248, 240), NAVY)):
        d.line([rx0, y + 10 + j * 6, rx1, y + 10 + j * 6], fill=col,
               width=2)
    for px in (rx0, rx1):
        d.line([px, y + 6, px, y + h - 8], fill=INK, width=2)
    d.rectangle([rx0 - 4, y + h - 8, rx1 + 4, y + h - 3], fill=NAVY)
    for cx, flip in ((x + 92, 1), (x + 138, -1)):  # two boxers
        person(d, cx, y + h - 8, 24)
        d.ellipse([cx + flip * 6 - 4, y + h - 26, cx + flip * 6 + 4,
                   y + h - 18], fill=RED)
        d.ellipse([cx - flip * 2 - 4, y + h - 21, cx - flip * 2 + 4,
                   y + h - 13], fill=RED)


def sc_fish(d, x, y, w, h):
    _scene_bg(d, x, y, w, h, (190, 215, 235))
    d.polygon([(x + 12, y + h - 14), (x + 88, y + h - 14), (x + 76,
               y + h - 5), (x + 24, y + h - 5)], fill=(150, 90, 50))
    d.rectangle([x + 38, y + h - 24, x + 62, y + h - 14],
                fill=(250, 248, 240), outline=NAVY, width=1)
    d.line([x + 70, y + h - 14, x + 70, y + 4], fill=INK, width=2)
    d.polygon([(x + 70, y + 4), (x + 80, y + 7), (x + 70, y + 10)],
              fill=RED)
    for nx in (x + 84, x + 100, x + 116):  # net lines toward the fish
        d.line([nx, y + h - 12, nx + 22, y + 12], fill=(200, 205, 210),
               width=1)
    fx0 = x + 148  # the albacore
    d.ellipse([fx0, y + 10, fx0 + 62, y + 27], fill=(90, 130, 180))
    d.polygon([(fx0 + 58, y + 12), (fx0 + 74, y + 6), (fx0 + 74, y + 31),
               (fx0 + 58, y + 25)], fill=(70, 105, 155))
    d.polygon([(fx0 + 26, y + 10), (fx0 + 34, y + 3), (fx0 + 38, y + 10)],
              fill=(70, 105, 155))
    d.ellipse([fx0 + 8, y + 15, fx0 + 12, y + 19], fill=(255, 255, 255))
    d.line([x + 4, y + h - 3, x + w - 4, y + h - 3], fill=(70, 120, 190),
           width=3)


GRID_SCENE = {"bars": sc_jobless, "tents": sc_tents2, "train": sc_train2,
              "space": sc_space2, "chartline": sc_sensex, "pill": sc_pill2,
              "boxing": sc_boxing, "fish": sc_fish}


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    stories = len(C.CARDS) + len(C.ALSO)
    regions = {}
    for c in C.CARDS:
        regions[c["region"]] = regions.get(c["region"], 0) + 1
    for r, _f, _c, _b, _s in C.ALSO:
        regions[r] = regions.get(r, 0) + 1
    fields = {c["field"] for c in C.CARDS} | {f for _r, f, _c, _b, _s
                                              in C.ALSO}
    sources = [s.strip() for s in
               C.SOURCE_LIST.replace("Sources:", "").split("\u2014")[0]
               .split("\u00b7") if s.strip()]

    # masthead: title left, computed counts right (winner pattern); the
    # cutoff label is the fixed hour of the last event on the page.
    d.text((M, 6), "THE WORLD IN ONE DAY", font=F(SERIF_B, 23), fill=INK)
    counts = (f"{stories} STORIES \u00b7 {len(regions)} REGIONS \u00b7 "
              f"{len(fields)} FIELDS \u00b7 {len(sources)} SOURCES \u00b7 "
              f"AS REPORTED BY {CUTOFF} UTC \u00b7 ALL TIMES UTC")
    cf = F(SANS_B, 10.5)
    d.text((W - M - tw(d, counts, cf), 13), counts, font=cf, fill=RED)
    d.line([M, 33, W - M, 33], fill=INK, width=3)
    d.line([M, 37, W - M, 37], fill=INK, width=1)

    # giant date
    date_txt = f"{C.DAY_NAME} {C.DAY_DATE}"
    f = fit(d, date_txt, SERIF_B, 54, W - 2 * M)
    d.text((W / 2, 41), date_txt, font=f, fill=INK, anchor="ma")

    # deck line
    f = fit(d, C.DECK, SERIF_B, 14, W - 2 * M)
    d.text((W / 2, 99), C.DECK, font=f, fill=DARKRED, anchor="ma")

    # six-number strip, each number superscripted with its card number
    y0, y1 = 116, 168
    bw = (W - 2 * M - 5 * 6) / 6
    for i, (num, label, card_no) in enumerate(C.STRIP):
        x = M + i * (bw + 6)
        d.rectangle([x, y0, x + bw, y1], outline=INK, width=1)
        fn = fit(d, num, SERIF_B, 25, bw - 26)
        d.text((x + 8, y0 + 4), num, font=fn, fill=RED)
        d.text((x + 10 + tw(d, num, fn), y0 + 3), str(card_no),
               font=F(SANS_B, 11), fill=NAVY)
        block(d, x + 8, y0 + 33, label, F(SANS_B, 9), bw - 14, 9.5,
              fill=INK, max_lines=2)

    # the day in UTC: one line, six verified slots, ascending
    y0, y1 = 174, 192
    d.rectangle([M, y0, W - M, y1], fill=LIGHT)
    d.text((M + 8, y0 + 4), "THE DAY IN UTC", font=F(SANS_B, 9.5), fill=RED)
    x = M + 118
    slot_b = F(SANS_B, 10)
    slot_f = F(SANS, 9.5)
    for hh, txt in C.UTC_SLOTS:
        d.text((x, y0 + 4), hh, font=slot_b, fill=NAVY)
        x += tw(d, hh, slot_b) + 4
        d.text((x, y0 + 4), txt, font=slot_f, fill=INK)
        x += tw(d, txt, slot_f) + 16

    # HERO: card 1 alone, scene left, text right
    c = C.CARDS[0]
    y0, hh = 198, 174
    d.rectangle([M, y0, W - M, y0 + hh], fill=CARD_BG, outline=INK, width=1)
    d.rectangle([M, y0, M + 6, y0 + hh], fill=RED)
    art_hero_mall(d, M + 12, y0 + 5, 498, hh - 10)
    tx = M + 524
    tw_ = W - M - 10 - tx
    kick = f"{c['n']} \u00b7 {c['kicker']} \u2014 {c['field'].upper()}"
    d.text((tx, y0 + 8), kick, font=F(SANS_B, 11), fill=RED)
    d.text((W - M - 10, y0 + 9), c["source"], font=F(SANS, 9), fill=GRAY,
           anchor="ra")
    block(d, tx, y0 + 24, c["headline"],
          fit(d, c["headline"], SERIF_B, 29, tw_), tw_, 30, max_lines=2)
    d.rectangle([tx, y0 + 90, tx + tw_, y0 + 113], fill=NAVY)
    fb = fit(d, c["banner"], SANS_B, 16, tw_ - 16)
    d.text((tx + 8, y0 + 94), c["banner"], font=fb, fill=(255, 255, 255))
    block(d, tx, y0 + 119, c["body"], F(SANS, 11), tw_, 13.5, max_lines=3)
    d.text((tx, y0 + 161), "WHY IT MATTERS: " + c["why"],
           font=F(SANS_B, 9.5), fill=DARKRED)

    # SUPPORT cards: cards 2-4, scene on top, banner chip on the scene
    y0, sh = 378, 132
    sw = (W - 2 * M - 12) / 3
    for i, c in enumerate(C.CARDS[1:4]):
        x = M + i * (sw + 6)
        d.rectangle([x, y0, x + sw, y0 + sh], fill=CARD_BG, outline=INK,
                    width=1)
        SUPPORT_ART[c["art"]](d, x + 5, y0 + 4, sw - 10, 46)
        chip_f2 = F(SANS_B, 10)
        bw2 = tw(d, c["banner"], chip_f2) + 10
        d.rectangle([x + sw - 6 - bw2, y0 + 6, x + sw - 6, y0 + 21],
                    fill=RED)
        d.text((x + sw - 6 - bw2 / 2, y0 + 13.5), c["banner"],
               font=chip_f2, fill=(255, 255, 255), anchor="mm")
        cred_f = F(SANS, 7.5)
        swd = tw(d, c["source"], cred_f) + 6
        d.rectangle([x + 5, y0 + 38, x + 5 + swd, y0 + 50], fill=NAVY)
        d.text((x + 8, y0 + 40), c["source"], font=cred_f,
               fill=(255, 255, 255))
        kick = f"{c['n']} \u00b7 {c['kicker']} \u2014 {c['field'].upper()}"
        d.text((x + 7, y0 + 56), kick, font=F(SANS_B, 9.5), fill=RED)
        block(d, x + 7, y0 + 67, c["headline"],
              fit(d, c["headline"], SERIF_B, 19, sw - 14), sw - 14, 19.5,
              max_lines=2)
        block(d, x + 7, y0 + 107, c["body"], F(SANS, 9.5), sw - 14, 10.5,
              max_lines=2)

    # grid cards: 4 across, 2 rows, scene-led, eight regions
    y0 = 516
    gw = (W - 2 * M - 3 * 6) / 4
    gh = 108
    for i, c in enumerate(C.CARDS[4:12]):
        row, col = divmod(i, 4)
        x = M + col * (gw + 6)
        y = y0 + row * (gh + 6)
        d.rectangle([x, y, x + gw, y + gh], fill=CARD_BG, outline=INK,
                    width=1)
        GRID_SCENE[c["art"]](d, x + 4, y + 3, gw - 8, 38)
        chip_f2 = F(SANS_B, 10)
        bw2 = tw(d, c["banner"], chip_f2) + 10
        d.rectangle([x + gw - 6 - bw2, y + 5, x + gw - 6, y + 20], fill=RED)
        d.text((x + gw - 6 - bw2 / 2, y + 12.5), c["banner"], font=chip_f2,
               fill=(255, 255, 255), anchor="mm")
        cred_f = F(SANS, 7.5)
        swd = tw(d, c["source"], cred_f) + 6
        d.rectangle([x + 4, y + 29, x + 4 + swd, y + 41], fill=NAVY)
        d.text((x + 7, y + 31), c["source"], font=cred_f,
               fill=(255, 255, 255))
        kick = f"{c['n']} \u00b7 {c['kicker']} \u2014 {c['field'].upper()}"
        d.text((x + 6, y + 47), kick, font=F(SANS_B, 9), fill=RED)
        block(d, x + 6, y + 57, c["headline"],
              fit(d, c["headline"], SERIF_B, 16, gw - 12), gw - 12, 16.5,
              max_lines=2)
        block(d, x + 6, y + 88, c["body"], F(SANS, 9.2), gw - 12, 9.6,
              max_lines=2)

    # not-yet strip
    y0 = 744
    d.rectangle([M, y0, W - M, y0 + 15], fill=NAVY)
    f = fit(d, C.NOT_YET_LINE, SANS_B, 9.5, W - 2 * M - 16)
    d.text((W / 2, y0 + 7.5), C.NOT_YET_LINE, font=f, fill=(255, 255, 255),
           anchor="mm")

    # bottom: ALSO table (2 columns) + map panel
    y0 = 765
    d.text((M, y0), "ALSO TODAY", font=F(SERIF_B, 13), fill=INK)
    note = "every line Thursday 3 Dec unless a day is named in it"
    d.text((672 - tw(d, note, F(SANS, 8.5)), y0 + 3), note,
           font=F(SANS, 8.5), fill=GRAY)
    d.line([M, y0 + 16, 672, y0 + 16], fill=INK, width=2)
    tag_f = F(SANS_B, 9.5)
    src_f = F(SANS, 7.5)
    colw2 = (672 - M - 10) / 2
    half = (len(C.ALSO) + 1) // 2
    for ci, rows in enumerate((C.ALSO[:half], C.ALSO[half:])):
        x = M + ci * (colw2 + 10)
        yy = y0 + 21
        for _r, _f2, city, brief, src in rows:
            d.text((x, yy), city, font=tag_f, fill=RED)
            sw2 = tw(d, src, src_f)
            bf = fit(d, brief, SANS, 9.5, colw2 - 82 - sw2 - 8)
            d.text((x + 82, yy), brief, font=bf, fill=INK)
            d.text((x + colw2 - sw2, yy), src, font=src_f, fill=GRAY)
            yy += 9.8

    # map panel
    bx = 684
    d.text((bx, y0), "WHERE IT HAPPENED \u2014 12 CARD STORIES, NUMBERED",
           font=F(SANS_B, 9.5), fill=INK)
    my0, my1 = y0 + 16, y0 + 146
    d.rectangle([bx, my0, W - M, my1], fill=(206, 216, 188))
    blobs = [  # schematic continents: (cx, cy, rx, ry) in percent of panel
        (16, 34, 13, 30), (27, 78, 5, 20), (47, 26, 7, 22), (52, 62, 6, 26),
        (68, 36, 16, 30), (86, 80, 6, 18),
    ]
    for cx, cy, rx, ry in blobs:
        px = bx + cx / 100 * (W - M - bx)
        py = my0 + cy / 100 * (my1 - my0)
        d.ellipse([px - rx / 100 * (W - M - bx) / 2,
                   py - ry / 100 * (my1 - my0) / 2,
                   px + rx / 100 * (W - M - bx) / 2,
                   py + ry / 100 * (my1 - my0) / 2], fill=(168, 186, 148))
    for c in C.CARDS:
        if c["pin"] is None:
            continue
        px = bx + c["pin"][0] / 100 * (W - M - bx)
        py = my0 + c["pin"][1] / 100 * (my1 - my0)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255))
        d.text((px, py), str(c["n"]), font=F(SANS_B, 9), fill=(255, 255, 255),
               anchor="mm")
    block(d, bx, my1 + 5, C.PIN_NOTE, F(SANS, 8.5), W - M - bx, 9.8,
          fill=GRAY, max_lines=2)

    # DATE CHECK strip: title flows into the fragment lines
    y0 = 941
    d.rectangle([M, y0, W - M, y0 + 42], outline=RED, width=2)
    title = "DATE CHECK \u2014 LEFT OUT, NOT 3 DECEMBER: "
    tf = F(SANS_B, 9.5)
    d.text((M + 8, y0 + 4), title, font=tf, fill=RED)
    frag = " \u00b7 ".join(C.DATE_CHECK)
    fx = M + 8 + tw(d, title, tf)
    ff = F(SANS, 9)
    first_w = W - M - 8 - fx
    head = wrap(d, frag, ff, first_w)
    if head:
        d.text((fx, y0 + 4), head[0], font=ff, fill=INK)
        rest = frag[len(head[0]):].lstrip(" \u00b7")
        yy = y0 + 4 + 9.8
        for ln in wrap(d, rest, ff, W - 2 * M - 16)[:3]:
            d.text((M + 8, yy), ln, font=ff, fill=INK)
            yy += 9.8

    # footer
    y = 987
    f = fit(d, C.HOW_SURE, SANS_B, 9.5, W - 2 * M)
    d.text((W / 2, y), C.HOW_SURE, font=f, fill=INK, anchor="ma")
    y += 10.5
    f = fit(d, C.DATE_RULE, SERIF_I, 9.5, W - 2 * M)
    d.text((W / 2, y), C.DATE_RULE, font=f, fill=INK, anchor="ma")
    y += 10.5
    block(d, M, y, C.SOURCE_LIST, F(SANS, 7.4), W - 2 * M, 8.2, fill=GRAY,
          max_lines=2)

    out = HERE / "entry.png"
    img.save(out)
    print(f"wrote {out} stories={stories} regions={len(regions)} "
          f"fields={len(fields)} sources={len(sources)}")


if __name__ == "__main__":
    main()
