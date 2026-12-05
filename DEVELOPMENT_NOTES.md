# Development notes

## 0.3.7 ARCADE SIGN REDO, patch 2 of 2: flashing overlay (version bumped to 0.3.7)
- Re-added a small RenderedWorld overlay (earlier removed in 0.3.6 for alignment/scaling trouble). It draws assets/ArcadeSignFrames.png (5 frames of 48x22: bulbs chase + letters cycle colour, 140 ms per frame) over the baked sign at sprite px (32,46), scale 4, using the formula topLeft=(tileX*64, (tileY+3-8)*64) + (SignX*4, SignY*4). That same formula was seen aligned in-game in 0.3.1.
- SAFETY: the sign is also baked into ArcadeExterior.png, so a missing/failed overlay just means no flashing; errors are caught and logged once; frames load lazily with their own try/catch.
- CI changes: the old guards forbidding RenderedWorld/ArcadeMarquee were replaced. CI now requires the overlay, requires assets/ArcadeSignFrames.png (240x22), and asserts ModEntry.cs SignX/SignY/SignW/SignH equal SIGN_X/SIGN_Y/SIGN_W/SIGN_H in tools/build_arcade_art.py. The old name ArcadeMarquee stays forbidden (use ArcadeSignFrames).
- To change the sign position/size: edit SIGN_* in the generator AND the Sign* consts in ModEntry.cs together, or CI fails.
- Needs Android in-game confirmation of flashing + alignment.

## ARCADE SIGN REDO, patch 1 of 2 (baked sign; ships under 0.3.6 metadata, 0.3.7 bump comes with patch 2)
- User feedback (screenshot 135346.jpg): sign was tiny/unreadable (32x32 Saloon panel with 3x5 letters touching the frame). Only the sign is changed.
- Sign is now a wide 48x22 marquee sign baked into the exterior at sprite px (SIGN_X=32, SIGN_Y=46): navy outline, gold frame, dark face, two rows of 11 warm bulbs, and real 5x7 "ARCADE" lettering (cream with magenta drop shadow). See the SIGN comment block in tools/build_arcade_art.py for the exact row layout.
- build_sign_frames() in the same file already generates the 5 flashing frames (bulbs chase, letters cycle colour) with identical geometry; they are NOT shipped yet. Patch 2 (next) adds the overlay in ModEntry.cs + CI guard change. If the overlay is ever removed again, the baked sign still reads correctly on its own.
- Exterior walls/roof/door/windows/lights, building data, version metadata scheme: unchanged. Version metadata intentionally still 0.3.6 in this patch (changing it means editing build.yml in 3 places; done in patch 2).
- (File re-saved as UTF-8; it previously contained a stray Latin-1 byte.)

## 0.3.6 custom arcade facade redesign
- Rebuilt the exterior generator using the same custom-facade construction approach as the BentleyPlayz café generator instead of the previous simple recolor-only approach.
- Kept the 112x128 vanilla Big Shed-compatible silhouette and 7x3 building data, while adding arcade display windows with cabinet silhouettes, striped purple-and-gold canopies, architectural pilasters, a redesigned door surround, and warm decorative lights.
- Reused the actual vanilla Stardew Saloon hanging-sign panel from the reference town tilesheet, recolored its frame, and rendered compact vanilla-style ARCADE lettering plus a small joystick emblem.
- Removed the undersized animated overlay and its RenderedWorld hook. The sign is now part of the exterior texture, avoiding the previous alignment and scaling problem.
- Kept Robin construction, 100 Wood + 20 Stone, one build day, door (3,2), and Shed2 interior unchanged.
- Added a 5x nearest-neighbor exterior preview as a separate Actions artifact, outside the installable mod folder.
- Bumped all release metadata to 0.3.6. The generated preview must be visually reviewed and Android gameplay still needs confirmation; compilation alone is not visual verification.
