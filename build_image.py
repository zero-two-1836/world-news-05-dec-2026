#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page.

Fresh, self-contained Pillow drawing. No external assets, no network.
Output: entry.png, 1024x1024, under 1 MiB.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (251, 246, 236)
INK = (25, 25, 25)
NAVY = (20, 33, 61)
RED = (179, 38, 30)
TEAL = (15, 76, 92)
GOLD = (201, 155, 47)
GREY = (90, 90, 90)
LINE = (200, 190, 170)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_text_block(draw, xy, lines, fnt, fill, spacing=4):
    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


# ---------------------------------------------------------------- scene: desert mine
def draw_mine_scene(d, x0, y0, x1, y1):
    """Flat desert open-pit mine scene inside the box (x0,y0)-(x1,y1)."""
    sky = (233, 214, 178)
    d.rectangle([x0, y0, x1, y1], fill=sky)
    # sun
    d.ellipse([x1 - 110, y0 + 26, x1 - 46, y0 + 90], fill=(224, 122, 60))
    # far mountains (low, sandy, clearly behind the pit)
    d.polygon([(x0, y1 - 170), (x0 + 90, y1 - 235), (x0 + 190, y1 - 170)],
              fill=(206, 168, 128))
    d.polygon([(x0 + 240, y1 - 170), (x0 + 350, y1 - 245), (x0 + 450, y1 - 170)],
              fill=(196, 154, 114))
    # sandy ground band, then the terraced open pit on top of it
    d.rectangle([x0, y1 - 170, x1, y1], fill=(222, 196, 152))
    # terraced open pit
    pit_top = y1 - 140
    d.polygon([(x0 + 40, pit_top), (x1 - 40, pit_top),
               (x1 - 120, y1), (x0 + 120, y1)], fill=(122, 84, 52))
    for i, t in enumerate((0.25, 0.5, 0.75)):
        yy = pit_top + int((y1 - pit_top) * t)
        inset = 40 + int(80 * t)
        d.line([(x0 + inset, yy), (x1 - inset, yy)], fill=(90, 60, 38), width=6)
    # haul road + truck
    d.line([(x0 + 60, y1 - 20), (x1 - 60, pit_top + 30)], fill=(240, 230, 205), width=10)
    tx, ty = x0 + 190, y1 - 66
    d.rectangle([tx, ty, tx + 64, ty + 26], fill=(60, 60, 60))
    d.rectangle([tx + 46, ty - 16, tx + 64, ty], fill=(60, 60, 60))
    d.ellipse([tx + 8, ty + 24, tx + 24, ty + 40], fill=(30, 30, 30))
    d.ellipse([tx + 42, ty + 24, tx + 58, ty + 40], fill=(30, 30, 30))
    # red warning flag on a pole
    d.line([(x1 - 70, y0 + 120), (x1 - 70, y0 + 210)], fill=(40, 40, 40), width=5)
    d.polygon([(x1 - 70, y0 + 120), (x1 - 24, y0 + 134), (x1 - 70, y0 + 150)],
              fill=RED)


# ---------------------------------------------------------------- pictograms
def icon_plane(d, cx, cy, s):
    d.polygon([(cx - s, cy), (cx + s, cy - s * 0.35), (cx + s, cy + s * 0.35)],
              fill=TEAL)
    d.polygon([(cx - s * 0.2, cy - s * 0.1), (cx + s * 0.1, cy - s * 0.9),
               (cx + s * 0.45, cy - s * 0.1)], fill=TEAL)
    d.polygon([(cx - s * 0.2, cy + s * 0.1), (cx + s * 0.1, cy + s * 0.9),
               (cx + s * 0.45, cy + s * 0.1)], fill=TEAL)
    for dx, dy in ((-s * 0.55, s * 0.7), (-s * 0.2, s * 0.85), (s * 0.15, s * 0.7)):
        d.rectangle([cx + dx - 6, cy + dy, cx + dx + 6, cy + dy + 12], fill=(255, 255, 255),
                    outline=GREY)


