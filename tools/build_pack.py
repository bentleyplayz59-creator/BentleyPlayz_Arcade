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
    manifest={"Name":"BentleyPlayz Arcade","Author":"BentleyPlayz","Version":"0.3.0","Description":"A custom farm-placeable arcade with a five-frame animated marquee.","UniqueID":"BentleyPlayz.Arcade","EntryDll":"BentleyPlayz.Arcade.dll","MinimumApiVersion":"4.0.0"}
    building={"Name":"BentleyPlayz Arcade","NameForGeneralType":"Arcade","Description":"A lively place for games, friendly competition, and fun.","Texture":"Mods/BentleyPlayz.Arcade/assets/ArcadeExterior","Builder":"Robin","BuildCost":0,"BuildMaterials":[{"Id":"(O)388","ItemId":"(O)388","Amount":100},{"Id":"(O)390","ItemId":"(O)390","Amount":20}],"BuildDays":1,"BuildingToUpgrade":None,"BuildCondition":None,"UpgradeSignTile":"-1, -1","UpgradeSignHeight":0,"Size":{"X":7,"Y":3},"HumanDoor":{"X":3,"Y":2},"IndoorMap":"Shed2","IndoorMapType":"StardewValley.Shed"}
    (PACK/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    (ASSETS/"ArcadeBuilding.json").write_text(json.dumps(building,indent=2)+"\n",encoding="utf-8")
    from PIL import Image
    with Image.open(ASSETS/"ArcadeExterior.png") as im: assert im.size==(112,128), im.size
    with Image.open(ASSETS/"ArcadeMarquee.png") as im: assert im.size==(240,16), im.size
    print("Generated custom storefront, building data, and five marquee frames.")
if __name__=="__main__": main()
