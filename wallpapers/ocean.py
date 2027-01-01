#!/usr/bin/env python3
"""Original underwater pixel scene (480x270 grid, x4 = 1920x1080) -> ~/.local/share/backgrounds/pixelboy-ocean.png"""
import math, os, random
from PIL import Image

random.seed(21)
W, H, S = 480, 270, 4
HEX = {
    "deep": "#07122e", "d1": "#0b1d47", "d2": "#10306a", "d3": "#174a8f", "d4": "#1f66b0", "surf": "#3a9be0",
    "ray": "#2a7cc6", "sand": "#2a3f6e", "sand2": "#1c2d55", "sandhi": "#3a5590",
    "rock": "#121c3c", "rockhi": "#22336a", "weed": "#0e6b6a", "weed2": "#0a4a52", "weedhi": "#19a09a",
    "coral": "#e8507a", "coral2": "#b03060", "coralhi": "#ff8aa8", "coralb": "#ffb347", "coralb2": "#d07a1e",
    "fishO": "#ff9a1a", "fishOd": "#c4600e", "fishY": "#ffe14a", "fishYd": "#c9a41c", "fishP": "#ff7ab0",
    "fishPd": "#c0407a", "fishC": "#5fe0ff", "fishCd": "#1f9ac0", "white": "#f2fbff", "black": "#04081a",
    "bubble": "#9fdcff", "jelly": "#c8a0ff", "jellyd": "#8a60d0",
}
C = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in HEX.items()}
im = Image.new("RGB", (W, H))
p = im.load()
B4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        p[x, y] = C[c]


# water: light at the surface, dark at depth, dithered between bands
bands = ["surf", "d4", "d3", "d2", "d1", "deep"]
for y in range(H):
    t = y / H * (len(bands) - 1)
    i, f = int(t), t - int(t)
    for x in range(W):
        c = bands[min(i + (1 if f * 16 > B4[y % 4][x % 4] else 0), len(bands) - 1)]
        p[x, y] = C[c]

# surface ripple line
for x in range(W):
    y = int(3 + 1.5 * math.sin(x * 0.08))
    put(x, y, "white" if x % 7 else "bubble")
    put(x, y + 1, "bubble")

# light rays fanning down from the surface (dithered so they stay subtle)
for rx, w in ((70, 18), (170, 26), (300, 20), (410, 24)):
    for y in range(6, 190):
        spread = w + y * 0.25
        x0 = int(rx + y * 0.35 - spread / 2)
        for x in range(x0, int(x0 + spread)):
            if 0 <= x < W and (x + y) % 3 == 0 and y < 190 - (x - x0) % 40:
                if p[x, y] != C["deep"]:
                    p[x, y] = C["ray"] if y > 40 else C["surf"]

# sea floor: dunes of sand with a lighter crest
def dune(x):
    return 228 + 8 * math.sin(x * 0.021 + 1) + 4 * math.sin(x * 0.07)


for x in range(W):
    top = int(dune(x))
    for y in range(top, H):
        c = "sandhi" if y == top else ("sand" if (y - top) < 10 or B4[y % 4][x % 4] > 6 else "sand2")
        put(x, y, c)
    if random.random() < 0.06:
        put(x, top + random.randint(3, 20), "sandhi")        # pebbles

