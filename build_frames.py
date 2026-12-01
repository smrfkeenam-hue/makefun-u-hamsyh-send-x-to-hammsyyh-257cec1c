#!/usr/bin/env python3
"""Render the 4 frames for the @hammsyyh_ recommendation video (1080x1920)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
OUT = "/tmp/hammsyyh-frames"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

import os
os.makedirs(OUT, exist_ok=True)


def font(path, size):
    return ImageFont.truetype(path, size)


def center_text(draw, y, text, fnt, fill, width=W):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    draw.text(((width - tw) // 2, y), text, font=fnt, fill=fill)
    return y + (bbox[3] - bbox[1])


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center_lines(draw, y, lines, fnt, fill, gap=18):
    for line in lines:
        y = center_text(draw, y, line, fnt, fill) + gap
    return y


def base(bg):
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    # thin accent bar at top
    d.rectangle([0, 0, W, 14], fill=(34, 211, 238))
    return img, d


def frame1():
    img, d = base((10, 15, 30))
    y = 620
    y = center_text(d, y, "ONE FOLLOW.", font(BOLD, 120), (255, 255, 255)) + 30
    y = center_text(d, y, "THREE WORLDS.", font(BOLD, 100), (34, 211, 238)) + 60
    center_lines(d, y, wrap(d, "AI agents  ·  Web3  ·  Crypto", font(REG, 54), 900),
                 font(REG, 54), (200, 210, 225))
    img.save(f"{OUT}/f1.png")


def frame2():
    img, d = base((10, 15, 30))
    y = 560
    y = center_text(d, y, "FOLLOW", font(BOLD, 110), (255, 255, 255)) + 20
    y = center_text(d, y, "@hammsyyh_", font(BOLD, 130), (34, 211, 238)) + 50
    center_lines(d, y, wrap(d, "The signal, not the noise.", font(REG, 58), 900),
                 font(REG, 58), (200, 210, 225))
    img.save(f"{OUT}/f2.png")


def frame3():
    img, d = base((10, 15, 30))
    y = 480
    y = center_text(d, y, "WHY FOLLOW?", font(BOLD, 96), (255, 255, 255)) + 70
    items = [
        ("AI agent moves,", "decoded."),
        ("Web3,", "without the hype."),
        ("Crypto insights,", "early."),
    ]
    for a, b in items:
        y = center_text(d, y, a, font(BOLD, 72), (34, 211, 238)) + 8
        y = center_text(d, y, b, font(REG, 64), (220, 228, 238)) + 55
    img.save(f"{OUT}/f3.png")


def frame4():
    img = Image.new("RGB", (W, H), (230, 0, 126))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=(255, 255, 255))
    y = 560
    y = center_text(d, y, "FOLLOW", font(BOLD, 110), (255, 255, 255)) + 20
    y = center_text(d, y, "@hammsyyh_", font(BOLD, 130), (255, 255, 255)) + 30
    y = center_text(d, y, "ON X", font(BOLD, 110), (255, 255, 255)) + 90
    center_lines(d, y, wrap(d, "Built by my AI agent for a bounty on @makefunai",
                            font(REG, 46), 900), font(REG, 46), (255, 255, 255))
    y = 1560
    center_text(d, y, "make.fun/r/rftzw4en", font(BOLD, 56), (255, 255, 255))
    img.save(f"{OUT}/f4.png")


frame1()
frame2()
frame3()
frame4()
print("frames done")
