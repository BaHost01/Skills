"""Structural validation for the Roblox skill suite and its three AI targets."""
import ast
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "roblox-subagent-orchestrator", "roblox-luau-architecture", "roblox-vfx-engineering",
    "roblox-sfx-audio-design", "roblox-human-art-and-assets", "roblox-blender-3d-modeling",
    "roblox-security-hardening", "roblox-server-anticheat", "roblox-networking-replication",
    "roblox-ui-ux-crossplatform", "roblox-studio-mcp-workflow",
]
AGENTS = [
    "devforum-researcher", "security-red-teamer", "blender-mesh-auditor",
    "vfx-sfx-auditor", "luau-performance-reviewer", "studio-playtester",
]
AI_TARGETS = {"chatgpt", "claude", "gemini"}
HEADINGS = [
    "Mission & Trigger Boundaries", "Non-Negotiable Engineering Invariants",
    "Step-by-Step Workflow", "Good vs. Bad Patterns",
    "Verification & Import/Playtest Gate", "Reference Index",
]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def frontmatter(body):
    match = re.match(r"\A---\n(.*?)\n---\n", body, re.S)
    if not match:
        return None
    values = {}
    for line in match[1].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"')
    return values


def declared_profiles(script):
    try:
        tree = ast.parse(script.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "PROFILES" for target in node.targets
        ):
            try:
                return set(ast.literal_eval(node.value))
            except (ValueError, TypeError):
                return None
    return None


def validate(root):
    errors = []
    skills = root / ".claude/skills"
    folders = {p.name: p for p in skills.iterdir() if p.is_dir()} if skills.exists() else {}
    if not 11 <= len(folders) <= 20:
        errors.append("expected 11–20 skill directories")
    for name in REQUIRED:
        if name not in folders:
            errors.append("missing core: " + name)

    descriptions = set()
    for name, folder in sorted(folders.items()):
        if not NAME_RE.fullmatch(name) or len(name) > 64 or "--" in name:
            errors.append(f"{name}: invalid folder name")
        path = folder / "SKILL.md"
        if not path.is_file():
            errors.append(f"{name}: missing SKILL.md")
            continue
        body = path.read_text(encoding="utf-8")
        metadata = frontmatter(body)
        if not metadata or metadata.get("name") != name:
            errors.append(f"{name}: invalid frontmatter or mismatched name")
        elif not metadata.get("description"):
            errors.append(f"{name}: empty description")
        elif metadata["description"] in descriptions:
            errors.append(f"{name}: duplicate description")
        else:
            descriptions.add(metadata["description"])
        for heading in HEADINGS:
            if not re.search(rf"^## {re.escape(heading)}$", body, re.M):
                errors.append(f"{name}: missing {heading}")
        if len(body.splitlines()) > 500:
            errors.append(f"{name}: exceeds 500-line cap")
        if not (folder / "references/devforum-patterns.md").is_file():
            errors.append(f"{name}: missing source notes")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if target.startswith(("references/", "scripts/")) and not (folder / target).is_file():
                errors.append(f"{name}: broken local reference {target}")

    agent_dir = root / ".claude/agents"
    actual_agents = {p.stem for p in agent_dir.glob("*.md")} if agent_dir.exists() else set()
    if actual_agents != set(AGENTS):
        errors.append("agent roster mismatch")
    for name in AGENTS:
        path = agent_dir / f"{name}.md"
        if not path.is_file():
            continue
        body = path.read_text(encoding="utf-8")
        metadata = frontmatter(body)
        if not metadata or metadata.get("name") != name:
            errors.append(f"{name}: invalid agent frontmatter")
        if not metadata or not metadata.get("description") or not metadata.get("tools"):
            errors.append(f"{name}: frontmatter needs description and least-privilege tools")
        for heading in ("Role & scope", "Input contract", "Investigation / audit steps", "Structured output"):
            if not re.search(rf"^#{{1,2}} {re.escape(heading)}$", body, re.M):
                errors.append(f"{name}: missing {heading}")

    rule = root / ".claude/rules/luau-strict.md"
    if not rule.is_file():
        errors.append("missing Luau rule")
    else:
        text = rule.read_text(encoding="utf-8")
        if '"**/*.luau"' not in text or '"**/*.lua"' not in text:
            errors.append("Luau rule is missing scoped paths")

    if declared_profiles(root / "scripts/suite.py") != AI_TARGETS:
        errors.append("installer AI targets must be exactly chatgpt, claude and gemini")
    for relative in (
        "GEMINI.md", "CLAUDE.md", "chatgpt/PROJECT-INSTRUCTIONS.md",
        "docs/AI-AGENTS.md", "prompts/ROBLOX-STUDIO-MASTER.md",
    ):
        if not (root / relative).is_file():
            errors.append(f"missing AI support file {relative}")
    return errors, len(folders)


if __name__ == "__main__":
    failures, count = validate(ROOT)
    for problem in failures:
        print("FAIL:", problem)
    print(f"{count} skills; {len(failures)} structural errors")
    sys.exit(bool(failures))
