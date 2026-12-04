# Development notes

## 0.3.0 exterior redesign
- Replaced the recolored Big Shed appearance with a purpose-drawn 112x128 storefront façade.
- Added a recessed marquee and generated five 48x16 sign frames with cycling accent-light palettes.
- Added a small SMAPI RenderedWorld companion under MarqueeRenderer. It draws the active marquee frame over the arcade building every few ticks. No Harmony patches are used.
- Kept the main building registration as a Content Patcher pack.
- Preserved Robin construction, 7x3 footprint, door (3,2), 100 Wood + 20 Stone, one build day, and built-in Shed2 interior.
- The installable artifact must have exactly one ZIP root folder: BentleyPlayz_Arcade. The nested renderer is inside that root, not a second top-level folder.
- CI validates the renderer DLL, both manifests, five-frame texture dimensions, building data, and exact archive layout.
- Runtime placement and sign alignment still need an Android in-game check.
