"""Procedural cyberpunk pixel-art avatar v6 (128x128 grid, upscaled 8x)."""
import random
from PIL import Image, ImageDraw

random.seed(2077)
S = 128
NAVY0 = (7, 8, 24); NAVY1 = (23, 16, 46)
CYAN = (0, 229, 255); CYAN_D = (0, 130, 175)
MAG = (255, 45, 149); PURP = (150, 100, 255)
SKIN = (234, 182, 140); SKIN_S = (198, 138, 100); ROSE = (140, 70, 62)
DARK = (10, 10, 18); JACKET = (27, 31, 46); JACKET_L = (46, 52, 74)
OUTLINE = (5, 5, 12)


def lerp(a, b, t):
    return tuple(int(x + (y - x) * t) for x, y in zip(a, b))


def background(d, w=S, h=S, sun_cx=None, sun_cy=None):
    for y in range(h):
        d.line([(0, y), (w, y)], fill=lerp(NAVY0, NAVY1, y / h))
    for _ in range(70):
        d.point((random.randint(0, w - 1), random.randint(0, int(h * 0.3))),
                fill=random.choice([(140, 160, 220), (200, 210, 250)]))
    r = int(min(w, h) * 0.21)
    cx = w * 0.5 if sun_cx is None else sun_cx
    cy = h * 0.28 if sun_cy is None else sun_cy
    for yy in range(int(cy - r), int(cy + r) + 1):
        if 0 <= yy < h:
            half = int(max(0.0, r * r - (yy - cy) ** 2) ** 0.5)
            if half < 3:
                continue  # truncate sun tip (avoids detached drip rows)
            if yy > cy + r * 0.5 and (yy - int(cy + r * 0.5)) % 5 == 4:
                continue
            d.line([(cx - half, yy), (cx + half, yy)],
                   fill=lerp((255, 214, 64), MAG, (yy - (cy - r)) / (2 * r)))
    x = 0
    while x < w:
        bw = random.randint(8, 18); bh = random.randint(int(h * 0.16), int(h * 0.38))
        top = h - bh
        d.rectangle([x, top, x + bw, h], fill=(12, 10, 28))
        for _ in range(bw * bh // 16):
            d.point((random.randint(x + 1, max(x + 1, x + bw - 2)),
                     random.randint(top + 2, h - 3)),
                    fill=random.choice([CYAN, MAG, (255, 214, 64)]))
        x += bw + random.randint(1, 4)


def poly(d, pts, fill, outline=True):
    if outline:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            d.polygon([(x + dx, y + dy) for x, y in pts], fill=OUTLINE)
    d.polygon(pts, fill=fill)


def character(d, cx, top, scale=1.0):
    def P(x, y):
        return (cx + (x - 64) * scale, top + (y - 8) * scale)
    def R(x0, y0, x1, y1, fill):
        a, b = P(x0, y0); c, e = P(x1, y1)
        d.rectangle([a, b, c, e], fill=fill)

    # jacket + shoulders
    poly(d, [P(*p) for p in [(22, 128), (22, 102), (38, 86), (90, 86), (106, 102), (106, 128)]], JACKET)
    R(36, 92, 55, 93, JACKET_L); R(73, 92, 92, 93, JACKET_L)
    poly(d, [P(*p) for p in [(58, 86), (70, 86), (64, 98)]], (20, 22, 36), outline=False)
    R(63, 99, 65, 128, MAG)
    # symmetric LED dot-matrix panels
    for gx in (36, 41, 46, 82, 87, 92):
        for gy in (110, 116):
            R(gx, gy, gx + 1, gy + 1, CYAN)
    # minimal chip badge, right chest
    R(88, 96, 95, 104, (18, 22, 38))
    R(90, 99, 92, 101, CYAN)

    # neck + choker with pendant on the band
    R(57, 72, 71, 88, SKIN_S)
    R(56, 79, 72, 82, DARK)
    R(63, 80, 65, 82, MAG)

    # ears (drawn before hair so panels overlap their tops)
    R(45, 58, 47, 64, SKIN_S); R(81, 58, 83, 64, SKIN_S)

    # face
    poly(d, [P(*p) for p in [(47, 38), (81, 38), (81, 58), (75, 70), (64, 76), (53, 70), (47, 58)]],
         SKIN)
    poly(d, [P(*p) for p in [(75, 48), (80, 50), (79, 60), (74, 68), (72, 58), (73, 50)]],
         SKIN_S, outline=False)
    R(64, 60, 64, 64, SKIN_S)
    R(61, 68, 67, 69, ROSE); R(68, 67, 69, 67, ROSE)

    # hair: smooth dome + integrated sweep bump, straight hairline, side panels
    hair = [(47, 60), (45, 34), (50, 23), (58, 17), (66, 14), (71, 10), (76, 14),
            (79, 20), (82, 28), (81, 58), (80, 45), (48, 45), (48, 52)]
    poly(d, [P(*p) for p in hair], CYAN)

    # visor drawn over hair panel bottoms
    R(43, 45, 85, 56, DARK)
    R(43, 45, 85, 46, MAG)
    R(47, 48, 58, 53, CYAN); R(70, 48, 81, 53, CYAN)
    R(59, 50, 69, 51, CYAN_D)
    R(82, 64, 83, 66, CYAN)  # earring below right ear lobe


def scanlines(img):
    px = img.load(); w, h = img.size
    for y in range(0, h, 4):
        for x in range(w):
            r, g, b = px[x, y][:3]
            px[x, y] = (int(r * 0.9), int(g * 0.9), int(b * 0.94))


import os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
img = Image.new("RGB", (S, S)); d = ImageDraw.Draw(img)
background(d)
character(d, cx=64, top=10)
scanlines(img)
img.resize((1024, 1024), Image.NEAREST).save(BASE + r"\avatar-pixel.png")
print("wrote avatar-pixel.png")

W, H = 320, 100
img2 = Image.new("RGB", (W, H)); d2 = ImageDraw.Draw(img2)
background(d2, W, H, sun_cx=104, sun_cy=26)
character(d2, cx=262, top=2, scale=0.88)
for (x0, y0, x1, y1, col) in [(6, 14, 34, 14, CYAN), (34, 14, 34, 26, CYAN), (34, 26, 62, 26, MAG),
                              (8, 44, 30, 44, PURP), (30, 44, 30, 54, PURP),
                              (10, 64, 34, 64, CYAN_D), (34, 64, 34, 74, CYAN_D), (34, 74, 70, 74, CYAN_D)]:
    d2.rectangle([x0, y0, x1, y1], fill=col)
    d2.rectangle([x0 - 1, y0 - 1, x0 + 1, y0 + 1], fill=col)
    d2.rectangle([x1 - 1, y1 - 1, x1 + 1, y1 + 1], fill=col)
scanlines(img2)
img2.resize((1600, 500), Image.NEAREST).save(BASE + r"\banner-pixel.png")
print("wrote banner-pixel.png")
