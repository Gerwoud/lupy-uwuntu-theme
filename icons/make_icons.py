#!/usr/bin/python3
"""Build the PixelBoy icon theme: 32x32 retro pixel art for normal sizes, 16x16 sprites for tiny ones.

Usage: /usr/bin/python3 icons/make_icons.py [--preview OUT.png NAME...]
Builds ~/.local/share/icons/PixelBoy and desktop overrides for apps whose icon is an absolute path.
"""
import io, os, re, sys, glob, json, configparser
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GdkPixbuf
from PIL import Image, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites import sprite_for, FOLDER_NAMES, file_kind
from sprites32 import sprite32_for, PAL32_LIST

GRID = 16                      # pixel grid per icon
BLOCK = 8                      # source pixels per output pixel when voting
# PICO-8 16-colour palette; index 0 (black) is the outline colour
PAL = ["#000000", "#1d2b53", "#7e2553", "#008751", "#ab5236", "#5f574f", "#c2c3c7", "#fff1e8",
       "#ff004d", "#ffa300", "#ffec27", "#00e436", "#29adff", "#83769c", "#ff77a8", "#ffccaa",
       "#5d6cf0", "#3a44b0", "#0b66c3", "#2b2b3b"]   # extras: indigo, dark indigo, deep blue, charcoal
HOME = os.path.expanduser("~")
THEME = f"{HOME}/.local/share/icons/PixelBoy"
APPS_DIR = f"{HOME}/.local/share/applications"
STATE = os.path.join(HOME, ".local/state/lupy-uwuntu")
os.makedirs(STATE, exist_ok=True)
MANIFEST = os.path.join(STATE, "desktop-overrides.json")
CONTEXTS = {"apps": "Applications", "places": "Places", "mimetypes": "MimeTypes", "devices": "Devices", "status": "Status"}

theme = Gtk.IconTheme()
theme.set_custom_theme("Yaru")


def load(src, size=256):
    """src: icon name or absolute path -> PIL RGBA or None."""
    try:
        if os.path.isabs(src):
            pb = GdkPixbuf.Pixbuf.new_from_file_at_size(src, size, size)
        else:
            info = theme.lookup_icon(src, size, Gtk.IconLookupFlags.FORCE_SIZE | Gtk.IconLookupFlags.FORCE_REGULAR)
            if not info or "symbolic" in (info.get_filename() or ""):
                return None
            pb = info.load_icon()
    except Exception:
        return None
    ok, buf = pb.save_to_bufferv("png", [], [])
    return Image.open(io.BytesIO(buf)).convert("RGBA")


def pixelate(img, size=GRID, pal=None):
    """-> size x size list of palette indices or None (transparent)."""
    inner = size - 2
    # crop to content so small glyphs fill the grid
    bbox = img.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox()
    if not bbox:
        return None
    img = img.crop(bbox)
    w, h = img.size
    s = max(w, h)
    sq = Image.new("RGBA", (s, s))
    sq.paste(img, ((s - w) // 2, (s - h) // 2))
    big = sq.resize((inner * BLOCK, inner * BLOCK), Image.LANCZOS)
    alpha = big.getchannel("A").load()
    rgb = ImageEnhance.Color(big.convert("RGB")).enhance(1.3)
    palimg = Image.new("P", (1, 1))
    pal = pal or PAL
    flat = [int(c[i:i + 2], 16) for c in pal for i in (1, 3, 5)]
    palimg.putpalette(flat + [0] * (768 - len(flat)))
    q = rgb.quantize(palette=palimg, dither=Image.Dither.NONE).load()
    # the icon's dominant colour; details in other colours get extra vote weight so they survive
    totals = {}
    for y in range(inner * BLOCK):
        for x in range(inner * BLOCK):
            if alpha[x, y] > 128:
                totals[q[x, y]] = totals.get(q[x, y], 0) + 1
    if not totals:
        return None
    dom = max(totals, key=totals.get)
    grid = [[None] * size for _ in range(size)]
    found = False
    for by in range(inner):
        for bx in range(inner):
            votes = {}
            for y in range(by * BLOCK, by * BLOCK + BLOCK):
                for x in range(bx * BLOCK, bx * BLOCK + BLOCK):
                    if alpha[x, y] > 128:
                        votes[q[x, y]] = votes.get(q[x, y], 0) + 1
            if sum(votes.values()) >= BLOCK * BLOCK * 0.4:
                grid[by + 1][bx + 1] = max(votes, key=lambda c: votes[c] * (1 if c == dom else 2.2))
                found = True
    if not found:
        return None
    # 1px black outline around the silhouette (index 0 is black in both palettes)
    out = [row[:] for row in grid]
    for y in range(size):
        for x in range(size):
            if grid[y][x] is None and any(
                0 <= y + dy < size and 0 <= x + dx < size and grid[y + dy][x + dx] is not None
                for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0))):
                out[y][x] = 0
    return out


