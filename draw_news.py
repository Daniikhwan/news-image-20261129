#!/usr/bin/env python3
"""Draw the news-image-20261129 entry: a newspaper front page summing up
Sunday 29 November 2026 in one 1024x1024 PNG.

Stories, all first reported on (or happening on) 29 November 2026:
  1. California: magnitude 5.0 quake off Manhattan Beach shakes Los Angeles;
     safety flares erupt at Chevron's El Segundo refinery (USGS, 29 Nov).
  2. Spain: snap general election held today; right leads polls, Vox could
     enter national government for the first time since Franco (29 Nov).
  3. Israel: Netanyahu offers rival Eisenkot the PM chair first in a unity
     government; coalition talks open today (29 Nov).
  4. Taiwan: KMT holds Taipei and New Taipei in local elections; DPP gains
     ground, its best result in a decade (results reported 29 Nov).
  5. Afghanistan: explosion at a school in the east kills at least 10 and
     hurts more than 100 (29 Nov).
  6. Davis Cup: Alcaraz powers Spain past Britain 2-0 into the final (29 Nov).
  Ticker: UK net migration lowest since 1997; Erdogan approves the
     Saudi-Pakistan defence pact; Houthis claim strikes on Riyadh;
     Gukesh-Sindarov drawn 2-2; Pant passes Stokes; US Air Force cloud hacked;
     two Italians killed in a drone attack in Kuwait.

Pure PIL drawing, no network, deterministic output.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 242, 230)
INK = (22, 21, 19)
RED = (179, 39, 45)
BLUE = (31, 78, 121)
TEAL = (23, 110, 110)
GOLD = (201, 148, 42)
LIGHT = (255, 253, 246)
GREY = (90, 86, 78)
SKY_TOP = (246, 217, 168)
SKY_BOT = (239, 163, 92)
FLAME = (232, 96, 28)
FLAME_IN = (250, 196, 66)
SMOKE = (120, 116, 108)
BALL = (178, 204, 60)
COURT = (74, 140, 82)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)         # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def draw_centered(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - text_w(draw, text, fnt) / 2, y), text, font=fnt, fill=fill)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill=INK, lh=None):
    if lh is None:
        lh = fnt.size + 4
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def vgrad(draw, box, top, bot):
    """Vertical gradient inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for yy in range(y0, y1):
        t = (yy - y0) / span
        col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        draw.line([(x0, yy), (x1, yy)], fill=col)


# ---------------------------------------------------------------- art panels

def art_quake(draw, x, y, w, h):
    """Los Angeles quake scene: dusk sky, skyline, cracked ground,
    seismic rings, refinery with safety flare."""
    vgrad(draw, (x, y, x + w, y + h), SKY_TOP, SKY_BOT)
    ground_y = y + h - 30
    # distant skyline silhouettes
    sil = (43, 43, 51)
    buildings = [
        (0.02, 0.52, 0.10), (0.12, 0.66, 0.09), (0.21, 0.44, 0.10),
        (0.31, 0.60, 0.08), (0.40, 0.48, 0.11), (0.52, 0.62, 0.09),
    ]
    for fx, fh, fw in buildings:
        bx = x + int(w * fx)
        bw = int(w * fw)
        bh = int(h * fh)
        draw.rectangle([bx, ground_y - bh, bx + bw, ground_y], fill=sil)
        for wy in range(ground_y - bh + 8, ground_y - 6, 14):
            for wx in range(bx + 5, bx + bw - 5, 12):
                if (wx + wy) % 29 < 13:
                    draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(246, 217, 168))
    # ground + crack
    draw.rectangle([x, ground_y, x + w, y + h], fill=(138, 111, 77))
    crack = [(x + 40, ground_y + 4), (x + 150, ground_y + 12), (x + 260, ground_y + 5),
             (x + 380, ground_y + 16), (x + 500, ground_y + 8), (x + 620, ground_y + 14)]
    draw.line(crack, fill=(60, 44, 30), width=4, joint="curve")
    # seismic rings around the epicentre, out at sea (left)
    cx, cy = x + 90, ground_y - 22
    for r, col in ((16, RED), (28, RED), (40, (179, 39, 45))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)
    # refinery, right side: tank, tower, flare stack with flame + smoke
    rx = x + w - 150
    draw.rectangle([rx, ground_y - 66, rx + 58, ground_y], fill=(96, 96, 100))
    draw.rectangle([rx + 66, ground_y - 96, rx + 92, ground_y], fill=(70, 70, 76))
    draw.rectangle([rx + 66, ground_y - 96, rx + 92, ground_y - 88], fill=(120, 120, 126))
    # flame teardrop above the stack
    fx = rx + 79
    fy = ground_y - 96
    flame = [(fx - 16, fy), (fx - 10, fy - 26), (fx - 3, fy - 46),
             (fx + 4, fy - 30), (fx + 14, fy - 12), (fx + 10, fy)]
    draw.polygon(flame, fill=FLAME)
    inner = [(fx - 7, fy - 2), (fx - 4, fy - 18), (fx + 1, fy - 30),
             (fx + 5, fy - 14), (fx + 6, fy - 2)]
    draw.polygon(inner, fill=FLAME_IN)
    # smoke puffs
    for sx, sy, sr in ((fx - 26, fy - 52, 12), (fx + 6, fy - 66, 15),
                       (fx + 30, fy - 56, 11)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=SMOKE)
    # caption bar
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=INK)
    draw.text((x + 10, y + h - 22), "LOS ANGELES, CALIFORNIA — AFTER THE 5.0 TREMOR",
              font=SANS_B(13), fill=PAPER)


