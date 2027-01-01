---
name: roblox-sfx-audio-design
description: "Create and route sound cues, music, spatial audio, buses and marker-driven playback; not visual effects."
---
# roblox-sfx-audio-design

## Mission & Trigger Boundaries
Create and route sound cues, music, spatial audio, buses and marker-driven playback; not visual effects.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Use licensed or original assets; verify ownership and experience permissions.
- Keep UI sound nonspatial and world cues spatial; do not confuse legacy SoundGroup routing with Audio API wires.
- Cap concurrent voices; protect hearing with balanced gain and user volume controls.
- Cosmetic audio never determines gameplay; missing assets degrade silently without blocking actions.

## Step-by-Step Workflow
1. Write sound brief with sub/body/transient/tail layers, tempo, material, distance and loop requirements.

2. Generate or source audio; audition and trim silence, normalize relative loudness and inspect loop seam; preserve asset provenance.

3. Build AudioPlayer→AudioEmitter and listener→AudioDeviceOutput spatial paths; use Wire for connections and effects; nonspatial output uses a separate graph.

4. Add per-category gain, bounded pitch/volume variation, priority voice allocation, ducking and pool cleanup; preload only critical assets.

5. Subscribe to animation marker cues for footsteps and impacts; disconnect on track/controller disposal; avoid gameplay changes in marker callbacks.

## Good vs. Bad Patterns
Bad: play a full-volume duplicate sound on every frame. Good: one cue per event ID, limited voices and a user-adjustable SFX gain. Use SoundGroup only with the legacy Sound graph.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Inspect graph connections and test spatial attenuation, mute and accessibility.
- Verify asset permissions and missing-audio fallback; test overlapping cues and loop seams.
- Measure active voices and memory on target devices.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
