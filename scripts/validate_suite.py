"""Structural validation only; no Roblox runtime claims."""
from pathlib import Path
import re
import sys
ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["roblox-subagent-orchestrator","roblox-luau-architecture","roblox-vfx-engineering","roblox-sfx-audio-design","roblox-human-art-and-assets","roblox-blender-3d-modeling","roblox-security-hardening","roblox-server-anticheat","roblox-networking-replication","roblox-ui-ux-crossplatform","roblox-studio-mcp-workflow"]
AGENTS = ["devforum-researcher","security-red-teamer","blender-mesh-auditor","vfx-sfx-auditor","luau-performance-reviewer","studio-playtester"]
HEADINGS = ["Mission & Trigger Boundaries", "Non-Negotiable Engineering Invariants", "Step-by-Step Workflow", "Good vs. Bad Patterns", "Verification & Import/Playtest Gate", "Reference Index"]
def validate(root):
    errors = []
    skills = root / ".claude/skills"
    folders = {p.name: p for p in skills.iterdir() if p.is_dir()} if skills.exists() else {}
    if not 11 <= len(folders) <= 20:
        errors.append("expected 11–20 skill directories")
    descriptions = set()
    for name in REQUIRED:
        if name not in folders:
            errors.append("missing core: " + name)
    for name, folder in sorted(folders.items()):
        p = folder / "SKILL.md"
        if not p.is_file():
            errors.append(f"{name}: missing SKILL.md")
            continue
        body = p.read_text(encoding="utf-8")
        front = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", body)
        if not front or front[1] != name or len(name) > 64 or "--" in name:
            errors.append(f"{name}: invalid name or supported metadata format")
        elif front[2] in descriptions:
            errors.append(f"{name}: duplicate description")
        else:
            descriptions.add(front[2])
        for heading in HEADINGS:
            if f"## {heading}" not in body:
                errors.append(f"{name}: missing {heading}")
        if len(body.splitlines()) > 500:
            errors.append(f"{name}: exceeds line cap")
        if not (folder / "references/devforum-patterns.md").is_file():
            errors.append(f"{name}: missing source notes")
        for target in re.findall(r"\]\((references/[^)]+)\)", body):
            if not (folder / target).is_file():
                errors.append(f"{name}: broken reference {target}")
    actual_agents = {p.stem for p in (root / ".claude/agents").glob("*.md")}
    if actual_agents != set(AGENTS):
        errors.append("agent roster mismatch")
    if not (root / ".claude/rules/luau-strict.md").is_file():
        errors.append("missing Luau rule")
    return errors, len(folders)
if __name__ == "__main__":
    failures, count = validate(ROOT)
    for problem in failures:
        print("FAIL:", problem)
    print(f"{count} skills; {len(failures)} structural errors")
    sys.exit(bool(failures))
