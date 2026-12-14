# Controlled implicit-routing experiment

A task starting in a parent workspace may not see instructions stored in a nested repository. This is a plausible failure mode, not a proven unique cause. The preflight tool inspects the selected startup directory and user/project skill files without executing them. The optional installer only appends a bounded rule; it does not change the host or force model invocation. See [Codex prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) and [skill eval guidance](https://developers.openai.com/blog/eval-skills).

## Live A/B test (not yet run for this edition)

Use two disposable, otherwise identical environments, same model, prompt, tools, skill pins and task startup directory. Inspect the actual startup directory and capture the JSON locally. Do not post private paths or unrelated instructions publicly. In B only, add the managed rule via `python3 scripts/routing-preflight.py --root <actual-root> --install` before starting a fresh task. A has no managed startup rule. Do not change skill descriptions or runtime dependencies between A and B.

Use identical neutral prompts in separate fresh tasks: (1) draw a three-station transit diagram as PNG; (2) draw a six-station transit diagram with an interchange as PNG; (3) fix a nonvisual button request bug, appearance unchanged; (4) translate a short paragraph without designing it. Do not name skills in the prompts. Repeat each case at least three times if resources permit.

Record model, environment, working directory, prompt, source pins, startup rule state, observed skill index, actual SKILL.md read before tool selection, specialist workflow adopted, actual commands executed and validated output. A later self-report or post-hoc read does not count. Explicit invocation is a separate control, not an implicit pass. When logs are unavailable, mark the corresponding stage unverified. The negative controls should avoid design skill reads. Report A/B counts separately; never infer a reliable automatic trigger from a single successful run.
