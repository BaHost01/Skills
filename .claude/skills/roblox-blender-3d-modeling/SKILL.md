---
name: roblox-blender-3d-modeling
description: "Model, audit, rig, UV, bake and round-trip Blender assets into Roblox Studio; not runtime animation control."
---
# roblox-blender-3d-modeling

## Mission & Trigger Boundaries
Model, audit, rig, UV, bake and round-trip Blender assets into Roblox Studio; not runtime animation control.

**Inputs:** target workspace and revision, user goal, relevant assets/code, supported device tiers, available tools, constraints and acceptance criteria. Inspect existing conventions before imposing new ones.

**Output:** a scoped implementation or audit with concrete changed paths, domain-specific acceptance evidence and handoff notes. If runtime access is unavailable, return an offline artifact and identify the blocked check.

## Non-Negotiable Engineering Invariants
- General individual mesh cap is 20,000 triangles; avatar categories have their own budgets. Verify limits for the actual category and lower project budgets.
- Evaluate modifiers before counting triangles; do not hide topology faults with DoubleSided.
- Use explicit selection and non-destructive copies; do not indiscriminately apply rig transforms or strip cage UVs.
- glTF and FBX have different exporter coordinate conventions; verify version and round-trip scale rather than blindly applying axis presets.

## Step-by-Step Workflow
1. Classify prop, environment, rigid accessory, layered item or character. Obtain current specifications and choose triangle, material, texel-density and collision budgets.

2. Block out silhouette and scale using a known reference. Set logical origin, clean duplicate/degenerate geometry, inspect normals and intentional boundaries; apply transforms only when safe for the rig.

3. UV unwrap with appropriate padding; preserve cage topology/UV constraints. Bake color, normal, metallic and roughness maps; inspect non-color data maps and material splits.

4. For rigged assets, inspect bone names, bind pose, normalized influences and category-specific cages; verify deformation at extreme poses. Export animations separately when required.

5. Use selected-only GLB for suitable static/PBR assets or FBX for supported rig workflows. Check exporter operator properties in the installed Blender version; disable unnecessary bones/animation where appropriate.

6. Re-import into an empty Blender scene and Studio import preview; compare scale, pivot, material, normals, bone mapping and bounds. Select the cheapest collision shape that meets interaction needs; test with actual characters.

## Good vs. Bad Patterns
Bad: export every hidden object, fix inverted normals with DoubleSided, and assume 50k triangles fits all rigs. Good: evaluate mesh triangles per category, export a selected duplicate, re-import and compare dimensions. Use the included read-only audit script before export.

Do not paste examples blindly: adapt them to the actual project API, strict types, ownership and version. The example is a design pattern, not a tested drop-in module.

## Verification & Import/Playtest Gate
- Run Blender audit on selected objects; investigate every over-budget or degenerate mesh.
- Compare source and re-imported bounds, material count and deformation; include preview screenshots.
- Verify Studio RenderFidelity and CollisionFidelity choices in a representative scene; do not publish without authorization.

Record test inputs, expected and actual results, revision and artifact path. Use PASS, FAIL, BLOCKED or NOT RUN. Stop affected release work on unresolved correctness/security issues; continue independent tasks. Do not equate static review with a live test.

## Reference Index
- [Evidence and DevForum research notes](references/devforum-patterns.md)
- [Domain checklist and failure triage](references/checklist.md)
- [Read-only Blender mesh audit](scripts/audit_mesh.py)
- [Format-specific export and round-trip profiles](references/export-profiles.md)
