#!/usr/bin/env python3
"""Turn a small/blurry pixel-art image into a crisp 1920x1080 wallpaper and apply it.

Usage: python3 set_wallpaper.py IMAGE [native_height]
native_height = the image's real pixel rows (default: half its height, right for most web copies).
"""
import os, subprocess, sys
from PIL import Image, ImageFilter

src = Image.open(sys.argv[1]).convert("RGB")
nh = int(sys.argv[2]) if len(sys.argv) > 2 else src.height // 2
nw = round(src.width * nh / src.height)
nat = src.filter(ImageFilter.MedianFilter(3)).resize((nw, nh), Image.BOX)          # undo JPEG smear
nat = nat.quantize(colors=48, method=Image.Quantize.MEDIANCUT, kmeans=4,
                   dither=Image.Dither.NONE).convert("RGB")                          # clean flat colours
W, H = 1920, 1080
s = max(W / nw, H / nh)
big = nat.resize((round(nw * s), round(nh * s)), Image.NEAREST)                     # hard-edged upscale
l, t = (big.width - W) // 2, (big.height - H) // 2
out = os.path.expanduser("~/.local/share/backgrounds/pixelboy-custom.png")
big.crop((l, t, l + W, t + H)).save(out)
for key in ("picture-uri", "picture-uri-dark"):
    subprocess.run(["/usr/bin/gsettings", "set", "org.gnome.desktop.background", key, ""])
    subprocess.run(["/usr/bin/gsettings", "set", "org.gnome.desktop.background", key, "file://" + out])
print("wallpaper set:", out)
