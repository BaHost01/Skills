# Export profiles and round-trip verification

- Static props: selected-only glTF binary where supported. Inspect exporter version and options; do not apply FBX axes to glTF. Preserve material textures and explicit asset scale.
- FBX: selected mesh plus required armature; inspect axis and unit conversion settings, avoid unnecessary leaf bones, include animation only if desired; validate armature hierarchy and bind pose on import.
- Avatar: verify current category-specific requirements, attachments, cage names and topology, and influences. Do not use the general 20k mesh cap as a substitute for avatar specs.
- Before export: duplicate working scene, audit evaluated geometry, compare reference dimensions, check transforms, material assignments and texture color space.
- After export: re-import into a clean scene, compare dimensions and bounds, inspect normals, deformation and materials, then preview in Studio importer with upload disabled when possible.
- Studio-to-Blender: verify ownership and current glTF export permissions; do not export third-party assets without authorization.
- Official references: https://create.roblox.com/docs/studio/importer ; https://create.roblox.com/docs/onboarding/artists ; https://create.roblox.com/docs/avatar/rigid-accessories/specifications
- DevForum historical export announcement: https://devforum.roblox.com/t/gltf-export-beta-available-now/3905928
