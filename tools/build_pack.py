#!/usr/bin/env python3
"""Build the BentleyPlayz Arcade Content Patcher pack and marquee assets."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "dist" / "BentleyPlayz_Arcade"
ASSETS = PACK / "assets"
sys.path.insert(0, str(ROOT / "tools"))
from build_arcade_art import build as build_art

def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_art(ASSETS)
    manifest = {
        "Name": "BentleyPlayz Arcade",
        "Author": "BentleyPlayz",
        "Version": "0.3.0",
        "Description": "A custom farm-placeable arcade with a five-frame animated marquee.",
        "UniqueID": "BentleyPlayz.Arcade",
        "MinimumApiVersion": "4.0.0",
        "ContentPackFor": {"UniqueID": "Pathoschild.ContentPatcher"},
    }
    (PACK / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    content = {
        "Format": "2.9.0",
        "Changes": [
            {"LogName": "Load the custom arcade storefront exterior", "Action": "Load",
             "Target": "Mods/{{ModId}}/ArcadeExterior", "FromFile": "assets/ArcadeExterior.png"},
            {"LogName": "Register the standalone Robin-built arcade using the supplied Big Shed data schema",
             "Action": "EditData", "Target": "Data/Buildings",
             "Entries": {"BentleyPlayz_Arcade": {
                 "Name": "BentleyPlayz Arcade", "NameForGeneralType": "Arcade",
                 "Description": "A lively place for games, friendly competition, and fun.",
                 "Texture": "Mods/{{ModId}}/ArcadeExterior", "Builder": "Robin",
                 "BuildCost": 0,
                 "BuildMaterials": [
                     {"Id": "(O)388", "ItemId": "(O)388", "Amount": 100},
                     {"Id": "(O)390", "ItemId": "(O)390", "Amount": 20}],
                 "BuildDays": 1, "BuildingToUpgrade": None, "BuildCondition": None,
                 "UpgradeSignTile": "-1, -1", "UpgradeSignHeight": 0,
                 "Size": {"X": 7, "Y": 3}, "HumanDoor": {"X": 3, "Y": 2},
                 "IndoorMap": "Shed2", "IndoorMapType": "StardewValley.Shed"
             }}}
        ]
    }
    (PACK / "content.json").write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")
    renderer = PACK / "MarqueeRenderer"
    renderer.mkdir(parents=True, exist_ok=True)
    renderer_manifest = {
        "Name": "BentleyPlayz Arcade Marquee Renderer", "Author": "BentleyPlayz",
        "Version": "0.3.0", "Description": "Displays the arcade's five-frame animated exterior marquee.",
        "UniqueID": "BentleyPlayz.Arcade.Marquee",
        "EntryDll": "BentleyPlayz.Arcade.Marquee.dll", "MinimumApiVersion": "4.0.0"
    }
    (renderer / "manifest.json").write_text(json.dumps(renderer_manifest, indent=2) + "\n", encoding="utf-8")
    from PIL import Image
    with Image.open(ASSETS / "ArcadeExterior.png") as image:
        assert image.size == (112, 128), f"Unexpected exterior dimensions: {image.size}"
    with Image.open(ASSETS / "ArcadeMarquee.png") as image:
        assert image.size == (240, 16), f"Expected five 48x16 marquee frames, got {image.size}"
    print(f"Generated custom exterior and five-frame marquee in {ASSETS}")
    print(f"Prepared Content Patcher pack: {PACK}")

if __name__ == "__main__":
    main()
