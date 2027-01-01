"""Hand-drawn 16x16 pixel sprites. Characters map to PICO-8 palette indices (see make_icons.PAL)."""

CH = {".": None, "k": 0, "K": 1, "M": 2, "E": 3, "B": 4, "D": 5, "G": 6, "W": 7,
      "R": 8, "O": 9, "Y": 10, "L": 11, "U": 12, "V": 13, "P": 14, "H": 15,
      "I": 16, "J": 17, "N": 18, "C": 19}

FOLDER = [
    "................",
    "................",
    ".KKKKK..........",
    "KOOOOOK.........",
    "KOOOOOOKKKKKKKK.",
    "KOOOOOOOOOOOOOOK",
    "KKKKKKKKKKKKKKKK",
    "KWYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KYYYYYYYYYYYYYYK",
    "KOOOOOOOOOOOOOOK",
    ".KKKKKKKKKKKKKK.",
]
FOLDER_EMBLEM_AT = (5, 8)          # x, y of a 6x6 emblem on the folder flap

PAGE = [
    "..KKKKKKKK......",
    "..KWWWWWWKK.....",
    "..KWWWWWWKGK....",
    "..KWWWWWWKGGK...",
    "..KWWWWWWKKKKK..",
    "..KWWWWWWWWWWK..",
    "..KWWWWWWWWWWK..",
    "..KWWWWWWWWWWK..",
    "..KWWWWWWWWWWK..",
    "..KWWWWWWWWWWK..",
    "..KWWWWWWWWWWK..",
    "..KWWWWWWWWWWK..",
    "..KWWWWWWWWWWK..",
    "..KGGGGGGGGGGK..",
    "..KKKKKKKKKKKK..",
    "................",
]
PAGE_EMBLEM_AT = (5, 6)

EMBLEMS = {
    "docs":     ["BBBB..", "......", "BBBBBB", "......", "BBBBB.", "......"],
    "download": ["..BB..", "..BB..", "BBBBBB", ".BBBB.", "..BB..", "BBBBBB"],
    "music":    [".BBBBB", ".B...B", ".B...B", "BB..BB", "BB..BB", "......"],
    "pictures": ["....B.", "......", "..B...", ".BBB.B", "BBBBBB", "......"],
    "videos":   [".B....", ".BBB..", ".BBBBB", ".BBB..", ".B....", "......"],
    "desktop":  ["BBBBBB", "B....B", "B....B", "BBBBBB", "..BB..", ".BBBB."],
    "home":     ["..BB..", ".BBBB.", "BBBBBB", ".B..B.", ".B.BB.", ".B.BB."],
    "public":   ["..BB..", "..BB..", "......", ".BBBB.", "BBBBBB", "......"],
    "remote":   [".BBBB.", "B.B..B", "BBBBBB", "B..B.B", ".BBBB.", "......"],
    "templates": ["B.B.B.", "......", "B....B", "......", ".B.B.B", "......"],
    "recent":   [".BBBB.", "B..B.B", "B..BBB", "B....B", ".BBBB.", "......"],
    # file-type emblems
    "text":     ["DDDDDD", "......", "DDDDD.", "......", "DDDDDD", "......"],
    "image":    ["UUUUYU", "UUUUUU", "UUEUUU", "UEEEUE", "EEEEEE", "EEEEEE"],
    "audio":    [".MMMMM", ".M...M", ".M...M", "MM..MM", "MM..MM", "......"],
    "video":    ["kkkkkk", "kRkkkk", "kRRRkk", "kRRRRk", "kRRRkk", "kRkkkk"],
    "archive":  ["..D...", "...D..", "..D...", "...D..", "..DD..", "..DD.."],
    "code":     ["......", ".U..U.", "U....U", ".U..U.", "......", "......"],
    "pdf":      ["......", "......", "RRRRRR", "RWRRWR", "RRRRRR", "......"],
    "doc":      ["UUUUUU", "......", "UUUUU.", "......", "UUUUUU", "......"],
    "sheet":    ["EEEEEE", "E.E..E", "EEEEEE", "E.E..E", "EEEEEE", "......"],
    "slides":   ["OOOOOO", "O....O", "O.OO.O", "O....O", "OOOOOO", "......"],
    "exec":     ["......", ".LLLL.", "LLkkLL", "LLkkLL", ".LLLL.", "......"],
}

TRASH = [
    "................",
    "......KKKK......",
    ".KKKKKKGGKKKKKK.",
    ".KGGGGGGGGGGGGK.",
    ".KKKKKKKKKKKKKK.",
    "..KGGGGGGGGGGK..",
    "..KWGDGGDGGDGK..",
    "..KWGDGGDGGDGK..",
    "..KWGDGGDGGDGK..",
    "..KWGDGGDGGDGK..",
    "..KWGDGGDGGDGK..",
    "..KWGDGGDGGDGK..",
    "..KWGDGGDGGDGK..",
    "..KGGGGGGGGGGK..",
    "...KKKKKKKKKK...",
    "................",
]
TRASH_FULL = ["...KK.KKK.KK....", "..KWWKWWWKWWK..."] + TRASH[2:]

