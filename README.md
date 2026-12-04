# BentleyPlayz Arcade

A farm-placeable arcade building for Stardew Valley 1.6.

## Exterior
The building now has a purpose-drawn storefront façade rather than the supplied Big Shed appearance: flat parapet roof, brick fascia, cream masonry, display windows, double glass doors, and a recessed arcade marquee. The marquee is a five-frame 48x16 pixel-art strip. A small SMAPI renderer draws the frames in sequence over the sign; it does not use Harmony.

## Building
- Built by Robin.
- 100 Wood and 20 Stone.
- One construction day, no gold cost.
- 7x3 construction footprint, door at (3,2).
- Uses the game's built-in Shed2 interior map.

## Requirements
- Stardew Valley 1.6.
- SMAPI 4.0.0 or later.
- Content Patcher 2.9.0 or later.

The ZIP contains one top-level `BentleyPlayz_Arcade` folder. It includes the Content Patcher pack and the nested marquee-renderer SMAPI mod. Extract that one folder into Mods.

CI validates data, image dimensions, renderer output, and archive layout. In-game Android testing is still required to confirm building placement and marquee alignment.
