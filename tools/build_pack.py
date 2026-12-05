#!/usr/bin/env python3
from pathlib import Path
import json, sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT/"dist"/"BentleyPlayz_Arcade"
ASSETS=PACK/"assets"
sys.path.insert(0,str(ROOT/"tools"))
from build_arcade_art import build as build_art, build_sign_frames
def main():
    ASSETS.mkdir(parents=True,exist_ok=True)
    img=build_art()
    img.save(ASSETS/"ArcadeExterior.png",optimize=True)
    frames=build_sign_frames()
    frames.save(ASSETS/"ArcadeSignFrames.png",optimize=True)
    preview_path=ROOT/"preview"/"ArcadeExterior_preview_x5.png"
    preview_path.parent.mkdir(parents=True,exist_ok=True)
    preview=Image.new("RGBA",(img.width+16,img.height+16),(104,137,77,255))
    preview.alpha_composite(img,(8,8))
    preview.resize((preview.width*5,preview.height*5),Image.Resampling.NEAREST).save(preview_path)
    manifest={"Name":"BentleyPlayz Arcade","Author":"BentleyPlayz","Version":"0.3.8","Description":"A custom arcade building with a vanilla-style sign and detailed arcade facade.","UniqueID":"BentleyPlayz.Arcade","EntryDll":"BentleyPlayz.Arcade.dll","MinimumApiVersion":"4.0.0"}
    (PACK/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    with Image.open(ASSETS/"ArcadeExterior.png") as im: assert im.size==(112,128), im.size
    with Image.open(ASSETS/"ArcadeSignFrames.png") as im: assert im.size==(240,22), im.size
    print("Generated custom cafe-structure arcade exterior and vanilla-style ARCADE sign.")
if __name__=="__main__": main()