def art_spain(draw, x, y, w, h):
    """Spanish flag stripes + ballot box with a cast vote."""
    draw.rectangle([x, y, x + w, y + h], fill=LIGHT)
    # flag: red-yellow-red
    draw.rectangle([x + 8, y + 6, x + w - 8, y + 15], fill=(198, 12, 48))
    draw.rectangle([x + 8, y + 15, x + w - 8, y + 25], fill=(255, 196, 0))
    draw.rectangle([x + 8, y + 25, x + w - 8, y + 34], fill=(198, 12, 48))
    # ballot box
    bx, by = x + w // 2 - 34, y + 44
    draw.rectangle([bx, by, bx + 68, by + 30], fill=BLUE)
    draw.rectangle([bx - 4, by - 5, bx + 72, by + 2], fill=(22, 58, 96))
    draw.rectangle([bx + 18, by - 2, bx + 50, by + 1], fill=INK)
    # ballot paper rising from the slot, marked with a cross
    draw.polygon([(bx + 22, by - 3), (bx + 46, by - 3), (bx + 46, by - 24),
                  (bx + 22, by - 24)], fill=(255, 255, 255),
                 outline=INK)
    draw.line([(bx + 27, by - 20), (bx + 41, by - 8)], fill=RED, width=3)
    draw.line([(bx + 41, by - 20), (bx + 27, by - 8)], fill=RED, width=3)


def art_israel(draw, x, y, w, h):
    """Government building: pediment, columns and dome."""
    draw.rectangle([x, y, x + w, y + h], fill=LIGHT)
    bx, by = x + w // 2 - 52, y + h - 34
    # steps + columns
    draw.rectangle([bx - 8, by + 24, bx + 112, by + 30], fill=(150, 146, 138))
    draw.rectangle([bx, by, bx + 104, by + 24], fill=(196, 192, 182))
    for i in range(4):
        cx = bx + 12 + i * 28
        draw.rectangle([cx, by + 2, cx + 10, by + 26], fill=(226, 222, 210),
                       outline=(120, 116, 108))
    # pediment + dome
    draw.polygon([(bx - 6, by + 2), (bx + 52, by - 22), (bx + 110, by + 2)],
                 fill=(176, 172, 162))
    draw.pieslice([bx + 34, by - 38, bx + 70, by - 8], 180, 360, fill=BLUE)
    draw.rectangle([bx + 50, by - 46, bx + 54, by - 36], fill=BLUE)
    # two small flags
    for fx, col in ((bx - 26, BLUE), (bx + 122, BLUE)):
        draw.line([(fx, by + 26), (fx, by - 6)], fill=INK, width=2)
        draw.polygon([(fx, by - 6), (fx + 18, by - 2), (fx, by + 2)], fill=col)


