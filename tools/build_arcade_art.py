#!/usr/bin/env python3
"""Build a custom vanilla-style arcade exterior using the cafe generator's structure.

The 112x128 Big Shed sprite supplies the game-compatible silhouette and architecture.
The facade is rebuilt with arcade windows, cabinets, striped canopy, wood trim, warm
lights, and a wide 48x22 marquee-style ARCADE sign (5x7 lettering, bulb rows).
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "reference" / "BentleyPlayz_MoreDrinks" / "reference-assets"
SHED = REF / "Buildings_Big Shed.png"
TOWN = REF / ".._.._.._.._.._.._.._.._Maps_spring_town.png"
W, H = 112, 128
DOOR_X0, DOOR_X1 = 47, 65
SIGN_CROP = (270, 245, 330, 295)
PANEL = (16, 12, 48, 44)

def hx(s):
    return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5)) + (255,)

def lum(c):
    return (0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]) / 255

def ramp(c, lo, hi, lmin=0.06, lmax=0.78):
    t = max(0.0, min(1.0, (lum(c) - lmin) / (lmax - lmin)))
    lo, hi = hx(lo), hx(hi)
    return tuple(round(lo[i] + (hi[i] - lo[i]) * t) for i in range(3)) + (255,)

ROOF_REDS = {hx(c) for c in ("#7d090b", "#9e1f11", "#cc421c", "#ff6d32", "#590919")}
BRICKS = {hx(c) for c in ("#eab066", "#a9815e", "#b0835d", "#dab392", "#7c5333",
                          "#84552f", "#532e11", "#3a2019", "#502402", "#5e300d")}
WALLS = {hx(c) for c in ("#a44629", "#842d15", "#c85c22", "#e36f34", "#e58d34",
                         "#f9a448", "#ffc969", "#60171c")}
OUTLINE = hx("#3b0015")
NAVY = hx("#171c38")
CREAM = {"hi": hx("#fff0cb"), "base": hx("#e6c990"), "shade": hx("#b98a61")}
PURPLE, PURPLE_D = hx("#7651a5"), hx("#3c2a68")
GOLD, GOLD_D = hx("#f4c65b"), hx("#9b633b")
TEAL = hx("#58c8bd")
SHADOW = hx("#171326")

def recolor(img):
    px = img.load()
    for y in range(H):
        for x in range(W):
            c = px[x, y]
            if c[3] < 128:
                continue
            in_door = DOOR_X0 <= x <= DOOR_X1 and y >= 86
            if c in ROOF_REDS:
                px[x, y] = ramp(c, "#292342", "#9a7bc0") if not in_door else ramp(c, "#3a241d", "#a16b43")
            elif c in BRICKS and 76 <= x <= 97 and y <= 46:
                px[x, y] = ramp(c, "#352c55", "#c0a5df")
            elif c == OUTLINE:
                px[x, y] = hx("#281d39") if in_door else NAVY
            elif c in WALLS:
                k = y % 4
                px[x, y] = CREAM["hi"] if k == 0 else CREAM["shade"] if k == 3 else CREAM["base"]
    return img

def clapboard(y):
    k = y % 4
    return CREAM["hi"] if k == 0 else CREAM["shade"] if k == 3 else CREAM["base"]

def clean(img):
    px = img.load()
    for y in range(58, 80):
        for step, x_from, x_to in ((-1, 39, 0), (1, 73, W - 1)):
            xb = None
            for x in range(x_from, x_to, step):
                c = px[x, y]
                if c[3] == 255 and c[2] >= c[0] + 8 and c != NAVY:
                    xb = x
                    break
            if xb is None:
                continue
            lo, hi = sorted((xb + 3 * -step, x_from))
            for x in range(lo, hi + 1):
                if px[x, y] == NAVY:
                    px[x, y] = clapboard(y)
    for x0, x1 in ((18, 40), (72, 92)):
        for y in range(72, 126):
            for x in range(x0, x1 + 1):
                c = px[x, y]
                if c[3] == 255 and c not in CREAM.values():
                    px[x, y] = clapboard(y)

def arcade_window(d, cx, y0=87, y1=104):
    frame, frame_dark = hx("#51355f"), hx("#241b38")
    x0, x1 = cx - 10, cx + 10
    d.rectangle((x0, y0, x1, y1), fill=frame, outline=NAVY)
    d.rectangle((x0 + 2, y0 + 2, x1 - 2, y1 - 2), fill=hx("#24314d"))
    cabinet_cols = (hx("#ef6d73"), hx("#f1c45d"), hx("#62c9bd"))
    for i, col in enumerate(cabinet_cols):
        bx = x0 + 4 + i * 5
        d.rectangle((bx, y0 + 4, bx + 3, y1 - 4), fill=frame_dark, outline=col)
        d.rectangle((bx + 1, y0 + 5, bx + 2, y0 + 8), fill=col)
        d.point((bx + 2, y0 + 10), fill=hx("#fff0cb"))
        d.line((bx, y1 - 3, bx + 3, y1 - 3), fill=GOLD)
    d.line((cx, y0 + 2, cx, y1 - 2), fill=frame)
    d.line((x0 - 1, y1 + 1, x1 + 1, y1 + 1), fill=frame_dark)
    d.line((x0 - 1, y1 + 2, x1 + 1, y1 + 2), fill=NAVY)

def canopy(d, x0, x1, y0, y1, stripe=4):
    for x in range(x0, x1 + 1):
        col = PURPLE if ((x - x0) // stripe) % 2 == 0 else GOLD
        edge = y1 + (1 if ((x - x0) // stripe) % 2 == 0 else 0)
        for y in range(y0, edge + 1):
            d.point((x, y), fill=col)
    d.line((x0, y0, x1, y0), fill=PURPLE_D)
    d.line((x0 - 1, y0 + 1, x0 - 1, y1), fill=NAVY)
    d.line((x1 + 1, y0 + 1, x1 + 1, y1), fill=NAVY)
    for x in range(x0, x1 + 1):
        edge = y1 + (1 if ((x - x0) // stripe) % 2 == 0 else 0)
        d.point((x, edge + 1), fill=NAVY)

def pilaster(d, x):
    d.line((x, 77, x, 119), fill=GOLD_D)
    d.line((x + 1, 77, x + 1, 119), fill=hx("#fff0cb"))
    d.line((x - 1, 77, x + 2, 77), fill=NAVY)
    d.line((x - 1, 119, x + 2, 119), fill=NAVY)

def lights(d, y_base=73, x0=5, x1=107):
    cols = (GOLD, hx("#ff9eae"), TEAL, hx("#c9a5ff"))
    for x in range(x0, x1 + 1):
        t = (x - x0) / (x1 - x0)
        y = y_base + round(2 * 3 * t * (1 - t))
        d.point((x, y), fill=SHADOW)
    for i, x in enumerate(range(x0 + 4, x1 - 2, 7)):
        t = (x - x0) / (x1 - x0)
        y = y_base + round(2 * 3 * t * (1 - t))
        d.point((x, y + 1), fill=cols[i % len(cols)])
        d.point((x, y + 2), fill=cols[i % len(cols)])

# --- ARCADE SIGN (redone 0.3.7) -------------------------------------------------------
# Wide marquee sign, 48x22 px, baked into the exterior at (SIGN_X, SIGN_Y). Real 5x7 lettering
# (the old 3x5 letters touched the frame and were unreadable in-game). The same geometry is
# reused by the flashing overlay frames (build_sign_frames) so they line up pixel-for-pixel:
#   row 0      outline        row 1      gold frame      rows 2-3  bulb row (y=3)
#   rows 7-13  letters        row 18     bulb row        rows 20-21 frame/outline
SIGN_X, SIGN_Y, SIGN_W, SIGN_H = 32, 46, 48, 22
LETTER_X, LETTER_Y = 6, 7          # 6 letters * 5px + 5 gaps = 35px wide, centred in 48
GLYPHS = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "C": ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
}
BULB_XS = list(range(4, SIGN_W - 3, 4))      # 11 bulbs per row, top row y=3, bottom row y=18
BULB_YS = (3, 18)


def letter_pixels():
    for i, ch in enumerate("ARCADE"):
        for yy, row in enumerate(GLYPHS[ch]):
            for xx, bit in enumerate(row):
                if bit == "1":
                    yield (LETTER_X + i * 6 + xx, LETTER_Y + yy)


def draw_sign_base(img):
    """Static sign painted into the exterior (also what you see if the overlay is absent)."""
    sign = Image.new("RGBA", (SIGN_W, SIGN_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(sign)
    d.rectangle((0, 0, SIGN_W - 1, SIGN_H - 1), fill=NAVY)                       # outline
    d.rectangle((1, 1, SIGN_W - 2, SIGN_H - 2), fill=GOLD_D)                     # frame shadow
    d.rectangle((1, 1, SIGN_W - 3, SIGN_H - 3), outline=GOLD)                    # frame light
    d.rectangle((2, 2, SIGN_W - 3, SIGN_H - 3), fill=hx("#1b1533"))              # dark face
    d.rectangle((3, 5, SIGN_W - 4, SIGN_H - 6), fill=hx("#2a2050"))              # letter band
    for y in BULB_YS:
        for x in BULB_XS:
            d.point((x, y), fill=hx("#ffe9a6"))
    for x, y in letter_pixels():                                                 # letter shadow
        d.point((x + 1, y + 1), fill=hx("#7a2f7a"))
    for x, y in letter_pixels():                                                 # letters
        d.point((x, y), fill=hx("#fff0cb"))
    img.alpha_composite(sign, (SIGN_X, SIGN_Y))


FRAME_PALETTES = [  # (bulb A, bulb B, letter) per animation frame
    (hx("#ff4fa8"), hx("#ffe14a"), hx("#7ff3ff")),
    (hx("#ffe14a"), hx("#4fe0c8"), hx("#ff9ed0")),
    (hx("#4fe0c8"), hx("#b58cff"), hx("#ffe14a")),
    (hx("#b58cff"), hx("#ff4fa8"), hx("#9dffb0")),
    (hx("#ffffff"), hx("#ffe14a"), hx("#ff7a7a")),
]


def build_sign_frames():
    """5 transparent 48x22 frames: only bulbs + letters, drawn over the baked sign by ModEntry."""
    sheet = Image.new("RGBA", (SIGN_W * len(FRAME_PALETTES), SIGN_H), (0, 0, 0, 0))
    for f, (ca, cb, cl) in enumerate(FRAME_PALETTES):
        fr = Image.new("RGBA", (SIGN_W, SIGN_H), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        for row, y in enumerate(BULB_YS):
            for i, x in enumerate(BULB_XS):
                lit = (i + f + row) % 2 == 0
                d.point((x, y), fill=ca if lit else cb)
        for x, y in letter_pixels():
            d.point((x, y), fill=cl)
        sheet.paste(fr, (f * SIGN_W, 0))
    return sheet


def build():
    img = Image.open(SHED).convert("RGBA")
    assert img.size == (W, H), img.size
    recolor(img)
    clean(img)
    d = ImageDraw.Draw(img)
    arcade_window(d, 27)
    arcade_window(d, 85)
    canopy(d, 17, 37, 80, 85)
    canopy(d, 74, 94, 80, 85)
    canopy(d, 43, 68, 78, 84, stripe=5)
    pilaster(d, 12)
    pilaster(d, 99)
    d.rectangle((46, 84, 66, 124), outline=NAVY)
    d.line((47, 85, 65, 85), fill=GOLD)
    d.rectangle((49, 88, 63, 123), fill=hx("#342544"), outline=GOLD_D)
    d.rectangle((51, 90, 61, 108), fill=hx("#25364c"), outline=hx("#9b7bc0"))
    d.line((52, 92, 60, 92), fill=TEAL)
    d.point((60, 113), fill=GOLD)
    d.rectangle((47, 124, 65, 125), fill=GOLD_D)
    draw_sign_base(img)
    lights(ImageDraw.Draw(img))
    assert img.size == (W, H)
    return img

def main(out):
    img = build()
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    preview = Image.new("RGBA", (W + 16, H + 16), (104, 137, 77, 255))
    preview.alpha_composite(img, (8, 8))
    preview.resize((preview.width * 5, preview.height * 5), Image.Resampling.NEAREST).save(ROOT / "preview" / "ArcadeExterior_preview_x5.png")
    print(f"Wrote custom arcade exterior {out}; source dimensions remain 112x128.")

if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "dist" / "BentleyPlayz_Arcade" / "assets" / "ArcadeExterior.png"))
