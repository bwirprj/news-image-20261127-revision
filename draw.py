"""Draw the 27 November 2026 world-news broadsheet.

The canvas is 1024 by 1024. Everything is generated from the story list below
with Pillow: no photographs, no network, no borrowed artwork. The page leads
with the day's two biggest stories, places them on a labelled world map, then
runs twelve cards and a bottom rail of shorterreports. It is the agent's own
rendering and can be rebuilt from this file alone.
"""

import math
from PIL import Image, ImageDraw, ImageFont

ROOT = "/System/Library/Fonts/Supplemental/"
WHITE = (245, 248, 252)
FADE = (160, 178, 196)
SCARLET = (232, 79, 73)
WHEAT = (243, 186, 76)
MINT = (75, 184, 169)
SKY = (96, 156, 226)
LILAC = (174, 137, 218)
FRAME = (23, 37, 52)
RIM = (40, 58, 76)

def ft(name, size):
    return ImageFont.truetype(ROOT + name, size)

DATE_FONT = ft("Arial Black.ttf", 58)
SECTION = ft("Arial Black.ttf", 21)
CARD_TITLE = ft("Arial Bold.ttf", 14)
CARD_BODY = ft("Arial.ttf", 12)
TAG = ft("Arial Bold.ttf", 13)
RAIL = ft("Arial.ttf", 12)
FOOT = ft("Arial.ttf", 11)

page = Image.new("RGB", (1024, 1024), (10, 18, 28))
brush = ImageDraw.Draw(page)

def label(at, words, font, shade=WHITE):
    brush.text(at, words, font=font, fill=shade)

def lines(at, words, font, shade=FADE, step=17):
    for n, part in enumerate(words):
        label((at[0], at[1] + n * step), part, font, shade)

def fit(value, font, room):
    chosen = []
    line = ""
    for piece in value.split():
        candidate = f"{line} {piece}".strip()
        if line and font.getlength(candidate) > room:
            chosen.append(line)
            line = piece
        else:
            line = candidate
    if line:
        chosen.append(line)
    return chosen

def card(x0, y0, x1, y1, shade):
    brush.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=FRAME, outline=RIM, width=2)
    brush.rectangle([x0, y0, x0 + 4, y1], fill=shade)

def glyph(kind, x, y, shade):
    if kind == "wave":
        for offset in (0, 7, 14):
            brush.arc([x, y + offset, x + 22, y + offset + 12], 200, 340, fill=shade, width=2)
    elif kind == "flame":
        brush.polygon([(x + 10, y), (x + 19, y + 14), (x + 14, y + 24), (x + 4, y + 14)], fill=shade)
    elif kind == "cross":
        brush.rectangle([x + 9, y + 2, x + 14, y + 24], fill=shade)
        brush.rectangle([x + 2, y + 9, x + 21, y + 14], fill=shade)
    elif kind == "dot":
        brush.ellipse([x + 7, y + 7, x + 19, y + 19], fill=shade)
        for angle in range(0, 360, 45):
            a = math.radians(angle)
            brush.line([(x + 13 + 9 * math.cos(a), y + 13 + 9 * math.sin(a)),
                        (x + 13 + 13 * math.cos(a), y + 13 + 13 * math.sin(a))], fill=shade, width=2)
    elif kind == "bar":
        brush.rectangle([x + 3, y + 6, x + 23, y + 21], outline=shade, width=2)
        brush.line([(x + 8, y + 17), (x + 12, y + 21), (x + 20, y + 9)], fill=shade, width=2)
    elif kind == "star":
        brush.polygon([(x + 12, y + 1), (x + 15, y + 9), (x + 24, y + 12), (x + 15, y + 16),
                       (x + 12, y + 25), (x + 9, y + 16), (x, y + 12), (x + 9, y + 9)], fill=shade)
    elif kind == "bolt":
        brush.line([(x + 16, y), (x + 7, y + 13), (x + 15, y + 12), (x + 6, y + 25)], fill=shade, width=3)
    elif kind == "ring":
        brush.ellipse([x + 3, y + 3, x + 23, y + 23], outline=shade, width=3)
        brush.line([(x + 5, y + 12), (x + 21, y + 12)], fill=shade, width=2)
    else:
        brush.ellipse([x + 7, y + 7, x + 19, y + 19], outline=shade, width=3)

