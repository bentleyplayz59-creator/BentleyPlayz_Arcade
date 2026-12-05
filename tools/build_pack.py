#!/usr/bin/env python3
from pathlib import Path
import json
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "dist" / "BentleyPlayz_Arcade"
CODE = PACK
CONTENT = ROOT / "dist" / "BentleyPlayz_Arcade_Content"
ASSETS = CODE / "assets"
sys.path.insert(0, str(ROOT / "tools"))

from build_arcade_art import build as build_art, build_sign_frames
from build_arcade_interior import apply as build_interior

VERSION = "0.4.0"


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    CONTENT.mkdir(parents=True, exist_ok=True)

    img = build_art()
    img.save(ASSETS / "ArcadeExterior.png", optimize=True)
    frames = build_sign_frames()
    frames.save(ASSETS / "ArcadeSignFrames.png", optimize=True)

    preview_path = ROOT / "preview" / "ArcadeExterior_preview_x5.png"
    preview_path.parent.mkdir(parents=True, exist_ok=True)
    preview = Image.new("RGBA", (img.width + 16, img.height + 16), (104, 137, 77, 255))
    preview.alpha_composite(img, (8, 8))
    preview.resize((preview.width * 5, preview.height * 5), Image.Resampling.NEAREST).save(preview_path)

    code_manifest = {
        "Name": "BentleyPlayz Arcade",
        "Author": "BentleyPlayz",
        "Version": VERSION,
        "Description": "A custom farm-placeable arcade building with an original arcade interior.",
        "UniqueID": "BentleyPlayz.Arcade",
        "EntryDll": "BentleyPlayz.Arcade.dll",
        "MinimumApiVersion": "4.0.0",
        "Dependencies": [{"UniqueID": "Pathoschild.ContentPatcher", "IsRequired": True}]
    }
    (CODE / "manifest.json").write_text(json.dumps(code_manifest, indent=2) + "\n", encoding="utf-8")

    content_manifest = {
        "Name": "BentleyPlayz Arcade - Interior",
        "Author": "BentleyPlayz",
        "Version": VERSION,
        "Description": "Original arcade wallpaper, wall displays, and flooring for BentleyPlayz Arcade.",
        "UniqueID": "BentleyPlayz.Arcade.Content",
        "ContentPackFor": {"UniqueID": "Pathoschild.ContentPatcher"},
        "Dependencies": [{"UniqueID": "BentleyPlayz.Arcade", "IsRequired": True}]
    }
    (CONTENT / "manifest.json").write_text(json.dumps(content_manifest, indent=2) + "\n", encoding="utf-8")
    build_interior(CONTENT)

    with Image.open(ASSETS / "ArcadeExterior.png") as art:
        assert art.size == (112, 128), art.size
    with Image.open(ASSETS / "ArcadeSignFrames.png") as art:
        assert art.size == (240, 22), art.size
    with Image.open(CONTENT / "assets" / "ArcadeInteriorTiles.png") as art:
        assert art.size == (272, 256), art.size
        preview = art.resize((art.width * 3, art.height * 3), Image.Resampling.NEAREST)
        preview.save(ROOT / "preview" / "ArcadeInterior_preview_x3.png", optimize=True)
    print("Generated arcade exterior, sign animation, and separate Content Patcher interior pack.")


if __name__ == "__main__":
    main()
