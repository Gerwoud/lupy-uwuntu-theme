"""Hand-drawn 32x32 icons in a 90s desktop style: black outlines, white highlights, grey/dark shading.

Everything is drawn with a tiny canvas API, so shapes stay tweakable. Colours are names into PAL32.
"""
import math

PAL32 = {
    "k": "#000000", "w": "#ffffff", "l": "#c6c6c6", "g": "#868686", "d": "#4a4a4a", "e": "#e4e4e4",
    "y": "#ffd84a", "Y": "#fff3a8", "o": "#d69a1e", "O": "#ff9a1a", "B": "#8a5526",
    "r": "#d42020", "R": "#ff6a5a", "m": "#7a1010",
    "G": "#1f8f2f", "L": "#4fe04f", "E": "#0f5f1f",
    "b": "#1f5fd8", "s": "#8cc8ff", "n": "#10307a", "c": "#30d8ff", "N": "#1d2b53",
    "p": "#ffcfa0", "P": "#8a4ad0", "V": "#c8a0ff", "I": "#5865f2", "M": "#d04070",
    "Q": "#e95420", "T": "#b83a5e", "X": "#77216f",          # Ubuntu orange, rose, aubergine
}
KEYS = list(PAL32)                     # grid cells hold indices into this list
PAL32_LIST = [PAL32[k] for k in KEYS]
IDX = {k: i for i, k in enumerate(KEYS)}
N = 32


