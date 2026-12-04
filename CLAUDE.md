# BentleyPlayz Arcade contributor rules

- Keep the initial release Content Patcher-only; no C# DLL or Harmony.
- Treat tools/build_pack.py as the canonical generator.
- Use the checked-in More Drinks reference assets and schema; do not guess or invent building data.
- Preserve reference/BentleyPlayz_MoreDrinks and its assets. Never package reference files or nested Git metadata.
- Generate the Arcade exterior from reference-assets/Buildings_Big Shed.png.
- Derive the building entry from the Big Shed object in reference-assets/Data_Buildings.json, overriding Arcade-specific values and clearing BuildingToUpgrade.
- Use Shed2 and StardewValley.Shed for this milestone.
- The installable ZIP must contain one root folder BentleyPlayz_Arcade/ with manifest.json, content.json, and assets/ArcadeExterior.png.
- Actions must run tools/build_pack.py, validate the generated pack, and verify ZIP structure.
- CI is not Android runtime verification; do not claim in-game compatibility until tested.
