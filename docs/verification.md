# Verification and limitations

Release preparation review: 2026-12-14.

## Directly verified in this review

- Read the main-branch tree and all 17 nonempty tracked text files at the review baseline.
- Basic pattern screening for common GitHub/OpenAI token formats and private-key headers found no matches in that snapshot. Private development metadata and unrelated project references are not included in this public edition.
- Read top-level LICENSE files at all four pinned upstream commits and matched declared MIT/Apache-2.0 families. Embedded assets and extra notices have not received a comprehensive legal audit.
- Reviewed the existing installer and full archive builder source. They are designed to avoid upstream installation script execution, preserve upstream notices and check pins. No fresh network install, full archive build or live model invocation was performed in this review.

## Offline regression suite

Seven fixture tests are included. They cover read-only checks, matching and mismatching pins, refusal to overwrite unknown local skills, router installation, custom router preservation, and symlink rejection. Run `python3 -m unittest discover -s tests -v`. Fresh execution results should be recorded separately; this document does not independently certify a test run. The marker check compares the recorded pin, not the integrity of every installed upstream file.

## Tests needed before a stronger functional claim

1. On a fresh environment run the installer and check, record Python/Git versions and actual results.
2. Repeat in user scope and a second repository; check whether the runtime discovers the actual files.
3. Run each prompt in router-smoke-tests.md in a fresh task; record selected route and evidence of reading the actual skill.
4. Run a small real design task per supported medium and inspect the resulting artifact, with and without optional runtime dependencies.
5. Confirm nonvisual tasks do not trigger irrelevant design workflows.
6. For full plugin redistribution, separately audit asset licenses, run the builder and verify the archive.

## Publication notes

This source-only edition is published as a fresh repository without the private development repository's history. MIT licensing for original files was approved on 2026-12-14. External adoption and reliable implicit invocation across all hosts are not claimed.

## Startup preflight regression (2026-12-14)

A startup directory check and opt-in rule installer were added to address a plausible scope mismatch. Fourteen offline tests ran successfully in a Linux Python environment (seven installer and seven preflight tests); no real Codex model invocation or upstream downloads were exercised. The preflight reports file presence, not injection. See routing-experiment.md for the live acceptance protocol.
