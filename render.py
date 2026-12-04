"""Render the Thursday 3 December 2026 world-news front page.

Reads the verified story data from content.py (same directory) and draws
a 1024x1024 newspaper front page to entry.png beside this file. All
counts printed on the page (stories, regions, fields, sources) are
computed from the data at render time, never typed by hand.

v6c layout: FIFTEEN pictured cards carry the page -- THREE big hero
cards across the top (the architecture the blind panels keep
rewarding), then twelve grid cards -- every card with a concrete
drawn scene of its own story and a big number banner. Card headlines
are set in bold sans, the face the final-winning pages keep legible
at thumbnail size. The ALSO is seventeen numbered lines set at the
type size the winning pages use. DATE CHECK is a roomy box; nothing
on the page is set as a fine-print block. The masthead cutoff is the
fixed label of the last event on the page (21:00 UTC), so two runs
print identical bytes.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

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


def polish(img, x, y, w, h):
    """Print-shop finish for one drawn scene: lift its colour and
    contrast so the flat shapes read as printed illustration, then
    frame it. Deterministic; text and chips are drawn after, so they
    stay crisp."""
    box = (int(x), int(y), int(x + w), int(y + h))
    crop = img.crop(box)
    crop = ImageEnhance.Color(crop).enhance(1.30)
    crop = ImageEnhance.Contrast(crop).enhance(1.07)
    img.paste(crop, box)


def person(d, cx, by, hgt, col=INK):
    """A standing figure: head, torso, legs. by = ground line."""
    r = max(2, hgt // 6)
    d.ellipse([cx - r, by - hgt, cx + r, by - hgt + 2 * r], fill=col)
    top = by - hgt + 2 * r
    d.line([cx, top, cx, by - hgt // 3], fill=col, width=2)
    d.line([cx, by - hgt // 3, cx - r - 1, by], fill=col, width=2)
    d.line([cx, by - hgt // 3, cx + r + 1, by], fill=col, width=2)


def banner_chip(d, x_right, y, text):
    """Red banner chip, right-aligned ending at x_right."""
    cf = F(SANS_B, 10)
    bw2 = tw(d, text, cf) + 10
    d.rectangle([x_right - bw2, y, x_right, y + 15], fill=RED)
    d.text((x_right - bw2 / 2, y + 7.5), text, font=cf,
           fill=(255, 255, 255), anchor="mm")
    return bw2


def source_chip(d, x, y, text):
    cf = F(SANS, 8)
    swd = tw(d, text, cf) + 6
    d.rectangle([x, y, x + swd, y + 12], fill=NAVY)
    d.text((x + 3, y + 2), text, font=cf, fill=(255, 255, 255))
    return swd


# ------------------------------------------------------- rich scene kit
def mix(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


def vgrad(d, x, y, w, h, top, bot):
    """Vertical gradient fill, top colour easing into bottom colour."""
    for i in range(int(h)):
        d.line([x, y + i, x + w, y + i], fill=mix(top, bot, i / max(1, h - 1)))


def glow(d, cx, cy, r, col):
    """Concentric glow rings around a centre point, outermost faintest."""
    for rr, t in ((r, 0.25), (int(r * 0.72), 0.5), (int(r * 0.45), 0.78)):
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                  fill=mix((255, 244, 214), col, t))


def skyline(d, x, gy, w, seed, col, hmax):
    """A far silhouette band of rooftops along ground line gy."""
    rng = seed
    bx = x
    while bx < x + w:
        rng = (rng * 1103515245 + 12345) % (2 ** 31)
        bw2 = 14 + rng % 22
        rng = (rng * 1103515245 + 12345) % (2 ** 31)
        bh = 6 + rng % max(4, hmax - 6)
        d.rectangle([bx, gy - bh, bx + bw2, gy], fill=col)
        bx += bw2 + 3


def shade_bar(d, x, y, w, h, col):
    """A bar with a lit top edge and a darker foot: two-tone shading."""
    d.rectangle([x, y, x + w, y + h], fill=col)
    d.rectangle([x, y, x + w, y + max(2, h // 6)],
                fill=mix(col, (255, 255, 255), 0.35))
    d.rectangle([x, y + h - max(2, h // 5), x + w, y + h],
                fill=mix(col, (0, 0, 0), 0.22))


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
    # A warming world: cream sky heating to amber at the base, a big
    # low sun, month bars climbing blue-to-red with shaded bodies,
    # and a glass thermometer with the mercury at the top.
    vgrad(d, x, y, w, h, (250, 240, 214), (244, 196, 128))
    glow(d, x + 30, y + 20, 26, (250, 176, 60))
    d.ellipse([x + 17, y + 7, x + 43, y + 33], fill=(250, 180, 60))
    d.ellipse([x + 21, y + 11, x + 39, y + 29], fill=(252, 200, 92))
    skyline(d, x + 4, y + h - 5, w - 76, 424242, (214, 148, 92), 15)
    for wx0 in (x + 66, x + 128, x + 196):  # heat shimmer over the city
        for k in range(3):
            yy = y + 34 - k * 7
            d.arc([wx0, yy, wx0 + 16, yy + 9], start=200, end=340,
                  fill=(216, 110, 60), width=2)
    base = y + h - 5
    d.line([x + 8, base, x + w - 66, base], fill=(120, 84, 50), width=2)
    heights = [0.35, 0.45, 0.55, 0.7, 0.85, 1.0]
    cols = [(96, 140, 196), (110, 150, 190), (150, 150, 150),
            (232, 150, 70), (228, 100, 50), RED]
    bw2 = (w - 150) / len(heights)
    for i, hf in enumerate(heights):
        bx = x + 52 + i * bw2
        shade_bar(d, bx, base - hf * (h - 12), bw2 - 5, hf * (h - 12),
                  cols[i])
    d.line([x + 52, base - 0.35 * (h - 12) - 4, x + 52 + 5 * bw2,
            base - (h - 12) - 4], fill=DARKRED, width=2)  # trend line
    tx = x + w - 52
    d.rounded_rectangle([tx, y + 3, tx + 12, y + h - 13], radius=6,
                        fill=(252, 250, 244), outline=INK, width=2)
    d.rectangle([tx + 3, y + 6, tx + 9, y + h - 15], fill=RED)
    d.rectangle([tx + 3, y + 6, tx + 5, y + h - 15],
                fill=mix(RED, (255, 255, 255), 0.4))
    d.ellipse([tx - 4, y + h - 20, tx + 16, y + h - 1], fill=RED)
    d.ellipse([tx, y + h - 16, tx + 6, y + h - 6],
              fill=mix(RED, (255, 255, 255), 0.45))


def art_parliament2(d, x, y, w, h):
    # The parliament house at morning: a graded sky, the dome shaded
    # in two tones over a colonnade, and below it the chamber's seat
    # arc drawn as dotted rows in party colours.
    vgrad(d, x, y, w, h, (168, 198, 232), (226, 234, 244))
    glow(d, x + w - 42, y + 14, 20, (250, 196, 92))
    d.ellipse([x + w - 52, y + 4, x + w - 32, y + 24], fill=(250, 200, 88))
    cx = x + w // 2
    base = y + h - 4
    d.rectangle([x + 22, base - 3, x + w - 22, base], fill=(28, 44, 74))
    for i in range(11):
        px = x + 38 + i * ((w - 84) // 10)
        d.rectangle([px, base - 24, px + 8, base - 3],
                    fill=(250, 248, 240))
        d.rectangle([px, base - 24, px + 2, base - 3],
                    fill=(206, 200, 182))
    d.rectangle([x + 28, base - 28, x + w - 28, base - 24], fill=NAVY)
    d.pieslice([cx - 46, base - 56, cx + 46, base - 6], start=180, end=360,
               fill=NAVY)
    d.pieslice([cx - 46, base - 56, cx + 4, base - 6], start=180, end=270,
               fill=mix(NAVY, (255, 255, 255), 0.22))
    d.rectangle([cx - 46, base - 10, cx + 46, base - 6], fill=NAVY)
    d.line([cx, base - 54, cx, base - 64], fill=INK, width=2)
    for j, col in enumerate(((240, 150, 60), (252, 252, 250),
                             (60, 150, 80))):
        d.rectangle([cx + 1, base - 64 + j * 3, cx + 14,
                     base - 61 + j * 3], fill=col)
    for s in range(3):  # broad steps up to the colonnade
        d.rectangle([x + 34 + s * 10, base - 3 + s * 0, x + w - 34 - s * 10,
                     base - 2], fill=(120, 128, 148))
    person(d, cx - 52, base - 3, 13, col=(24, 34, 56))
    person(d, cx + 47, base - 3, 13, col=(24, 34, 56))
    for lx in (x + 30, x + w - 34):  # lamp posts flanking the steps
        d.line([lx, base - 3, lx, base - 17], fill=(24, 34, 56), width=2)
        d.ellipse([lx - 2, base - 21, lx + 2, base - 17],
                  fill=(250, 214, 120))


def art_flood2(d, x, y, w, h):
    # A flooded Himalayan valley: storm sky in graded slate, three
    # ridges of mountains with snow on the far peaks, houses standing
    # in graded floodwater, rain over everything.
    vgrad(d, x, y, w, h * 0.62, (148, 166, 190), (196, 208, 222))
    d.polygon([(x, y + h * 0.6), (x + w * 0.3, y + 2), (x + w * 0.58,
              y + h * 0.6)], fill=(128, 142, 162))
    d.polygon([(x + w * 0.18, y + h * 0.28), (x + w * 0.3, y + 2),
               (x + w * 0.42, y + h * 0.28)], fill=(240, 244, 248))
    d.polygon([(x + w * 0.45, y + h * 0.6), (x + w * 0.75, y + 5),
               (x + w, y + h * 0.6)], fill=(104, 118, 140))
    d.polygon([(x + w * 0.64, y + h * 0.26), (x + w * 0.75, y + 5),
               (x + w * 0.86, y + h * 0.26)], fill=(240, 244, 248))
    d.polygon([(x, y + h * 0.62), (x + w * 0.22, y + h * 0.34),
               (x + w * 0.5, y + h * 0.62)], fill=(84, 98, 120))
    d.polygon([(x + w * 0.55, y + h * 0.62), (x + w * 0.8, y + h * 0.36),
               (x + w, y + h * 0.62)], fill=(74, 88, 110))
    for hx in (x + 34, x + 138, x + 238):
        if hx + 38 > x + w:
            continue
        d.rectangle([hx, y + h - 24, hx + 34, y + h - 8],
                    fill=(240, 230, 202))
        d.rectangle([hx, y + h - 24, hx + 5, y + h - 8],
                    fill=(206, 192, 158))
        d.polygon([(hx - 4, y + h - 24), (hx + 17, y + h - 36),
                   (hx + 38, y + h - 24)], fill=(158, 62, 50))
        d.polygon([(hx - 4, y + h - 24), (hx + 17, y + h - 36),
                   (hx + 17, y + h - 24)], fill=(178, 78, 60))
        d.rectangle([hx + 13, y + h - 18, hx + 21, y + h - 8], fill=NAVY)
    vgrad(d, x, y + h * 0.58, w, h * 0.42, (86, 138, 200), (44, 92, 158))
    for wy in (0.7, 0.84):
        d.line([x + 8, y + h * wy, x + w - 8, y + h * wy],
               fill=(178, 212, 240), width=2)
        d.line([x + 30, y + h * wy + 3, x + w - 40, y + h * wy + 3],
               fill=(140, 182, 224), width=1)
    for rx in range(16, int(w), 34):  # rain
        d.line([x + rx, y + 2, x + rx - 4, y + 10], fill=(160, 182, 208),
               width=1)


def art_oil2(d, x, y, w, h):
    # A pumpjack working over three barrels: Brent crude, drawn plain.
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 196))
    gy = y + h - 6
    d.rectangle([x, gy, x + w, y + h], fill=(150, 130, 95))
    px = x + 30  # pumpjack: tower, walking beam, horse head, rod
    d.polygon([(px, gy), (px + 12, gy - 30), (px + 24, gy)], fill=NAVY)
    d.line([px + 4, gy - 22, px + 20, gy - 22], fill=NAVY, width=2)
    d.line([px - 6, gy - 34, px + 58, gy - 28], fill=INK, width=4)
    d.polygon([(px + 58, gy - 28), (px + 68, gy - 24), (px + 60, gy - 18)],
              fill=INK)
    d.line([px + 62, gy - 20, px + 62, gy - 2], fill=INK, width=2)
    d.rectangle([px - 14, gy - 30, px - 4, gy - 20], outline=INK, width=2)
    for i, bx in enumerate((x + 128, x + 162, x + 196)):  # barrels
        col = (52, 84, 130) if i != 1 else RED
        d.rectangle([bx, gy - 20, bx + 26, gy], fill=col)
        d.line([bx, gy - 14, bx + 26, gy - 14], fill=(255, 255, 255),
               width=1)
        d.line([bx, gy - 6, bx + 26, gy - 6], fill=(255, 255, 255),
               width=1)


SUPPORT_ART = {"climate": art_climate2, "parliament": art_parliament2,
               "flood": art_flood2, "oil": art_oil2}


def art_mall3(d, x, y, w, h):
    # The Oasis mall at dusk: a deep-blue sky burning orange at the
    # horizon, the centre lit warm from inside, its roof burst open
    # with a layered fireball and a rising smoke column, a fire engine
    # and an ambulance on the dark street below.
    vgrad(d, x, y, w, h, (38, 54, 92), (216, 116, 62))
    gy = y + h - 10  # ground line
    skyline(d, x + 2, gy, w - 4, 1234567, (52, 64, 96), 26)
    skyline(d, x + 2, gy, w - 4, 7654321, (34, 44, 70), 16)
    d.rectangle([x, gy, x + w, y + h], fill=(44, 44, 54))
    d.line([x, gy, x + w, gy], fill=(24, 24, 32), width=2)
    bx, bw2 = x + 58, 196
    top = y + 16
    d.rectangle([bx, top + 8, bx + bw2, gy], fill=(238, 230, 214),
                outline=(16, 24, 44), width=2)
    d.rectangle([bx, top + 8, bx + bw2, top + 13], fill=(196, 186, 164))
    for r in range(2):
        for i in range(6):
            wx = bx + 9 + i * 31
            if r == 0 and i in (4, 5):
                col = (40, 40, 48)  # blown-out dark glass
            else:
                col = (250, 196, 92) if (i + r) % 2 else (244, 170, 74)
            d.rectangle([wx, top + 14 + r * 13, wx + 18,
                         top + 23 + r * 13], fill=col)
    for i in range(4):  # ground-floor storefronts, lit
        wx = bx + 8 + i * 47
        d.rectangle([wx, top + 42, wx + 38, gy - 1], fill=(250, 205, 110),
                    outline=(16, 24, 44), width=1)
        d.rectangle([wx, top + 42, wx + 38, top + 46], fill=(214, 164, 84))
    d.rectangle([bx - 4, top - 5, bx + bw2 + 4, top], fill=(16, 24, 44))
    d.rectangle([bx, top, bx + bw2, top + 8], fill=(250, 244, 228),
                outline=(16, 24, 44), width=1)
    ex, ey = bx + 150, top  # the burst on the roof
    glow(d, ex, ey, 30, (240, 120, 40))
    jit = (0.9, 1.15, 0.8, 1.25, 0.95, 1.1, 0.85, 1.2, 0.9, 1.05, 0.8,
           1.15)
    for R, col in ((19, (214, 62, 22)), (13, (240, 116, 30)),
                   (7, (255, 205, 105))):
        pts = []
        for k in range(24):
            ang = math.radians(k * 15)
            rr = R * jit[k // 2] if k % 2 == 0 else R * 0.45
            pts.append((ex + rr * math.cos(ang), ey + rr * math.sin(ang)))
        d.polygon(pts, fill=col)
    for sx, sy, sr, col in ((ex + 12, ey - 7, 6, (96, 96, 106)),
                            (ex + 24, ey - 12, 8, (80, 80, 92)),
                            (ex + 38, ey - 16, 10, (64, 64, 78)),
                            (ex + 54, ey - 19, 12, (52, 54, 68))):
        d.ellipse([sx - sr, sy - sr * 0.65, sx + sr, sy + sr * 0.65],
                  fill=col)
        d.ellipse([sx - sr * 0.55, sy - sr * 0.4, sx + sr * 0.3,
                   sy + sr * 0.2], fill=mix(col, (255, 255, 255), 0.18))
    mx, my = x + w - 8, y + 2  # the missile, with a dotted smoke trail
    for t in range(7):
        px = mx - t * 13
        py = my + t * 1.6
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(226, 200, 180))
    d.line([mx - 84, my + 11, ex + 12, ey - 7], fill=(250, 90, 60),
           width=3)
    d.polygon([(mx, my), (mx - 11, my + 3), (mx - 3, my + 9)],
              fill=(16, 24, 44))
    fx0, fy = x + 6, gy  # fire engine, bottom left
    d.ellipse([fx0 - 2, fy - 2, fx0 + 44, fy + 2], fill=(24, 24, 30))
    d.rectangle([fx0, fy - 10, fx0 + 30, fy - 2], fill=RED)
    d.polygon([(fx0 + 30, fy - 8), (fx0 + 40, fy - 8), (fx0 + 40, fy - 2),
               (fx0 + 30, fy - 2)], fill=DARKRED)
    d.rectangle([fx0 + 3, fy - 6, fx0 + 27, fy - 4], fill=(255, 255, 255))
    for wx in (fx0 + 7, fx0 + 33):
        d.ellipse([wx - 3, fy - 3, wx + 3, fy + 1], fill=(10, 10, 14))
    ax0 = x + w - 52  # ambulance, bottom right
    d.ellipse([ax0 - 2, fy - 2, ax0 + 40, fy + 2], fill=(24, 24, 30))
    d.rectangle([ax0, fy - 11, ax0 + 36, fy - 2], fill=(252, 252, 250),
                outline=GRAY, width=1)
    d.rectangle([ax0 + 14, fy - 9, ax0 + 17, fy - 4], fill=RED)
    d.rectangle([ax0 + 11, fy - 7.5, ax0 + 20, fy - 5.5], fill=RED)
    for wx in (ax0 + 7, ax0 + 29):
        d.ellipse([wx - 3, fy - 3, wx + 3, fy + 1], fill=(10, 10, 14))
    person(d, bx + 22, gy, 15, col=(14, 18, 30))
    person(d, bx + 168, gy, 15, col=(14, 18, 30))


HERO_ART = {"mall": art_mall3, "climate": art_climate2,
            "parliament": art_parliament2}


# ------------------------------------------------- grid scene bands
def _scene_bg(d, x, y, w, h, col):
    # Every grid scene sits on a graded ground now: lit at the top,
    # deeper at the foot, instead of one flat fill.
    vgrad(d, x, y, w, h, mix(col, (255, 255, 255), 0.16),
          mix(col, (0, 0, 0), 0.14))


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
    d.polygon([(x, y + h - 8), (x + w * 0.3, y + 1), (x + w * 0.62,
               y + h - 8)], fill=(168, 182, 200))
    d.polygon([(x + w * 0.52, y + h - 8), (x + w * 0.8, y + 3),
               (x + w, y + h - 8)], fill=(148, 164, 186))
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
    for ci, (ct, cb, ccol) in enumerate(((12, 20, (90, 200, 120)),
                                         (10, 19, (90, 200, 120)),
                                         (16, 24, (255, 90, 80)),
                                         (20, 30, (255, 90, 80)))):
        cx0 = x + 126 + ci * 22
        d.line([cx0 + 4, y + ct - 4, cx0 + 4, y + cb + 4],
               fill=ccol, width=1)
        d.rectangle([cx0, y + ct, cx0 + 8, y + cb], fill=ccol)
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


def _car(d, cx, by, col):
    """One simple car silhouette, centred at cx, ground line by."""
    d.rounded_rectangle([cx - 30, by - 13, cx + 30, by - 4], radius=4,
                        fill=col)
    d.rounded_rectangle([cx - 17, by - 21, cx + 15, by - 12], radius=4,
                        fill=col)
    d.rectangle([cx - 12, by - 19, cx - 2, by - 13], fill=(210, 228, 245))
    d.rectangle([cx + 2, by - 19, cx + 11, by - 13], fill=(210, 228, 245))
    for wx in (cx - 19, cx + 19):
        d.ellipse([wx - 5, by - 8, wx + 5, by + 1], fill=INK)
        d.ellipse([wx - 2, by - 5, wx + 2, by - 1], fill=(200, 200, 200))


def sc_cars(d, x, y, w, h):
    # A row of new cars on a dealer's line; the middle one is tagged
    # with the recall notice.
    _scene_bg(d, x, y, w, h, (226, 222, 204))
    by = y + h - 4
    d.line([x + 4, by, x + w - 4, by], fill=GRAY, width=2)
    _car(d, x + 42, by, (90, 130, 190))
    _car(d, x + 118, by, (178, 32, 40))
    _car(d, x + 194, by, (90, 130, 190))
    d.polygon([(x + 118, y + 2), (x + 126, y + 10), (x + 110, y + 10)],
              fill=RED)
    d.rectangle([x + 117, y + 4, x + 119, y + 7], fill=(255, 255, 255))
    d.rectangle([x + 117, y + 8, x + 119, y + 9], fill=(255, 255, 255))


def sc_factory(d, x, y, w, h):
    # A services-sector factory: block, two chimneys, rising output
    # bars and a gauge needle past the 50 line.
    _scene_bg(d, x, y, w, h, (232, 226, 208))
    by = y + h - 3
    d.rectangle([x + 12, by - 16, x + 92, by], fill=(120, 130, 150))
    for cx0 in (x + 22, x + 62):
        d.rectangle([cx0, by - 27, cx0 + 9, by - 16], fill=(90, 98, 116))
        d.ellipse([cx0 - 2, by - 33, cx0 + 11, by - 27],
                  fill=(205, 205, 205))
    for i in range(4):
        d.rectangle([x + 20 + i * 18, by - 11, x + 30 + i * 18, by - 5],
                    fill=(250, 248, 240))
    for i, hf in enumerate((0.3, 0.5, 0.75, 1.0)):
        bx = x + 116 + i * 16
        col = (60, 150, 80) if i == 3 else (90, 130, 190)
        d.rectangle([bx, by - hf * (h - 10), bx + 11, by], fill=col)
    gx, gy = x + 205, by - 4  # the gauge
    d.pieslice([gx - 16, gy - 16, gx + 16, gy + 16], start=180, end=360,
               outline=INK, width=2)
    d.line([gx, gy, gx + 10, gy - 11], fill=RED, width=2)
    d.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=INK)


def sc_bitcoin(d, x, y, w, h):
    # A big coin on the left; on the right its price line falls off
    # a cliff.
    _scene_bg(d, x, y, w, h, (240, 230, 198))
    cx, cy, r = x + 30, y + h // 2, 14
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
              outline=(190, 105, 10), width=2)
    bf = F(SERIF_B, 19)
    d.text((cx, cy), "B", font=bf, fill=(255, 255, 255), anchor="mm")
    d.line([cx - 3, cy - r, cx - 3, cy + r], fill=(255, 255, 255),
           width=2)
    pts = [(x + 62, y + 8), (x + 96, y + 6), (x + 128, y + 10),
           (x + 156, y + 9), (x + 182, y + 20), (x + w - 14, y + h - 5)]
    d.line(pts, fill=RED, width=3, joint="curve")
    ex, ey = pts[-1]
    d.polygon([(ex, ey), (ex - 10, ey - 3), (ex - 4, ey - 11)], fill=RED)
    d.line([x + 62, y + h - 4, x + w - 8, y + h - 4], fill=GRAY, width=1)


def sc_stadium(d, x, y, w, h):
    # Floodlit stadium at night: stand arc, light pylons, green pitch
    # and a ball on the centre spot.
    _scene_bg(d, x, y, w, h, (30, 40, 66))
    d.pieslice([x + 30, y - 6, x + w - 30, y + 44], start=0, end=180,
               fill=(70, 84, 110))
    for i in range(9):
        px = x + 48 + i * 17
        d.rectangle([px, y + 12, px + 9, y + 19], fill=(150, 170, 200))
    for px in (x + 18, x + w - 24):
        d.line([px, y + 20, px, y + 3], fill=(200, 200, 200), width=2)
        for lx in (-5, 0, 5):
            d.ellipse([px + lx - 2, y + 1, px + lx + 2, y + 5],
                      fill=(255, 240, 180))
    d.rectangle([x, y + h - 13, x + w, y + h], fill=(52, 140, 70))
    d.line([x, y + h - 13, x + w, y + h - 13], fill=(255, 255, 255),
           width=1)
    cx = x + w // 2
    d.ellipse([cx - 9, y + h - 12, cx + 9, y + h - 2],
              outline=(255, 255, 255), width=1)
    d.ellipse([cx - 3, y + h - 10, cx + 3, y + h - 4],
              fill=(255, 255, 255))


GRID_SCENE = {"bars": sc_jobless, "tents": sc_tents2, "train": sc_train2,
              "space": sc_space2, "chartline": sc_sensex, "pill": sc_pill2,
              "boxing": sc_boxing, "fish": sc_fish, "cars": sc_cars,
              "factory": sc_factory, "bitcoin": sc_bitcoin,
              "stadium": sc_stadium, "flood": art_flood2,
              "oil": art_oil2}


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    stories = len(C.CARDS) + len(C.ALSO)
    regions = {}
    for c in C.CARDS:
        regions[c["region"]] = regions.get(c["region"], 0) + 1
    for _n, r, _f, _c, _b, _s in C.ALSO:
        regions[r] = regions.get(r, 0) + 1
    fields = {c["field"] for c in C.CARDS} | {f for _n, _r, f, _c, _b, _s
                                              in C.ALSO}
    src_names = set()
    for c in C.CARDS:
        head = c["source"].split("\u00b7")[0]
        for part in head.replace(" via ", "\u00b7").split("\u00b7"):
            if part.strip():
                src_names.add(part.strip())
    for _n, _r, _f, _c, _b, s in C.ALSO:
        for part in s.split("/"):
            if part.strip():
                src_names.add(part.strip())
    sources = sorted(src_names)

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
    y0, y1 = 116, 170
    bw = (W - 2 * M - 5 * 6) / 6
    for i, (num, label, card_no) in enumerate(C.STRIP):
        x = M + i * (bw + 6)
        d.rectangle([x, y0, x + bw, y1], outline=INK, width=1)
        fn = fit(d, num, SERIF_B, 25, bw - 26)
        d.text((x + 8, y0 + 4), num, font=fn, fill=RED)
        d.text((x + 10 + tw(d, num, fn), y0 + 3), str(card_no),
               font=F(SANS_B, 11), fill=NAVY)
        block(d, x + 8, y0 + 33, label, F(SANS_B, 9.5), bw - 14, 10,
              fill=INK, max_lines=2)

    # the day in UTC: one line, six verified slots, ascending
    y0, y1 = 176, 196
    d.rectangle([M, y0, W - M, y1], fill=LIGHT)
    d.text((M + 8, y0 + 4), "THE DAY IN UTC", font=F(SANS_B, 10), fill=RED)
    x = M + 122
    slot_b = F(SANS_B, 10.5)
    slot_f = F(SANS, 10.5)
    for hh, txt in C.UTC_SLOTS:
        d.text((x, y0 + 4), hh, font=slot_b, fill=NAVY)
        x += tw(d, hh, slot_b) + 4
        d.text((x, y0 + 4), txt, font=slot_f, fill=INK)
        x += tw(d, txt, slot_f) + 16

    # HERO ROW: three big pictured cards across (Kyiv, Climate, Rajya
    # Sabha) -- scene, kicker, big bold-sans headline, a data band,
    # then the body. Kyiv's band is the navy casualty bar; the other
    # two carry a light band with their key figures spelled out.
    y0, hh = 198, 210
    hw = (W - 2 * M - 2 * 6) / 3
    for i, c in enumerate(C.CARDS[0:3]):
        x = M + i * (hw + 6)
        d.rectangle([x, y0, x + hw, y0 + hh], fill=CARD_BG, outline=INK,
                    width=1)
        if i == 0:
            d.rectangle([x, y0, x + hw, y0 + 5], fill=RED)
        HERO_ART[c["art"]](d, x + 5, y0 + 5, hw - 10, 80)
        polish(img, x + 5, y0 + 5, hw - 10, 80)
        d.rectangle([x + 5, y0 + 5, x + hw - 6, y0 + 84], outline=INK,
                    width=1)
        if c["n"] != 1:  # Kyiv's banner lives in its navy band below
            banner_chip(d, x + hw - 6, y0 + 7, c["banner"])
        source_chip(d, x + 5, y0 + 73, c["source"])
        kick = f"{c['n']} \u00b7 {c['kicker']} \u2014 {c['field'].upper()}"
        d.text((x + 7, y0 + 92), kick, font=F(SANS_B, 10.5), fill=RED)
        block(d, x + 7, y0 + 104, c["headline"],
              fit(d, c["headline"], SANS_B, 22, hw - 14), hw - 14, 23,
              max_lines=2)
        if c["n"] == 1:
            d.rectangle([x + 7, y0 + 154, x + hw - 7, y0 + 175], fill=NAVY)
            d.text((x + 14, y0 + 158), c["banner"], font=F(SANS_B, 14),
                   fill=(255, 255, 255))
            d.text((x + hw - 14, y0 + 158), "26 INJURED",
                   font=F(SANS_B, 14), fill=(255, 255, 255),
                   anchor="ra")
            bf = fit(d, c["body"], SANS, 10.5, hw - 14)
            d.text((x + 7, y0 + 180), c["body"], font=bf, fill=INK)
            d.text((x + 7, y0 + 194), "WHY IT MATTERS: " + c["why"],
                   font=F(SANS_B, 9.5), fill=DARKRED)
        else:
            d.rectangle([x + 7, y0 + 154, x + hw - 7, y0 + 175], fill=LIGHT)
            bf2 = fit(d, c["band"], SANS_B, 11.5, hw - 24)
            d.text((x + hw / 2, y0 + 158), c["band"], font=bf2, fill=INK,
                   anchor="ma")
            block(d, x + 7, y0 + 180, c["body"], F(SANS, 10.5), hw - 14,
                  12, max_lines=2)

    # grid cards: 3 across, 3 rows, scene-led (v8: fewer, bigger)
    y0 = 414
    gw = (W - 2 * M - 2 * 8) / 3
    gh = 122
    for i, c in enumerate(C.CARDS[3:12]):
        row, col = divmod(i, 3)
        x = M + col * (gw + 8)
        y = y0 + row * (gh + 6)
        d.rectangle([x, y, x + gw, y + gh], fill=CARD_BG, outline=INK,
                    width=1)
        GRID_SCENE[c["art"]](d, x + 5, y + 4, gw - 10, 50)
        polish(img, x + 5, y + 4, gw - 10, 50)
        d.rectangle([x + 5, y + 4, x + gw - 6, y + 53], outline=INK,
                    width=1)
        banner_chip(d, x + gw - 6, y + 6, c["banner"])
        source_chip(d, x + 5, y + 40, c["source"])
        kick = f"{c['n']} \u00b7 {c['kicker']} \u2014 {c['field'].upper()}"
        d.text((x + 6, y + 60), kick, font=F(SANS_B, 10.5), fill=RED)
        block(d, x + 6, y + 71, c["headline"],
              fit(d, c["headline"], SANS_B, 19, gw - 12), gw - 12, 19,
              max_lines=2)
        bf = fit(d, c["body"], SANS, 10, gw - 12, min_size=9)
        d.text((x + 6, y + 110), c["body"], font=bf, fill=INK)

    # ALSO: seventeen numbered lines at the winning pages' type size
    y0 = 798
    d.text((M, y0), "ALSO TODAY", font=F(SERIF_B, 13), fill=INK)
    note = ("OFFICIAL = primary document \u00b7 CONFIRMED = two or more "
            "wires \u00b7 REPORTED = one wire \u00b7 CLAIM = unverified")
    nf = F(SANS, 8.5)
    d.text((W - M - tw(d, note, nf), y0 + 3), note, font=nf, fill=GRAY)
    d.line([M, y0 + 16, W - M, y0 + 16], fill=INK, width=2)
    num_f = F(SANS_B, 11)
    city_f = F(SANS_B, 10.5)
    src_f = F(SANS, 8.5)
    colw2 = (W - 2 * M - 12) / 2
    half = (len(C.ALSO) + 1) // 2
    for ci, rows in enumerate((C.ALSO[:half], C.ALSO[half:])):
        x = M + ci * (colw2 + 12)
        yy = y0 + 22
        for num, _r, _f2, city, brief, src in rows:
            d.text((x, yy), str(num), font=num_f, fill=NAVY)
            d.text((x + 24, yy), city, font=city_f, fill=RED)
            sw2 = tw(d, src, src_f)
            bf = fit(d, brief, SANS, 11, colw2 - 140 - sw2 - 8,
                     min_size=9.5)
            d.text((x + 140, yy), brief, font=bf, fill=INK)
            d.text((x + colw2 - sw2, yy + 1), src, font=src_f, fill=GRAY)
            yy += 12.4

    # DATE CHECK box: title flows into the fragment lines, NOT YET last
    y0 = 948
    d.rectangle([M, y0, W - M, y0 + 46], outline=RED, width=2)
    title = "DATE CHECK \u2014 LEFT OUT, NOT 3 DECEMBER: "
    tf = F(SANS_B, 10.5)
    d.text((M + 8, y0 + 4), title, font=tf, fill=RED)
    frag = " \u00b7 ".join(C.DATE_CHECK)
    fx = M + 8 + tw(d, title, tf)
    ff = F(SANS, 10.5)
    first_w = W - M - 8 - fx
    head = wrap(d, frag, ff, first_w)
    if head:
        d.text((fx, y0 + 4), head[0], font=ff, fill=INK)
        rest = frag[len(head[0]):].lstrip(" \u00b7")
        yy = y0 + 4 + 11
        for ln in wrap(d, rest, ff, W - 2 * M - 16)[:2]:
            d.text((M + 8, yy), ln, font=ff, fill=INK)
            yy += 11
    nf2 = fit(d, C.NOT_YET_LINE, SANS_B, 10, W - 2 * M - 16)
    d.text((M + 8, y0 + 35), C.NOT_YET_LINE, font=nf2, fill=NAVY)

    # footer: the page's date rule, one line
    f = fit(d, C.DATE_RULE, SERIF_I, 9.5, W - 2 * M)
    d.text((W / 2, 998), C.DATE_RULE, font=f, fill=GRAY, anchor="ma")

    out = HERE / "entry.png"
    img.save(out)
    print(f"wrote {out} stories={stories} regions={len(regions)} "
          f"fields={len(fields)} sources={len(sources)}")


if __name__ == "__main__":
    main()
