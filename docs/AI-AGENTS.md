# Supported AI workflows

The suite targets only Gemini CLI, ChatGPT Projects, and Claude Code. Its source of truth remains `.claude/skills`. The installer adapts the files to each target's workflow. It never installs an AI client, requests credentials, configures an MCP server, starts a build, or grants tools.

## Support matrix

| Installer profile | Skill destination | Instructions or supporting files | How skills load |
|---|---|---|---|
| `gemini` | `.agents/skills/` | `GEMINI.md` | Gemini CLI discovers workspace skills from `.agents/skills` and reads `GEMINI.md` project context. |
| `claude` | `.claude/skills/` | `CLAUDE.md`, six `.claude/agents/`, `.claude/rules/luau-strict.md` | Claude Code discovers project skills, agents and path-scoped rules. |
| `chatgpt` | `chatgpt/skills/` | `chatgpt/PROJECT-INSTRUCTIONS.md` | Upload selected skill files or a prompt pack to a ChatGPT Project. This profile prepares files locally and does not create a Project or auto-load a local directory. |

## Install

Preview Gemini CLI installation:

```bash
python3 scripts/suite.py install --ai gemini --target /path/to/game --dry-run
```

Apply after reviewing the paths:

```bash
python3 scripts/suite.py install --ai gemini --target /path/to/game --apply
```

Claude Code uses the same command with `--ai claude`. ChatGPT Projects use `--ai chatgpt`, then upload selected files from `chatgpt/skills/` and add `chatgpt/PROJECT-INSTRUCTIONS.md` to Project instructions or sources. When a single compact file is easier, use the prompt packer:

```bash
python3 scripts/suite.py pack luau-architecture security-hardening --task "Review this private game's shop remotes" --max-chars 18000 > roblox-review-prompt.md
```

Add `--brief` to keep mission, invariants and verification gates. Add `--references` to include the selected skills' Markdown reference files. Check current ChatGPT Project file limits and availability in the target account before uploading a large pack.

Installer behavior:

- Preview is the default. `--apply` creates missing files. `--check` reports missing files and exits nonzero when any are absent.
- `--skill` can be repeated to select skill names. Names can be supplied with or without the `roblox-` prefix. Without it, all 20 skills are selected.
- `--skills-only` skips project instructions and, for Claude Code, review agents and rules.
- Existing differing content causes a preflight conflict before writes. Existing identical files are preserved. Symlink and junction paths are rejected.
- Multiple profiles can be selected in one command. Each profile writes to its own destination. Gemini uses `.agents/skills/`, Claude uses `.claude/skills/`, and ChatGPT files are staged under `chatgpt/`.

## Tool and capability boundaries

The installed text does not add browser, shell, Studio, Blender, subagent or GitHub access. Each AI must inspect its currently available tools and identify the right project/place before acting. Runtime checks are only PASS when performed in the target application. Mark unavailable checks BLOCKED and untouched checks NOT RUN.
