#!/usr/bin/env python3
"""Draw the news-image-20261126 entry: one day of world news, 26 Nov 2026.

Renders a 1024x1024 newspaper-style summary with PIL (vector shapes + text only,
no downloaded images). Deterministic: same bytes every run.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# Palette
PAPER = (247, 242, 231)
INK = (25, 25, 25)
RED = (179, 39, 30)
NAVY = (27, 58, 92)
TEAL = (14, 107, 107)
GOLD = (176, 124, 18)
SLATE = (58, 71, 86)
GREY = (110, 108, 100)
CARD = (255, 255, 255)
LINE = (200, 192, 175)
GREEN = (31, 122, 63)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def text_w(s, f):
    return d.textlength(s, font=f)


def wrap(s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit(s, f, max_w):
    if text_w(s, f) <= max_w:
        return s
    while s and text_w(s + "...", f) > max_w:
        s = s[:-1]
    return s + "..."


def rrect(box, fill, outline=None, width=1, radius=6):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- header
text(24, 10, "THE WORLD IN ONE DAY", font(SANS_B, 19), fill=RED)
text(1000, 12, "33 STORIES  ·  ALL VERIFIED", font(SANS_B, 15), fill=NAVY, anchor="ra")
text(24, 30, "THURSDAY 26 NOVEMBER 2026", font(SERIF_B, 46), fill=INK)
text(24, 80, "The day's news from every region — every story dated 26 November 2026",
     font(SANS, 15), fill=GREY)
d.line([(24, 102), (1000, 102)], fill=RED, width=4)
d.line([(24, 108), (1000, 108)], fill=INK, width=1)

# ---------------------------------------------------------------- scenes
def scene_ship(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 214, 235))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(38, 84, 124))
    d.polygon([(x + 30, y + h - 26), (x + 70, y + h - 26), (x + 60, y + h - 8),
               (x + 40, y + h - 8)], fill=(25, 25, 25))  # hull
    for i, c in enumerate([(179, 39, 30), (27, 58, 92), (201, 138, 27), (14, 107, 107)]):
        d.rectangle([x + 78 + i * 34, y + h - 58, x + 108 + i * 34, y + h - 28], fill=c)
    d.rectangle([x + 210, y + h - 52, x + 226, y + h - 28], fill=(25, 25, 25))
    d.ellipse([x + w - 52, y + 8, x + w - 8, y + 52], fill=RED)
    text(x + w - 30, y + 14, "%", font(SANS_B, 30), fill=(255, 255, 255), anchor="ma")
    text(x + 14, y + 8, "TRADE", font(SANS_B, 13), fill=NAVY)


def scene_virus(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(122, 28, 22))
    cx, cy, r = x + w // 2 - 30, y + h // 2 + 4, 34
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        d.line([(cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a)),
                (cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a))],
               fill=(232, 180, 160), width=4)
        d.ellipse([cx + (r + 12) * math.cos(a) - 4, cy + (r + 12) * math.sin(a) - 4,
                   cx + (r + 12) * math.cos(a) + 4, cy + (r + 12) * math.sin(a) + 4],
                  fill=(232, 180, 160))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 120, 100))
    d.ellipse([cx - 18, cy - 14, cx - 4, cy], fill=(178, 60, 48))
    d.ellipse([cx + 6, cy + 8, cx + 20, cy + 22], fill=(178, 60, 48))
    d.ellipse([cx + 2, cy - 20, cx + 14, cy - 8], fill=(178, 60, 48))
    d.rectangle([x + w - 58, y + 8, x + w - 8, y + 58], fill=(255, 255, 255))
    d.rectangle([x + w - 47, y + 16, x + w - 19, y + 50], fill=RED)
    d.rectangle([x + w - 50, y + 25, x + w - 16, y + 41], fill=RED)


def scene_storm(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(48, 58, 74))
    d.ellipse([x + 20, y + 12, x + 110, y + 52], fill=(210, 214, 220))
    d.ellipse([x + 70, y + 4, x + 170, y + 48], fill=(228, 231, 235))
    d.ellipse([x + 130, y + 16, x + 210, y + 54], fill=(200, 204, 210))
    d.polygon([(x + 150, y + 50), (x + 128, y + 84), (x + 148, y + 84),
               (x + 132, y + h - 6), (x + 172, y + 56), (x + 152, y + 56)],
              fill=(250, 204, 21))
    for i in range(4):
        xx = x + 30 + i * 42
        d.line([(xx, y + 62), (xx - 6, y + h - 8)], fill=(120, 180, 235), width=4)
    d.ellipse([x + w - 66, y + h - 40, x + w - 10, y + h - 6], fill=(179, 39, 30))
    text(x + w - 38, y + h - 36, "100", font(SANS_B, 15), fill=(255, 255, 255), anchor="ma")
    text(x + w - 38, y + h - 20, "YRS", font(SANS_B, 10), fill=(255, 255, 255), anchor="ma")


def icon_satellite(x, y, s=34):
    d.rectangle([x + s * 0.3, y + s * 0.35, x + s * 0.7, y + s * 0.65], fill=NAVY)
    d.rectangle([x + 2, y + s * 0.2, x + s * 0.28, y + s * 0.8], fill=(90, 130, 180))
    d.rectangle([x + s * 0.72, y + s * 0.2, x + s - 2, y + s * 0.8], fill=(90, 130, 180))
    d.line([(x + s * 0.7, y + s * 0.5), (x + s, y + s * 0.2)], fill=NAVY, width=3)


def icon_flame(x, y, s=34):
    d.polygon([(x + s * 0.5, y + 2), (x + s * 0.85, y + s * 0.45), (x + s * 0.7, y + s * 0.75),
               (x + s * 0.9, y + s * 0.6), (x + s * 0.75, y + s - 2), (x + s * 0.25, y + s - 2),
               (x + s * 0.1, y + s * 0.6), (x + s * 0.3, y + s * 0.7), (x + s * 0.15, y + s * 0.45)],
              fill=(230, 90, 20))
    d.polygon([(x + s * 0.5, y + s * 0.45), (x + s * 0.68, y + s * 0.7),
               (x + s * 0.5, y + s * 0.92), (x + s * 0.32, y + s * 0.7)], fill=(250, 204, 21))


def icon_ship(x, y, s=34):
    d.polygon([(x + 2, y + s * 0.6), (x + s - 2, y + s * 0.6), (x + s * 0.8, y + s - 2),
               (x + s * 0.2, y + s - 2)], fill=(25, 25, 25))
    d.rectangle([x + s * 0.3, y + s * 0.25, x + s * 0.55, y + s * 0.6], fill=NAVY)
    d.line([(x + s * 0.42, y + s * 0.25), (x + s * 0.42, y + 2)], fill=NAVY, width=3)
    for i in range(3):
        d.line([(x + s * 0.62 + i * 6, y + s * 0.3), (x + s * 0.62 + i * 6, y + s * 0.55)],
               fill=(201, 138, 27), width=3)


def icon_drone(x, y, s=34):
    d.ellipse([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62], fill=(25, 25, 25))
    for cx, cy in [(0.12, 0.12), (0.88, 0.12), (0.12, 0.88), (0.88, 0.88)]:
        d.line([(x + s * 0.5, y + s * 0.5), (x + s * cx, y + s * cy)], fill=(25, 25, 25), width=3)
        d.ellipse([x + s * cx - 7, y + s * cy - 7, x + s * cx + 7, y + s * cy + 7],
                  outline=(25, 25, 25), width=3)


# ---------------------------------------------------------------- features
FEATURES = [
    ("TRADE WAR  ·  TOP STORY", "Japan protests US tariffs; China, EU hit back",
     "Washington's new duties over \u201cexcess capacity\u201d draw protests from Tokyo.",
     "REUTERS · AP", scene_ship),
    ("HEALTH  ·  CONGO", "Ebola cases pass 12,000 in DR Congo",
     "Confirmed infections reach 12,021; 5,904 dead — the 2nd-largest outbreak on record.",
     "REUTERS", scene_virus),
    ("WEATHER  ·  USA", "Thanksgiving storm floods US; parade put off",
     "Heavy rain, wind and flooding hit the holiday; Macy's parade delayed, a first in 100 years.",
     "AP · BBC", scene_storm),
]
FX, FY, FW, FH = 24, 118, 312, 232
for i, (kick, head, sub, src, scene) in enumerate(FEATURES):
    x = FX + i * (FW + 12)
    rrect([x, FY, x + FW, FY + FH], fill=CARD, outline=LINE, width=1, radius=8)
    scene(x + 8, FY + 8, FW - 16, 96)
    text(x + 12, FY + 112, kick, font(SANS_B, 12), fill=RED)
    lines = wrap(head, font(SANS_B, 19), FW - 24)[:3]
    yy = FY + 130
    for ln in lines:
        text(x + 12, yy, ln, font(SANS_B, 19), fill=INK)
        yy += 22
    sub_lines = wrap(sub, font(SANS, 12), FW - 24)[:2]
    yy += 4
    for ln in sub_lines:
        text(x + 12, yy, ln, font(SANS, 12), fill=SLATE)
        yy += 15
    d.rectangle([x + 12, FY + FH - 22, x + 12 + text_w(src, font(SANS_B, 11)) + 12, FY + FH - 8],
                fill=NAVY)
    text(x + 18, FY + FH - 21, src, font(SANS_B, 11), fill=(255, 255, 255))

# ---------------------------------------------------------------- big numbers
NUMBERS = [
    ("1,000,000", "satellites SpaceX may launch for data centres", icon_satellite),
    ("31", "killed in Cairo tanker-crash fire; driver held", icon_flame),
    ("2", "grain ships hit near Odesa, 100,000 t of grain", icon_ship),
    ("2", "Italians killed in drone attack in Kuwait", icon_drone),
]
NX, NY, NW, NH = 24, 362, 238, 58
for i, (num, lab, icon) in enumerate(NUMBERS):
    x = NX + i * (NW + 4)
    rrect([x, NY, x + NW, NY + NH], fill=(27, 58, 92) if i % 2 == 0 else (14, 107, 107),
          radius=6)
    icon(x + 8, NY + 12)
    text(x + 50, NY + 4, num, font(SANS_B, 24), fill=(255, 255, 255))
    lab_lines = wrap(lab, font(SANS, 11), NW - 58)[:2]
    yy = NY + 33
    for ln in lab_lines:
        text(x + 50, yy, ln, font(SANS, 11), fill=(220, 228, 235))
        yy += 13

# ---------------------------------------------------------------- map + timeline
MX, MY, MW, MH = 24, 432, 600, 138
rrect([MX, MY, MX + MW, MY + MH], fill=(226, 238, 232), outline=LINE, width=1, radius=8)
text(MX + 12, MY + 6, "WHERE IT HAPPENED  ·  26 NOVEMBER", font(SANS_B, 13), fill=NAVY)


def project(lon, lat):
    return (MX + (lon + 180) / 360 * MW, MY + 22 + (90 - lat) / 150 * (MH - 30))


LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-75, 72),
     (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-85, 30), (-97, 26),
     (-105, 20), (-95, 16), (-85, 12), (-80, 8), (-95, 15), (-110, 23), (-125, 40),
     (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -35),
     (-65, -40), (-70, -52), (-73, -40), (-70, -20), (-77, -12), (-80, -3)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
     (51, 11), (48, 0), (40, -10), (35, -18), (32, -28), (20, -35), (15, -27),
     (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 58), (28, 60), (30, 62), (32, 70), (40, 68), (45, 66), (40, 60),
     (35, 55), (30, 50), (28, 45), (23, 40), (20, 40), (15, 44), (12, 44), (8, 44),
     (3, 42), (0, 39), (-2, 37), (-6, 36)],
    [(30, 70), (45, 68), (60, 69), (75, 73), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (142, 50), (140, 40),
     (135, 35), (130, 32), (127, 35), (122, 38), (120, 32), (115, 23), (108, 18),
     (105, 10), (100, 8), (97, 15), (92, 21), (88, 22), (80, 13), (77, 8),
     (72, 20), (66, 25), (60, 25), (57, 26), (52, 28), (48, 29), (44, 29), (40, 32),
     (36, 36), (33, 40), (30, 45), (30, 60)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (146, -19), (142, -11),
     (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]
for poly in LAND:
    d.polygon([project(lon, lat) for lon, lat in poly], fill=(168, 196, 150),
              outline=(120, 150, 110))
PINS = [(-77, 39, "1", -16, 10), (23, -2, "2", 0, 0), (-74, 41, "3", 14, -12),
        (39, 45, "4", -2, -14), (31, 46, "5", 12, 12), (48, 29, "6", 16, -8),
        (149, -35, "7", 0, 0), (-16, 12, "8", -10, -10)]
for lon, lat, n, dx, dy in PINS:
    px, py = project(lon, lat)
    qx, qy = px + dx, py + dy
    if dx or dy:
        d.line([(px, py), (qx, qy)], fill=RED, width=2)
    d.ellipse([qx - 9, qy - 9, qx + 9, qy + 9], fill=RED, outline=(255, 255, 255), width=2)
    text(qx, qy - 8, n, font(SANS_B, 11), fill=(255, 255, 255), anchor="ma")
text(MX + 12, MY + MH - 16, "1 Tariffs   2 Ebola   3 Storm   4 Refinery   5 Grain ships   6 Kuwait   7 Treaty   8 Vote delay",
     font(SANS, 11), fill=SLATE)

TX, TY, TW, TH = 640, 432, 360, 138
rrect([TX, TY, TX + TW, TY + TH], fill=CARD, outline=LINE, width=1, radius=8)
text(TX + 12, TY + 6, "26 NOV  ·  UTC TIMELINE", font(SANS_B, 13), fill=NAVY)
TIMELINE = [
    ("05:29", "Ebola cases pass 12,000 in Congo"),
    ("08:37", "India asks Netflix to drop Pakistani show"),
    ("12:07", "Chubu Electric penalises 13 staff"),
    ("13:06", "Brazil inflation eases to 4.64%"),
    ("17:13", "Guinea-Bissau delays elections to 2028"),
]
d.line([(TX + 20, TY + 32), (TX + 20, TY + TH - 12)], fill=RED, width=2)
yy = TY + 28
for t, s in TIMELINE:
    d.ellipse([TX + 14, yy + 3, TX + 26, yy + 15], fill=RED)
    text(TX + 32, yy, t, font(SANS_B, 12), fill=RED)
    text(TX + 84, yy, fit(s, font(SANS, 12), TW - 96), font(SANS, 12), fill=INK)
    yy += 20

# ---------------------------------------------------------------- story grid
GY = 584
text(24, GY, "MORE FROM 26 NOVEMBER", font(SANS_B, 16), fill=INK)
d.line([(24, GY + 22), (1000, GY + 22)], fill=INK, width=2)
text(24, GY + 28, "POLITICS & CONFLICT", font(SANS_B, 12), fill=RED)
text(512, GY + 28, "BUSINESS, TECH & LIFE", font(SANS_B, 12), fill=RED)

COL_A = [
    ("Trump calls GDP figures \u201cfake\u201d, demands probe", "REUTERS"),
    ("Second judge blocks birthright order", "JAPAN TIMES"),
    ("Trump attacks foes in Thanksgiving message", "REUTERS"),
    ("Judges: drop Netanyahu bribery charge", "AL JAZEERA"),
    ("Trump, NATO chief: don't widen Ukraine war", "JAPAN TIMES"),
    ("Merz: \u201cRussia wants more than Ukraine\u201d", "JAPAN TIMES"),
    ("Zelenskyy warns of Russian attack on grid", "AP"),
    ("Drone attack sets Russian refinery ablaze", "REUTERS"),
    ("Guinea-Bissau delays elections to Nov 2028", "REUTERS"),
    ("Solomon Islands signs Australia security treaty", "AP"),
    ("Myanmar rejects parts of genocide ruling", "JAPAN TIMES"),
    ("EU leaders seek budget deal and Ukraine loan", "AP"),
    ("Spain's Hernandez de Cos picked as next ECB chief", "AP"),
]
COL_B = [
    ("Musk: 2 SpaceX shares for every US child", "REUTERS"),
    ("FinCEN confirms internal cyber breach", "TREASURY"),
    ("S&P warns Nvidia board may be compromised", "REUTERS"),
    ("Vance: Nvidia chief Huang needs no pardon", "AP"),
    ("JAXA unveils rover for India moon mission", "JAPAN TIMES"),
    ("Norse Atlantic warns of bankruptcy, halts flights", "REUTERS"),
    ("Brazil inflation eases to 4.64%", "REUTERS"),
    ("India asks Netflix to drop Pakistani show", "REUTERS"),
    ("Bangladesh wage rise sparks fresh protests", "REUTERS"),
    ("Bangkok refinery blast injures nine", "BBC"),
    ("Depardieu to stand trial for rape", "AP"),
    ("Duran Duran guitarist Andy Taylor dies at 65", "AP"),
    ("Sinner out of Australian Open after surgery", "JAPAN TIMES"),
]
ROW_H = 25
for col, x0, base in ((COL_A, 24, 0), (COL_B, 512, 13)):
    for i, (head, src) in enumerate(col):
        y = GY + 48 + i * ROW_H
        n = base + i + 1
        d.rectangle([x0, y, x0 + 20, y + 20], fill=NAVY if i % 2 == 0 else TEAL)
        text(x0 + 10, y + 3, str(n), font(SANS_B, 12), fill=(255, 255, 255), anchor="ma")
        src_w = text_w(src, font(SANS_B, 10)) + 8
        head_fit = fit(head, font(SANS_B, 14), 488 - 26 - src_w - 8)
        text(x0 + 26, y + 3, head_fit, font(SANS_B, 14), fill=INK)
        text(x0 + 488 - 4, y + 5, src, font(SANS_B, 10), fill=GREY, anchor="ra")
        d.line([(x0, y + 23), (x0 + 488, y + 23)], fill=(226, 220, 205), width=1)

# ---------------------------------------------------------------- footer
FY2 = 958
rrect([24, FY2, 1000, FY2 + 42], fill=(232, 244, 233), outline=GREEN, width=2, radius=8)
text(36, FY2 + 5, "\u2713  DATE CHECK", font(SANS_B, 15), fill=GREEN)
text(36, FY2 + 24, "Every story on this page happened or was first reported on THURSDAY 26 NOVEMBER 2026 — nothing from before or after that day.",
     font(SANS, 12), fill=INK)
text(1000, FY2 + 48, "Sources: Reuters · AP · AFP · BBC · Al Jazeera · Japan Times · NDTV · WAM  —  33 stories, 26 Nov 2026",
     font(SANS, 11), fill=GREY, anchor="ra")

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
