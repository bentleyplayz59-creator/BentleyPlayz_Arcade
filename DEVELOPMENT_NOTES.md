# Development notes

## 0.3.0 exterior redesign
- Replaced the recolored Big Shed appearance with a purpose-drawn 112x128 storefront façade.
- Added a recessed marquee and generated five 48x16 sign frames with cycling accent-light palettes.
- Consolidated building registration and marquee animation into one SMAPI mod. AssetRequested adds the building; RenderedWorld draws the current marquee frame. No Harmony patches are used.
- Kept the installable ZIP to exactly one top-level BentleyPlayz_Arcade folder with one manifest, one DLL, and assets inside.
- Preserved Robin construction, 7x3 footprint, door (3,2), 100 Wood + 20 Stone, one build day, and built-in Shed2 interior.
- CI validates building data, image dimensions, compiled DLL, and exact archive layout.
- Runtime placement and sign alignment still need an Android in-game check.

## 0.3.1 root-cause fix (building rendered as red error sprite)
- Cause: the building was cloned from Big Shed via System.Text.Json. BuildingData (and Point/Rectangle) use public FIELDS, which System.Text.Json ignores, so the registered building was all defaults: no texture, size 0x0, no materials. Earlier "null property" patches never touched this.
- Also dropped SMAPI's internal per-mod asset key; the exterior now loads via AssetRequested at `Mods/BentleyPlayz.Arcade/ArcadeExterior` (same mechanism as a Content Patcher Load, which the More Drinks reference uses on Android).
- BuildingData is now assigned field-by-field in C#; assets/ArcadeBuilding.json is gone.
- Added a SaveLoaded/DayStarted self-check that logs `Self-check OK` or `SELF-CHECK FAILED` with the reason; render and marquee loading are exception-guarded.
- CI now fails on System.Text.Json, SMAPI-internal asset keys, and Harmony.
- Old saves: a building placed by a broken version just picks up the fixed data on next load; no migration needed.
