# Roblox Studio Skill Suite

A modular, model-independent engineering toolkit for Claude Code and other coding agents. Includes 20 domain skills, six restricted review agents, a Luau rule, a master maintenance prompt, and a suite validator.

## Install

Clone or download this repository. Copy the contents of `.claude/` into your game's existing `.claude/` directory **without replacing existing custom files**. Merge the root CLAUDE.md guidance if your project already has one. Restart or reload the agent and check that skills are discovered. Configure Studio MCP separately using the official setup instructions; Blender MCP is optional. No external service, token, or plugin is installed automatically.

## Use

Invoke a skill explicitly (for example `/roblox-combat-and-hitboxes`) or ask your agent to select it by scope. For multi-domain work, begin with `/roblox-subagent-orchestrator`. For maintenance or expansion, use [the master prompt](prompts/ROBLOX-STUDIO-MASTER.md).

## Skill catalog

1. [roblox-subagent-orchestrator](.claude/skills/roblox-subagent-orchestrator/SKILL.md)
2. [roblox-luau-architecture](.claude/skills/roblox-luau-architecture/SKILL.md)
3. [roblox-vfx-engineering](.claude/skills/roblox-vfx-engineering/SKILL.md)
4. [roblox-sfx-audio-design](.claude/skills/roblox-sfx-audio-design/SKILL.md)
5. [roblox-human-art-and-assets](.claude/skills/roblox-human-art-and-assets/SKILL.md)
6. [roblox-blender-3d-modeling](.claude/skills/roblox-blender-3d-modeling/SKILL.md)
7. [roblox-security-hardening](.claude/skills/roblox-security-hardening/SKILL.md)
8. [roblox-server-anticheat](.claude/skills/roblox-server-anticheat/SKILL.md)
9. [roblox-networking-replication](.claude/skills/roblox-networking-replication/SKILL.md)
10. [roblox-ui-ux-crossplatform](.claude/skills/roblox-ui-ux-crossplatform/SKILL.md)
11. [roblox-studio-mcp-workflow](.claude/skills/roblox-studio-mcp-workflow/SKILL.md)
12. [roblox-datastore-persistence](.claude/skills/roblox-datastore-persistence/SKILL.md)
13. [roblox-combat-and-hitboxes](.claude/skills/roblox-combat-and-hitboxes/SKILL.md)
14. [roblox-npc-pathfinding-ai](.claude/skills/roblox-npc-pathfinding-ai/SKILL.md)
15. [roblox-performance-profiling](.claude/skills/roblox-performance-profiling/SKILL.md)
16. [roblox-animation-and-rigging](.claude/skills/roblox-animation-and-rigging/SKILL.md)
17. [roblox-lighting-and-environment](.claude/skills/roblox-lighting-and-environment/SKILL.md)
18. [roblox-physics-and-constraints](.claude/skills/roblox-physics-and-constraints/SKILL.md)
19. [roblox-monetization-and-liveops](.claude/skills/roblox-monetization-and-liveops/SKILL.md)
20. [roblox-testing-and-qa-harness](.claude/skills/roblox-testing-and-qa-harness/SKILL.md)

## Quality checks

Run `python3 scripts/validate_suite.py` from the repository root (Python 3.9+, standard library only). This validates structural contracts, not Roblox runtime behavior. See [verification](docs/VERIFICATION.md), [routing](docs/ROUTING.md), and [sources](docs/SOURCES.md).

## Status

Initial implementation: static guidance and local audit utilities. Studio, Blender, device, and production tests must be performed in the target environment. No claims of production certification are made. License: see LICENSE.
