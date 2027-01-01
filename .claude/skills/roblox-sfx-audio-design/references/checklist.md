# Implementation worksheet: roblox-sfx-audio-design

## Design review
- [ ] Use licensed or original assets; verify ownership and experience permissions.
- [ ] Keep UI sound nonspatial and world cues spatial; do not confuse legacy SoundGroup routing with Audio API wires.
- [ ] Cap concurrent voices; protect hearing with balanced gain and user volume controls.
- [ ] Cosmetic audio never determines gameplay; missing assets degrade silently without blocking actions.

## Build milestones
- [ ] Write sound brief with sub/body/transient/tail layers, tempo, material, distance and loop requirements.
- [ ] Generate or source audio; audition and trim silence, normalize relative loudness and inspect loop seam; preserve asset provenance.
- [ ] Build AudioPlayer→AudioEmitter and listener→AudioDeviceOutput spatial paths; use Wire for connections and effects; nonspatial output uses a separate graph.
- [ ] Add per-category gain, bounded pitch/volume variation, priority voice allocation, ducking and pool cleanup; preload only critical assets.
- [ ] Subscribe to animation marker cues for footsteps and impacts; disconnect on track/controller disposal; avoid gameplay changes in marker callbacks.

## Regression and failure triage
- [ ] Inspect graph connections and test spatial attenuation, mute and accessibility.
- [ ] Verify asset permissions and missing-audio fallback; test overlapping cues and loop seams.
- [ ] Measure active voices and memory on target devices.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