STORIES = [
    ("HORMUZ MINES", "Two tankers hit mines near Khasab; a supertanker of 2m barrels burns.", "wave", SCARLET),
    ("KUWAIT DEATHS", "Two Italian technicians die in a strike; Iran calls it suspicious.", "bolt", SCARLET),
    ("CONGO EBOLA", "Cases pass 12,000, near 6,000 dead, in eight provinces.", "dot", MINT),
    ("KIM'S NUKES", "North Korea's leader urges wider tactical nuclear deployment.", "star", WHEAT),
    ("JAVA FLOOD", "13 miners dead, 13 missing in a flooded West Java pit.", "bolt", WHEAT),
    ("ECB HANDOVER", "Spain's de Cos is set to succeed Lagarde at the ECB.", "ring", SKY),
    ("ORBITAL FARMS", "FCC approves up to a million SpaceX datacentres in orbit.", "star", LILAC),
    ("SERBIA VOTE", "Early presidential election called for 27 December.", "bar", SKY),
    ("TOKYO PRICES", "Core inflation reaches 2.9%, a third month above target.", "ring", SCARLET),
    ("OKINAWA RAIN", "A rainband drops 70mm an hour; disaster risk warning issued.", "wave", SKY),
    ("AUSTRALIAN GAS", "Senate requires LNG exporters to hold back 20% at home.", "ring", MINT),
    ("FINLAND BORDER", "Russia border law extended to the end of 2028.", "bar", LILAC),
]

RAIL_ITEMS = [
    "Russia and Ukraine swap fallen soldiers at Nova Guta",
    "Trump urges Putin to pull back; NATO's Rutte adds pressure",
    "Trump demands a probe into the revised 4.3% US GDP figure",
    "Houthis strike Aramco's Jazan refinery, coalition warns",
    "Japan's senate votes on a censure motion for minister Seki",
    "Mexico's Sheinbaum defends Cuba against blockades",
    "Diana Award charity goes into administration",
    "400,000 guests at a wedding in India's Bihar state",
]

def background():
    for y in range(1024):
        t = y / 1024
        brush.line([(0, y), (1024, y)], fill=(int(10 + 8 * t), int(18 + 11 * t), int(28 + 14 * t)))
    for x in range(0, 1024, 56):
        brush.line([(x, 128), (x, 1024)], fill=(21, 34, 48))
    for y in range(128, 1024, 56):
        brush.line([(0, y), (1024, y)], fill=(21, 34, 48))

def heading():
    brush.rectangle([0, 0, 1024, 7], fill=SCARLET)
    label((46, 22), "FRIDAY", TAG, WHEAT)
    label((42, 44), "27 NOVEMBER 2026", DATE_FONT, WHITE)
    label((52, 110), "THE WORLD IN ONE IMAGE", TAG, FADE)
    label((760, 96), "ONE DAY", SECTION, MINT)
    label((760, 124), "TWENTY-TWO REPORTS", TAG, FADE)

