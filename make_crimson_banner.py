"""Procedural crimson-moon Neo-Tokyo pixel banner (320x100 grid, upscaled 5x).

Same recipe as make_avatar.py: navy-to-purple sky, seeded stars,
striped synthwave moon (crimson gradient here), two skyline layers
with neon windows, Tokyo Tower + torii silhouettes, scanline finish.
Output: assets/banner-crimson.png (1600x500, NEAREST upscale).
"""
import os
import random

from PIL import Image, ImageDraw

random.seed(2077)
W, H = 320, 100
NAVY0 = (7, 8, 24)
PURP = (40, 10, 54)
HORIZON_COL = (122, 30, 82)
CYAN = (0, 229, 255)
MAG = (255, 45, 149)
YELLOW = (255, 176, 84)
ORANGE = (250, 84, 58)
CRIMSON = (205, 24, 52)
BACK = (42, 17, 69)
FRONT = (12, 10, 28)
SILHOUETTE = (7, 3, 15)


def lerp(a, b, t):
    return tuple(int(x + (y - x) * t) for x, y in zip(a, b))


def sky_color(y):
    t = y / H
    if t < 0.55:
        return lerp(NAVY0, PURP, t / 0.55)
    return lerp(PURP, HORIZON_COL, (t - 0.55) / 0.45)


def moon_color(t):
    if t < 0.5:
        return lerp(YELLOW, ORANGE, t / 0.5)
    return lerp(ORANGE, CRIMSON, (t - 0.5) / 0.5)


def skyline(d, color, hmin, hmax, window_density):
    x = 0
    while x < W:
        bw = random.randint(8, 18)
        bh = random.randint(int(H * hmin), int(H * hmax))
        top = H - bh
        d.rectangle([x, top, x + bw, H], fill=color)
        if random.random() < 0.3:  # antenna + beacon
            d.line([(x + bw // 2, top), (x + bw // 2, top - 5)], fill=color, width=1)
            d.point((x + bw // 2, top - 6), fill=MAG)
        for _ in range(bw * bh // window_density):
            d.point((random.randint(x + 1, max(x + 1, x + bw - 2)),
                     random.randint(top + 2, H - 3)),
                    fill=random.choice([CYAN, MAG, YELLOW]))
        x += bw + random.randint(1, 4)


def main():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=sky_color(y))
    for _ in range(90):
        d.point((random.randint(0, W - 1), random.randint(0, int(H * 0.35))),
                fill=random.choice([(140, 160, 220), (200, 210, 250)]))

    # crimson striped moon, right of centre
    cx, cy, r = 228, 32, 27
    for yy in range(cy - r, cy + r + 1):
        if not (0 <= yy < H):
            continue
        half = int(max(0.0, r * r - (yy - cy) ** 2) ** 0.5)
        if half < 3:
            continue
        if yy > cy + 8 and (yy - (cy + 8)) % 5 == 4:
            continue  # synthwave stripe cut
        d.line([(cx - half, yy), (cx + half, yy)],
               fill=moon_color((yy - (cy - r)) / (2 * r)))
    for _ in range(14):  # craters
        while True:
            px = random.randint(cx - r + 3, cx + r - 3)
            py = random.randint(cy - r + 3, cy + r - 3)
            if (px - cx) ** 2 + (py - cy) ** 2 < (r - 3) ** 2:
                d.point((px, py), fill=(196, 38, 62))
                break
    # cloud bands across the moon
    for (x0, x1, y) in [(176, 268, 24), (196, 300, 42), (160, 240, 13)]:
        d.line([(x0, y), (x1, y)], fill=(18, 4, 31), width=2)

    skyline(d, BACK, 0.16, 0.38, window_density=40)

    # Tokyo Tower silhouette
    tx = 288
    d.polygon([(tx - 3, 34), (tx + 3, 34), (tx + 16, H), (tx - 16, H)], fill=SILHOUETTE)
    for wy in (44, 58, 72, 86):
        d.line([(tx - 9, wy), (tx + 9, wy)], fill=SILHOUETTE, width=2)
    d.point((tx, 32), fill=MAG)

    # torii gate, front-left
    d.rectangle([18, 58, 21, H], fill=SILHOUETTE)
    d.rectangle([38, 58, 41, H], fill=SILHOUETTE)
    d.rectangle([8, 52, 52, 55], fill=SILHOUETTE)
    d.rectangle([16, 63, 44, 66], fill=SILHOUETTE)
    d.rectangle([28, 55, 31, 66], fill=SILHOUETTE)
    d.line([(8, 52), (52, 52)], fill=MAG, width=1)

    skyline(d, FRONT, 0.08, 0.26, window_density=16)

    # scanline finish (same as make_avatar.py)
    px = img.load()
    for y in range(0, H, 4):
        for x in range(W):
            r_, g_, b_ = px[x, y][:3]
            px[x, y] = (int(r_ * 0.9), int(g_ * 0.9), int(b_ * 0.94))

    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
    img.resize((1600, 500), Image.NEAREST).save(os.path.join(base, "banner-crimson.png"))
    print("wrote assets/banner-crimson.png")


if __name__ == "__main__":
    main()
