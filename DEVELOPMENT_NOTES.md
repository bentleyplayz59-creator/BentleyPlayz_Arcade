# Development Notes

## Current build

Content Patcher-only standalone Robin building:
- ID: BentleyPlayz_Arcade
- Materials: 100 Wood ((O)388), 20 Stone ((O)390)
- Gold: 0; build time: 1 day
- Footprint: 7x3; door: (3,2)
- Interior: Shed2 / StardewValley.Shed
- Exterior: ARCADE plaque generated from the supplied Big Shed texture

## Reference-driven generator

`tools/build_pack.py` is canonical.
- Clones the vanilla Big Shed entry from `reference/BentleyPlayz_MoreDrinks/reference-assets/Data_Buildings.json`, verifies the reference footprint/door/interior, then overrides Arcade-specific fields. It explicitly clears BuildingToUpgrade so Arcade is not a Big Shed upgrade.
- Uses `reference/BentleyPlayz_MoreDrinks/reference-assets/Buildings_Big Shed.png` as the pixel-art base and redraws only its plaque.
- Parses `reference/BentleyPlayz_MoreDrinks/reference-assets/Maps_Shed2.tmx` as a map reference; the release uses the game's built-in Shed2 map and does not package this TMX.
- Generates root content.json and the clean dist/BentleyPlayz_Arcade pack.

## Release packaging

Actions installs Pillow, runs the generator, validates the generated manifest/content/texture reference, then zips only dist/BentleyPlayz_Arcade. The ZIP root must be exactly BentleyPlayz_Arcade/ and include manifest.json, content.json, and assets/ArcadeExterior.png. Reference assets, scripts, workflow files, and Git metadata are excluded.

CI does not prove Android runtime compatibility. Test Content Patcher loading, Robin's menu, materials, construction, entrance, exterior rendering, and Shed2 interior on the target Android setup.

## Later work

Only after the building is verified in-game: design a custom arcade interior and add arcade machines in separate testable milestones. Keep Harmony and a C# DLL out of the initial implementation.
