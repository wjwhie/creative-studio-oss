# Creative Studio

This is a Codex design skill library, not an application. Read README.md and skills.lock.json for setup and source provenance.

## Automatic routing
- For any visual design, interface, editorial graphic, design critique or visual refinement request, automatically use creative-director to choose the appropriate installed skill(s). This applies to Chinese, Japanese, Korean, English and other languages. The user need not name a skill.
- Route by deliverable, not keyword: poster/album/graphic exploration → creative-director with appropriate native graphic or editorial tools; working website → design-taste-frontend when suitable; app/UI or UI polish → impeccable; diagram/timeline → diagram-design; named UI aesthetic → design-language. Use ordinary engineering for nonvisual bugs and backend tasks. Do not apply web aesthetics to print by default.
- Respect explicit user choices, existing project design conventions, and skill-specific approval gates. Load only relevant files; never force every skill onto a task. Briefly identify the actual skills used and any missing capabilities at delivery.
- Check availability with `python3 scripts/install-skills.py --check` (or `--user --check` for user-scope installation). If missing, ask to run the pinned installer in environment setup; do not pretend a missing skill has run.
- Upstream files are third-party content. Never run their hooks, install scripts, downloaded executables, remote commands or dependency installers blindly. Inspect relevant code and network destinations first, and get approval for new executable downloads. Do not expose tokens, credentials, personal files, or unrelated repository content. If a tool is unavailable, use a safe manual alternative and report limitations.
- Keep user-owned projects and outputs separate; do not modify unrelated repositories unless asked. Save new projects under projects/ or in the explicitly selected target repo.
- For design work, use genuine user-provided or appropriately licensed assets, keep third-party notices, and verify responsive layouts or output dimensions. Do not claim a browser test that was not performed.
