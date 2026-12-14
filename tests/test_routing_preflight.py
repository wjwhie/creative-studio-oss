import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/routing-preflight.py"


class RoutingPreflightTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "workspace"
        self.root.mkdir()
        self.home = Path(tmp.name) / "home"
        self.home.mkdir()
        self.rules = self.root / "AGENTS.md"

    def run_tool(self, *args):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        return subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root), *args],
                              env=env, capture_output=True, text=True, timeout=10)

    def report(self, *args):
        r = self.run_tool(*args)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

    def test_read_only_missing(self):
        report = self.report()
        self.assertEqual(report["rule_state"], "absent")
        self.assertFalse(self.rules.exists())
        self.assertFalse(report["model_invocation_verified"])
        self.assertFalse(report["runtime_injection_verified"])

    def test_nested_repository_rule_not_startup_rule(self):
        child = self.root / "repository"
        child.mkdir()
        (child / "AGENTS.md").write_text("nested rules")
        self.assertEqual(self.report()["rule_state"], "absent")

    def test_user_and_project_skill_paths(self):
        for base in (self.root, self.home):
            p = base / ".agents/skills/diagram-design/SKILL.md"
            p.parent.mkdir(parents=True)
            p.write_text("fixture")
        self.assertEqual(len(self.report()["skills"]["diagram-design"]), 2)

    @unittest.skipUnless(os.name == "posix", "POSIX installation only")
    def test_install_preserves_original_and_is_idempotent(self):
        original = b"# Existing rules\r\nKeep this."
        self.rules.write_bytes(original)
        self.assertEqual(self.report("--install")["rule_state"], "present")
        installed = self.rules.read_bytes()
        self.assertTrue(installed.startswith(original))
        self.report("--install")
        self.assertEqual(self.rules.read_bytes(), installed)

    @unittest.skipUnless(os.name == "posix", "POSIX installation only")
    def test_conflict_not_overwritten(self):
        original = b"<!-- creative-studio-routing:begin -->\ncustom"
        self.rules.write_bytes(original)
        self.assertNotEqual(self.run_tool("--install").returncode, 0)
        self.assertEqual(self.rules.read_bytes(), original)

    @unittest.skipUnless(os.name == "posix", "POSIX installation only")
    def test_override_blocks_install(self):
        (self.root / "AGENTS.override.md").write_text("custom override")
        self.assertTrue(self.report()["override_present"])
        self.assertNotEqual(self.run_tool("--install").returncode, 0)
        self.assertFalse(self.rules.exists())

    @unittest.skipUnless(os.name == "posix", "POSIX installation only")
    def test_symlink_not_followed(self):
        other = self.home / "private.md"
        other.write_text("untouched")
        self.rules.symlink_to(other)
        self.assertEqual(self.report()["rule_state"], "unsafe")
        self.assertNotEqual(self.run_tool("--install").returncode, 0)
        self.assertEqual(other.read_text(), "untouched")


if __name__ == "__main__":
    unittest.main()