def art_taiwan(draw, x, y, w, h):
    """Taiwan island silhouette on a pale sea, with a ballot check."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    # island: elongated tilted shape
    isl = [(x + 150, y + 6), (x + 178, y + 16), (x + 186, y + 40),
           (x + 172, y + 70), (x + 150, y + 80), (x + 132, y + 60),
           (x + 128, y + 30), (x + 138, y + 12)]
    draw.polygon(isl, fill=TEAL)
    draw.text((x + 132, y + 34), "TAIPEI", font=SANS_B(11), fill=(255, 255, 255))
    # ballot box + tick, lower left
    bx, by = x + 22, y + h - 44
    draw.rectangle([bx, by, bx + 52, by + 30], fill=BLUE)
    draw.rectangle([bx - 3, by - 5, bx + 55, by + 1], fill=(22, 58, 96))
    draw.line([(bx + 10, by + 16), (bx + 22, by + 26), (bx + 44, by + 4)],
              fill=(255, 255, 255), width=4)
    draw.text((x + 196, y + 8), "KMT 11 — DPP 10", font=SANS_B(13), fill=INK)


def art_afghanistan(draw, x, y, w, h):
    """School building under an explosion burst."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 226, 205))
    # burst
    cx, cy = x + w // 2, y + 26
    burst = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        r = 30 if i % 2 == 0 else 13
        burst.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(burst, fill=FLAME)
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=FLAME_IN)
    # smoke
    for sx, sy, sr in ((cx - 50, cy + 4, 9), (cx + 52, cy + 2, 10)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=SMOKE)
    # school: ochre block, roof, windows, door
    bx, by = x + 62, y + 48
    draw.polygon([(bx - 10, by), (bx + 104, by), (bx + 118, by - 16),
                  (bx - 24, by - 16)], fill=(120, 72, 44))
    draw.rectangle([bx, by, bx + 94, by + 40], fill=(196, 148, 92))
    for i in range(3):
        wx = bx + 10 + i * 30
        draw.rectangle([wx, by + 10, wx + 16, by + 24], fill=(70, 90, 120))
    draw.rectangle([bx + 40, by + 26, bx + 54, by + 40], fill=(90, 60, 40))


