import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import sprites32 as S
from sprites import FOLDER_NAMES, file_kind
names = sys.argv[2:]
S_ = 4
tiles = []
for n in names:
    ctx, _, nm = n.partition(":")
    g = S.sprite32_for(ctx, nm, FOLDER_NAMES, file_kind)
    im = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    for y, row in enumerate(g):
        for x, c in enumerate(row):
            if c is not None:
                h = S.PAL32_LIST[c]; im.putpixel((x, y), tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) + (255,))
    tiles.append(im.resize((32 * S_, 32 * S_), Image.NEAREST))
cols = 8
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGBA", (cols * (32 * S_ + 8) + 8, rows * (32 * S_ + 8) + 8), "#3fb8b0")
for i, t in enumerate(tiles):
    sheet.paste(t, (8 + (i % cols) * (32 * S_ + 8), 8 + (i // cols) * (32 * S_ + 8)), t)
sheet.save(sys.argv[1])