LOGO_TILE = ("firefox",)      # real logo shrunk onto a cream tile


def logo_tile(name, src):
    n = name.replace("pixelboy-", "")
    if not any(n == k or n.startswith(k + "_") for k in LOGO_TILE) or n.endswith("url-handler"):
        return None
    img = load(src)
    glyph = pixelate(img, 11) if img else None
    if not glyph:
        return None
    from sprites import tile
    g = tile("W", "H", [])
    for y, row in enumerate(glyph):
        for x, c in enumerate(row):
            if c is not None:
                g[3 + y][2 + x] = c
    return g


def to_svg(grid, pal=None):
    pal = pal or PAL
    n = len(grid)
    rects = []
    for y, row in enumerate(grid):
        x = 0
        while x < n:
            c = row[x]
            if c is None:
                x += 1; continue
            x0 = x
            while x < n and row[x] == c:
                x += 1
            rects.append(f'<rect x="{x0}" y="{y}" width="{x - x0}" height="1" fill="{pal[c]}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n}" height="{n}" '
            f'viewBox="0 0 {n} {n}" shape-rendering="crispEdges">' + "".join(rects) + "</svg>")


def render_png(grid, scale=8, pal=None):
    pal = pal or PAL
    n = len(grid)
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c is not None:
                im.putpixel((x, y), tuple(int(pal[c][i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    return im.resize((n * scale, n * scale), Image.NEAREST)


def grid16(ctx, name, src, img):
    g = logo_tile(name, src) if ctx == "apps" else None
    if g is None:
        g = sprite_for(ctx, name)
    if g is None and img:
        g = pixelate(img)
    return g


SYMMETRIC = ("discord",)      # logos that are mirror-symmetric: copy the left half onto the right


def symmetrize(g):
    n = len(g)
    return [row[:n // 2] + row[:n // 2][::-1] for row in g]


def grid32(ctx, name, img):
    g = sprite32_for(ctx, name, FOLDER_NAMES, file_kind)
    if g is None and img:
        g = pixelate(img, 32, PAL32_LIST)
        if g and any(k in name.lower() for k in SYMMETRIC):
            g = symmetrize(g)
    return g


def write(ctx, name, src):
    img = None if (sprite_for(ctx, name) and sprite32_for(ctx, name, FOLDER_NAMES, file_kind)) else load(src)
    g16, g32 = grid16(ctx, name, src, img), grid32(ctx, name, img)
    if not (g16 or g32):
        return False
    for sub, g, pal in (("16x16", g16, PAL), ("scalable", g32 or g16, PAL32_LIST if g32 else PAL)):
        if g:
            d = f"{THEME}/{sub}/{ctx}"
            os.makedirs(d, exist_ok=True)
            with open(f"{d}/{name}.svg", "w") as f:
                f.write(to_svg(g, pal))
    return True


def desktop_files():
    dirs = ["/usr/share/applications", "/var/lib/snapd/desktop/applications",
            "/var/lib/flatpak/exports/share/applications", f"{HOME}/.local/share/flatpak/exports/share/applications"]
    for d in dirs:
        yield from glob.glob(f"{d}/*.desktop")
    for f in glob.glob(f"{APPS_DIR}/*.desktop"):
        yield f


def main():
    if "--preview" in sys.argv:
        i = sys.argv.index("--preview")
        out, names = sys.argv[i + 1], sys.argv[i + 2:]
        tiles = []
        for n in names:
            ctx, _, n = n.rpartition(":") if ":" in n and not n.startswith("/") else ("apps", "", n)
            img = load(n) or Image.new("RGBA", (256, 256))
            g = (logo_tile(n, n) if ctx == "apps" and n.startswith("/") else None) or sprite_for(ctx, n) or pixelate(img)
            if g:
                tiles.append((img.resize((128, 128)), render_png(g, 8)))
        sheet = Image.new("RGBA", (len(tiles) * 136, 272), "#e8e0f0")
        for k, (orig, pix) in enumerate(tiles):
            sheet.paste(orig, (k * 136 + 4, 4), orig)
            sheet.paste(pix, (k * 136 + 4, 140), pix)
        sheet.save(out)
        print(out, len(tiles), "icons")
        return

    done = set()
    # 0. hand-drawn folder sprites, also for names Yaru lacks
    for name in FOLDER_NAMES:
        ctx = "apps" if name in ("org.gnome.Nautilus", "system-file-manager") else "places"
        write(ctx, name, name)
        done.add((ctx, name))
    for name in ("user-trash", "user-trash-full"):
        for ctx in ("places", "status"):
            write(ctx, name, name)
            done.add((ctx, name))
    # 1. Yaru full-colour icons
    for ctx in CONTEXTS:
        for p in glob.glob(f"/usr/share/icons/Yaru/256x256/{ctx}/*.png") + \
                 glob.glob(f"/usr/share/icons/Yaru/scalable/{ctx}/*.svg"):
            name = os.path.basename(p).rsplit(".", 1)[0]
            if "symbolic" in name or (ctx, name) in done:
                continue
            if write(ctx, name, p):
                done.add((ctx, name))
    # 2. every app's icon from its .desktop file
    manifest = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else []
    for df in desktop_files():
        try:
            txt = open(df, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        m = re.search(r"^Icon=(.+)$", txt, re.M)
        if not m:
            continue
        icon = m.group(1).strip()
        if os.path.isabs(icon):
            base = os.path.basename(df)
            name = "pixelboy-" + base[:-8]
            if not write("apps", name, icon):
                continue
            done.add(("apps", name))
            target = f"{APPS_DIR}/{base}"
            if os.path.dirname(df) == APPS_DIR and base not in manifest:
                continue                     # never rewrite the user's own launchers
            os.makedirs(APPS_DIR, exist_ok=True)
            with open(target, "w") as f:
                f.write(re.sub(r"^Icon=.*$", f"Icon={name}", txt, flags=re.M))
            if base not in manifest:
                manifest.append(base)
        elif icon.startswith("pixelboy-"):
            continue                         # our own launcher copy; already built from the original
        elif ("apps", icon) not in done and write("apps", icon, icon):
            done.add(("apps", icon))
    json.dump(manifest, open(MANIFEST, "w"), indent=1)

    dirs = [f"16x16/{c}" for c in CONTEXTS] + [f"scalable/{c}" for c in CONTEXTS]
    with open(f"{THEME}/index.theme", "w") as f:
        f.write("[Icon Theme]\nName=PixelBoy\nComment=Retro pixel-art icons (16px sprites + 32px art)\n"
                "Inherits=Yaru,hicolor\nDirectories=" + ",".join(dirs) + "\n\n")
        for c, label in CONTEXTS.items():
            f.write(f"[16x16/{c}]\nContext={label}\nSize=16\nMinSize=8\nMaxSize=23\nType=Scalable\n\n")
            f.write(f"[scalable/{c}]\nContext={label}\nSize=32\nMinSize=24\nMaxSize=512\nType=Scalable\n\n")
    os.system(f"/usr/bin/gtk-update-icon-cache -f -t {THEME} >/dev/null 2>&1")
    os.system(f"/usr/bin/update-desktop-database {APPS_DIR} >/dev/null 2>&1")
    n = sum(len(os.listdir(f"{THEME}/{d}")) for d in dirs if d.startswith("scalable") and os.path.isdir(f"{THEME}/{d}"))
    print(f"PixelBoy: {n} icons, {len(manifest)} launcher overrides")


if __name__ == "__main__":
    main()
