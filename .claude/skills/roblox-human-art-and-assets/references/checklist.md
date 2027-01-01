# Implementation worksheet: roblox-human-art-and-assets

## Design review
- [ ] Do not claim generated assets exist without returned artifacts; preserve ownership and license evidence.
- [ ] Use a consistent palette, scale, silhouette and material language; avoid generic quality buzzwords.
- [ ] Native mesh prompts describe the object, not camera or background; external concepts may specify composition.
- [ ] Validate transparency, PBR channels, texture dimensions and moderation; no real-person or copyrighted imitation assumptions.

## Build milestones
- [ ] Establish art bible: shape motifs, palette, roughness range, lighting reference, scale and style exclusions.
- [ ] Choose native Studio generator only if discovered and available; otherwise produce an external brief or offline asset. Do not invent slash commands.
- [ ] Specify object-only silhouette, construction and wear for 3D; for external 2D specify medium, composition, color hierarchy and surface detail.
- [ ] Review visual output at intended size; remove alpha fringes, inspect normal orientation and tile seams; export maps with correct color-space conventions.
- [ ] Log asset source, prompt, author/license, dimensions and import status; hand geometry to Blender and interface assets to UI.

## Regression and failure triage
- [ ] Check thumbnails at actual UI size and inspect transparent edges on light/dark backgrounds.
- [ ] Test PBR under neutral lighting and verify channel assignments.
- [ ] Verify generator/tool capability and ownership before upload; record visual evidence.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
