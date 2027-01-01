# Roblox Studio Skill Suite

A Roblox engineering toolkit with 20 domain skills, six review agents, a scoped Luau rule, a master maintenance prompt, and safe local packaging for Gemini CLI, ChatGPT Projects and Claude Code.

## Install and use

Preview a Gemini CLI install into an existing game project:

```bash
python3 scripts/suite.py install --ai gemini --target /path/to/your/game --dry-run
```

Apply after checking the planned paths:

```bash
python3 scripts/suite.py install --ai gemini --target /path/to/your/game --apply
```

Use `--ai claude` for Claude Code or `--ai chatgpt` to prepare a local upload bundle for ChatGPT Projects. ChatGPT's profile does not connect to the ChatGPT app or auto-load the local folder. Upload selected skill files and the project instructions, or generate a single prompt file:

```bash
python3 scripts/suite.py pack combat-and-hitboxes security-hardening --task "Build a private-place melee prototype" --max-chars 18000 > roblox-task.md
```

The installer previews by default, writes only missing files with `--apply`, and stops before writing if a destination conflict or symlink is found. Use `--skills-only` to skip project instructions and supporting files. See [AI support and install paths](docs/AI-AGENTS.md).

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

Run from the repository root:

```bash
python3 scripts/validate_suite.py
python3 -m unittest discover -s tests
```

These checks validate suite structure and installer safety. They do not certify a live Roblox experience. See [verification](docs/VERIFICATION.md), [routing](docs/ROUTING.md), [AI support](docs/AI-AGENTS.md), and [research sources](docs/SOURCES.md).

## Scope and status

Only Gemini CLI, ChatGPT Projects and Claude Code are supported targets. The repository contains authoring guidance and local packaging utilities. Studio, device, Blender and live-service checks require their actual target environments. No production certification is claimed. License: see [LICENSE](LICENSE).
