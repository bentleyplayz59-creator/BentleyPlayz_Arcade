# Development notes

## 0.3.6 custom arcade facade redesign
- Rebuilt the exterior generator using the same custom-facade construction approach as the BentleyPlayz café generator instead of the previous simple recolor-only approach.
- Kept the 112x128 vanilla Big Shed-compatible silhouette and 7x3 building data, while adding arcade display windows with cabinet silhouettes, striped purple-and-gold canopies, architectural pilasters, a redesigned door surround, and warm decorative lights.
- Reused the actual vanilla Stardew Saloon hanging-sign panel from the reference town tilesheet, recolored its frame, and rendered compact vanilla-style ARCADE lettering plus a small joystick emblem.
- Removed the undersized animated overlay and its RenderedWorld hook. The sign is now part of the exterior texture, avoiding the previous alignment and scaling problem.
- Kept Robin construction, 100 Wood + 20 Stone, one build day, door (3,2), and Shed2 interior unchanged.
- Added a 5x nearest-neighbor exterior preview as a separate Actions artifact, outside the installable mod folder.
- Bumped all release metadata to 0.3.6. The generated preview must be visually reviewed and Android gameplay still needs confirmation; compilation alone is not visual verification.
