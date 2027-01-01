#!/usr/bin/python3
"""Render the README preview images into docs/. Needs the fonts from apply.sh (Pixelify Sans, VT323)."""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "icons"))
import sprites32 as S
from sprites import FOLDER_NAMES, file_kind

FONTS = os.path.expanduser("~/.local/share/fonts/pixelboy")
NAVY, CREAM, PEACH, INK = "#1d2b53", "#fff1e8", "#ffccaa", "#0d1838"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def sprite_png(grid, scale):
    im = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c is not None:
                h = S.PAL32_LIST[c]
                im.putpixel((x, y), tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    return im.resize((32 * scale, 32 * scale), Image.NEAREST)


def wallpaper(script, out_name):
    """Run a wallpaper generator into a temp HOME-free path by reading its output file."""
    path = subprocess.run(["/usr/bin/python3", os.path.join(ROOT, script)], capture_output=True, text=True).stdout.strip()
    im = Image.open(path).convert("RGB")
    im.resize((960, 540), Image.NEAREST).save(os.path.join(HERE, out_name))
    return im


# ---- icon sheet ----
ICONS = [("places", "folder", "Folder"), ("places", "folder-documents", "Documents"),
         ("places", "folder-download", "Downloads"), ("places", "folder-music", "Music"),
         ("places", "folder-pictures", "Pictures"), ("places", "folder-videos", "Videos"),
         ("places", "user-desktop", "Desktop"), ("places", "folder-publicshare", "Public"),
         ("places", "folder-remote", "Network"), ("places", "folder-recent", "Recent"),
         ("mimetypes", "text-plain", "Text"), ("mimetypes", "image-png", "Image"),
         ("mimetypes", "audio-mpeg", "Audio"), ("mimetypes", "video-mp4", "Video"),
         ("mimetypes", "application-zip", "Archive"), ("mimetypes", "text-x-python", "Code"),
         ("mimetypes", "application-pdf", "PDF"), ("mimetypes", "application-vnd.oasis.opendocument.spreadsheet", "Sheet"),
         ("mimetypes", "application-vnd.oasis.opendocument.presentation", "Slides"),
         ("mimetypes", "application-x-executable", "Program"), ("devices", "drive-harddisk", "Drive")]
cols, cell, sc = 7, 150, 3
rows = (len(ICONS) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cell + 40, rows * cell + 40), NAVY)
d = ImageDraw.Draw(sheet)
lab = font("PixelifySans.ttf", 18)
for i, (ctx, name, label) in enumerate(ICONS):
    g = S.sprite32_for(ctx, name, FOLDER_NAMES, file_kind)
    x, y = 20 + (i % cols) * cell, 20 + (i // cols) * cell
    im = sprite_png(g, sc)
    sheet.paste(im, (x + (cell - 96) // 2, y + 8), im)
    w = d.textlength(label, font=lab)
    d.text((x + (cell - w) / 2, y + 112), label, font=lab, fill=CREAM)
sheet.save(os.path.join(HERE, "icons.png"))

# ---- wallpapers ----
ocean = wallpaper("wallpapers/ocean.py", "wallpaper-ocean.png")
wallpaper("wallpapers/dusk.py", "wallpaper-dusk.png")

# ---- banner: ocean crop + title ----
ban = ocean.crop((0, 0, 1920, 640)).resize((1280, 427), Image.NEAREST)
d = ImageDraw.Draw(ban)
title = font("PixelifySans.ttf", 96)
sub = font("PixelifySans.ttf", 30)
t, s = "lupy-uwuntu", "a cosy pixel-art makeover for Ubuntu"
tw, sw = d.textlength(t, font=title), d.textlength(s, font=sub)
tx, ty = (1280 - tw) / 2, 120
for dx, dy in ((6, 6), (4, 4)):
    d.text((tx + dx, ty + dy), t, font=title, fill=INK)
d.text((tx, ty), t, font=title, fill=CREAM)
d.rectangle(((1280 - sw) / 2 - 18, 262, (1280 + sw) / 2 + 18, 312), fill=NAVY, outline="#000000", width=3)
d.text(((1280 - sw) / 2, 268), s, font=sub, fill=PEACH)
# a row of icons along the bottom
for i, (ctx, name, _) in enumerate(ICONS[:10]):
    im = sprite_png(S.sprite32_for(ctx, name, FOLDER_NAMES, file_kind), 2)
    ban.paste(im, (1280 // 2 - 5 * 76 + i * 76 + 6, 340), im)
ban.save(os.path.join(HERE, "banner.png"))

# ---- palette ----
swatches = [("#1d2b53", "navy · accent"), ("#0d1838", "terminal"), ("#fff6ec", "content"), ("#fbe9d7", "window"),
            ("#f6dcc3", "sidebar"), ("#ffccaa", "peach · active"), ("#ffd84a", "folders"), ("#e2c3a6", "lines")]
pal = Image.new("RGB", (len(swatches) * 150 + 20, 170), NAVY)
d = ImageDraw.Draw(pal)
small = font("PixelifySans.ttf", 16)
for i, (hx, name) in enumerate(swatches):
    x = 20 + i * 150
    d.rectangle((x + 6, 26, x + 126, 106), fill="#000000")
    d.rectangle((x, 20, x + 120, 100), fill=hx, outline="#000000", width=3)
    d.text((x, 112), hx, font=small, fill=CREAM)
    d.text((x, 134), name, font=small, fill=PEACH)
pal.save(os.path.join(HERE, "palette.png"))

# ---- terminal mock ----
PAL16 = ['#1a2444', '#ff4d6d', '#4fe08a', '#ffd84a', '#4aa8ff', '#c88cff', '#5fe0ff', '#e8e0d8']
term = Image.new("RGB", (900, 360), INK)
d = ImageDraw.Draw(term)
d.rectangle((0, 0, 899, 40), fill="#fbe9d7")
d.line((0, 40, 899, 40), fill=NAVY, width=3)
d.text((20, 8), "~ : bash", font=font("PixelifySans.ttf", 22), fill=NAVY)
for i, c in enumerate(("#ff4d6d", "#ffd84a", "#4fe08a")):
    d.rectangle((820 + i * 24, 12, 836 + i * 24, 28), fill=c, outline="#000000", width=2)
mono = font("VT323-Regular.ttf", 30)
lines = [
    [("lupy@uwuntu", "#4fe08a"), (":", CREAM), ("~", "#4aa8ff"), ("$ ", CREAM), ("ls", CREAM)],
    [("Desktop  Documents  Downloads  ", "#4aa8ff"), ("Music  ", "#4aa8ff"), ("notes.txt  ", CREAM), ("run.sh", "#4fe08a")],
    [("lupy@uwuntu", "#4fe08a"), (":", CREAM), ("~", "#4aa8ff"), ("$ ", CREAM), ("git status", CREAM)],
    [("On branch ", CREAM), ("main", "#5fe0ff")],
    [("  modified:   ", "#ff4d6d"), ("fish.py", "#ff4d6d")],
    [("lupy@uwuntu", "#4fe08a"), (":", CREAM), ("~", "#4aa8ff"), ("$ ", CREAM), ("echo ", CREAM), ('"blub blub"', "#ffd84a")],
    [("blub blub", CREAM)],
    [("lupy@uwuntu", "#4fe08a"), (":", CREAM), ("~", "#4aa8ff"), ("$ ", CREAM)],
]
y = 56
for ln in lines:
    x = 20
    for txt, col in ln:
        d.text((x, y), txt, font=mono, fill=col)
        x += d.textlength(txt, font=mono)
    y += 36
d.rectangle((x, y - 34, x + 13, y - 8), fill=PEACH)
term.save(os.path.join(HERE, "terminal.png"))
print("previews written to", HERE)
