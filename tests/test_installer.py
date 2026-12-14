"""Offline installer behavior tests; fixtures are not real upstream skills."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = {"repo": "example/fixture", "commit": "a" * 40,
        "path": "skill", "name": "fixture", "extra": ["LICENSE"], "license": "MIT"}


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.repo = root / "repo"
        self.home = root / "home"
        self.home.mkdir()
        self.target = self.home / ".agents/skills"
        self.router = self.repo / ".agents/skills/creative-director"
        self.router.mkdir(parents=True)
        (self.router / "SKILL.md").write_text("fixture router\n")
        (self.repo / "scripts").mkdir()
        shutil.copy2(ROOT / "scripts/install-skills.py", self.repo / "scripts/install-skills.py")
        (self.repo / "skills.lock.json").write_text(json.dumps([SPEC]))

    def run_installer(self, *args):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        return subprocess.run([sys.executable, str(self.repo / "scripts/install-skills.py"),
                               "--user", *args], env=env, capture_output=True, text=True, timeout=10)

    def seed(self, spec=SPEC):
        dest = self.target / "fixture"
        dest.mkdir(parents=True)
        (dest / "SKILL.md").write_text("fixture skill\n")
        (dest / ".creative-studio-source.json").write_text(json.dumps(spec))
        return dest

    def seed_router(self, text="fixture router\n"):
        dest = self.target / "creative-director"
        dest.mkdir(parents=True)
        (dest / "SKILL.md").write_text(text)
        return dest / "SKILL.md"

    def test_empty_check_is_read_only(self):
        result = self.run_installer("--check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertFalse(self.target.exists())

    def test_matching_markers_and_router_pass_check(self):
        self.seed()
        self.seed_router()
        result = self.run_installer("--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_mismatched_marker_fails_check(self):
        self.seed(dict(SPEC, commit="b" * 40))
        self.seed_router()
        result = self.run_installer("--check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_existing_unknown_skill_is_not_overwritten(self):
        dest = self.seed(dict(SPEC, commit="b" * 40))
        self.seed_router()
        original = (dest / ".creative-studio-source.json").read_bytes()
        result = self.run_installer()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("Refusing to overwrite", result.stdout)
        self.assertEqual(original, (dest / ".creative-studio-source.json").read_bytes())

    def test_user_router_install_is_idempotent(self):
        self.seed()
        for _ in range(2):
            result = self.run_installer()
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual((self.target / "creative-director/SKILL.md").read_text(), "fixture router\n")

    def test_custom_router_is_not_overwritten(self):
        self.seed()
        router = self.seed_router("custom local edits\n")
        result = self.run_installer()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(router.read_text(), "custom local edits\n")

    def test_symlink_skill_is_not_accepted_as_installed(self):
        dest = self.seed()
        self.seed_router()
        external = self.home / "external"
        dest.rename(external)
        try:
            dest.symlink_to(external, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        result = self.run_installer("--check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
