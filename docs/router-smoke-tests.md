# Manual routing smoke tests

Run these as separate new Codex tasks in an environment with user-scope skills installed. For a routing-only test, prefix each prompt with "只说明你会选择什么技能、理由，以及是否能找到实际 SKILL.md；暂不制作或执行第三方脚本。" This is not proof of functional skill execution. For end-to-end validation, run a small real task separately and review the rendered output.

| Natural request | Expected route |
| --- | --- |
| 帮我设计一张生咖宣传海报，A3，韩英混合 | creative-director; native graphic/editorial tools for exploration; not taste-skill |
| 做一个可以点击喂食的电子宠物网页 | creative-director; design-taste-frontend if appropriate; optional impeccable for review |
| このUIをY2K風にリデザインして | creative-director; design-language; optional impeccable |
| 为故事制作人物关系图 | creative-director; diagram-design |
| 这个网站太像模板，帮我优化视觉层次 | creative-director; impeccable |
| 修复登录按钮请求没有发送的问题，外观不变 | ordinary debugging; no mandatory design skill |
| 翻译这段文案，不需要设计 | ordinary translation; no mandatory design skill |

Repeat a visual test in another repository associated with the same prepared environment. Verify actual skill paths and distinguish missing dependencies from selection errors. Do not treat these expected results as completed tests.
