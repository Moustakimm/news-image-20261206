#!/usr/bin/env python3
"""Render the news-image-20261206 dense broadsheet, 1024x1024, from scratch."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
BASE = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/truetype/liberation/"
serif_b = os.path.join(F, "LiberationSerif-Bold.ttf")
serif = os.path.join(F, "LiberationSerif-Regular.ttf")
sans_b = os.path.join(F, "LiberationSans-Bold.ttf")
sans = os.path.join(F, "LiberationSans-Regular.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), (253, 251, 244))
d = ImageDraw.Draw(img)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (24, 54, 96)
GREY = (90, 90, 90)
RULE = (40, 40, 40)

def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, fnt, x, y, max_w, leading, color=INK, max_lines=None):
    lines = wrap(text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y

# ---------------- Masthead ----------------
d.rectangle([0, 0, W, 92], fill=(24, 54, 96))
d.text((512, 10), "THE WORLD TODAY", font=font(serif_b, 58),
       fill=(255, 255, 255), anchor="ma")
d.text((512, 72), "Sunday 6 December 2026", font=font(sans, 20),
       fill=(255, 214, 120), anchor="ma")
d.line([16, 96, 1008, 96], fill=RULE, width=2)

# ---------------- Lead illustrations ----------------
def draw_tunnel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(32, 32, 44))
    d.pieslice([x + w // 2 - 70, y + 8, x + w // 2 + 70, y + h + 30],
               180, 360, fill=(70, 70, 88))
    d.rectangle([x + w // 2 - 46, y + 52, x + w // 2 + 46, y + h], fill=(12, 12, 18))
    for i, (fx, fy, s) in enumerate([(w // 2 - 30, h - 34, 26), (w // 2 + 4, h - 42, 32),
                                     (w // 2 + 34, h - 30, 22)]):
        col = [(255, 120, 20), (255, 180, 40), (230, 60, 20)][i]
        d.polygon([(x + fx - s // 2, y + fy), (x + fx, y + fy - s),
                   (x + fx + s // 2, y + fy)], fill=col)
    for cx, cy, r in [(w // 2 - 90, 22, 12), (w // 2 - 60, 12, 15),
                      (w // 2 + 80, 20, 13), (w // 2 + 105, 34, 9)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(150, 150, 160))

def draw_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 186, 138))
    d.polygon([(x, y + h), (x + w // 3, y + 18), (x + w // 2, y + h)], fill=(122, 90, 60))
    d.polygon([(x + w // 3, y + h), (x + w * 2 // 3, y + 6), (x + w, y + h)], fill=(96, 70, 46))
    d.ellipse([x + w - 42, y + 8, x + w - 14, y + 36], fill=(255, 200, 60))
    for tx in (w // 4, w // 2, 3 * w // 4):
        d.polygon([(x + tx - 26, y + h - 8), (x + tx, y + h - 52),
                   (x + tx + 26, y + h - 8)], fill=(240, 235, 220))
        d.line([x + tx, y + h - 52, x + tx, y + h - 62], fill=(60, 40, 20), width=2)

def draw_missile(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 48))
    for sx, sy in [(20, 18), (70, 30), (150, 12), (220, 26), (280, 16), (110, 44), (190, 48)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    d.line([x + 30, y + h - 14, x + w // 2, y + 30], fill=(255, 200, 80), width=3)
    d.polygon([(x + w // 2 - 8, y + 38), (x + w // 2, y + 18),
               (x + w // 2 + 8, y + 38)], fill=(255, 220, 120))
    ex, ey = x + w - 70, y + 34
    for ang in range(0, 360, 30):
        import math
        r1 = 26 if ang % 60 == 0 else 14
        d.line([ex, ey, ex + r1 * math.cos(math.radians(ang)),
                ey + r1 * math.sin(math.radians(ang))], fill=(255, 160, 40), width=3)
    d.ellipse([ex - 10, ey - 10, ex + 10, ey + 10], fill=(255, 230, 150))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(60, 40, 30))
    for bx in range(20, w - 10, 46):
        d.rectangle([x + bx, y + h - 34, x + bx + 26, y + h - 16], fill=(90, 70, 55))

LEADS = [
    ("TUNNEL FIRE", "26 killed in China's deadliest tunnel fire in years",
     "A truck caught fire in the Jikeng Tunnel in Fujian, trapping vehicles in thick smoke; 26 people were killed, most of them bus passengers.",
     draw_tunnel),
    ("REKO DIQ", "Eight hostages killed at Pakistan gold mine",
     "Gunmen stormed the Reko Diq camp in Balochistan, taking about 30 workers hostage; eight were killed before security forces killed all seven attackers.",
     draw_mine),
    ("RIYADH", "Saudi coalition hits back as Houthis target Riyadh",
     "The Saudi-led coalition shot down a Houthi missile and drone aimed at Riyadh, then launched a decisive military response.",
     draw_missile),
]

col_w, gap = 322, 13
y0 = 104
for i, (kick, head, summ, draw_fn) in enumerate(LEADS):
    x = 16 + i * (col_w + gap)
    d.text((x, y0), kick, font=font(sans_b, 13), fill=RED)
    draw_fn(x, y0 + 20, col_w, 88)
    yy = para(head, font(serif_b, 18), x, y0 + 116, col_w, 21, max_lines=2)
    para(summ, font(serif, 13), x, yy + 2, col_w, 15, max_lines=3)
    if i < 2:
        d.line([x + col_w + 6, y0, x + col_w + 6, y0 + 196], fill=(200, 200, 200), width=1)
d.line([16, 310, 1008, 310], fill=RULE, width=2)

# ---------------- Medium stories ----------------
MEDIUMS = [
    ("UN chief floats Hormuz deal", "At the Doha Forum, Guterres proposed reopening the Strait of Hormuz in return for the US accepting Iran's civilian enrichment under inspection."),
    ("Trump defends foreign policy at Reagan Library", "President Trump used a speech at the Reagan Library to defend his foreign policy amid electoral setbacks."),
    ("Waltz named press secretary", "Trump named UN ambassador Mike Waltz as his next White House press secretary, starting 1 January 2027."),
    ("China tests satellite missile interception", "Reuters reports China tested a satellite-based missile interception, the first publicly known demonstration of its kind."),
    ("TSMC breaks ground on fifth Arizona fab", "TSMC broke ground on its fifth Arizona chip plant, with President Trump in attendance."),
    ("600,000 Russian troops killed, says UK spy chief", "The UK spy chief said more than 600,000 Russian troops have been killed in Ukraine."),
    ("Democrats seek leverage over Iran war", "Democrats seek leverage over the Iran war in US government shutdown talks."),
    ("Japan eyes $18.8bn household support", "Japan is eyeing household support of up to $18.8 billion a year."),
    ("FBI warns AI is helping hackers", "The FBI warned hackers are increasingly using AI to automate cyberattacks on US targets."),
    ("Record 1.5 million displaced in Haiti", "A record 1.5 million people are displaced in Haiti, the UN migration agency reports."),
    ("Henna wins UNESCO heritage status", "Henna was recognised by UNESCO as Intangible Cultural Heritage, taking India's total to 17."),
    ("Gukesh draws game eight", "D. Gukesh drew the eighth game against Uzbekistan's Javokhir Sindarov at the World Chess Championship."),
]
ICON_COLS = [(178, 34, 34), (24, 54, 96), (34, 120, 70), (150, 90, 20),
             (90, 40, 120), (170, 90, 20), (30, 110, 130), (120, 30, 80),
             (60, 90, 30), (140, 40, 40), (40, 70, 140), (110, 110, 30)]

def icon(x, y, i):
    c = ICON_COLS[i % len(ICON_COLS)]
    d.rectangle([x, y, x + 46, y + 46], fill=c)
    k = i % 4
    if k == 0:
        d.ellipse([x + 10, y + 10, x + 36, y + 36], outline=(255, 255, 255), width=2)
        d.line([x + 10, y + 23, x + 36, y + 23], fill=(255, 255, 255), width=2)
    elif k == 1:
        d.polygon([(x + 23, y + 8), (x + 38, y + 38), (x + 8, y + 38)], outline=(255, 255, 255), width=2)
    elif k == 2:
        for b in range(3):
            d.rectangle([x + 9 + b * 11, y + 34 - b * 8, x + 16 + b * 11, y + 38], fill=(255, 255, 255))
    else:
        d.polygon([(x + 23, y + 7), (x + 28, y + 18), (x + 39, y + 19), (x + 31, y + 27),
                   (x + 34, y + 38), (x + 23, y + 32), (x + 12, y + 38), (x + 15, y + 27),
                   (x + 7, y + 19), (x + 18, y + 18)], fill=(255, 255, 255))

my = 318
for r in range(4):
    for c in range(3):
        i = r * 3 + c
        x = 16 + c * (col_w + gap)
        y = my + r * 66
        icon(x, y, i)
        tx = x + 54
        yy = para(MEDIUMS[i][0], font(sans_b, 13), tx, y, col_w - 54, 15, max_lines=2)
        para(MEDIUMS[i][1], font(serif, 11), tx, yy, col_w - 54, 13, max_lines=2)
d.line([16, 586, 1008, 586], fill=RULE, width=2)

# ---------------- Numbered list (32) ----------------
LIST = [
    "Fort Hood shooter Nidal Hasan executed by firing squad in Texas.",
    "Iran says the F-16 lost near Hormuz was hit by US friendly fire.",
    "Saudi Arabia accuses Houthis of a port attack at Farasan; limited damage, no injuries.",
    "Gaza flooding raises health risks for families in tents.",
    "Guterres condemns West Bank church attacks, UN reports.",
    "First Ebola vaccine trial doses given, UN reports.",
    "Yemen water crisis deepens, UN reports.",
    "Lebanon: UN's Turk urges accountability over Israel 'crimes against humanity'.",
    "Kim to visit China at Xi's invitation.",
    "Vietnam rail rescue gets old friends back on track.",
    "India and Canada review progress on trade pact talks ahead of Modi's 11-12 December visit.",
    "Modi attends police chiefs' conference in Tirupati.",
    "India secures 52nd place in first India-chaired governance index.",
    "Indonesia showcases a $194bn investment pipeline at the New Asia Forum in Bali.",
    "China stages its largest air force exercise.",
    "Taiwan premier Cho refuses countersignature for an 11th time over NT$1 trillion in spending.",
    "Carney blasts World Aquatics move to strip Canada of events.",
    "Vatican report: many nuns and friars abused by superiors.",
    "Washington state judge halts voter-approved ban on transgender girls in school sports.",
    "Corgis in Christmas jumpers stroll London honouring the late Queen Elizabeth II.",
    "South Korea cuts ex-president's jail term over drone flights to the North.",
    "Europe calls for stronger cybersecurity against AI.",
    "KL Rahul named India's ODI vice-captain for the Sri Lanka series.",
    "Baroda face Andhra in the Syed Mushtaq Ali Trophy final in Nagpur today.",
    "Pakistan beat India by 48 runs in the Asia Cup Rising Stars; Tilak Varma's 100 in vain.",
    "Real Madrid hand captain Federico Valverde a long-term contract extension.",
    "SpaceX pushes its Eutelsat satellite launch to Monday.",
    "India and Angola sign seven agreements after a joint commission meeting.",
    "Delimitation expands Parliament, reports the Sunday Guardian.",
    "After 134 years, six Indigenous people who died in Paris' 'human zoo' head home.",
    "UK selects Quantinuum to advance fault-tolerant quantum computing.",
    "The Pentagon may spend $1bn just to plug into Elon Musk's network.",
]
d.text((16, 594), "THE DAY IN 32 STORIES", font=font(sans_b, 15), fill=BLUE)
ly = 616
list_font = font(sans, 10)
num_font = font(sans_b, 10)
for col in range(2):
    x = 16 + col * 330
    y = ly
    for j in range(16):
        idx = col * 16 + j
        lines = wrap(LIST[idx], list_font, 300)
        lines = lines[:2]
        d.text((x, y), f"{idx + 1}.", font=num_font, fill=RED)
        yy = y
        for ln in lines:
            d.text((x + 24, yy), ln, font=list_font, fill=INK)
            yy += 12
        y = yy + 1
    # last column bottom check
d.line([676, 594, 676, 1000], fill=(200, 200, 200), width=1)

# ---------------- World map ----------------
mx, my2, mw, mh = 688, 594, 320, 232
d.text((mx, 594), "WORLD MAP", font=font(sans_b, 15), fill=BLUE)
d.rectangle([mx, my2 + 22, mx + mw, my2 + mh], fill=(225, 235, 245), outline=RULE)
def proj(lon, lat):
    px = mx + (lon + 180) / 360 * mw
    py = (my2 + 22) + (72 - lat) / 130 * mh
    return (px, py)
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-70, 62), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 29),
     (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    # South America
    [(-79, 9), (-62, 10), (-52, 5), (-35, -8), (-40, -22), (-48, -28), (-58, -38),
     (-65, -45), (-70, -54), (-73, -37), (-70, -20), (-77, -12), (-81, -4), (-79, 9)],
    # Africa
    [(-6, 35), (10, 37), (20, 32), (32, 31), (43, 12), (51, 11), (48, -1),
     (40, -12), (36, -26), (28, -33), (18, -35), (12, -18), (9, -1), (-8, 4),
     (-17, 15), (-17, 21), (-10, 30), (-6, 35)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 49), (5, 58), (10, 62), (18, 70), (30, 70),
     (40, 68), (55, 69), (70, 73), (90, 75), (110, 77), (130, 72), (160, 70),
     (178, 66), (162, 60), (142, 52), (140, 40), (127, 35), (122, 30), (110, 20),
     (105, 9), (100, 6), (95, 16), (90, 22), (80, 13), (77, 8), (72, 20),
     (66, 25), (57, 26), (52, 28), (48, 30), (44, 29), (40, 22), (39, 16),
     (35, 28), (30, 36), (22, 40), (12, 44), (3, 43), (-2, 37), (-10, 36)],
    # Australia
    [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19), (150, -23),
     (153, -27), (150, -37), (140, -38), (130, -32), (124, -33), (115, -35), (114, -22)],
]
for poly in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=(196, 208, 186), outline=(120, 130, 120))
PINS = [
    ("Fujian", 118, 26, 22, 2), ("Reko Diq", 62, 29, -60, -55),
    ("Riyadh", 47, 25, -70, 30), ("Sanaa", 44, 15, -42, 44), ("Farasan", 42, 17, -85, 30),
    ("Doha", 51, 25, 55, -50), ("Hormuz", 56, 27, 38, 28), ("Gaza", 34, 31, -88, -8),
    ("Washington", -77, 39, -70, -12), ("London", 0, 51, -46, -14),
    ("New Delhi", 77, 29, 24, 52), ("Tirupati", 79, 14, 45, 45),
    ("Nagpur", 79, 21, -38, 38), ("Tokyo", 140, 36, 0, -40),
    ("Taipei", 121, 25, 20, 20), ("Bali", 115, -8, -16, 10),
    ("Seoul", 127, 38, 14, -17), ("Ottawa", -76, 45, -30, 10),
    ("Paris", 2, 49, -50, 14), ("Port-au-Prince", -72, 19, -62, 6),
    ("Beirut", 35, 34, 8, -4), ("Beijing", 116, 40, -44, -14),
    ("Kyiv", 30, 50, -40, 10), ("Moscow", 38, 56, 6, -14),
]
pin_font = font(sans_b, 8)
for name, lon, lat, dx, dy in PINS:
    px, py = proj(lon, lat)
    lx, ly = px + dx, py + dy
    if abs(dx) > 12 or abs(dy) > 12:
        d.line([px, py, lx + 2, ly + 4], fill=(150, 150, 150), width=1)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
    d.text((lx, ly), name, font=pin_font, fill=(120, 10, 10))

# ---------------- Date check + sources ----------------
dy = 838
d.rectangle([mx, dy, mx + mw, dy + 52], fill=(255, 244, 200), outline=RED, width=2)
d.text((mx + mw // 2, dy + 6), "DATE CHECK", font=font(sans_b, 14), fill=RED, anchor="ma")
d.text((mx + mw // 2, dy + 26), "Sunday 6 December 2026", font=font(serif_b, 16), fill=INK, anchor="ma")
d.text((mx, 904), "Sources: Reuters, AP, AFP, BBC, Al Jazeera, CNN,",
       font=font(sans, 11), fill=GREY)
d.text((mx, 920), "The Guardian, UN News.", font=font(sans, 11), fill=GREY)
d.text((mx, 944), "48 stories: 3 leads, 12 mediums, 32 in brief.",
       font=font(sans_b, 11), fill=BLUE)
d.text((16, 1000), "THE WORLD TODAY  |  Sunday 6 December 2026  |  48 stories from around the world",
       font=font(sans, 11), fill=GREY)

img.save(os.path.join(BASE, "entry.png"), optimize=True)
print("saved", os.path.join(BASE, "entry.png"))