class Canvas:
    def __init__(self):
        self.g = [[None] * N for _ in range(N)]

    def px(self, x, y, c):
        if 0 <= x < N and 0 <= y < N:
            self.g[y][x] = None if c is None else IDX[c]

    def get(self, x, y):
        return self.g[y][x] if 0 <= x < N and 0 <= y < N else None

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.px(x, y, c)

    def box(self, x0, y0, x1, y1, fill, hi="w", sh="g", line="k"):
        """Bevelled box: outline, top-left highlight, bottom-right shadow (the classic 3D button)."""
        self.rect(x0, y0, x1, y1, line)
        self.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)
        if hi:
            self.line(x0 + 1, y0 + 1, x1 - 1, y0 + 1, hi)
            self.line(x0 + 1, y0 + 1, x0 + 1, y1 - 1, hi)
        if sh:
            self.line(x0 + 1, y1 - 1, x1 - 1, y1 - 1, sh)
            self.line(x1 - 1, y0 + 1, x1 - 1, y1 - 1, sh)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def poly(self, pts, c, edge=None):
        n = len(pts)
        for y in range(N):
            for x in range(N):
                px, py = x + 0.5, y + 0.5
                inside = False
                for i in range(n):
                    (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
                    if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
                        inside = not inside
                if inside and c is not None:
                    self.px(x, y, c)
        if edge:
            for i in range(n):
                (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
                self.line(round(x1), round(y1), round(x2), round(y2), edge)

    def disc(self, cx, cy, r, c, edge=None):
        for y in range(N):
            for x in range(N):
                d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
                if d <= r:
                    self.px(x, y, edge if (edge and d > r - 1) else c)

    def outline(self, c="k"):
        """1px outline hugging the outside of everything drawn so far."""
        old = [r[:] for r in self.g]
        for y in range(N):
            for x in range(N):
                if old[y][x] is None and any(
                        0 <= x + dx < N and 0 <= y + dy < N and old[y + dy][x + dx] is not None
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    self.g[y][x] = IDX[c]
        return self

    def stamp(self, other):
        for y in range(N):
            for x in range(N):
                if other.g[y][x] is not None:
                    self.g[y][x] = other.g[y][x]
        return self

    def text(self, x, y, s, c):
        for ch in s:
            for dy, row in enumerate(FONT[ch]):
                for dx, bit in enumerate(row):
                    if bit == "#":
                        self.px(x + dx, y + dy, c)
            x += len(FONT[ch][0]) + 1


FONT = {   # 3x5 pixel font for tiny labels
    "P": ["##.", "#.#", "##.", "#..", "#.."], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "F": ["###", "#..", "##.", "#..", "#.."], "Z": ["###", "..#", ".#.", "#..", "###"],
    "I": ["###", ".#.", ".#.", ".#.", "###"], ">": ["#..", ".#.", "..#", ".#.", "#.."],
    "_": ["...", "...", "...", "...", "###"], "W": ["#.#", "#.#", "#.#", "###", "#.#"],
    "A": [".#.", "#.#", "###", "#.#", "#.#"],
}


def emblem(draw):
    """Draw on a fresh canvas and give it its own black outline, ready to stamp on top."""
    e = Canvas()
    draw(e)
    return e.outline("k")


# ---------------- folders ----------------

def folder(em=None, page=False):
    c = Canvas()
    # back panel with tab
    back = [(2, 5), (12, 5), (14, 8), (28, 8), (28, 25), (2, 25)]
    c.poly(back, "o")
    c.poly(back, None, edge="k")
    c.line(3, 6, 11, 6, "y")
    c.line(3, 6, 3, 24, "y")
    if page:                                             # a sheet of paper sticking out
        c.rect(7, 3, 22, 14, "w")
        for yy in (6, 8, 10):
            c.line(9, yy, 20, yy, "g")
        c.rect(6, 2, 23, 2, "k"); c.rect(6, 2, 6, 14, "k"); c.rect(23, 2, 23, 14, "k")
    # front flap, leaning for an "open folder" look
    flap = [(6, 11), (30, 11), (27, 28), (2, 28)]
    c.poly(flap, "y")
    c.line(6, 12, 29, 12, "Y")
    c.line(6, 12, 3, 27, "Y")
    c.line(4, 27, 26, 27, "o")
    c.line(29, 12, 26, 27, "o")
    c.poly(flap, None, edge="k")
    if em:
        c.stamp(emblem(em))
    return c


def em_download(e):
    e.rect(14, 13, 18, 18, "L")
    e.poly([(10, 18), (23, 18), (16.5, 25)], "L")
    e.line(15, 14, 15, 18, "w")


def em_music(e):
    e.disc(12.5, 22.5, 2.6, "b")
    e.disc(20.5, 21.5, 2.6, "b")
    e.rect(14, 13, 15, 22, "b")
    e.rect(22, 12, 23, 21, "b")
    e.rect(14, 12, 23, 14, "b")
    e.px(12, 21, "s"); e.px(20, 20, "s")


def em_pictures(e):
    e.rect(10, 14, 23, 24, "s")
    e.poly([(10, 24), (14, 19), (18, 24)], "G")
    e.poly([(15, 24), (20, 18), (24, 24)], "E")
    e.disc(20, 16.5, 1.8, "y")
    e.rect(9, 13, 24, 13, "B"); e.rect(9, 25, 24, 25, "B"); e.rect(9, 13, 9, 25, "B"); e.rect(24, 13, 24, 25, "B")


def em_videos(e):
    e.rect(9, 15, 24, 24, "d")
    for x in range(10, 24, 3):
        e.px(x, 16, "w"); e.px(x, 23, "w")
    e.rect(11, 18, 22, 21, "s")
    e.poly([(15, 18), (15, 22), (19, 20)], "r")


def em_desktop(e):
    e.box(10, 13, 23, 22, "l")
    e.rect(12, 15, 21, 20, "b")
    e.line(12, 15, 21, 15, "s")
    e.rect(15, 23, 18, 24, "g")
    e.rect(12, 25, 21, 25, "l")


def em_home(e):
    e.rect(11, 18, 22, 25, "w")
    e.poly([(8.5, 18.5), (16.5, 11), (24.5, 18.5)], "r")
    e.line(10, 18, 16, 12, "R")
    e.rect(15, 21, 17, 25, "B")
    e.rect(19, 20, 21, 22, "s")
    e.rect(12, 20, 13, 22, "s")


def em_public(e):
    e.disc(16.5, 15.5, 3, "p")
    e.poly([(10, 26), (11, 21), (22, 21), (23, 26)], "b")
    e.line(12, 21, 21, 21, "s")


def em_remote(e):
    e.disc(16.5, 19.5, 6, "b")
    for x, y in [(13, 16), (14, 16), (14, 17), (15, 17), (13, 18), (18, 21), (19, 21), (19, 22), (20, 22),
                 (18, 15), (19, 15), (14, 22), (15, 23), (20, 18)]:
        e.px(x, y, "L")
    e.px(14, 15, "s"); e.px(15, 14, "s")


def em_clock(e):
    e.disc(16.5, 19.5, 6, "w")
    e.line(16, 19, 16, 15, "k")
    e.line(16, 19, 19, 21, "k")
    for x, y in [(16, 14), (21, 19), (16, 24), (11, 19)]:
        e.px(x, y, "g")


def em_templates(e):
    e.rect(10, 14, 23, 24, "w")
    for x in range(10, 24, 2):
        e.px(x, 14, "b"); e.px(x, 24, "b")
    for y in range(14, 25, 2):
        e.px(10, y, "b"); e.px(23, y, "b")


FOLDER_KINDS = {
    "docs": dict(page=True), "download": dict(em=em_download), "music": dict(em=em_music),
    "pictures": dict(em=em_pictures), "videos": dict(em=em_videos), "desktop": dict(em=em_desktop),
    "home": dict(em=em_home), "public": dict(em=em_public), "remote": dict(em=em_remote),
    "templates": dict(em=em_templates), "recent": dict(em=em_clock),
}


# ---------------- documents ----------------

def page(content=None):
    c = Canvas()
    body = [(6, 2), (20, 2), (26, 8), (26, 29), (6, 29)]
    c.poly(body, "w")
    c.line(25, 9, 25, 28, "e")
    c.line(7, 28, 25, 28, "e")
    c.poly([(20, 2), (20, 8), (26, 8)], "l")
    c.line(21, 7, 25, 7, "g")
    c.poly(body, None, edge="k")
    c.line(20, 2, 20, 8, "k"); c.line(20, 8, 26, 8, "k")
    if content:
        content(c)
    return c


def pc_text(c):
    for y, x1 in ((11, 22), (14, 20), (17, 22), (20, 18), (23, 21), (26, 16)):
        c.line(9, y, x1, y, "g")


def pc_image(c):
    c.rect(9, 11, 23, 24, "s")
    c.poly([(9, 24), (14, 17), (19, 24)], "G")
    c.poly([(14, 24), (20, 16), (24, 24)], "E")
    c.disc(19.5, 13.5, 1.8, "y")
    for x in (9, 23):
        c.line(x, 11, x, 24, "k")
    c.line(9, 11, 23, 11, "k"); c.line(9, 24, 23, 24, "k")


def pc_audio(c):
    c.disc(12.5, 23.5, 2.8, "P")
    c.disc(20.5, 21.5, 2.8, "P")
    c.rect(14, 12, 15, 23, "P"); c.rect(22, 10, 23, 21, "P"); c.rect(14, 10, 23, 13, "P")
    c.px(12, 22, "V"); c.px(20, 20, "V")


def pc_video(c):
    c.rect(8, 11, 24, 25, "d")
    for y in range(12, 25, 3):
        c.px(9, y, "w"); c.px(23, y, "w")
    c.rect(11, 13, 21, 23, "n")
    c.poly([(14, 15), (14, 22), (19.5, 18.5)], "R")


def pc_archive(c):
    for y in range(3, 27):
        c.px(15 + (y % 2), y, "d"); c.px(16 - (y % 2), y, "l")
    c.box(12, 16, 19, 23, "y", hi="Y", sh="o")
    c.rect(14, 19, 17, 20, "k")


def pc_code(c):
    rows = [(11, 9, "b", 6), (11, 16, "r", 5), (14, 11, "G", 8), (17, 11, "b", 4), (17, 16, "o", 6),
            (20, 13, "G", 7), (23, 11, "r", 5), (26, 9, "b", 3)]
    for y, x, col, w in rows:
        c.line(x, y, x + w, y, col)


def pc_pdf(c):
    pc_text(c)
    c.rect(6, 18, 26, 25, "r")
    c.line(7, 18, 25, 18, "R")
    c.text(10, 19, "PDF", "w")


def pc_doc(c):
    c.rect(9, 10, 23, 13, "b")
    c.text(14, 9 + 0, "", "w")
    for y, x1 in ((16, 22), (19, 20), (22, 22), (25, 17)):
        c.line(9, y, x1, y, "g")


def pc_sheet(c):
    c.rect(9, 11, 23, 25, "w")
    for y in range(11, 26, 3):
        c.line(9, y, 23, y, "G")
    for x in (9, 14, 19, 23):
        c.line(x, 11, x, 25, "G")
    c.rect(10, 12, 13, 13, "L")


def pc_slides(c):
    c.rect(9, 11, 23, 13, "O")
    for x, h in ((11, 5), (15, 9), (19, 7)):
        c.rect(x, 25 - h, x + 2, 24, "O" if x != 15 else "r")
    c.line(9, 25, 23, 25, "k")


def pc_exec(c):
    c.box(8, 12, 24, 25, "l")
    c.rect(9, 13, 23, 15, "n")
    c.px(22, 14, "w")
    c.rect(10, 17, 22, 23, "w")


PAGE_KINDS = {"text": pc_text, "image": pc_image, "audio": pc_audio, "video": pc_video, "archive": pc_archive,
              "code": pc_code, "pdf": pc_pdf, "doc": pc_doc, "sheet": pc_sheet, "slides": pc_slides,
              "exec": pc_exec}


# ---------------- objects ----------------

def trash(full=False):
    c = Canvas()
    # tapered body
    body = [(8, 11), (24, 11), (22, 29), (10, 29)]
    c.poly(body, "l")
    c.line(9, 12, 11, 28, "w")                           # left highlight
    c.line(23, 12, 21, 28, "g")                          # right shade
    c.line(11, 28, 21, 28, "g")
    for x0, x1 in ((12, 13), (16, 16), (20, 19)):       # bevelled grooves: dark line + light line
        c.line(x0, 13, x1, 26, "g")
        c.line(x0 + 1, 13, x1 + 1, 26, "w")
    c.rect(9, 13, 23, 13, "g")                          # rim shadow under the lid
    c.poly(body, None, edge="k")
    if full:                                             # crumpled paper peeking out
        c.disc(10.5, 6.5, 3.6, "w", edge="k")
        c.disc(22, 6, 3.6, "e", edge="k")
        c.disc(16.5, 3.5, 2.8, "w", edge="k")
        c.line(9, 5, 11, 7, "l"); c.line(21, 5, 23, 7, "l"); c.px(16, 3, "l")
    # lid: slightly wider, with a bevel and a handle
    c.rect(6, 9, 26, 12, "k")
    c.rect(7, 10, 25, 11, "l")
    c.line(7, 10, 25, 10, "w")
    c.line(7, 11, 25, 11, "g")
    c.rect(13, 6, 19, 9, "k")
    c.rect(14, 7, 18, 8, "l")
    c.line(14, 7, 18, 7, "w")
    c.rect(15, 8, 17, 9, "k")
    return c


def crt(screen_draw):
    c = Canvas()
    c.box(2, 2, 29, 22, "l")                            # case
    c.rect(4, 4, 27, 19, "g")                           # bezel
    c.rect(5, 5, 26, 18, "k")                           # screen
    screen_draw(c)
    c.px(25, 20, "L")                                   # power LED
    c.rect(11, 23, 20, 24, "g"); c.line(11, 23, 20, 23, "d")
    c.box(6, 25, 25, 28, "l")
    c.outline("k")
    return c


def scr_terminal(c):
    c.text(7, 7, ">", "L")
    c.rect(11, 11, 15, 11, "L")
    c.line(7, 14, 18, 14, "E"); c.line(7, 16, 14, 16, "E")


def drive():
    c = Canvas()
    c.box(2, 10, 29, 22, "l")
    c.rect(5, 15, 20, 16, "d")
    c.line(5, 17, 20, 17, "w")
    c.rect(24, 17, 26, 18, "L")
    c.line(3, 20, 28, 20, "g")
    return c


# ---------------- dispatch ----------------

def grid(c):
    return c.g


ORIGINAL32 = {"user-home", "folder-home", "go-home"}   # use Ubuntu's own icon, pixelated


def sprite32_for(ctx, name, folder_names, file_kind):
    if name in ORIGINAL32:
        return None
    if name in folder_names:
        kind = folder_names[name]
        return grid(folder(**FOLDER_KINDS.get(kind, {}))) if kind else grid(folder())
    if ctx == "places" and name.startswith("folder"):
        return grid(folder())
    if name.startswith("drive-harddisk") or name in ("drive-removable-media", "drive-multidisk"):
        return grid(drive())
    if ctx == "mimetypes":
        k = file_kind(name)
        return grid(page(PAGE_KINDS.get(k)))
    return None
