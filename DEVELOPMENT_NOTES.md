# Development notes

## 0.3.0 exterior redesign
- Replaced the recolored Big Shed appearance with a purpose-drawn 112x128 storefront faÃ§ade.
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


## 0.3.2 vanilla Big Shed exterior retexture
- Replaced the hand-drawn storefront generator with a pixel-aware recolor of the repository's actual vanilla `Buildings_Big Shed.png` reference.
- Preserves the original 112x128 alpha silhouette exactly; the generator checks the source and output alpha masks pixel-for-pixel and reports the count of retextured opaque pixels.
- Recolors roof, clapboard walls, trim, and door palette into a colorful premium arcade finish while retaining vanilla shed geometry and pixel-art texture.
- Adds a compact arcade identity in the existing gable plaque and generates five 32x16 animated ARCADE logo frames.
- Moves the C# marquee overlay to the same plaque coordinates (40,28) and changes frame slicing to 32x16, so the animation sits on the sprite instead of floating over the roof.
- Updates CI asset-dimension and version checks to 0.3.2. Android runtime placement/sign alignment still requires in-game confirmation.

## 0.3.3 release metadata and version discipline
- Bumped this build to 0.3.3 across manifest.json, generated manifest, project assembly version, README, CI validation, and artifact name.
- CI now checks that the manifest version, generated package version, project version, and artifact name all match.
- Every distinct build/artifact gets a new version number. Re-running an unchanged commit may reuse its version; any source/build change producing a new artifact increments the patch version at minimum. Never publish different artifacts under the same mod version.
- This is a version-metadata correction; it does not claim additional gameplay or art changes beyond 0.3.2.


## 0.3.5 exterior palette and marquee correction
- Reworked the vanilla Big Shed recolor using material-region tonal mapping that preserves source luminance and pixel shading: muted slate-teal roof, restrained warm brick fascia, warm limestone walls, and dark wood door.
- Removed saturated violet/blue wall treatment and artificial horizontal neon bands that overwhelmed the original architecture.
- Corrected marquee source rectangle from 48x16 to the generated frame size of 32x16; each frame now advances by exactly 32 pixels, preventing adjacent-frame bleed/duplicate lettering.
- Slowed marquee animation from 140 ms to 700 ms per frame (3.5-second full cycle).
- Incremented all release metadata to 0.3.5. Android in-game appearance still requires a fresh runtime check.


## 0.3.5 build correction
- Fixed Pillow RGBA assignment in the exterior generator: tonal mapping already returns an RGBA tuple, so the generator no longer appends a fifth channel. This caused the 0.3.4 image-generation step to fail before compilation.
- Fixed the C# marquee source rectangle to 32x16 and frame stride to 32 pixels, matching the generated 160x16 five-frame sheet. This prevents adjacent-frame sampling and overlapping lettering.
- Kept the 700 ms frame interval (3.5-second five-frame cycle).
- Bumped all release metadata to 0.3.5. Build and Android runtime verification are still required.
