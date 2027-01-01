# Implementation worksheet: roblox-blender-3d-modeling

## Design review
- [ ] General individual mesh cap is 20,000 triangles; avatar categories have their own budgets. Verify limits for the actual category and lower project budgets.
- [ ] Evaluate modifiers before counting triangles; do not hide topology faults with DoubleSided.
- [ ] Use explicit selection and non-destructive copies; do not indiscriminately apply rig transforms or strip cage UVs.
- [ ] glTF and FBX have different exporter coordinate conventions; verify version and round-trip scale rather than blindly applying axis presets.

## Build milestones
- [ ] Classify prop, environment, rigid accessory, layered item or character. Obtain current specifications and choose triangle, material, texel-density and collision budgets.
- [ ] Block out silhouette and scale using a known reference. Set logical origin, clean duplicate/degenerate geometry, inspect normals and intentional boundaries; apply transforms only when safe for the rig.
- [ ] UV unwrap with appropriate padding; preserve cage topology/UV constraints. Bake color, normal, metallic and roughness maps; inspect non-color data maps and material splits.
- [ ] For rigged assets, inspect bone names, bind pose, normalized influences and category-specific cages; verify deformation at extreme poses. Export animations separately when required.
- [ ] Use selected-only GLB for suitable static/PBR assets or FBX for supported rig workflows. Check exporter operator properties in the installed Blender version; disable unnecessary bones/animation where appropriate.
- [ ] Re-import into an empty Blender scene and Studio import preview; compare scale, pivot, material, normals, bone mapping and bounds. Select the cheapest collision shape that meets interaction needs; test with actual characters.

## Regression and failure triage
- [ ] Run Blender audit on selected objects; investigate every over-budget or degenerate mesh.
- [ ] Compare source and re-imported bounds, material count and deformation; include preview screenshots.
- [ ] Verify Studio RenderFidelity and CollisionFidelity choices in a representative scene; do not publish without authorization.

If a check fails, reproduce on the smallest fixture, isolate the relevant owner, capture actual versus expected, correct the root cause, and rerun the failed and neighboring checks. Do not mask warnings or silently degrade security. For unavailable tools list required setup and leave the check BLOCKED.

## Handoff record
- Owner / revision:
- Changed paths or Explorer paths:
- Project-specific budgets and rationale:
- Test environment and version:
- Evidence paths and observed result:
- Open risk / rollback:
