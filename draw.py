#!/usr/bin/env python3
"""Draw the front page of a one-day newspaper: the world on Friday 4 December 2026.

Everything here is drawn with Pillow primitives and system fonts; no photo or
clip art is used. Run: python3 draw.py  -> writes entry.png (1024x1024, <1 MiB).
"""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (163, 18, 18)
BLUE = (26, 47, 90)
GREY = (90, 86, 78)
LIGHT = (233, 226, 210)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, max_w, text, fnt, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def center(draw, y, text, fnt, fill=INK, cx=W // 2):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.15)


def rule(draw, x0, x1, y, fill=INK, w=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def draw_explosion(draw, cx, cy, r):
    """Stylised blast: jagged starburst in amber over a dark facility silhouette."""
    # facility silhouette along the bottom of the box
    draw.rectangle([0, cy + r * 0.45, W, cy + r * 0.95], fill=(38, 38, 44))
    for bx, bw, bh in [(0.06, 0.10, 0.55), (0.20, 0.07, 0.75), (0.32, 0.12, 0.45),
                       (0.55, 0.08, 0.85), (0.68, 0.11, 0.5), (0.84, 0.09, 0.7)]:
        x0 = int(W * bx)
        draw.rectangle([x0, cy + r * 0.95 - bh * r, x0 + int(W * bw), cy + r * 0.95], fill=(38, 38, 44))
        draw.rectangle([x0 + int(W * bw * 0.35), cy + r * 0.95 - bh * r - r * 0.28,
                        x0 + int(W * bw * 0.55), cy + r * 0.95 - bh * r], fill=(38, 38, 44))
    # smoke puffs
    for sx, sy, sr in [(0.22, 0.52, 0.16), (0.78, 0.48, 0.18), (0.62, 0.60, 0.13), (0.38, 0.62, 0.12)]:
        draw.ellipse([W * sx - sr * r, cy + r * 0.95 - sr * r * 2.4,
                      W * sx + sr * r, cy + r * 0.95 - sr * r * 0.4], fill=(120, 116, 108))
    # layered jagged starburst: red-orange edge, amber middle, pale core
    for scale, colour in [(1.0, (214, 90, 20)), (0.78, (232, 148, 24)), (0.55, (246, 196, 66))]:
        pts = []
        n = 20
        for i in range(n * 2):
            ang = math.pi * i / n - math.pi / 2
            rr = r * scale * (1.0 if i % 2 == 0 else 0.38)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.82))
        draw.polygon(pts, fill=colour)
    draw.ellipse([cx - r * 0.30, cy - r * 0.26, cx + r * 0.30, cy + r * 0.26], fill=(255, 226, 130))


def draw_globe(draw, cx, cy, r, fill=BLUE):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=fill, width=4)
    draw.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=fill, width=3)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=fill, width=3)
    draw.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 0, 360, fill=fill, width=3)


def draw_chip(draw, cx, cy, s, fill=INK):
    draw.rectangle([cx - s, cy - s, cx + s, cy + s], outline=fill, width=4)
    draw.rectangle([cx - s * 0.45, cy - s * 0.45, cx + s * 0.45, cy + s * 0.45], outline=fill, width=3)
    for k in (-1, 0, 1):
        draw.line([(cx + k * s * 0.6, cy - s - 8), (cx + k * s * 0.6, cy + s + 8)], fill=fill, width=3)
        draw.line([(cx - s - 8, cy + k * s * 0.6), (cx + s + 8, cy + k * s * 0.6)], fill=fill, width=3)