TERMINAL = [
    "................",
    "................",
    ".KKKKKKKKKKKKKK.",
    ".KGGGGGGGGGRYLK.",
    ".KKKKKKKKKKKKKK.",
    ".KkkkkkkkkkkkkK.",
    ".KkLkkkkkkkkkkK.",
    ".KkkLkkkkkkkkkK.",
    ".KkLkkLLLkkkkkK.",
    ".KkkkkkkkkkkkkK.",
    ".KkkkkkkkkkkkkK.",
    ".KkkkkkkkkkkkkK.",
    ".KkkkkkkkkkkkkK.",
    ".KKKKKKKKKKKKKK.",
    "................",
    "................",
]

DRIVE = [
    "................",
    "................",
    "................",
    "................",
    ".KKKKKKKKKKKKKK.",
    ".KWWWWWWWWWWWWK.",
    ".KGGGGGGGGGGGGK.",
    ".KGGGGGGGGGGGGK.",
    ".KGGDDDDDDGGLGK.",
    ".KGGGGGGGGGGGGK.",
    ".KDDDDDDDDDDDDK.",
    ".KKKKKKKKKKKKKK.",
    "................",
    "................",
    "................",
    "................",
]


def grid(rows, emblem=None, at=None):
    g = [[CH[c] for c in r] for r in rows]
    if emblem:
        ex, ey = at
        for dy, r in enumerate(EMBLEMS[emblem]):
            for dx, c in enumerate(r):
                if c != ".":
                    g[ey + dy][ex + dx] = CH[c]
    return g


FOLDER_NAMES = {
    "folder": None, "folder-open": None, "inode-directory": None, "org.gnome.Nautilus": None,
    "system-file-manager": None, "folder-drag-accept": None, "folder-dropbox": None,
    "folder-saved-search": None, "folder-new": None,
    "folder-documents": "docs", "folder-download": "download", "folder-downloads": "download",
    "folder-music": "music", "folder-pictures": "pictures", "folder-images": "pictures",
    "folder-videos": "videos", "folder-video": "videos",
    "user-desktop": "desktop", "folder-desktop": "desktop",
    "user-home": "home", "folder-home": "home", "go-home": "home",
    "folder-publicshare": "public", "folder-public": "public",
    "folder-remote": "remote", "network-workgroup": "remote", "folder-network": "remote",
    "folder-templates": "templates", "folder-recent": "recent", "document-open-recent": "recent",
}


def file_kind(name):
    n = name.lower()
    if n.startswith("image-"):
        return "image"
    if n.startswith("audio-"):
        return "audio"
    if n.startswith("video-"):
        return "video"
    if "pdf" in n:
        return "pdf"
    if any(k in n for k in ("zip", "tar", "compress", "archive", "7z", "rar", "bzip", "gzip", "xz", "cpio", "deb", "rpm", "package")):
        return "archive"
    if any(k in n for k in ("spreadsheet", "calc", "excel", "csv", "sheet")):
        return "sheet"
    if any(k in n for k in ("presentation", "impress", "powerpoint", "slides")):
        return "slides"
    if any(k in n for k in ("wordprocessing", "writer", "msword", "document", "opendocument-text", "rtf")):
        return "doc"
    if any(k in n for k in ("executable", "x-sharedlib", "appimage", "x-ms-dos", "x-desktop")):
        return "exec"
    if any(k in n for k in ("script", "python", "java", "x-c", "x-csrc", "x-chdr", "source", "json", "xml",
                            "html", "css", "javascript", "typescript", "rust", "go", "ruby", "perl", "php",
                            "makefile", "yaml", "sql", "shellscript")):
        return "code"
    if n.startswith("text-"):
        return "text"
    return None


def sprite_for(ctx, name):
    """Return a hand-drawn grid for this icon name, or None to fall back to auto-pixelation."""
    if name in FOLDER_NAMES:
        return grid(FOLDER, FOLDER_NAMES[name], FOLDER_EMBLEM_AT)
    if ctx == "places" and name.startswith("folder"):
        return grid(FOLDER)
    if name in ("user-trash", "trashcan_empty", "edit-delete"):
        return grid(TRASH)
    if name in ("user-trash-full", "trashcan_full"):
        return grid(TRASH_FULL)
    if name in ("org.gnome.Terminal", "utilities-terminal", "gnome-terminal", "org.gnome.Ptyxis",
                "terminal", "org.gnome.Console", "com.gexperts.Tilix", "xterm"):
        return _app_tile("terminal")
    if name.startswith("drive-harddisk") or name in ("drive-removable-media", "drive-multidisk", "media-flash"):
        return grid(DRIVE)
    if ctx == "apps":
        sp = app_sprite(name)
        if sp:
            return sp
    if ctx == "mimetypes":
        k = file_kind(name)
        return grid(PAGE, k, PAGE_EMBLEM_AT) if k else grid(PAGE)
    return None


