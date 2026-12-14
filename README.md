# Creative Studio

**A reproducible, multilingual design-skill toolkit for Codex.**

[简体中文](docs/README.zh-CN.md) · [Routing tests](docs/router-smoke-tests.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Release verification](docs/verification.md)

Creative Studio helps users turn ordinary design requests into appropriate skill workflows, rather than needing to memorize specialist names. It is designed for users who work across repositories and devices, including mobile Codex users who rely on a prepared cloud environment.

This is an independent community project, not an official OpenAI product.

## What this project contributes

- **Creative Director:** an original, medium-first routing workflow for multilingual design prompts, with explicit nonvisual-task exclusions and honest fallbacks.
- **Pinned installer:** reproducible installation of four independent upstream skills, project-local or user-wide, with version checks and refusal to overwrite unknown local versions.
- **Plugin packaging:** the private development edition also has a full-bundle builder. This public edition deliberately distributes the source installer and coordinator only, pending a separate third-party asset review.
- **Verification guidance:** distinguish model selection, actual instruction loading, runtime availability and verified output. These are different tests.

| User request | Intended workflow |
| --- | --- |
| Design a print poster | Creative Director + appropriate graphic tools |
| Build an interactive website | design-taste-frontend |
| Improve an existing UI | impeccable |
| Draw a relationship diagram | diagram-design |
| Apply a named UI aesthetic | design-language |
| Fix a nonvisual bug or translate text | Normal engineering or translation |

The routes are guidance for an agent, not a deterministic dispatcher. Successful installation does not guarantee automatic invocation or functional execution in every host.

## Getting started

Requirements: Python 3, Git, a Codex environment with skill support, and network access to GitHub during installation. Individual skills may need additional runtimes or browser access. Review the pinned sources before installing or executing third-party tools.

From a local checkout:

```sh
python3 scripts/install-skills.py
python3 scripts/install-skills.py --check
```

For a prepared environment shared across repositories:

```sh
python3 scripts/install-skills.py --user
python3 scripts/install-skills.py --user --check
```

For mobile Codex, prepare and save the cloud environment before opening a new task. Verify that the installed skill directories remain available in that environment. Separate environments require separate setup. See [optional global instructions](docs/global-instructions.md).

Then try a normal prompt, e.g. “Build a small responsive portfolio site with a distinctive visual direction.” You do not need to name a skill. For a diagnostic, explicitly ask the agent to report which actual SKILL.md it loaded and what it tested.

The installer downloads pinned sources without executing their setup scripts. It does not sandbox later execution. Review external commands, licenses and assets before use.

## Upstream projects

Creative Studio coordinates, but does not claim authorship of, [taste-skill](https://github.com/Leonxlnx/taste-skill), [Impeccable](https://github.com/pbakaus/impeccable), [diagram-design](https://github.com/cathrynlavery/diagram-design), and [claude-artisan](https://github.com/ara-mkr/claude-artisan). See [skills.lock.json](skills.lock.json) and [third-party notices](THIRD_PARTY_NOTICES.md).

## Current status

This is an early-stage project. External adoption and reliable implicit invocation across all hosts have not been established. The project includes seven offline installer regression tests and a symlink validation fix, plus a routing smoke-test plan and installation regression checks; see [verification](docs/verification.md) for the exact evidence and outstanding tests. No claims of production readiness or external usage are made.

The release candidate intentionally excludes downloaded third-party skill directories and prebuilt plugin archives. Full-bundle redistribution requires a separate asset and dependency license review.

## Startup routing diagnosis (opt-in)

If the task starts outside this repository, its AGENTS.md may not be in scope. Inspect the actual startup directory before changing anything:

```sh
python3 scripts/routing-preflight.py --root /path/to/task-startup
```

The JSON report lists local/user skill files and hashes, detects the managed rule and an override file. It does not prove runtime discovery or invocation. On POSIX, an explicitly selected existing startup directory can be configured with the same command plus `--install`. Existing instructions are preserved; conflicts and overrides are rejected. Start a fresh task after setup. See [controlled routing experiments](docs/routing-experiment.md).

## Offline regression tests

```sh
python3 -m unittest discover -s tests -v
```

These tests use temporary directories and synthetic fixtures, not real upstream downloads. They check marker matching, read-only checks, refusal to overwrite, user-router installation and symlink rejection. A passing test suite is not proof of live model routing.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for reproducible bug reports and [SECURITY.md](SECURITY.md) for handling sensitive findings. Particularly useful contributions include host-specific invocation diagnostics, safe installation improvements and reproducible design-output tests.

Original Creative Studio files are licensed under [MIT](LICENSE). Third-party materials retain their own terms.