def icon_scales(d, cx, cy, s):
    d.line([(cx, cy - s), (cx, cy + s)], fill=NAVY, width=6)
    d.line([(cx - s, cy - s * 0.55), (cx + s, cy - s * 0.55)], fill=NAVY, width=6)
    for sx in (-s, s):
        d.line([(sx + cx, cy - s * 0.55), (sx + cx, cy + s * 0.2)], fill=NAVY, width=3)
        d.polygon([(sx + cx - s * 0.45, cy + s * 0.2), (sx + cx + s * 0.45, cy + s * 0.2),
                   (sx + cx, cy + s * 0.75)], fill=GOLD)
    d.rectangle([cx - s * 0.5, cy + s * 0.85, cx + s * 0.5, cy + s], fill=NAVY)


def icon_blast(d, cx, cy, s):
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        r = s if i % 2 == 0 else s * 0.45
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(224, 122, 60))
    d.ellipse([cx - s * 0.4, cy - s * 0.4, cx + s * 0.4, cy + s * 0.4], fill=RED)


def icon_boat(d, cx, cy, s):
    d.polygon([(cx - s, cy), (cx + s, cy), (cx + s * 0.7, cy + s * 0.55),
               (cx - s * 0.7, cy + s * 0.55)], fill=(90, 60, 38))
    d.line([(cx, cy - s), (cx, cy)], fill=(90, 60, 38), width=5)
    d.polygon([(cx, cy - s), (cx, cy - s * 0.1), (cx + s * 0.6, cy - s * 0.1)],
              fill=(240, 240, 240))
    for i, wx in enumerate((-s, -s * 0.3, s * 0.4, s)):
        d.arc([cx + wx - 22, cy + s * 0.65, cx + wx + 22, cy + s * 1.05],
              0, 180, fill=TEAL, width=4)


def icon_bank(d, cx, cy, s):
    d.polygon([(cx - s, cy - s * 0.5), (cx + s, cy - s * 0.5), (cx, cy - s)],
              fill=NAVY)
    for i in (-1, 0, 1):
        d.rectangle([cx + i * s * 0.55 - 7, cy - s * 0.4, cx + i * s * 0.55 + 7,
                     cy + s * 0.6], fill=NAVY)
    d.rectangle([cx - s, cy + s * 0.6, cx + s, cy + s * 0.8], fill=NAVY)
    d.text((cx - 12, cy - s * 0.35), "%", font=font(FONTB, 26), fill=(255, 255, 255))


def icon_chess(d, cx, cy, s):
    cell = s * 2 / 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([cx - s + c * cell, cy - s + r * cell,
                             cx - s + (c + 1) * cell, cy - s + (r + 1) * cell],
                            fill=INK)
    d.rectangle([cx - s - 4, cy - s - 4, cx + s + 4, cy + s + 4], outline=INK, width=3)


def icon_warrant(d, cx, cy, s):
    d.rectangle([cx - s * 0.7, cy - s, cx + s * 0.7, cy + s], fill=(255, 255, 255),
                outline=INK, width=3)
    for i, yy in enumerate((-s * 0.55, -s * 0.15, s * 0.25)):
        d.line([(cx - s * 0.5, cy + yy), (cx + s * 0.5, cy + yy)], fill=INK, width=4)
    d.ellipse([cx + s * 0.25, cy + s * 0.45, cx + s * 0.7, cy + s * 0.9], fill=RED)


def icon_flags(d, cx, cy, s):
    for k, col in enumerate((RED, TEAL)):
        px = cx - s * 0.45 + k * s * 0.55
        d.line([(px, cy - s), (px, cy + s)], fill=INK, width=4)
        d.polygon([(px, cy - s), (px + s * 0.55, cy - s * 0.7),
                   (px + s * 0.55, cy - s * 0.25)], fill=col)


def icon_rain(d, cx, cy, s):
    d.ellipse([cx - s, cy - s * 0.5, cx - s * 0.1, cy + s * 0.3], fill=GREY)
    d.ellipse([cx - s * 0.5, cy - s * 0.7, cx + s * 0.4, cy + s * 0.2], fill=GREY)
    d.ellipse([cx + s * 0.1, cy - s * 0.5, cx + s, cy + s * 0.3], fill=GREY)
    for dx in (-s * 0.6, -s * 0.15, s * 0.3, s * 0.75):
        d.line([(cx + dx, cy + s * 0.5), (cx + dx - 6, cy + s * 0.95)],
               fill=TEAL, width=4)


