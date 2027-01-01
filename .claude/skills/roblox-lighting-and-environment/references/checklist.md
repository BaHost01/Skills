# Implementation worksheet: roblox-lighting-and-environment

## Design review
- [ ] Keep gameplay silhouettes readable and navigation cues visible across quality settings.
- [ ] Use PBR materials under consistent lighting; avoid hiding defects with bloom or extreme exposure.
- [ ] Effects must respect accessibility and mobile performance; no rapid high-contrast flashing.
- [ ] Do not assume a lighting property is available without checking current Studio settings.

## Build milestones
- [ ] Define time-of-day palette, light direction, value hierarchy, weather and gameplay visibility requirements.
- [ ] Set a neutral reference scene; tune ambient/exposure and atmosphere before local lights and post effects.
- [ ] Layer sky, Atmosphere, BloomEffect and ColorCorrectionEffect selectively; validate interior/exterior transitions and avoid excessive depth-of-field.
- [ ] Coordinate material variants and SurfaceAppearance with art/Blender; use low-cost mobile fallback and user settings.
- [ ] Capture matching viewpoints and quality tiers; compare visibility and performance to baseline.

## Regression and failure triage
- [ ] Capture day/night and interior/exterior scenes at low/high quality.
- [ ] Check critical objects visible and text remains legible; test reduced effects.
- [ ] Measure p95 frame time on target scene and device.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
