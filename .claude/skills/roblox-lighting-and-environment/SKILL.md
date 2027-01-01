---
name: roblox-lighting-and-environment
description: "Design Lighting, atmosphere, sky, post effects and environment readability; not asset topology or particle construction."
---
# roblox-lighting-and-environment

## Mission & Trigger Boundaries
Design Lighting, atmosphere, sky, post effects and environment readability; not asset topology or particle construction.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Keep gameplay silhouettes readable and navigation cues visible across quality settings.
- Use PBR materials under consistent lighting; avoid hiding defects with bloom or extreme exposure.
- Effects must respect accessibility and mobile performance; no rapid high-contrast flashing.
- Do not assume a lighting property is available without checking current Studio settings.

## Step-by-Step Workflow
1. Define time-of-day palette, light direction, value hierarchy, weather and gameplay visibility requirements.

2. Set a neutral reference scene; tune ambient/exposure and atmosphere before local lights and post effects.

3. Layer sky, Atmosphere, BloomEffect and ColorCorrectionEffect selectively; validate interior/exterior transitions and avoid excessive depth-of-field.

4. Coordinate material variants and SurfaceAppearance with art/Blender; use low-cost mobile fallback and user settings.

5. Capture matching viewpoints and quality tiers; compare visibility and performance to baseline.

## Good vs. Bad Patterns
Bad: turn bloom to maximum to disguise flat material. Good: establish neutral material response, add controlled highlights and compare UI/combat readability at low graphics quality.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Capture day/night and interior/exterior scenes at low/high quality.
- Check critical objects visible and text remains legible; test reduced effects.
- Measure p95 frame time on target scene and device.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
