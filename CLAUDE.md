# BentleyPlayz Arcade — Agent Instructions

## Project rules

- This is a Stardew Valley 1.6 Content Patcher mod.
- Preserve the initial scope: Robin-buildable arcade building first; custom arcade machines later.
- Do not add Harmony or a C# DLL for the initial milestone.
- Keep the internal building ID exactly `BentleyPlayz_Arcade`.
- Keep the build materials exactly 100 Wood (`(O)388`) and 20 Stone (`(O)390`), with `BuildCost: 0`.
- Preserve the 7x3 footprint, door at X=3/Y=2, `Shed2` interior, and `StardewValley.Shed` map type unless the owner explicitly changes the design.
- The More Drinks checkout is reference material only. Never package it or alter its nested Git metadata.

## Before changing code

1. Inspect the current repository state and recent commits.
2. Read `DEVELOPMENT_NOTES.md`.
3. Check the reference implementation only when a Stardew building or workflow detail needs verification.
4. Make focused changes and validate JSON before committing.
5. Record important decisions, test results, and handoff details in MCP project memory.

## Packaging

- The installable pack contains only `manifest.json` and `content.json`.
- The ZIP must contain exactly one top-level folder named `BentleyPlayz_Arcade`, with the two content pack files inside it.
- Never zip the contents directly without the root mod folder.
- Never include `.git`, `reference/`, `.github/`, or development notes in the installable ZIP.

## Truthful testing

Do not claim that the building works in-game based only on JSON validation or a successful Actions run. Mark Android runtime checks as pending until the owner confirms them.
