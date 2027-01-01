# Skill routing

Choose one primary owner. Consult adjacent skills only for interfaces. Orchestrator owns cross-domain plans, not implementation.

| Owner | Owns | Handoff |
|---|---|---|
| orchestrator | task graph | all domain owners |
| architecture | modules/types/lifecycle | performance, QA |
| VFX | visual feedback | networking, art |
| SFX | audio graph and sound cues | animation, networking |
| art | visual intent and texture source | Blender, UI |
| Blender | mesh asset production | animation, art |
| security | request and economy boundaries | anti-cheat, persistence |
| anti-cheat | behavior enforcement | combat, physics |
| networking | transport and serialization | security, VFX |
| UI | layout, inputs, interface state | art, networking |
| Studio MCP | live editing and evidence | QA, all owners |
| persistence | durable state | security, monetization |
| combat | hit resolution and combat states | animation, VFX |
| NPC | AI decisions and paths | physics, performance |
| performance | measurement and budgets | all owners |
| animation | rig runtime and tracks | Blender, SFX |
| lighting | environment render configuration | art, performance |
| physics | assemblies/constraints | anti-cheat, NPC |
| monetization | purchase and live event contracts | persistence, security |
| QA | test matrix and regression | all owners |
