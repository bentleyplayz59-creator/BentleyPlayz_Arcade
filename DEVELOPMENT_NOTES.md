# Development Notes

## Project objective

Create a farm-placeable arcade building that Robin constructs. The first release is intentionally a small, testable Content Patcher building registration.

## Confirmed initial design

- Internal building ID: `BentleyPlayz_Arcade`
- Display name: `BentleyPlayz Arcade`
- Builder: Robin
- Build cost: 0g
- Materials: 100 Wood (`(O)388`) and 20 Stone (`(O)390`)
- Build duration: 1 day
- Footprint: 7 wide x 3 high
- Human door: tile X=3, Y=2
- Interior map: `Shed2`
- Interior map type: `StardewValley.Shed`
- Initial visual: vanilla Big Shed texture
- Content framework: Content Patcher 2.9.x only

## Reference implementation

The More Drinks repository contains a working precedent for registering a Robin-built building through a Content Patcher `EditData` patch targeting `Data/Buildings`. Its cafe uses the same 7x3 footprint, door coordinate, `Shed2` interior, and `StardewValley.Shed` map type. The Arcade pack follows that established shape while using its own building ID and requested construction materials.

The reference checkout is development-only. Do not package it, copy its nested Git metadata, or make it a dependency of this mod.

## Build and packaging rules

1. Validate `manifest.json` and `content.json` as JSON.
2. Validate the expected building ID, builder, materials, size, door, and interior values.
3. Stage only `manifest.json` and `content.json` under `dist/BentleyPlayz_Arcade/`.
4. Create a ZIP whose top-level entry is exactly `BentleyPlayz_Arcade/`.
5. Do not include source references, Git metadata, workflow files, notes, or development tools in the installable ZIP.

## Runtime verification checklist

- [ ] Content Patcher detects the content pack without errors.
- [ ] Robin's construction menu lists BentleyPlayz Arcade.
- [ ] The displayed materials are exactly 100 Wood and 20 Stone.
- [ ] No gold is charged.
- [ ] Construction completes and the building appears on the farm.
- [ ] The entrance is accessible.
- [ ] The interior loads as the vanilla Big Shed interior.
- [ ] No unexpected map, asset, or SMAPI errors occur.

CI validation only checks file structure and expected values. It does not replace the Android in-game checklist.

## Future roadmap (not part of 0.1.0)

- Design a custom arcade interior after the basic building works.
- Add roughly ten playable arcade machines, drawing on familiar Stardew Valley mini-game concepts.
- Keep each machine as a separately testable feature.
- Prefer Content Patcher and supported game APIs; avoid Harmony unless a later feature has no reasonable alternative.
