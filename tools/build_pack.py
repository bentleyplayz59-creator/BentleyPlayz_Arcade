#!/usr/bin/env python3
"""Generate BentleyPlayz Arcade from the checked-in More Drinks reference assets."""
from copy import deepcopy
from pathlib import Path
import json
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "reference" / "BentleyPlayz_MoreDrinks" / "reference-assets"
BUILDINGS_FILE = REF / "Data_Buildings.json"
BIG_SHED_IMAGE = REF / "Buildings_Big Shed.png"
SHED2_TMX = REF / "Maps_Shed2.tmx"
PACK = ROOT / "dist" / "BentleyPlayz_Arcade"
ASSETS = PACK / "assets"
TEXTURE_KEY = "Mods/{{ModId}}/ArcadeExterior"
BUILDING_ID = "BentleyPlayz_Arcade"

def check(ok, message):
    if not ok:
        raise ValueError(message)

def make_exterior():
    check(BIG_SHED_IMAGE.is_file(), f"Missing supplied asset: {BIG_SHED_IMAGE}")
    image = Image.open(BIG_SHED_IMAGE).convert("RGBA")
    check(image.size == (112, 128), f"Expected 112x128 Big Shed texture, got {image.size}")
    draw = ImageDraw.Draw(image)
    # Reuse the small plaque treatment from More Drinks' build_pack.py.
    draw.rectangle((43, 47, 68, 59), fill=(47, 28, 22, 255), outline=(35, 22, 18, 255))
    draw.rectangle((44, 48, 67, 58), fill=(112, 62, 34, 255), outline=(207, 151, 75, 255))
    draw.line((45, 49, 66, 49), fill=(231, 186, 112, 255))
    glyphs = {
        "A": ("010", "101", "111", "101", "101"),
        "R": ("110", "101", "110", "101", "101"),
        "C": ("011", "100", "100", "100", "011"),
        "D": ("110", "101", "101", "101", "110"),
        "E": ("111", "100", "110", "100", "111"),
    }
    for index, letter in enumerate("ARCADE"):
        for gy, row in enumerate(glyphs[letter]):
            for gx, bit in enumerate(row):
                if bit == "1":
                    draw.point((45 + index * 4 + gx, 52 + gy), fill=(255, 229, 171, 255))
    ASSETS.mkdir(parents=True, exist_ok=True)
    output = ASSETS / "ArcadeExterior.png"
    image.save(output, optimize=True)
    with Image.open(output) as verify:
        check(verify.size == (112, 128), "Generated Arcade exterior dimensions changed")
    return output

def make_building():
    check(BUILDINGS_FILE.is_file(), "Missing reference Data_Buildings.json")
    vanilla = json.loads(BUILDINGS_FILE.read_text(encoding="utf-8"))
    check("Big Shed" in vanilla, "Reference has no Big Shed entry")
    entry = deepcopy(vanilla["Big Shed"])
    check(entry["Builder"] == "Robin", "Reference Big Shed builder changed")
    check(entry["Size"] == {"X": 7, "Y": 3}, "Reference Big Shed footprint changed")
    check(entry["HumanDoor"] == {"X": 3, "Y": 2}, "Reference Big Shed door changed")
    check(entry["IndoorMap"] == "Shed2", "Reference Big Shed interior changed")
    check(entry["IndoorMapType"] == "StardewValley.Shed", "Reference Big Shed interior type changed")
    entry.update({
        "Name": "BentleyPlayz Arcade",
        "NameForGeneralType": "Arcade",
        "Description": "A place for games, friendly competition, and fun.",
        "Texture": TEXTURE_KEY,
        "Builder": "Robin",
        "BuildCost": 0,
        "BuildMaterials": [
            {"Id": "(O)388", "ItemId": "(O)388", "Amount": 100},
            {"Id": "(O)390", "ItemId": "(O)390", "Amount": 20},
        ],
        "BuildDays": 1,
        "BuildingToUpgrade": None,
        "BuildCondition": None,
        "UpgradeSignTile": "-1, -1",
        "UpgradeSignHeight": 0,
        "Size": {"X": 7, "Y": 3},
        "HumanDoor": {"X": 3, "Y": 2},
        "IndoorMap": "Shed2",
        "IndoorMapType": "StardewValley.Shed",
    })
    return entry

def validate_map_reference():
    check(SHED2_TMX.is_file(), "Missing supplied Maps_Shed2.tmx reference")
    root = ET.parse(SHED2_TMX).getroot()
    check(root.tag == "map", "Maps_Shed2.tmx is not a TMX map")
    width, height = int(root.attrib.get("width", "0")), int(root.attrib.get("height", "0"))
    check(width > 0 and height > 0 and root.findall("layer"), "Shed2 TMX map is incomplete")
    return width, height

def main():
    map_width, map_height = validate_map_reference()
    make_exterior()
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    check(manifest.get("UniqueID") == "BentleyPlayz.Arcade", "Unexpected manifest UniqueID")
    check(manifest.get("ContentPackFor", {}).get("UniqueID") == "Pathoschild.ContentPatcher",
          "Content Patcher dependency missing")
    content = {
        "Format": "2.9.0",
        "Changes": [
            {"LogName": "Load Arcade exterior generated from supplied Big Shed texture",
             "Action": "Load", "Target": TEXTURE_KEY, "FromFile": "assets/ArcadeExterior.png"},
            {"LogName": "Register Arcade using the vanilla Big Shed building schema",
             "Action": "EditData", "Target": "Data/Buildings",
             "Entries": {BUILDING_ID: make_building()}},
        ],
    }
    text = json.dumps(content, indent=2, ensure_ascii=False) + "\n"
    (ROOT / "content.json").write_text(text, encoding="utf-8")
    PACK.mkdir(parents=True, exist_ok=True)
    (PACK / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (PACK / "content.json").write_text(text, encoding="utf-8")
    generated = json.loads((PACK / "content.json").read_text(encoding="utf-8"))
    building = generated["Changes"][1]["Entries"][BUILDING_ID]
    check(building["Texture"] == TEXTURE_KEY, "Texture key mismatch")
    check(building["BuildingToUpgrade"] is None, "Arcade must be standalone, not a Big Shed upgrade")
    check(building["BuildMaterials"] == [
        {"Id": "(O)388", "ItemId": "(O)388", "Amount": 100},
        {"Id": "(O)390", "ItemId": "(O)390", "Amount": 20},
    ], "Construction materials mismatch")
    print(f"Validated supplied Shed2 TMX reference ({map_width}x{map_height}).")
    print("Generated Arcade exterior from reference-assets/Buildings_Big Shed.png.")
    print("Generated Data/Buildings entry by cloning reference-assets/Data_Buildings.json -> Big Shed.")
    print(f"Prepared installable pack: {PACK}")

if __name__ == "__main__":
    main()
