---
name: roblox-human-art-and-assets
description: "Define art direction and create native mesh/material prompts or external concepts, textures, decals and UI artwork; not geometry repair."
---
# roblox-human-art-and-assets

## Mission & Trigger Boundaries
Define art direction and create native mesh/material prompts or external concepts, textures, decals and UI artwork; not geometry repair.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- Do not claim generated assets exist without returned artifacts; preserve ownership and license evidence.
- Use a consistent palette, scale, silhouette and material language; avoid generic quality buzzwords.
- Native mesh prompts describe the object, not camera or background; external concepts may specify composition.
- Validate transparency, PBR channels, texture dimensions and moderation; no real-person or copyrighted imitation assumptions.

## Step-by-Step Workflow
1. Establish art bible: shape motifs, palette, roughness range, lighting reference, scale and style exclusions.

2. Choose native Studio generator only if discovered and available; otherwise produce an external brief or offline asset. Do not invent slash commands.

3. Specify object-only silhouette, construction and wear for 3D; for external 2D specify medium, composition, color hierarchy and surface detail.

4. Review visual output at intended size; remove alpha fringes, inspect normal orientation and tile seams; export maps with correct color-space conventions.

5. Log asset source, prompt, author/license, dimensions and import status; hand geometry to Blender and interface assets to UI.

## Good vs. Bad Patterns
Bad mesh prompt: '8k masterpiece, cinematic camera, neon background.' Good: 'single low-poly weathered oak supply crate, iron corner brackets, asymmetric chipped edges, closed base, no extra objects.'

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Check thumbnails at actual UI size and inspect transparent edges on light/dark backgrounds.
- Test PBR under neutral lighting and verify channel assignments.
- Verify generator/tool capability and ownership before upload; record visual evidence.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
