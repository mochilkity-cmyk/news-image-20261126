#!/usr/bin/env python3
"""Draw entry.png: one 1024x1024 image summing up the world news of
Thursday 26 November 2026. Six story cards under a newspaper masthead,
plus an "also in the news" strip. Deterministic: no timestamps, no
randomness, fixed layout and fonts.

Stories (all reported on Thursday 26 November 2026; sources: One Turn
day page 2026-11-26, Algenom Daily Briefing 26 Nov 2026, AP via LA Post,
Reuters via Zark News, BBC/Guardian/CNBC via One Turn):
  1. US proposes new tariffs on 14 trading partners
  2. Drone attack kills two Italian technicians in Kuwait; Iran denies role
  3. Spain's Pablo Hernandez de Cos picked to lead the ECB
  4. Houthi strike hits Saudi Arabia's Jazan refinery
  5. DR Congo Ebola cases pass 12,000
  6. Storms disrupt US Thanksgiving; Macy's parade postponed
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232, 255)      # warm newsprint cream
CARD = (255, 253, 246, 255)       # card white
INK = (20, 33, 61, 255)           # deep navy ink
NAVY = (16, 28, 54, 255)          # masthead navy
RED = (178, 34, 34, 255)          # accent red
GREY = (90, 90, 84, 255)          # body grey
LINE = (216, 208, 184, 255)       # card border
CREAM = (247, 243, 232, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_BOLD = font("DejaVuSerif-Bold.ttf", 47)
SERIF = font("DejaVuSerif.ttf", 21)
SANS_BOLD = font("DejaVuSans-Bold.ttf", 25)
SANS = font("DejaVuSans.ttf", 18)
SANS_SMALL = font("DejaVuSans.ttf", 16)
TAG = font("DejaVuSans-Bold.ttf", 14)
MAST_SUB = font("DejaVuSans-Bold.ttf", 19)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_chart(d, x, y, s, col):
    # bar chart with a rising trend line: trade / tariffs
    d.line([x + 4, y + s - 6, x + s - 4, y + s - 6], fill=col, width=4)
    d.line([x + 4, y + s - 6, x + 4, y + 4], fill=col, width=4)
    bars = [(0.18, 0.45), (0.42, 0.65), (0.66, 0.85)]
    for fx, fh in bars:
        bx = x + s * fx
        bw = s * 0.16
        d.rectangle([bx, y + s - 6 - s * fh, bx + bw, y + s - 6], fill=col)
    d.line([(x + s * 0.1, y + s * 0.55), (x + s * 0.5, y + s * 0.32),
            (x + s * 0.9, y + s * 0.12)], fill=RED, width=4)


def draw_drone(d, x, y, s, col):
    # quadcopter drone seen from above
    cx, cy = x + s // 2, y + s // 2
    d.rectangle([cx - s * 0.16, cy - s * 0.1, cx + s * 0.16, cy + s * 0.1],
                fill=col)
    d.ellipse([cx - s * 0.07, cy - s * 0.07, cx + s * 0.07, cy + s * 0.07],
              fill=PAPER)
    for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        rx, ry = cx + sx * s * 0.34, cy + sy * s * 0.3
        d.line([cx, cy, rx, ry], fill=col, width=3)
        d.ellipse([rx - s * 0.13, ry - s * 0.05, rx + s * 0.13, ry + s * 0.05],
                  outline=col, width=3)


def draw_bank(d, x, y, s, col):
    # central bank: pediment, columns, steps
    d.polygon([(x + 2, y + s * 0.28), (x + s / 2, y + 2),
               (x + s - 2, y + s * 0.28)], outline=col, width=4)
    d.rectangle([x + 2, y + s * 0.3, x + s - 2, y + s * 0.38], fill=col)
    for i in range(3):
        cx = x + s * (0.22 + 0.28 * i)
        d.rectangle([cx - 5, y + s * 0.42, cx + 5, y + s * 0.82], fill=col)
    d.rectangle([x + 2, y + s * 0.84, x + s - 2, y + s * 0.92], fill=col)
    d.rectangle([x, y + s * 0.94, x + s, y + s], fill=col)


def draw_flame(d, x, y, s, col):
    pts = [(x + s * 0.5, y),
           (x + s * 0.85, y + s * 0.45),
           (x + s, y + s * 0.75),
           (x + s * 0.72, y + s),
           (x + s * 0.28, y + s),
           (x, y + s * 0.75),
           (x + s * 0.15, y + s * 0.45)]
    d.polygon(pts, fill=col)
    d.ellipse([x + s * 0.36, y + s * 0.55, x + s * 0.64, y + s * 0.85],
              fill=PAPER)


def draw_virus(d, x, y, s, col):
    # virus: spiked circle
    cx, cy, r = x + s // 2, y + s // 2, s * 0.3
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        x2, y2 = cx + (r + s * 0.14) * math.cos(a), cy + (r + s * 0.14) * math.sin(a)
        d.line([x1, y1, x2, y2], fill=col, width=4)
        d.ellipse([x2 - 4, y2 - 4, x2 + 4, y2 + 4], fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.ellipse([cx - r * 0.35, cy - r * 0.4, cx + r * 0.1, cy - r * 0.05],
              fill=PAPER)


def draw_storm(d, x, y, s, col):
    # storm cloud with rain and a lightning bolt
    d.ellipse([x + s * 0.05, y + s * 0.1, x + s * 0.5, y + s * 0.5], fill=col)
    d.ellipse([x + s * 0.35, y, x + s * 0.8, y + s * 0.45], fill=col)
    d.ellipse([x + s * 0.6, y + s * 0.15, x + s * 0.98, y + s * 0.5], fill=col)
    d.rectangle([x + s * 0.05, y + s * 0.32, x + s * 0.98, y + s * 0.52],
                fill=col)
    for i, fx in enumerate([0.2, 0.5, 0.8]):
        rx = x + s * fx
        d.line([rx, y + s * 0.6, rx - 6, y + s * 0.78], fill=col, width=4)
    d.polygon([(x + s * 0.52, y + s * 0.6), (x + s * 0.38, y + s * 0.88),
               (x + s * 0.5, y + s * 0.88), (x + s * 0.42, y + s),
               (x + s * 0.62, y + s * 0.72), (x + s * 0.5, y + s * 0.72)],
              fill=RED)


ICONS = {
    "chart": draw_chart,
    "drone": draw_drone,
    "bank": draw_bank,
    "flame": draw_flame,
    "virus": draw_virus,
    "storm": draw_storm,
}

# (icon, accent colour, tag, headline, body)
STORIES = [
    ("chart", (31, 120, 94, 255), "TRADE  ·  WASHINGTON",
     "US PROPOSES TARIFFS ON 14 PARTNERS",
     "Washington proposes new duties on goods from 14 trading "
     "partners, citing excess factory capacity; China and the EU "
     "push back."),
    ("drone", (178, 34, 34, 255), "CONFLICT  ·  KUWAIT",
     "DRONE ATTACK KILLS TWO IN KUWAIT",
     "Two Italian technicians die in a drone strike on a Kuwaiti "
     "military site; Kuwait blames Iran, Tehran denies any role."),
    ("bank", (24, 96, 150, 255), "ECONOMY  ·  BRUSSELS",
     "SPAIN'S DE COS TO LEAD THE ECB",
     "Eurozone leaders pick former Bank of Spain chief Pablo "
     "Hernandez de Cos to succeed Christine Lagarde in "
     "February 2027."),
    ("flame", (198, 84, 20, 255), "CONFLICT  ·  SAUDI ARABIA",
     "HOUTHI STRIKE HITS SAUDI REFINERY",
     "An attack on the Jazan refinery kills a Nepali worker and "
     "starts a fire; Saudi Arabia says it hit 50 Houthi targets."),
    ("virus", (96, 60, 140, 255), "HEALTH  ·  DR CONGO",
     "EBOLA PASSES 12,000 IN CONGO",
     "Confirmed cases top 12,000 with about 5,900 deaths — the "
     "second-largest outbreak on record."),
    ("storm", (60, 90, 120, 255), "WEATHER  ·  NEW YORK",
     "STORM HALTS THANKSGIVING PARADE",
     "Storms cut power to 800,000 on Thanksgiving; Macy's "
     "postpones its 100th parade to Saturday, a first in its "
     "history."),
]

ALSO = ("ALSO IN THE NEWS:  Cairo tanker fire kills 31; driver detained "
        "·  Judges suggest dropping Netanyahu bribery charge  ·  "
        "Israeli strikes kill Hamas officials in Gaza  ·  Nasdaq nears "
        "bear market in AI sell-off")


def draw_card(d, x, y, w, h, story):
    icon, accent, tag, headline, body = story
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + 9, y + h], fill=accent)
    ix, iy, isize = x + 26, y + 20, 58
    ICONS[icon](d, ix, iy, isize, accent)
    hx = x + 104
    hw = x + w - 18 - hx
    lines = wrap(d, headline, SANS_BOLD, hw)[:2]
    ty = y + 22
    for ln in lines:
        d.text((hx, ty), ln, font=SANS_BOLD, fill=INK)
        ty += 30
    by = y + 96
    for ln in wrap(d, body, SANS, w - 44)[:3]:
        d.text((x + 24, by), ln, font=SANS, fill=GREY)
        by += 24
    d.text((x + 24, y + h - 30), tag, font=TAG, fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([28, 28, 996, 168], fill=NAVY)
    d.rectangle([28, 28, 996, 168], outline=INK, width=2)
    d.text((52, 44), "THURSDAY 26 NOVEMBER 2026", font=SERIF_BOLD,
           fill=CREAM)
    d.text((52, 108), "THE WORLD IN ONE PICTURE  —  SIX STORIES FROM THURSDAY",
           font=MAST_SUB, fill=(214, 178, 94, 255))
    d.rectangle([28, 176, 996, 182], fill=RED)

    # Story cards: 2 columns x 3 rows
    cw, ch, gap = 476, 232, 14
    x0, y0 = 28, 196
    for i, story in enumerate(STORIES):
        cx = x0 + (i % 2) * (cw + gap)
        cy = y0 + (i // 2) * (ch + gap)
        draw_card(d, cx, cy, cw, ch, story)

    # Also-in-the-news strip
    fy = y0 + 3 * ch + 2 * gap + 12
    d.rectangle([28, fy, 996, fy + 78], fill=CARD, outline=LINE, width=2)
    d.rectangle([28, fy, 37, fy + 78], fill=RED)
    by = fy + 10
    for ln in wrap(d, ALSO, SANS_SMALL, 996 - 28 - 30 - 24)[:3]:
        d.text((52, by), ln, font=SANS_SMALL, fill=INK)
        by += 22

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