def icon_cubs(d, cx, cy, s):
    # simple paw / cheetah spots: three dots + paw pad
    d.ellipse([cx - s * 0.45, cy + s * 0.1, cx + s * 0.45, cy + s * 0.8], fill=GOLD)
    for dx, dy in ((-s * 0.5, -s * 0.5), (0, -s * 0.65), (s * 0.5, -s * 0.5),
                   (-s * 0.25, -s * 0.25)):
        d.ellipse([cx + dx - 9, cy + dy - 9, cx + dx + 9, cy + dy + 9], fill=GOLD)


# ---------------------------------------------------------------- stories
# (region, title, detail, icon, accent)
STORIES = [
    ("CARIBBEAN", "Leaflet flight over Havana",
     "Cuba denounces airspace breach", icon_plane, TEAL),
    ("UNITED STATES", "Fort Hood firing squad set",
     "Execution set for today", icon_scales, NAVY),
    ("RUSSIA", "Blast kills five at Sarov",
     "No radiation risk, officials say", icon_blast, RED),
    ("MEDITERRANEAN", "23 migrants die as boat sinks",
     "Boat went down off Tunisia", icon_boat, TEAL),
    ("INDIA", "Bank lifts rate to 6%",
     "Surprise rise to fight inflation", icon_bank, GOLD),
    ("CHESS", "Gukesh survives scare",
     "Sindarov leads 5.5-3.5", icon_chess, INK),
    ("MADAGASCAR", "Arrest warrant for Rajoelina",
     "Court cites terror financing", icon_warrant, RED),
    ("ASIA", "Kim ends state visit to China",
     "Talks with Xi in Beijing", icon_flags, NAVY),
    ("GAZA", "Rains flood Gaza camps",
     "Storms worsen shelter crisis", icon_rain, TEAL),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((32, 14), "THE WORLD IN ONE DAY", font=font(FONTB, 30),
           fill=(240, 200, 90))
    d.text((32, 50), "Saturday 5 December 2026", font=font(FONTB, 54),
           fill=(255, 255, 255))

    # ---- hero
    hy0, hy1 = 132, 486
    d.rectangle([14, hy0, W - 14, hy1], outline=INK, width=3)
    draw_mine_scene(d, 16, hy0 + 2, 500, hy1 - 2)
    d.rectangle([500, hy0, W - 16, hy1], fill=(255, 255, 255))
    tx = 528
    d.text((tx, hy0 + 22), "HOSTAGE CRISIS  •  PAKISTAN", font=font(FONTB, 26),
           fill=RED)
    y = draw_text_block(
        d, (tx, hy0 + 62),
        wrap(d, "HOSTAGES AT REKO DIQ", font(FONTB, 50), W - 16 - tx),
        font(FONTB, 50), INK, spacing=2)
    y += 6
    y = draw_text_block(
        d, (tx, y),
        wrap(d, "Militants seize workers at Barrick's copper-gold mine in Balochistan.",
             font(FONT, 28), W - 16 - tx - 8),
        font(FONT, 28), INK, spacing=4)
    y += 10
    draw_text_block(
        d, (tx, y),
        wrap(d, "Chief minister confirms foreign nationals among the hostages; rescue operation under way.",
             font(FONT, 24), W - 16 - tx - 8),
        font(FONT, 24), GREY, spacing=4)

    # ---- 3x3 grid of the other nine stories
    gx0, gy0 = 14, 502
    gw, gh = (W - 28) // 3, (H - gy0 - 40) // 3
    for i, (region, title, detail, icon, accent) in enumerate(STORIES):
        r, c = divmod(i, 3)
        x0 = gx0 + c * gw
        y0 = gy0 + r * gh
        x1, y1 = x0 + gw - 8, y0 + gh - 8
        d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=LINE, width=2)
        d.rectangle([x0, y0, x1, y0 + 30], fill=accent)
        d.text((x0 + 10, y0 + 5), f"{i + 2}.  {region}", font=font(FONTB, 19),
               fill=(255, 255, 255))
        icon(d, x0 + 52, y0 + 96, 32)
        tx2 = x0 + 100
        tw = x1 - tx2 - 10
        yy = draw_text_block(
            d, (tx2, y0 + 42),
            wrap(d, title, font(FONTB, 24), tw), font(FONTB, 24), INK, spacing=2)
        draw_text_block(
            d, (tx2, yy + 4),
            wrap(d, detail, font(FONT, 22), tw), font(FONT, 22), GREY, spacing=2)

    # ---- footer
    d.text((32, H - 26), "Ten stories, reported 5 December 2026  •  Sources in README",
           font=font(FONT, 19), fill=GREY)

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()
