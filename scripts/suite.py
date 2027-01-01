"""Offline installer for Gemini CLI, ChatGPT Projects, and Claude Code."""
import argparse
from pathlib import Path
import sys

from validate_suite import ROOT, validate

SKILLS = ROOT / ".claude/skills"
# The ChatGPT profile is a user-uploadable Project bundle, not a native
# workspace skill loader. Gemini and Claude use their documented project paths.
PROFILES = {
    "chatgpt": ("chatgpt/skills", "chatgpt/PROJECT-INSTRUCTIONS.md"),
    "claude": (".claude/skills", "CLAUDE.md"),
    "gemini": (".agents/skills", "GEMINI.md"),
}


def names():
    return sorted(p.name for p in SKILLS.iterdir() if p.is_dir())


def select(items):
    available = names()
    if not items:
        return available
    chosen = []
    for item in items:
        name = item if item.startswith("roblox-") else "roblox-" + item
        if name not in available:
            raise ValueError(f"Unknown skill {item!r}. Run 'list' for supported names.")
        if name not in chosen:
            chosen.append(name)
    return chosen


def contents(folder):
    for source in sorted(folder.rglob("*")):
        if source.is_symlink():
            raise ValueError(f"Refusing linked source {source}")
        if source.is_file() and source.suffix in {".md", ".py", ".luau"}:
            yield source.relative_to(folder), source.read_bytes()


def plan(profiles, skills, skills_only):
    files = {}
    for profile in sorted(set(profiles)):
        prefix, guide = PROFILES[profile]
        for skill in skills:
            for relative, data in contents(SKILLS / skill):
                files[Path(prefix, skill, relative)] = data
        if skills_only:
            continue
        files[Path(guide)] = (ROOT / guide).read_bytes()
        if profile == "claude":
            for folder in ("agents", "rules"):
                for relative, data in contents(ROOT / ".claude" / folder):
                    files[Path(".claude", folder, relative)] = data
    return files


def is_link(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def check_path(base, relative):
    current = base
    for part in relative.parts:
        current = current / part
        if is_link(current):
            raise ValueError(f"Refusing linked destination {current}")
    if not current.resolve().is_relative_to(base):
        raise ValueError(f"Outside project {current}")
    return current


def install(args):
    requested = args.target.expanduser()
    if is_link(requested):
        raise ValueError("Select a real project directory, not a symlink or junction.")
    target = requested.resolve(strict=True)
    if not target.is_dir() or target == ROOT:
        raise ValueError("Select an existing game project separate from the suite root.")
    files = plan(args.ai, select(args.skill), args.skills_only)
    missing, conflicts = [], []
    for relative, data in files.items():
        path = check_path(target, relative)
        if not path.exists():
            missing.append(relative)
        elif not path.is_file() or path.read_bytes() != data:
            conflicts.append(relative)
    print(f"{len(files)} files, {len(missing)} missing, {len(conflicts)} conflicts")
    for relative in conflicts:
        print(f"Conflict: {relative}", file=sys.stderr)
    if conflicts:
        raise ValueError("No files written. Merge existing files manually or use --skills-only for guide conflicts.")
    if args.check:
        for relative in missing:
            print(f"Missing: {relative}")
        return int(bool(missing))
    if not args.apply:
        for relative in missing:
            print(f"Would add {relative}")
        print("Preview only. Repeat with --apply to install.")
        return 0
    created = []
    try:
        for relative in missing:
            path = check_path(target, relative)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as handle:
                created.append(path)
                handle.write(files[relative])
    except (OSError, ValueError, KeyboardInterrupt):
        for path in reversed(created):
            path.unlink(missing_ok=True)
        raise
    print(f"Added {len(created)} files. Existing files preserved.")
    return 0


def pack(args):
    parts = [(ROOT / "prompts/PORTABLE.md").read_text(encoding="utf-8")]
    for name in select(args.skill):
        folder = SKILLS / name
        raw = (folder / "SKILL.md").read_text(encoding="utf-8")
        frontmatter = raw.split("---\n", 2)
        if len(frontmatter) != 3:
            raise ValueError(f"Invalid skill frontmatter in {folder / 'SKILL.md'}")
        body = frontmatter[2]
        if args.brief:
            mission = body.split("## Non-Negotiable Engineering Invariants")[0]
            invariants = body.split("## Non-Negotiable Engineering Invariants", 1)[1].split("## Step-by-Step Workflow", 1)[0]
            gates = body.split("## Verification & Import/Playtest Gate", 1)[1].split("## Reference Index", 1)[0]
            body = mission + "## Non-Negotiable Engineering Invariants" + invariants + "## Verification & Import/Playtest Gate" + gates
        else:
            body = body.split("## Reference Index")[0]
        parts.append(body.strip())
        if args.references:
            for path in sorted((folder / "references").glob("*.md")):
                parts.append(path.read_text(encoding="utf-8").strip())
    if args.task:
        parts.append("## Task\n\n" + args.task)
    result = "\n\n".join(parts).strip() + "\n"
    if args.max_chars and len(result) > args.max_chars:
        raise ValueError(f"Pack needs {len(result)} characters. Use --brief or fewer skills.")
    sys.stdout.buffer.write(result.encode("utf-8"))
    return 0


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="action", required=True)
    sub.add_parser("list")
    add = sub.add_parser("install", help="Preview by default, never replace an existing file")
    add.add_argument("--ai", action="append", choices=sorted(PROFILES), required=True)
    add.add_argument("--target", type=Path, required=True)
    add.add_argument("--skill", action="append", help="Repeat for a subset. Default is all skills.")
    add.add_argument("--skills-only", action="store_true", help="Skip project instructions, agents and rules")
    add.add_argument("--dry-run", action="store_true", help="Explicitly show the planned paths without writing files")
    mode = add.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    export = sub.add_parser("pack", help="Print a standalone UTF-8 prompt to stdout")
    export.add_argument("skill", nargs="+")
    export.add_argument("--task")
    export.add_argument("--max-chars", type=int)
    style = export.add_mutually_exclusive_group()
    style.add_argument("--references", action="store_true")
    style.add_argument("--brief", action="store_true")
    args = cli.parse_args()
    errors, _ = validate(ROOT)
    if errors:
        raise ValueError("\n".join(errors))
    if args.action == "list":
        print("Profiles:", ", ".join(sorted(PROFILES)))
        for name in names():
            print(name)
        return 0
    if args.action == "install":
        if args.apply and args.dry_run:
            raise ValueError("--apply and --dry-run cannot be used together")
        if args.dry_run:
            args.apply = False
        return install(args)
    return pack(args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(f"Error: {exc}")
