#!/usr/bin/env python3
"""Download pinned public sources; never run upstream setup or skill scripts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
LOCK = json.loads((ROOT / "skills.lock.json").read_text(encoding="utf-8"))
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--user", action="store_true", help="Install in ~/.agents/skills for all repos in this environment")
parser.add_argument("--check", action="store_true", help="Check installed versions without network or execution")
args = parser.parse_args()
target = Path.home() / ".agents/skills" if args.user else ROOT / ".agents/skills"
env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1")
def git(cwd, *cmd):
    return subprocess.check_output(["git", "-c", "core.hooksPath=/dev/null", "-c", "credential.helper=", "-C", str(cwd), *cmd], env=env, text=True).strip()

def status(spec, dest):
    marker = dest / ".creative-studio-source.json"
    if dest.is_symlink() or (dest / "SKILL.md").is_symlink() or marker.is_symlink():
        return False
    if not (dest / "SKILL.md").is_file() or not marker.is_file():
        return False
    try:
        return json.loads(marker.read_text(encoding="utf-8")) == spec
    except (OSError, ValueError):
        return False

def install(spec):
    name, sha = spec["name"], spec["commit"]
    assert re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", spec["repo"])
    assert re.fullmatch(r"[a-f0-9]{40}", sha)
    dest = target / name
    if status(spec, dest):
        print(f"OK (already installed): {name}", flush=True)
        return True
    if args.check:
        print(f"MISSING OR VERSION MISMATCH: {name}", flush=True)
        return False
    if dest.exists() or dest.is_symlink():
        raise RuntimeError(f"Refusing to overwrite {dest}; move it aside explicitly before reinstalling.")
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".studio-", dir=target) as tmp:
        temp = Path(tmp)
        src = temp / "source"
        src.mkdir()
        git(src, "init", "--quiet")
        git(src, "remote", "add", "origin", "https://github.com/" + spec["repo"] + ".git")
        git(src, "fetch", "--quiet", "--depth=1", "origin", sha)
        if git(src, "rev-parse", "FETCH_HEAD") != sha:
            raise RuntimeError("Fetched commit did not match lock")
        git(src, "-c", "advice.detachedHead=false", "checkout", "--quiet", "--detach", sha)
        selected = src / spec["path"]
        if not (selected / "SKILL.md").is_file():
            raise RuntimeError(f"SKILL.md missing at {selected}")
        # Reject symlinks in copied source rather than resolving arbitrary paths.
        for item in selected.rglob("*"):
            if ".git" not in item.relative_to(selected).parts and item.is_symlink():
                raise RuntimeError(f"Unexpected symlink: {item}")
        stage = temp / "skill"
        shutil.copytree(selected, stage, ignore=shutil.ignore_patterns(".git"))
        for filename in spec["extra"]:
            license_file = src / filename
            if license_file.is_symlink() or not license_file.is_file():
                raise RuntimeError(f"Missing or unsafe attribution file: {filename}")
            shutil.copy2(license_file, stage / filename)
        if name == "design-taste-frontend":
            skill = stage / "SKILL.md"
            original = skill.read_text(encoding="utf-8")
            parts = original.split("---\n", 2)
            if len(parts) != 3 or parts[0] != "":
                raise RuntimeError("Unexpected front matter; inspect before adapting")
            # Keep original for attribution/review, disable Claude-specific automatic hooks.
            (stage / "SKILL.upstream.txt").write_text(original, encoding="utf-8")
            parts[1] = re.sub(r"(?ms)^hooks:[^\n]*\n.*?(?=^[^ \t\n]|\Z)", "", parts[1])
            skill.write_text("---\n" + parts[1] + "---\n" + parts[2], encoding="utf-8")
        (stage / ".creative-studio-source.json").write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
        stage.rename(dest)
    print(f"INSTALLED: {name} @ {sha[:12]}", flush=True)
    return True

def main():
    ok = True
    for spec in LOCK:
        try:
            ok = install(spec) and ok
        except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
            print(f"ERROR: {spec['name']}: {exc}", flush=True)
            ok = False
    custom = ROOT / ".agents/skills/creative-director"
    dest = target / "creative-director"
    expected = (custom / "SKILL.md").read_bytes()
    installed = dest / "SKILL.md"
    if args.user and not args.check:
        if dest.is_symlink() or installed.is_symlink():
            print("ERROR: refusing symlinked creative-director")
            ok = False
        elif not dest.exists():
            target.mkdir(parents=True, exist_ok=True)
            shutil.copytree(custom, dest)
        elif installed.is_file():
            previous = installed.read_bytes()
            # Only upgrade the exact unmodified Creative Studio v1 router.
            old_blob = hashlib.sha1(b"blob " + str(len(previous)).encode("ascii") + b"\0" + previous).hexdigest()
            if previous != expected and old_blob == "32a2973542f548adab9e14bbf049002077fe36f0":
                fd, tmp_name = tempfile.mkstemp(prefix=".router-", dir=dest)
                try:
                    with os.fdopen(fd, "wb") as out:
                        out.write(expected)
                    os.replace(tmp_name, installed)
                finally:
                    if os.path.exists(tmp_name):
                        os.unlink(tmp_name)
                print("UPGRADED: creative-director (known unmodified v1)")
    if dest.is_symlink() or installed.is_symlink() or not installed.is_file() or installed.read_bytes() != expected:
        print("MISSING OR VERSION MISMATCH: creative-director; custom files not overwritten")
        ok = False
    else:
        print("OK: creative-director")
    print("Skill directory:", target)
    print("Runtime availability (not functional tests):")
    for cmd in ("git", "python3", "node", "npm", "chromium", "google-chrome", "ffmpeg"):
        print(f"  {cmd}: {shutil.which(cmd) or 'not found'}")
    raise SystemExit(0 if ok else 1)
if __name__ == "__main__":
    main()