def art_tennis(draw, x, y, w, h):
    """Tennis court with a big ball and the 2-0 score."""
    draw.rectangle([x, y, x + w, y + h], fill=COURT)
    draw.rectangle([x + 10, y + 8, x + w - 10, y + h - 8], outline=(255, 255, 255), width=2)
    draw.line([(x + w // 2, y + 8), (x + w // 2, y + h - 8)], fill=(255, 255, 255), width=2)
    # ball
    cx, cy, r = x + w // 2 - 30, y + h // 2, 40
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BALL, outline=(255, 255, 255), width=2)
    draw.arc([cx - r, cy - r, cx + r, cy + r], 40, 140, fill=(255, 255, 255), width=4)
    draw.arc([cx - r, cy - r, cx + r, cy + r], 220, 320, fill=(255, 255, 255), width=4)
    # score chip
    draw.rounded_rectangle([x + w - 96, y + 12, x + w - 14, y + 38], radius=6, fill=INK)
    draw.text((x + w - 88, y + 16), "SPAIN 2-0", font=SANS_B(13), fill=(255, 255, 255))


# ------------------------------------------------------------------- layout

def kicker(draw, x, y, text, size=15):
    draw.text((x, y), text, font=SANS_B(size), fill=RED)
    return y + size + 4


def headline(draw, x, y, text, size, max_w, fill=INK):
    lines = wrap(draw, text, SERIF_B(size), max_w)
    return draw_lines(draw, x, y, lines, SERIF_B(size), fill=fill, lh=size + 5)


def deck(draw, x, y, text, size, max_w, fill=INK):
    lines = wrap(draw, text, SANS(size), max_w)
    return draw_lines(draw, x, y, lines, SANS(size), fill=fill, lh=size + 4)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # double outer border
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

    # ---- masthead
    draw_centered(d, W // 2, 30, "THE WORLD TODAY", SERIF_B(66))
    d.line([(30, 112), (W - 30, 112)], fill=INK, width=2)
    draw_centered(d, W // 2, 122, "SUNDAY, 29 NOVEMBER 2026", SANS_B(40), fill=RED)
    draw_centered(d, W // 2, 172, "THE WORLD'S NEWS — IN ONE PICTURE", SANS(20))
    d.rectangle([30, 200, W - 30, 204], fill=INK)

    # ---- row 1: lead story + right column
    # lead panel: x 24..664
    art_quake(d, 24, 212, 640, 188)
    y = kicker(d, 24, 410, "LEAD STORY  •  CALIFORNIA")
    y = headline(d, 24, y, "5.0 QUAKE SHAKES LOS ANGELES", 52, 640)
    deck(d, 24, y + 4,
         "Tremor off Manhattan Beach sets off safety flares at Chevron "
         "refinery — no major damage.",
         20, 640)

    # right column: x 676..1000
    d.line([(668, 212), (668, 640)], fill=INK, width=2)
    # Spain
    art_spain(d, 676, 212, 324, 80)
    y = kicker(d, 676, 298, "SPAIN", size=14)
    y = headline(d, 676, y, "SPAIN VOTES IN SNAP ELECTION", 25, 324)
    deck(d, 676, y + 2,
         "Right leads polls; far right could join government for the "
         "first time since Franco.",
         15, 324)
    d.line([(676, 428), (1000, 428)], fill=INK, width=2)
    # Israel
    art_israel(d, 676, 436, 324, 76)
    y = kicker(d, 676, 518, "ISRAEL", size=14)
    y = headline(d, 676, y, "NETANYAHU OFFERS RIVAL TOP JOB", 25, 324)
    deck(d, 676, y + 2,
         "Unity deal would make Eisenkot PM first; talks open today.",
         15, 324)

    d.rectangle([24, 644, 1000, 648], fill=INK)

    # ---- row 2: three panels
    panels = [
        (24, "TAIWAN", "KMT HOLDS TAIPEI",
         "DPP gains ground in local elections — best result in a decade.",
         art_taiwan),
        (356, "AFGHANISTAN", "SCHOOL BLAST KILLS 10",
         "More than 100 hurt in explosion in eastern Afghanistan.",
         art_afghanistan),
        (688, "DAVIS CUP", "ALCARAZ SENDS SPAIN INTO FINAL",
         "Spain beat Britain 2-0 in Bologna to reach the Davis Cup final.",
         art_tennis),
    ]
    for x, kick, head, dk, art in panels:
        art(d, x, 656, 312, 88)
        y = kicker(d, x, 750, kick, size=14)
        y = headline(d, x, y, head, 25, 312)
        deck(d, x, y + 2, dk, 16, 312)
    d.line([(350, 656), (350, 872)], fill=INK, width=2)
    d.line([(682, 656), (682, 872)], fill=INK, width=2)

    # ---- ticker
    d.rectangle([24, 880, 1000, 944], fill=INK)
    ty = 886
    d.text((34, ty), "ALSO TODAY:", font=SANS_B(16), fill=(250, 196, 66))
    off = 34 + text_w(d, "ALSO TODAY: ", SANS_B(16))
    d.text((off, ty), "UK net migration lowest since 1997  •  Erdogan approves Saudi-Pakistan pact",
           font=SANS(16), fill=PAPER)
    d.text((34, ty + 20), "Houthis claim strikes on Riyadh  •  Gukesh-Sindarov drawn 2-2  •  Pant passes Stokes",
           font=SANS(16), fill=PAPER)
    d.text((34, ty + 40), "US Air Force cloud hacked  •  Two Italians killed in drone attack in Kuwait",
           font=SANS(16), fill=PAPER)

    # ---- footer
    draw_centered(d, W // 2, 956,
                  "Sources: Reuters  •  BBC  •  The Hindu  •  NYT  •  USGS",
                  SANS(15), fill=GREY)
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")
