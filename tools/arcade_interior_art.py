#!/usr/bin/env python3
"""Original, hand-drawn pixel art for the BentleyPlayz Arcade interior.

The 272x256 canvas maps to a 17x16 tile area at 16 pixels per tile.
The top 48 pixels contain original arcade wall trim and blank display panels.
The map builder leaves the vanilla Shed2 floor untouched.
"""
from PIL import Image, ImageDraw

W, H = 272, 256
INK = "#171329"
NAVY = "#211b3d"
PURPLE = "#382454"
PURPLE_L = "#56316f"
MAGENTA = "#d94f9b"
PINK = "#ff83bd"
CYAN = "#55d8d1"
CYAN_D = "#258c9b"
GOLD = "#f4c85b"
CREAM = "#fff0c8"
FLOOR_A = "#292442"
FLOOR_B = "#393052"
FLOOR_C = "#242039"
GROUT = "#17152b"


def rect(d, box, fill, outline=None):
    d.rectangle(box, fill=fill, outline=outline)


def pixel_text(d, text, x, y, color, scale=1):
    glyphs = {
        "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
        "C": ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
        "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
        "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
        "G": ("01111", "10000", "10000", "10111", "10001", "10001", "01110"),
        "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
        "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
        "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
        "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    }
    cursor = x
    for ch in text:
        glyph = glyphs.get(ch)
        if glyph:
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit == "1":
                        rect(d, (cursor + gx * scale, y + gy * scale,
                                 cursor + gx * scale + scale - 1, y + gy * scale + scale - 1), color)
        cursor += 6 * scale


def wall_art(d):
    # Deep indigo wall with fine horizontal neon pinstripes.
    rect(d, (0, 0, W - 1, 47), NAVY)
    for y in range(6, 43, 8):
        rect(d, (0, y, W - 1, y), "#2a2347")
    # Crown molding and lower illuminated rail.
    rect(d, (0, 0, W - 1, 2), INK)
    rect(d, (0, 3, W - 1, 4), PURPLE_L)
    rect(d, (0, 43, W - 1, 44), INK)
    rect(d, (0, 45, W - 1, 46), CYAN_D)
    rect(d, (0, 47, W - 1, 47), INK)

    # Left framed pixel-art cabinet display: entirely wall art, not a placed object.
    rect(d, (9, 8, 72, 38), INK)
    rect(d, (10, 9, 71, 37), GOLD)
    rect(d, (12, 11, 69, 35), PURPLE)
    rect(d, (16, 14, 39, 30), "#171c37", CYAN_D)
    rect(d, (19, 17, 36, 25), "#263b59")
    alien = [
        "00100100", "00011000", "00111100", "01111110",
        "11011011", "11111111", "10100101", "00100100"
    ]
    for yy, row in enumerate(alien):
        for xx, bit in enumerate(row):
            if bit == "1":
                d.point((23 + xx, 17 + yy), fill=CYAN if (xx + yy) % 3 else PINK)
    rect(d, (20, 28, 35, 29), GOLD)
    # Leave the display panel blank for the arcade cabinets that will sit in front of it.

    # Center wall marquee: custom ARCADE typography and a bulb border.
    rect(d, (88, 6, 184, 40), INK)
    rect(d, (90, 8, 182, 38), GOLD)
    rect(d, (92, 10, 180, 36), PURPLE)
    rect(d, (95, 13, 177, 33), "#17152f")
    for x in range(98, 175, 8):
        d.point((x, 11), fill=PINK if (x // 8) % 2 else CYAN)
        d.point((x, 35), fill=GOLD if (x // 8) % 2 else MAGENTA)
    # Keep the marquee frame unlettered; arcade machines will occupy this wall section.

    # Right wall art: pixel trophy and geometric score-board frame.
    rect(d, (199, 8, 262, 38), INK)
    rect(d, (200, 9, 261, 37), MAGENTA)
    rect(d, (202, 11, 259, 35), PURPLE)
    rect(d, (207, 14, 254, 32), "#1b1935", CYAN_D)
    rect(d, (226, 15, 234, 17), GOLD)
    rect(d, (224, 18, 236, 23), GOLD)
    rect(d, (226, 24, 234, 27), GOLD)
    rect(d, (222, 18, 223, 22), PINK)
    rect(d, (237, 18, 238, 22), PINK)
    rect(d, (228, 28, 232, 29), CREAM)
    rect(d, (224, 30, 236, 31), GOLD)
    for x, c in ((211, CYAN), (215, PINK), (246, GOLD), (250, CYAN)):
        rect(d, (x, 17, x + 1, 18), c)
        rect(d, (x, 27, x + 1, 28), c)

    # Small neon corner studs and wall panel seams.
    for x in (4, 79, 192, 267):
        rect(d, (x, 20, x + 1, 27), CYAN_D)
        d.point((x, 19), fill=GOLD)
        d.point((x + 1, 28), fill=MAGENTA)


def floor_art(d):
    # Large 16px checker tiles with hand-drawn highlights and deep grout.
    rect(d, (0, 48, W - 1, H - 1), GROUT)
    for ty, y in enumerate(range(48, H, 16)):
        for tx, x in enumerate(range(0, W, 16)):
            base = FLOOR_A if (tx + ty) % 2 == 0 else FLOOR_B
            rect(d, (x + 1, y + 1, x + 14, y + 14), base)
            rect(d, (x + 2, y + 2, x + 13, y + 2), "#51436b")
            rect(d, (x + 2, y + 13, x + 13, y + 13), FLOOR_C)
            d.point((x + 3, y + 4), fill=CYAN_D if (tx + ty) % 3 else MAGENTA)
            d.point((x + 12, y + 11), fill=PURPLE_L)

    # A broad central neon lane leads from the entrance toward the back wall.
    rect(d, (120, 64, 151, 239), "#211d39")
    rect(d, (121, 64, 122, 239), CYAN_D)
    rect(d, (149, 64, 150, 239), MAGENTA)
    for y in range(72, 232, 24):
        rect(d, (132, y, 139, y + 7), "#4c3b68")
        d.point((135, y + 2), fill=GOLD)
        d.point((136, y + 5), fill=CYAN)

    # Perimeter trim and short neon dashes, leaving the doorway center unobstructed.
    rect(d, (0, 48, 3, 239), INK)
    rect(d, (268, 48, 271, 239), INK)
    rect(d, (4, 52, 5, 235), PURPLE_L)
    rect(d, (266, 52, 267, 235), PURPLE_L)
    for y in range(64, 224, 32):
        rect(d, (8, y, 11, y + 2), MAGENTA)
        rect(d, (260, y + 8, 263, y + 10), CYAN)
    rect(d, (0, 240, 111, 242), INK)
    rect(d, (160, 240, 271, 242), INK)
    rect(d, (0, 243, 111, 243), GOLD)
    rect(d, (160, 243, 271, 243), CYAN_D)


def build():
    # Only the top three tile rows are used for custom wall art/baseboard.
    # Transparent unused rows prevent accidental custom flooring from appearing.
    image = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    wall_art(draw)
    assert image.size == (272, 256)
    assert image.crop((0, 0, W, 48)).getchannel("A").getextrema() == (255, 255)
    assert image.crop((0, 48, W, H)).getchannel("A").getextrema() == (0, 0)
    return image


if __name__ == "__main__":
    build().save("ArcadeInteriorTiles.png", optimize=True)