# ---- procedural app sprites (drawn with shapes, then outlined) ----
import math


def _canvas():
    return [[None] * 16 for _ in range(16)]


def _disc(g, cx, cy, r, c, pred=None):
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d <= r and (pred is None or pred(x, y, d)):
                g[y][x] = CH[c]


def _thick_line(g, x0, y0, x1, y1, c, w=1):
    n = max(abs(x1 - x0), abs(y1 - y0)) * 2 + 1
    for i in range(n + 1):
        t = i / n
        x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
        for dx in range(w):
            for dy in range(w):
                if 0 <= x + dx < 16 and 0 <= y + dy < 16:
                    g[y + dy][x + dx] = CH[c]


def _outline(g):
    out = [r[:] for r in g]
    for y in range(16):
        for x in range(16):
            if g[y][x] is None and any(0 <= y + dy < 16 and 0 <= x + dx < 16 and g[y + dy][x + dx] is not None
                                       for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0))):
                out[y][x] = CH["K"]
    return out


def _firefox():
    g = _canvas()
    cx, cy = 7.5, 8.5
    _disc(g, cx, cy, 6.6, "O")                                          # fox body ring
    _disc(g, cx, cy, 6.6, "R", lambda x, y, d: d > 5.4 and (y > 10 or x < 3))   # red outer edge
    _disc(g, cx, cy, 5.0, "Y", lambda x, y, d: x < 8 or y > 9)          # warm inner glow
    _disc(g, 8.6, 7.6, 4.2, "V")                                        # purple globe
    _disc(g, 8.6, 7.6, 4.2, "M", lambda x, y, d: x + y > 18)            # globe shade
    _disc(g, 8.6, 7.6, 4.2, "U", lambda x, y, d: x + y < 13)            # bluish top
    g[5][7] = g[5][8] = g[6][7] = CH["W"]                               # shine
    for x, y in ((11, 1), (12, 1), (11, 2), (12, 2), (13, 2), (12, 3), (13, 3), (13, 4)):  # ear
        g[y][x] = CH["O"]
    return _outline(g)


def _discord():
    g = _canvas()
    for y in range(2, 14):
        for x in range(1, 15):
            if not ((x in (1, 14)) and (y in (2, 13))):
                g[y][x] = CH["U"]
    for y in range(5, 12):                                       # cream controller face
        for x in range(3, 13):
            corner = (x in (3, 12) and y in (5, 11)) or (y == 11 and 6 <= x <= 9)
            if not corner:
                g[y][x] = CH["W"]
    g[4][4] = g[4][11] = CH["W"]
    for ex in (5, 9):
        for dx in (0, 1):
            g[7][ex + dx] = g[8][ex + dx] = CH["U"]
    return _outline(g)


SPOTIFY = [
    "................",
    ".....KKKKKK.....",
    "...KKLLLLLLKK...",
    "..KLLLLLLLLLLK..",
    ".KLLkkkkkkkkLLK.",
    ".KLkLLLLLLLLkLK.",
    ".KLLLLLLLLLLLLK.",
    ".KLLLkkkkkkLLLK.",
    ".KLLkLLLLLLkLLK.",
    ".KLLLLLLLLLLLLK.",
    ".KLLLLkkkkLLLLK.",
    "..KLLkLLLLkLLK..",
    "..KELLLLLLLLEK..",
    "...KKEEEEEEKK...",
    ".....KKKKKK.....",
    "................",
]

VSCODE = [
    "................",
    ".KKKKKKKKKKKKKK.",
    ".KUUUUUUUUUUUUK.",
    ".KUUUUUUUUUUUKK.",
    ".KUUUUUUUUUUUKK.",
    ".KUUUWWUUWWUUKK.",
    ".KUUWWUUUUWWUKK.",
    ".KUWWUUUUUUWWKK.",
    ".KUWWUUUUUUWWKK.",
    ".KUUWWUUUUWWUKK.",
    ".KUUUWWUUWWUUKK.",
    ".KUUUUUUUUUUUKK.",
    ".KUUUUUUUUUUUKK.",
    ".KKKKKKKKKKKKKK.",
    "..KKKKKKKKKKKKK.",
    "................",
]


def _spotify():
    return grid(SPOTIFY)


def _vscode():
    return grid(VSCODE)


