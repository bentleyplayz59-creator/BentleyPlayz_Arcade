# BentleyPlayz Arcade

A Content Patcher pack adding a farm-placeable arcade to Robin's construction menu.

- Robin builds it for 100 Wood, 20 Stone, 0g, and one day.
- Footprint: 7x3; door: (3,2).
- Interior: vanilla Shed2 map, type StardewValley.Shed.
- Exterior: ARCADE plaque generated from the supplied vanilla Big Shed texture.

## Reference-driven generator

`tools/build_pack.py` reads the checked-in More Drinks references:
- `reference/BentleyPlayz_MoreDrinks/reference-assets/Data_Buildings.json`: vanilla Big Shed schema template.
- `reference/BentleyPlayz_MoreDrinks/reference-assets/Buildings_Big Shed.png`: source image for the Arcade exterior.
- `reference/BentleyPlayz_MoreDrinks/reference-assets/Maps_Shed2.tmx`: checked interior-map reference.

The reference checkout is development-only and is never packaged. The build produces a clean Content Patcher folder containing manifest.json, content.json, and assets/ArcadeExterior.png. CI verifies the data, asset linkage, and ZIP root layout. Android runtime testing remains necessary.
