import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
import suite


def run_cli(*arguments):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "suite.py"), *map(str, arguments)],
        cwd=ROOT, text=True, capture_output=True,
    )


class ProfileTests(unittest.TestCase):
    def test_only_requested_targets_are_exposed(self):
        self.assertEqual(set(suite.PROFILES), {"gemini", "chatgpt", "claude"})
        result = run_cli("list")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Profiles: chatgpt, claude, gemini", result.stdout)

    def test_install_paths_are_provider_specific(self):
        selected = ["roblox-luau-architecture"]
        gemini = suite.plan(["gemini"], selected, False)
        chatgpt = suite.plan(["chatgpt"], selected, False)
        claude = suite.plan(["claude"], selected, False)
        self.assertIn(Path(".agents/skills/roblox-luau-architecture/SKILL.md"), gemini)
        self.assertIn(Path("GEMINI.md"), gemini)
        self.assertIn(Path("chatgpt/skills/roblox-luau-architecture/SKILL.md"), chatgpt)
        self.assertIn(Path("chatgpt/PROJECT-INSTRUCTIONS.md"), chatgpt)
        self.assertIn(Path(".claude/skills/roblox-luau-architecture/SKILL.md"), claude)
        self.assertIn(Path(".claude/agents/devforum-researcher.md"), claude)
        self.assertIn(Path(".claude/rules/luau-strict.md"), claude)

    def test_dry_run_does_not_write_and_apply_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            preview = run_cli("install", "--ai", "gemini", "--target", tmp, "--skill", "luau-architecture", "--dry-run")
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertFalse((Path(tmp) / ".agents/skills/roblox-luau-architecture/SKILL.md").exists())
            applied = run_cli("install", "--ai", "gemini", "--target", tmp, "--skill", "luau-architecture", "--apply")
            self.assertEqual(applied.returncode, 0, applied.stderr)
            repeated = run_cli("install", "--ai", "gemini", "--target", tmp, "--skill", "luau-architecture", "--apply")
            self.assertEqual(repeated.returncode, 0, repeated.stderr)
            self.assertIn("0 missing, 0 conflicts", repeated.stdout)

    def test_conflict_preflight_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "GEMINI.md").write_text("custom instructions\n", encoding="utf-8")
            result = run_cli("install", "--ai", "gemini", "--target", tmp, "--skill", "luau-architecture", "--apply")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("No files written", result.stderr)
            self.assertFalse((target / ".agents/skills").exists())
            self.assertEqual((target / "GEMINI.md").read_text(encoding="utf-8"), "custom instructions\n")

    def test_linked_target_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            actual = base / "actual"
            actual.mkdir()
            link = base / "linked"
            try:
                link.symlink_to(actual, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("directory symlinks are unavailable")
            result = run_cli("install", "--ai", "gemini", "--target", link, "--dry-run")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("symlink or junction", result.stderr)


    def test_full_apply_and_check_for_each_target(self):
        for profile in ("gemini", "chatgpt", "claude"):
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                before = run_cli("install", "--ai", profile, "--target", tmp, "--skill", "luau-architecture", "--check")
                self.assertEqual(before.returncode, 1)
                applied = run_cli("install", "--ai", profile, "--target", tmp, "--skill", "luau-architecture", "--apply")
                self.assertEqual(applied.returncode, 0, applied.stderr)
                after = run_cli("install", "--ai", profile, "--target", tmp, "--skill", "luau-architecture", "--check")
                self.assertEqual(after.returncode, 0, after.stderr)

    def test_skills_only_omits_provider_instructions(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_cli("install", "--ai", "chatgpt", "--target", tmp, "--skill", "luau-architecture", "--skills-only", "--apply")
            self.assertEqual(result.returncode, 0, result.stderr)
            target = Path(tmp)
            self.assertTrue((target / "chatgpt/skills/roblox-luau-architecture/SKILL.md").is_file())
            self.assertFalse((target / "chatgpt/PROJECT-INSTRUCTIONS.md").exists())

    def test_unknown_profiles_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_cli("install", "--ai", "cursor", "--target", tmp, "--dry-run")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("invalid choice", result.stderr)

    def test_chatgpt_pack_is_standalone_and_budgeted(self):
        result = run_cli("pack", "luau-architecture", "--task", "Review a module", "--brief")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Review a module", result.stdout)
        self.assertIn("Verification & Import/Playtest Gate", result.stdout)
        too_small = run_cli("pack", "luau-architecture", "--max-chars", "30")
        self.assertNotEqual(too_small.returncode, 0)
        self.assertIn("Pack needs", too_small.stderr)


if __name__ == "__main__":
    unittest.main()
