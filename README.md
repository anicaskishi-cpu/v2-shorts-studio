# V2 Shorts Studio
Current work → [Tagalog episodes](Tagalog/) · [Current handoff](HANDOFF.md) · [New chat prompt](PASTE.txt). Older pilot notes follow.

A reusable production workspace for vertical comedy Shorts. Open [HANDOFF.md](HANDOFF.md) first. The next episode is open.

![Cast](CastV2/Lineup.png)

## Start in Codex

Open the repository from an account with access, then paste [PASTE.txt](PASTE.txt). Read the [project memory](PROJECT_MEMORY.md), [style guide](STYLE_GUIDE.md), [workflow](WORKFLOW.md) and [asset inventory](ASSET_LIBRARY.md). Run `python verify_v2.py` from the repository root to compare the original 493 files with the baseline.

## Production

- [Last Snack pilot](Cutout/LastSnack.mp4) and [Blender workflow](Cutout/README.md)
- [Character library](CastV2/README.md) with 14 reusable characters
- [Location library](Locations/README.md) with two sets and three looks

Open CastV2/CastStudio.html and Locations/LocationStudio.html locally in a browser for offline editing. The Blender projects were built with bpy 5.3.1.

![Sets](Locations/Lineup.png)

## Switching workspaces

Pull the latest revision before starting. Keep episode work in Episodes/. Update HANDOFF.md with changed paths, test results and next steps. Commit and push the changes before switching. For separate branches, tell the next session which branch to open. Chat history and uncommitted changes stay in the original workspace.