def tile(fill, shade, glyph, at=(3, 5)):
    """App tile with the same footprint, outline, highlight and bottom band as the folder sprite."""
    rows = ["................", "................",
            ".KKKKKKKKKKKKKK."] + \
           ["K" + fill * 14 + "K" for _ in range(11)] + \
           ["K" + shade * 14 + "K", ".KKKKKKKKKKKKKK."]
    g = [[CH[c] for c in r] for r in rows]
    g[3][1] = CH["W"]
    gx, gy = at
    for dy, r in enumerate(glyph):
        for dx, c in enumerate(r):
            if c != ".":
                g[gy + dy][gx + dx] = CH[c]
    return g


GLYPHS = {
    "firefox": ("O", "R", ["...VVVV...",
                           "..VUUVVV..",
                           ".VUVVVVVM.",
                           ".VVVVVVVM.",
                           ".VVVVVVMM.",
                           ".VVVVVMMM.",
                           "..VMMMMM..",
                           "...MMMM..."]),
    "discord": ("I", "J", ["..W....W..",
                           ".WWWWWWWW.",
                           "WWWWWWWWWW",
                           "WWIIWWIIWW",
                           "WWIIWWIIWW",
                           "WWWWWWWWWW",
                           "WWW....WWW",
                           ".W......W."]),
    "spotify": ("L", "E", ["..........",
                           ".kkkkkkkk.",
                           "k........k",
                           "..kkkkkk..",
                           ".k......k.",
                           "...kkkk...",
                           "..k....k..",
                           ".........."]),
    "terminal": ("C", "k", ["..........",
                            ".L........",
                            "..L.......",
                            "...L......",
                            "..L.......",
                            ".L...LLLL.",
                            "..........",
                            ".........."]),
    "vscode": ("U", "N", ["..........",
                          "..W....W..",
                          ".W......W.",
                          "W........W",
                          ".W......W.",
                          "..W....W..",
                          "..........",
                          ".........."]),
}


def _logo_canvas(w=12, h=10):
    return [["." for _ in range(w)] for _ in range(h)]


def firefox_glyph():
    g = _logo_canvas()
    cx, cy = 6.0, 5.6
    for y in range(10):
        for x in range(12):
            d = math.hypot(x - cx, y - cy)
            a = math.degrees(math.atan2(y - cy, x - cx)) % 360      # 0 right, 90 down, 180 left, 270 up
            globe = math.hypot(x - 6.6, y - 4.8) <= 3.2
            body = (90 <= a <= 285 and 3.0 <= d <= 5.6) or (25 <= a < 90 and 4.2 <= d <= 5.6)
            if body and not globe:
                if a > 200 and d < 4.2:
                    g[y][x] = "Y"                                   # bright inner top-left
                elif 60 < a < 190 and d > 4.7:
                    g[y][x] = "R"                                   # deep red outer bottom
                else:
                    g[y][x] = "O"
            elif globe:
                g[y][x] = "V" if x + y < 9 else ("M" if x + y > 13 else "I")
    # fox head and ears sweeping over the top right of the globe
    for x, y in ((8, 0), (11, 0), (7, 1), (8, 1), (9, 1), (10, 1), (11, 1),
                 (6, 0), (9, 2), (10, 2), (11, 2), (11, 3), (11, 4)):
        g[y][x] = "O"
    g[1][9] = g[1][10] = "Y"
    return ["".join(r) for r in g]


VSCODE_GLYPH = [
    "........UUN.",
    ".UU....UUUN.",
    "UUUU..UUUUN.",
    ".UUUUUU.UUN.",
    "...UUU..UUN.",
    "...UUU..UUN.",
    ".UUUUUU.UUN.",
    "UUUU..UUUUN.",
    ".UU....UUUN.",
    "........UUN.",
]


def _app_tile(key):
    fill, shade, glyph = GLYPHS[key]
    return tile(fill, shade, glyph)


APP_SPRITES = {
    "firefox": lambda: tile("W", "H", firefox_glyph(), (2, 4)), "discord": lambda: _app_tile("discord"),
    "spotify": lambda: _app_tile("spotify"), "code": lambda: tile("W", "H", VSCODE_GLYPH, (2, 4)),
    "vscode": lambda: tile("W", "H", VSCODE_GLYPH, (2, 4)),
    "visual-studio-code": lambda: tile("W", "H", VSCODE_GLYPH, (2, 4)),
}


def app_sprite(name):
    n = name.lower().replace("pixelboy-", "")
    key = n.split("_")[0]
    if key in APP_SPRITES and not n.endswith("url-handler") or n in ("code_code-url-handler",):
        return APP_SPRITES[key]() if key in APP_SPRITES else None
    for k in ("firefox", "discord", "spotify"):
        if n.startswith(k):
            return APP_SPRITES[k]()
    return None
