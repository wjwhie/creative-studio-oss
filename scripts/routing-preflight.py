#!/usr/bin/env python3
"""Inspect the actual task startup directory; optionally install an opt-in rule (POSIX)."""
import argparse
import hashlib
import json
import os
import stat
from pathlib import Path

BEGIN = b"<!-- creative-studio-routing:begin -->"
END = b"<!-- creative-studio-routing:end -->"
RULE = b"""For a requested visual deliverable or visual revision, read the installed
creative-director SKILL.md, then the applicable specialist SKILL.md before choosing
implementation or export tools. Follow the specialist's production instructions.
Use ordinary workflows for translation alone and nonvisual bug fixes."""
BLOCK = b"\n".join((BEGIN, RULE, END))
SKILLS = ("creative-director", "design-taste-frontend", "impeccable", "diagram-design", "design-language")


def state(data):
    if BEGIN not in data and END not in data:
        return "absent"
    if data.count(BEGIN) == data.count(END) == 1 and BLOCK in data:
        return "present"
    return "conflict"


def inspect(root):
    path = root / "AGENTS.md"
    override = root / "AGENTS.override.md"
    if path.is_symlink() or (path.exists() and not path.is_file()):
        rule = "unsafe"
    else:
        rule = state(path.read_bytes()) if path.exists() else "absent"
    skills = {}
    for name in SKILLS:
        candidates = []
        for base in (root / ".agents/skills", Path.home() / ".agents/skills"):
            p = base / name / "SKILL.md"
            if p.is_file() and not p.is_symlink() and not p.parent.is_symlink():
                candidates.append({"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
        skills[name] = candidates
    return {"startup_root": str(root), "rule_state": rule,
            "override_present": override.exists() or override.is_symlink(),
            "skills": skills, "scope": "startup-root and user only; not runtime discovery",
            "runtime_injection_verified": False, "model_invocation_verified": False}


def install(root):
    if os.name != "posix":
        raise RuntimeError("Automatic rule installation requires POSIX; merge the documented rule manually")
    import fcntl
    override = root / "AGENTS.override.md"
    if override.exists() or override.is_symlink():
        raise RuntimeError("AGENTS.override.md exists; review its precedence manually")
    path = root / "AGENTS.md"
    flags = os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(path, flags, 0o600), "r+b") as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise RuntimeError("Expected a regular, unshared AGENTS.md")
        data = stream.read()
        current = state(data)
        if current == "conflict":
            raise RuntimeError("Conflicting routing block; existing instructions preserved")
        if current == "absent":
            stream.write((b"\n\n" if data else b"") + BLOCK + b"\n")
            stream.flush()
            os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Actual existing task startup directory")
    parser.add_argument("--install", action="store_true", help="Explicitly append the managed rule; otherwise read-only")
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise RuntimeError("Root must be an existing directory")
        if args.install:
            install(root)
        print(json.dumps(inspect(root), indent=2, ensure_ascii=False))
    except (OSError, RuntimeError) as exc:
        parser.exit(1, str(exc) + "\n")


if __name__ == "__main__":
    main()