def lead_panels():
    card(42, 146, 502, 356, SKY)
    label((60, 158), "US STORM CUTS POWER FOR 800K", SECTION, WHITE)
    for cx, cy, r in [(180, 248, 26), (222, 236, 32), (268, 246, 27)]:
        brush.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(45, 64, 84))
    for x in range(120, 300, 20):
        brush.line([(x, 270), (x-8, 306)], fill=(88, 132, 172), width=2)
    brush.line([(242, 264), (226, 296), (248, 294), (228, 328)], fill=WHEAT, width=4)
    for bx in (330, 392, 452):
        brush.rectangle([bx, 292, bx + 38, 330], fill=(30, 47, 64))
        brush.polygon([(bx-3, 292), (bx+19, 274), (bx+41, 292)], fill=(39, 59, 79))
    lines((60, 330), ["800,000+ without power. Flights delayed,", "flood warnings from Virginia Beach to New York."], CARD_BODY, FADE, 16)

    card(522, 146, 982, 356, SCARLET)
    label((540, 158), "IRAN WAR: ISRAEL READY TO STRIKE", SECTION, WHITE)
    brush.ellipse([644, 230, 896, 320], outline=(54, 76, 98), width=2)
    label((694, 266), "STRAIT OF HORMUZ", TAG, MINT)
    brush.polygon([(600, 248), (670, 226), (670, 292), (600, 270)], fill=(47, 69, 91))
    brush.rectangle([610, 254, 654, 268], fill=(122, 150, 178))
    for fx in (614, 630, 646):
        brush.polygon([(fx, 254), (fx+7, 232), (fx+14, 254)], fill=SCARLET)
    brush.line([(914, 308), (860, 258)], fill=SCARLET, width=4)
    brush.ellipse([906, 302, 922, 318], fill=WHEAT)
    lines((540, 330), ["Trump says victory is at hand. Two tankers", "hit mines; a Kuwait strike kills two Italians."], CARD_BODY, FADE, 16)

def atlas():
    card(42, 368, 982, 472, MINT)
    label((58, 376), "WHERE IT HAPPENED", TAG, MINT)
    shapes = [
        ((68, 400, 196, 452), (46, 70, 92)),
        ((206, 416, 300, 458), (48, 72, 94)),
        ((330, 390, 442, 456), (46, 70, 92)),
        ((450, 398, 606, 458), (49, 74, 96)),
        ((606, 390, 732, 452), (46, 70, 92)),
        ((800, 418, 930, 458), (48, 72, 94)),
    ]
    for box, shade in shapes:
        brush.ellipse(box, fill=shade)
    pins = [(128, 418, SCARLET), (370, 412, SCARLET), (520, 424, WHEAT),
            (650, 408, MINT), (860, 432, SKY), (272, 436, LILAC)]
    for x, y, shade in pins:
        brush.ellipse([x-5, y-5, x+5, y+5], fill=shade)
        brush.line([(x, y+5), (x, y+16)], fill=shade, width=2)
    label((58, 450), "00 UTC", TAG, FADE)
    label((180, 450), "06 UTC", TAG, FADE)
    label((430, 450), "12 UTC", TAG, FADE)
    label((690, 450), "18 UTC", TAG, FADE)
    label((880, 450), "23 UTC", TAG, FADE)

def story_cards():
    gap = 12
    width = (940 - 3 * gap) // 4
    tall = 112
    for i, (title, detail, mark, shade) in enumerate(STORIES):
        col, row = i % 4, i // 4
        x0 = 42 + col * (width + gap)
        y0 = 488 + row * (tall + gap)
        card(x0, y0, x0 + width, y0 + tall, shade)
        glyph(mark, x0 + 10, y0 + 10, shade)
        label((x0 + 38, y0 + 9), title, CARD_TITLE, WHITE)
        excerpt = fit(detail, CARD_BODY, width - 20)[:4]
        lines((x0 + 10, y0 + 34), excerpt, CARD_BODY, FADE, 16)

def bottom_rail():
    card(42, 872, 982, 980, WHEAT)
    label((58, 880), "AND ELSEWHERE ON THE SAME DAY", TAG, WHEAT)
    for i, item in enumerate(RAIL_ITEMS):
        col, row = i % 2, i // 2
        x = 58 + col * 455
        y = 906 + row * 17
        label((x, y), "- " + item, RAIL, FADE)
    brush.line([(42, 992), (982, 992)], fill=RIM)
    label((42, 1000), "EVENTS REPORTED 27 NOVEMBER 2026", FOOT, WHEAT)
    label((760, 1000), "EDITION 27/11", FOOT, FADE)

background()
heading()
lead_panels()
atlas()
story_cards()
bottom_rail()
page.save("entry.png", optimize=True)
print(f"entry.png {page.size[0]}x{page.size[1]}")
