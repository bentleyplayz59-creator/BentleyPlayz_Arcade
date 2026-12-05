# BentleyPlayz Arcade

**Current release: 0.4.0**

A farm-placeable arcade building for Stardew Valley 1.6.

The exterior is generated as original arcade pixel art with a custom marquee, display windows, striped canopies, architectural trim, and decorative lights. The interior now follows the proven two-part structure used by the BentleyPlayz More Drinks reference project: a SMAPI DLL registers the Robin-buildable building, while a companion Content Patcher pack loads a custom Shed2-based interior map with an original tilesheet.

The interior artwork is drawn from scratch for this mod. Vanilla Shed2 is used only as the technical room-layout reference; vanilla wallpaper and flooring artwork are not used as the base.

- Original arcade wallpaper with custom wall-mounted pixel-art displays.
- Original dark neon-checker flooring and illuminated center lane.
- No furniture is included in this phase.
- Built by Robin for 100 Wood and 20 Stone.
- One construction day, no gold cost.
- 7x3 construction footprint, door at (3,2).
- Sign animation defaults to 240 ms per frame. Open Options > BentleyPlayz Arcade to adjust it with the draggable slider. A slower rate may reduce flashing, but no setting can guarantee seizure safety.

Requirements: Stardew Valley 1.6, SMAPI 4.0.0 or later, and Content Patcher.

The installable artifact contains exactly one top-level `BentleyPlayz_Arcade` folder. Inside it are `Code/` (the SMAPI DLL mod) and `Content/` (the Content Patcher pack). Keep both folders together when installing into Mods.


## Installation

Install both folders from the release archive directly into `Stardew Valley/Mods`: `BentleyPlayz_Arcade` (SMAPI DLL mod) and `BentleyPlayz_Arcade_Content` (Content Patcher pack). These must be sibling folders; do not place one inside the other. Content Patcher is required.
