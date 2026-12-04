from pathlib import Path
from PIL import Image, ImageDraw

def build(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    width, height = 112, 128
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # A storefront silhouette: flat parapet, brick fascia, broad shopfront.
    draw.ellipse((5, 116, 107, 127), fill=(31, 25, 35, 105))
    draw.polygon([(8, 34), (14, 22), (20, 18), (92, 18), (98, 22), (104, 34), (104, 118), (8, 118)], fill=(48, 31, 38, 255))
    draw.rectangle((10, 20, 102, 39), fill=(93, 39, 48, 255), outline=(43, 29, 38, 255))
    draw.rectangle((13, 16, 99, 25), fill=(130, 53, 53, 255), outline=(43, 29, 38, 255))
    draw.rectangle((18, 12, 94, 20), fill=(73, 40, 51, 255), outline=(43, 29, 38, 255))
    draw.rectangle((20, 14, 92, 18), fill=(176, 76, 60, 255))
    for x in range(22, 92, 8):
        draw.rectangle((x, 13, x + 2, 14), fill=(218, 126, 76, 255))

    draw.rectangle((12, 38, 100, 117), fill=(225, 183, 124, 255), outline=(55, 36, 38, 255))
    for x in (14, 96):
        draw.rectangle((x, 40, x + 3, 113), fill=(156, 83, 58, 255))
        draw.line((x + 1, 42, x + 1, 111), fill=(239, 199, 137, 255))
    draw.rectangle((18, 42, 94, 58), fill=(116, 54, 54, 255))
    draw.rectangle((19, 43, 93, 46), fill=(147, 70, 58, 255))
    for y in (60, 91, 109):
        for x in range(20, 94, 12):
            draw.line((x, y, x + 5, y), fill=(188, 128, 85, 255))

    # Recessed sign housing. The animated marquee is drawn into this opening.
    draw.rectangle((28, 28, 84, 53), fill=(44, 31, 43, 255), outline=(32, 26, 37, 255))
    draw.rectangle((30, 30, 82, 51), fill=(92, 46, 54, 255), outline=(219, 162, 91, 255))
    draw.rectangle((32, 32, 80, 49), fill=(24, 35, 51, 255))
    for x in (25, 85):
        draw.rectangle((x, 31, x + 2, 51), fill=(224, 171, 93, 255))
        draw.point((x + 1, 29), fill=(255, 220, 145, 255))

    def window(x0: int, y0: int, x1: int, y1: int) -> None:
        draw.rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), fill=(57, 37, 43, 255), outline=(44, 30, 36, 255))
        draw.rectangle((x0, y0, x1, y1), fill=(71, 112, 117, 255), outline=(245, 205, 139, 255))
        draw.rectangle((x0 + 2, y0 + 2, x1 - 2, y1 - 2), fill=(117, 173, 163, 255))
        draw.rectangle((x0 + 3, y0 + 3, x0 + 5, y1 - 3), fill=(191, 220, 185, 255))
        draw.line((x0 + 1, (y0 + y1) // 2, x1 - 1, (y0 + y1) // 2), fill=(65, 85, 88, 255))
        draw.line(((x0 + x1) // 2, y0 + 1, (x0 + x1) // 2, y1 - 1), fill=(65, 85, 88, 255))
        draw.point((x0 + 3, y0 + 3), fill=(255, 239, 180, 255))

    window(17, 65, 34, 88)
    window(78, 65, 95, 88)
    draw.rectangle((15, 61, 36, 63), fill=(87, 48, 45, 255))
    draw.rectangle((76, 61, 97, 63), fill=(87, 48, 45, 255))

    # Double glass entrance and warm stone steps.
    draw.rectangle((40, 80, 72, 120), fill=(57, 36, 39, 255), outline=(45, 29, 34, 255))
    draw.rectangle((43, 83, 69, 119), fill=(119, 70, 51, 255), outline=(236, 190, 123, 255))
    for x0, x1 in ((45, 55), (57, 67)):
        draw.rectangle((x0, 86, x1, 116), fill=(56, 91, 94, 255), outline=(43, 43, 47, 255))
        draw.rectangle((x0 + 2, 88, x1 - 2, 103), fill=(116, 166, 157, 255))
        draw.line((x0 + 2, 89, x0 + 2, 101), fill=(211, 224, 183, 255))
        draw.rectangle((x0 + 2, 105, x1 - 2, 114), fill=(76, 120, 116, 255))
    draw.point((54, 104), fill=(255, 220, 128, 255))
    draw.point((58, 104), fill=(255, 220, 128, 255))
    draw.rectangle((44, 81, 68, 84), fill=(235, 197, 132, 255))
    draw.rectangle((36, 119, 76, 122), fill=(113, 75, 58, 255), outline=(47, 33, 36, 255))
    draw.rectangle((32, 123, 80, 126), fill=(157, 110, 75, 255), outline=(47, 33, 36, 255))
    draw.line((34, 123, 78, 123), fill=(226, 178, 112, 255))

    # Striped shop trim, wall lamps, and a masonry foundation.
    for x in range(31, 82, 6):
        color = (191, 67, 62, 255) if ((x - 31) // 6) % 2 == 0 else (240, 207, 150, 255)
        draw.rectangle((x, 55, min(x + 5, 82), 59), fill=color)
    draw.line((30, 60, 82, 60), fill=(63, 40, 42, 255))
    for x in (12, 100):
        draw.rectangle((x - 1, 52, x + 1, 57), fill=(59, 39, 41, 255))
        draw.rectangle((x - 2, 53, x + 2, 55), fill=(255, 213, 118, 255))
    draw.rectangle((10, 112, 102, 118), fill=(112, 59, 49, 255), outline=(46, 32, 37, 255))
    for x in range(14, 100, 10):
        draw.line((x, 114, x + 4, 114), fill=(181, 111, 76, 255))
        draw.point((x + 5, 117), fill=(68, 43, 42, 255))
    draw.rectangle((18, 94, 35, 103), fill=(81, 47, 44, 255), outline=(211, 160, 94, 255))
    draw.rectangle((20, 96, 33, 101), fill=(187, 127, 73, 255))
    image.save(output_dir / "ArcadeExterior.png", optimize=True)

    # Five 48x16 animation frames. The lettering stays readable while the
    # perimeter bulbs cycle through distinct vanilla-compatible accent colors.
    sheet = Image.new("RGBA", (240, 16), (0, 0, 0, 0))
    palettes = [
        ((55, 222, 190, 255), (255, 216, 125, 255)),
        ((255, 111, 92, 255), (255, 232, 155, 255)),
        ((255, 201, 77, 255), (255, 245, 185, 255)),
        ((183, 133, 255, 255), (244, 215, 255, 255)),
        ((93, 190, 255, 255), (210, 247, 255, 255)),
    ]
    glyphs = {
        "A": ["010", "101", "111", "101", "101"],
        "R": ["110", "101", "110", "101", "101"],
        "C": ["011", "100", "100", "100", "011"],
        "D": ["110", "101", "101", "101", "110"],
        "E": ["111", "100", "110", "100", "111"],
    }
    for frame, (glow, bright) in enumerate(palettes):
        panel = Image.new("RGBA", (48, 16), (0, 0, 0, 0))
        p = ImageDraw.Draw(panel)
        p.rectangle((0, 0, 47, 15), fill=(29, 31, 48, 255), outline=(240, 188, 112, 255))
        p.rectangle((2, 2, 45, 13), fill=(25, 48, 62, 255), outline=(72, 96, 105, 255))
        p.line((4, 3, 43, 3), fill=(80, 117, 119, 255))
        for index, x in enumerate(range(4, 45, 5)):
            color = glow if (index + frame) % 2 == 0 else bright
            p.point((x, 1), fill=color)
            p.point((x, 14), fill=color)
        for y in (5, 8, 11):
            p.point((1, y), fill=bright if (y + frame) % 2 else glow)
            p.point((46, y), fill=glow if (y + frame) % 2 else bright)
        for index, letter in enumerate("ARCADE"):
            for gy, row in enumerate(glyphs[letter]):
                for gx, bit in enumerate(row):
                    if bit == "1":
                        x = 12 + index * 4 + gx
                        y = 5 + gy
                        p.point((x, y), fill=bright)
                        if gy == 0:
                            p.point((x, y + 1), fill=glow)
        sheet.paste(panel, (frame * 48, 0))
    sheet.save(output_dir / "ArcadeMarquee.png", optimize=True)