# rocks
for cx, cw, ch in ((40, 46, 30), (250, 34, 20), (440, 60, 40)):
    base = int(dune(cx)) + 4
    for x in range(cx - cw // 2, cx + cw // 2):
        h = int(ch * math.sqrt(max(0, 1 - ((x - cx) / (cw / 2)) ** 2)))
        for y in range(base - h, base):
            put(x, y, "rockhi" if (y == base - h or x < cx - cw // 2 + 3) else "rock")

# seaweed: swaying columns
def weed(x0, height, col, hi):
    base = int(dune(x0)) + 2
    for k in range(height):
        sway = int(3 * math.sin(k * 0.22 + x0))
        y = base - k
        put(x0 + sway, y, col); put(x0 + sway + 1, y, col)
        if k % 6 == 2:
            put(x0 + sway - 1, y, hi); put(x0 + sway - 2, y - 1, hi)
        if k % 6 == 5:
            put(x0 + sway + 2, y, hi); put(x0 + sway + 3, y - 1, hi)


for x0 in list(range(8, W, 23)):
    x0 += random.randint(-6, 6)
    weed(x0, random.randint(25, 70), random.choice(["weed", "weed2"]), "weedhi")

# coral: branching pink and orange fans
def coral(x0, size, col, dark, hi):
    base = int(dune(x0)) + 2
    def branch(x, y, ang, length, depth):
        for i in range(length):
            x += math.cos(ang); y -= math.sin(ang)
            put(int(x), int(y), col); put(int(x) + 1, int(y), dark)
            if i == length - 1:
                put(int(x), int(y) - 1, hi)
        if depth:
            branch(x, y, ang + 0.5, int(length * 0.7), depth - 1)
            branch(x, y, ang - 0.5, int(length * 0.7), depth - 1)
    branch(x0, base, math.pi / 2, size, 3)


for x0, s, pal in ((95, 14, ("coral", "coral2", "coralhi")), (205, 11, ("coralb", "coralb2", "fishY")),
                   (330, 16, ("coral", "coral2", "coralhi")), (380, 10, ("coralb", "coralb2", "fishY")),
                   (20, 9, ("coralb", "coralb2", "fishY"))):
    coral(x0, s, *pal)

# fish
def fish(x, y, length, body, dark, face=1, stripe=None):
    hl = length // 2
    for dx in range(-hl, hl + 1):
        t = abs(dx) / hl
        half = int((length / 4) * math.sqrt(max(0, 1 - t * t)) + 0.5)
        for dy in range(-half, half + 1):
            c = dark if dy >= half - 1 and half > 1 else body
            if stripe and dx % 5 == 0 and abs(dx) < hl - 1:
                c = stripe
            put(x + dx * face, y + dy, c)
    # tail
    tx = x - (hl + 1) * face
    for k in range(length // 3):
        for dy in range(-k // 1 - 1, k + 2):
            if abs(dy) <= k + 1:
                put(tx - k * face, y + dy, dark if abs(dy) == k + 1 else body)
    # eye
    put(x + (hl - 2) * face, y - 1, "white"); put(x + (hl - 2) * face + face, y - 1, "black")
    # fin
    put(x, y - length // 4 - 1, dark); put(x - face, y - length // 4 - 1, dark)


fishes = [
    (120, 80, 16, "fishO", "fishOd", 1, "white"), (150, 96, 10, "fishO", "fishOd", 1, "white"),
    (330, 70, 14, "fishY", "fishYd", -1, None), (350, 84, 9, "fishY", "fishYd", -1, None),
    (240, 140, 18, "fishC", "fishCd", 1, None), (420, 150, 12, "fishP", "fishPd", -1, None),
    (60, 160, 11, "fishP", "fishPd", 1, None), (280, 190, 9, "fishO", "fishOd", -1, "white"),
]
for f in fishes:
    fish(*f)

# a little school of tiny fish far away
for i in range(14):
    x, y = 390 + (i % 5) * 9 + (i // 5) * 4, 40 + (i // 5) * 6 + (i % 2)
    put(x, y, "d4"); put(x + 1, y, "d4"); put(x - 1, y, "d3"); put(x + 1, y - 1, "surf")

# jellyfish
for jx, jy in ((60, 50), (455, 95)):
    for dx in range(-5, 6):
        for dy in range(-4, 1):
            if dx * dx / 30 + dy * dy / 17 <= 1:
                put(jx + dx, jy + dy, "jelly" if dy < -1 else "jellyd")
    put(jx - 2, jy - 3, "white")
    for t, tx in enumerate(range(-4, 5, 2)):
        for k in range(1, 9):
            put(jx + tx + int(math.sin(k * 0.8 + t)), jy + k, "jellyd")

# bubbles rising
for _ in range(70):
    x, y = random.randrange(W), random.randrange(10, 220)
    r = random.choice([0, 0, 0, 1, 1, 2])
    if r == 0:
        put(x, y, "bubble")
    else:
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                if abs(dx) + abs(dy) == r or (r == 2 and abs(dx) == abs(dy) == 1 and False):
                    put(x + dx, y + dy, "bubble")
        put(x - r + 1, y - r + 1, "white")

out = os.path.expanduser("~/.local/share/backgrounds/pixelboy-ocean.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
im.resize((W * S, H * S), Image.NEAREST).save(out)
print(out)
