#!/usr/bin/env python3
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT/"dist"/"BentleyPlayz_Arcade"
ASSETS=PACK/"assets"
sys_path=str(ROOT/"tools")
import sys
sys.path.insert(0,sys_path)
from build_arcade_art import build as build_art
def main():
    ASSETS.mkdir(parents=True,exist_ok=True)
    img=build_art()
    img.save(ASSETS/"ArcadeExterior.png",optimize=True)
    preview=Image.new("RGBA",(img.width+16,img.height+16),(104,137,77,255))
    preview.alpha_composite(img,(8,8))
    preview.resize((preview.width*5,preview.height*5),Image.Resampling.NEAREST).save(ROOT/"preview"/"ArcadeExterior_preview_x5.png")
    manifest={"Name":"BentleyPlayz Arcade","Author":"BentleyPlayz","Version":"0.3.6","Description":"A custom arcade building with a vanilla-style sign and detailed arcade facade.","UniqueID":"BentleyPlayz.Arcade","EntryDll":"BentleyPlayz.Arcade.dll","MinimumApiVersion":"4.0.0"}
    (PACK/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    with Image.open(ASSETS/"ArcadeExterior.png") as im: assert im.size==(112,128), im.size
    print("Generated custom cafe-structure arcade exterior and vanilla-style ARCADE sign.")
if __name__=="__main__":
    from PIL import Image
    main()
