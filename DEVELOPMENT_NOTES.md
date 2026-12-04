# Development notes

## 0.3.0 exterior redesign
- Replaced the recolored Big Shed appearance with a purpose-drawn 112x128 storefront façade.
- Added a recessed marquee and generated five 48x16 sign frames with cycling accent-light palettes.
- Consolidated building registration and marquee animation into one SMAPI mod. AssetRequested adds the building; RenderedWorld draws the current marquee frame. No Harmony patches are used.
- Kept the installable ZIP to exactly one top-level BentleyPlayz_Arcade folder with one manifest, one DLL, and assets inside.
- Preserved Robin construction, 7x3 footprint, door (3,2), 100 Wood + 20 Stone, one build day, and built-in Shed2 interior.
- CI validates building data, image dimensions, compiled DLL, and exact archive layout.
- Runtime placement and sign alignment still need an Android in-game check.
