#!/usr/bin/env python3
"""Cosy dusk pixel landscape -> ~/.local/share/backgrounds/pixelboy.png (1920x1080, 160x90 grid)."""
import math, os, random
from PIL import Image

HEX = dict(night="#1d2b53", plum="#7e2553", rose="#c0386b", pink="#ff77a8", peach="#ffccaa",
           cream="#fff1e8", sun="#ffec27", sunrim="#ffa300", mount="#83769c", mountlo="#5f4f7a",
           hill="#4a2147", near="#2a1a3a", ground="#120c22", star="#fff1e8", window="#ffec27")
C = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in HEX.items()}
W, H, S = 160, 90, 12
random.seed(3)
im = Image.new("RGB", (W, H))
p = im.load()

# sky bands top -> horizon, with a 1-row checker where two bands meet
bands = [(0, "night"), (22, "plum"), (34, "rose"), (42, "pink"), (50, "peach")]
HORIZON = 58


def sky(x, y):
    name = bands[0][1]
    for i, (start, n) in enumerate(bands):
        if y >= start:
            name = n
            if y == start and i and (x + y) % 2:
                name = bands[i - 1][1]
    return name


def wave(base, parts, x):
    return base + sum(a * math.sin(x * f + ph) for a, f, ph in parts)


far = [(8, 0.045, 0.7), (4, 0.12, 3.1), (1.5, 0.31, 1.9)]
mid = [(4, 0.07, 2.2), (2, 0.19, 0.3)]
near = [(2, 0.09, 4.4), (1, 0.27, 1.2)]
sun_x, sun_y, sun_r = 112, 36, 12

for y in range(H):
    for x in range(W):
        c = sky(x, y)
        d = math.hypot(x - sun_x, (y - sun_y) * 1.0)
        if d < sun_r and y < HORIZON:
            c = "sun" if d < sun_r - 2 else "sunrim"
            if y > sun_y - 8 and (sun_y - y) % 3 == 0:
                c = sky(x, y)                       # retro sun stripes
        fm = wave(46, far, x)
        if y > fm:
            slope = wave(46, far, x + 1) - fm           # >0: terrain falls to the right -> shadow side
            c = "cream" if y < fm + 1.5 else ("mountlo" if slope > 0.15 else "mount")
        if y > wave(60, mid, x):
            c = "hill"
        if y > wave(72, near, x):
            c = "near"
        if y > 86:
            c = "ground"
        p[x, y] = C[c]

# stars in the night band
for _ in range(40):
    x, y = random.randrange(W), random.randrange(0, 20)
    p[x, y] = C["star"]
for x, y in [(20, 6), (131, 9), (70, 4)]:           # a few twinkly plus-shaped stars
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        p[x + dx, y + dy] = C["star"]

# pine silhouettes on the near hills
for tx in list(range(4, 60, 7)) + list(range(120, W, 8)):
    tx += random.randint(-2, 2)
    if not 2 <= tx < W - 3:
        continue
    base = int(wave(72, near, tx)) + 2
    hgt = random.randint(8, 13)
    for k in range(hgt):
        half = (k * 3) // hgt + (k % 3 == 2)
        for dx in range(-half, half + 1):
            if 0 <= tx + dx < W:
                p[tx + dx, base - hgt + k] = C["near"]

# cottage on the hill with a warm window and a chimney
hx, hy = 80, int(wave(72, near, 80)) + 1
for yy in range(hy - 6, hy + 1):
    for xx in range(hx - 6, hx + 7):
        p[xx, yy] = C["near"]
for k in range(6):
    for xx in range(hx - 7 + k, hx + 8 - k):
        p[xx, hy - 7 - k] = C["near"]
for yy in range(hy - 14, hy - 9):
    p[hx + 4, yy] = C["near"]; p[hx + 5, yy] = C["near"]
for yy in range(hy - 4, hy - 1):
    for xx in range(hx + 1, hx + 4):
        p[xx, yy] = C["window"]
for yy in range(hy - 4, hy - 1):
    for xx in range(hx - 4, hx - 1):
        p[xx, yy] = C["window"]
for i, (dx, dy) in enumerate([(5, -16), (6, -18), (5, -20), (6, -22)]):   # chimney smoke
    p[hx + dx, hy + dy] = C["mount"]

out = os.path.expanduser("~/.local/share/backgrounds/pixelboy.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
im.resize((W * S, H * S), Image.NEAREST).save(out)
print(out)
