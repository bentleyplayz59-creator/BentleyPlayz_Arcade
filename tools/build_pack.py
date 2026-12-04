#!/usr/bin/env python3
from pathlib import Path
import json, sys
ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT/"dist"/"BentleyPlayz_Arcade"
ASSETS=PACK/"assets"
sys.path.insert(0,str(ROOT/"tools"))
from build_arcade_art import build as build_art
def main():
    ASSETS.mkdir(parents=True,exist_ok=True)
    build_art(ASSETS)
    manifest={"Name":"BentleyPlayz Arcade","Author":"BentleyPlayz","Version":"0.3.1","Description":"A custom farm-placeable arcade with a five-frame animated marquee.","UniqueID":"BentleyPlayz.Arcade","EntryDll":"BentleyPlayz.Arcade.dll","MinimumApiVersion":"4.0.0"}
    (PACK/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    from PIL import Image
    with Image.open(ASSETS/"ArcadeExterior.png") as im: assert im.size==(112,128), im.size
    with Image.open(ASSETS/"ArcadeMarquee.png") as im: assert im.size==(240,16), im.size
    print("Generated custom storefront and five marquee frames.")
if __name__=="__main__": main()
