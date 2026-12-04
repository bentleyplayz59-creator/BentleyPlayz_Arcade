# BentleyPlayz Arcade contributor rules

- Single SMAPI C# mod (no Harmony). Never round-trip BuildingData through System.Text.Json (it ignores fields); never use SMAPI-internal asset keys.
- Treat tools/build_pack.py as the canonical generator.
- Use the checked-in More Drinks reference assets and schema; do not guess or invent building data.
- Preserve reference/BentleyPlayz_MoreDrinks and its assets. Never package reference files or nested Git metadata.
- Generate the Arcade exterior from reference-assets/Buildings_Big Shed.png.
- Building data is assigned field-by-field in src/ModEntry.cs, mirroring the Big Shed entry in reference-assets/Data_Buildings.json (overriding Arcade-specific values, no BuildingToUpgrade).
- Use Shed2 and StardewValley.Shed for this milestone.
- The installable ZIP must contain one root folder BentleyPlayz_Arcade/ with manifest.json, BentleyPlayz.Arcade.dll, and assets/ArcadeExterior.png + assets/ArcadeMarquee.png.
- Actions must run tools/build_pack.py, validate the generated pack, and verify ZIP structure.
- After installing, check the SMAPI log for "Self-check OK" from BentleyPlayz Arcade; "SELF-CHECK FAILED" names the exact problem.
- CI is not Android runtime verification; do not claim in-game compatibility until tested.