def draw_dome(draw, cx, cy, r, fill=INK):
    draw.pieslice([cx - r, cy - r, cx + r, cy + r * 0.4], 180, 360, fill=fill)
    draw.rectangle([cx - r, cy, cx + r, cy + r * 0.12], fill=fill)
    for k in (-2, -1, 0, 1, 2):
        draw.rectangle([cx + k * r * 0.36 - 3, cy + r * 0.14, cx + k * r * 0.36 + 3, cy + r * 0.55], fill=fill)
    draw.rectangle([cx - r * 1.15, cy + r * 0.55, cx + r * 1.15, cy + r * 0.68], fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    # ---- masthead (fit to the page width) ----
    y = 22
    size = 74
    while d.textlength("THE WORLD IN ONE DAY", font=font(SERIF_B, size)) > W - 2 * M and size > 30:
        size -= 2
    y = center(d, y, "THE WORLD IN ONE DAY", font(SERIF_B, size), INK)
    rule(d, M, W - M, y + 6, INK, 4)
    rule(d, M, W - M, y + 13, INK, 1)
    y += 24
    d.text((M, y), "FRIDAY, 4 DECEMBER 2026", font=font(SANS_B, 26), fill=RED)
    tag = "ONE DAY  •  ONE IMAGE"
    d.text((W - M - d.textlength(tag, font=font(SANS_B, 26)), y), tag, font=font(SANS_B, 26), fill=INK)
    y += 40
    rule(d, M, W - M, y, INK, 2)
    y += 12

    # ---- lead story: Sarov blast ----
    d.text((M, y), "RUSSIA  —  LEAD STORY", font=font(SANS_B, 21), fill=RED)
    y += 30
    head = font(SERIF_B, 48)
    for ln in ["BLAST KILLS FIVE AT", "RUSSIA'S NUCLEAR", "ARMS CENTRE"]:
        d.text((M, y), ln, font=head, fill=INK)
        y += 54
    y += 4
    y = para(d, M, y, W - 2 * M,
             "A fire and explosion at the Federal Nuclear Centre in Sarov killed five staff. "
             "Officials say radiation levels are normal and there is no danger to the public.",
             font(SERIF_I, 23), leading=1.3)
    y += 8
    # illustration band
    box_y0, box_y1 = y, y + 112
    d.rectangle([M, box_y0, W - M, box_y1], fill=(238, 228, 205), outline=INK, width=2)
    clip = Image.new("RGB", (W - 2 * M - 4, box_y1 - box_y0 - 4), (238, 228, 205))
    dc = ImageDraw.Draw(clip)
    draw_explosion(dc, (W - 2 * M) // 2, 42, 52)
    img.paste(clip, (M + 2, box_y0 + 2))
    d = ImageDraw.Draw(img)
    y = box_y1 + 6
    d.text((M, y), "The Sarov site, Russia's main nuclear weapons research centre. Illustration: The World in One Day",
           font=font(SANS, 15), fill=GREY)
    y += 22
    rule(d, M, W - M, y, INK, 2)
    y += 12

    # ---- second row: two columns ----
    col_w = (W - 2 * M - 30) // 2
    y0 = y
    # left: fake transcript
    x = M
    d.text((x, y), "EUROPE", font=font(SANS_B, 19), fill=RED)
    y1 = para(d, x, y + 26, col_w, "The fake call that fooled no one", font(SERIF_B, 28), leading=1.15)
    y1 = para(d, x, y1 + 6, col_w,
              "The Kremlin read out a transcript it said was a call between Britain's PM Andy Burnham "
              "and France's President Macron. London and Paris denounced it as a fake.",
              font(SERIF, 19), leading=1.3)
    # right: Houthi strike
    x = M + col_w + 30
    d.text((x, y), "MIDDLE EAST", font=font(SANS_B, 19), fill=RED)
    y2 = para(d, x, y + 26, col_w, "Strike kills Syrian navy chief", font(SERIF_B, 28), leading=1.15)
    y2 = para(d, x, y2 + 6, col_w,
              "Yemen's Houthis struck a military base in Saudi Arabia, killing Syria's navy commander "
              "and three other Syrian officers, officials told AP.",
              font(SERIF, 19), leading=1.3)
    y = max(y1, y2) + 10
    rule(d, M, W - M, y, INK, 2)
    y += 12

    # ---- third row: three mini stories with icons ----
    third_w = (W - 2 * M - 60) // 3
    y0 = y
    stories = [
        ("TECHNOLOGY", "Nvidia chief grilled in the Senate",
         "Senate grills Jensen Huang over chips said to have reached China.",
         lambda cx, cy: draw_chip(d, cx, cy, 20)),
        ("MIDDLE EAST", "Gaza force 'within a month'",
         "A Gaza force could enter within a month, the Board of Peace head said.",
         lambda cx, cy: draw_globe(d, cx, cy, 24)),
        ("ASIA", "India votes to expand parliament",
         "Upper house backs a bigger lower house, a third of seats for women.",
         lambda cx, cy: draw_dome(d, cx, cy, 24)),
    ]
    ys = []
    for i, (kick, ttl, body, icon) in enumerate(stories):
        x = M + i * (third_w + 30)
        d.text((x, y), kick, font=font(SANS_B, 17), fill=RED)
        yy = para(d, x, y + 24, third_w, ttl, font(SERIF_B, 23), leading=1.15)
        yy = para(d, x, yy + 5, third_w, body, font(SERIF, 16), leading=1.28)
        icon(x + third_w - 28, yy + 16)
        ys.append(yy + 36)
    y = max(ys) + 4
    rule(d, M, W - M, y, INK, 2)
    y += 8

    # ---- bottom ticker ----
    y = para(d, M, y, W - 2 * M,
             "ALSO ON 4 DECEMBER:  Papua unrest toll rises to 62  •  UN: keep humans in control of nuclear "
             "weapons  •  Ethiopia cuts ties with Eritrea  •  Oil falls: Brent down to $92.94 a barrel",
             font(SANS, 16), fill=INK, leading=1.35)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
