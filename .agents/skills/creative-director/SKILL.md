---
name: creative-director
description: Automatically route visual and creative tasks (Chinese, Japanese, Korean, English or other languages): posters, flyers, birthday cafe graphics, album concepts, merchandise, logos, editorial layouts, zines, timelines, relationship diagrams, websites, apps, UI, visual themes, typography, motion, and design critique. Infer the medium and deliverable, choose only relevant installed design skills without asking the user to name them, coordinate implementation and review. Not for nonvisual writing, ordinary research, backend-only tasks or routine bug fixes.
---

# Creative Director — automatic design router

## Activation
When a user requests visual design, visual refinement, a creative interface or an editorial graphic, use this workflow automatically even if no skill is named. Understand the user's actual intent in any language; do not rely on keywords alone. Never ask which skill to use. A question about the actual brief, required format or approval of a design direction may still be appropriate. An explicitly requested skill or design direction takes precedence over automatic choices.

## Route by deliverable
| Intent | Primary route | Optional secondary route |
| --- | --- | --- |
| Posters, event graphics, album concept, promotional graphics, ZINE/editorial layout, visual prototypes, motion | creative-director with appropriate native graphic, editorial or motion tools | diagram-design only for meaningful diagrams; design-language only for relevant style references |
| Working public website, fan site, interactive merchandise or pet website, frontend layout | design-taste-frontend when its website-focused rules fit; otherwise normal frontend engineering | design-language for a named UI style; impeccable for review |
| Native app/UI, dashboard, existing application redesign | impeccable; use native prototyping tools for visual exploration when useful | design-language for theme or tokens; use existing codebase conventions |
| Timeline, relationship map, process, information graphic | diagram-design | creative-director for broader composition if appropriate |
| Named UI aesthetic, era, theme, design tokens | design-language | appropriate frontend skill or impeccable |
| Visual critique, responsive design, accessibility, excessive generic AI look | impeccable for UI; creative-director editorial review for print | relevant original medium-specific skill if needed |
| Logo, print production, packaging or other specialized graphic output | creative-director with the available appropriate production tools | do not force website-oriented rules onto print |
| Ordinary writing, translation, research, backend tasks, mechanical edits or nonvisual bugs | No design skill by default | none unless the user requests visual changes |

A request for a poster containing a timeline is a print/editorial task first, not automatically a website. A request to change a button's event handler is not a redesign. A request for a poster in an aesthetic style does not automatically require UI tokens. Do not run all skills on every task.

## Resolve and compose
1. Determine medium, deliverable format, dimensions, audience, references, and whether this is exploration, implementation, or critique. Make reasonable assumptions for nonessential gaps and report them.
2. Select one primary skill; add secondary skills only when they address distinct needs. Load their actual SKILL.md and only the relevant references. Locate each in the active repository's .agents/skills or in ~/.agents/skills (or the path advertised by the runtime); resolve paths relative to each installed skill, not an assumed project directory. Do not claim to use a skill whose files are absent. If unavailable, work with a safe fallback and state what is missing.
3. Use creative-director as the coordination layer, not an excuse to impose a uniform aesthetic. Follow the user's chosen output and existing project conventions. If independent skill instructions conflict, prioritize the user's brief, medium, safety, and the relevant primary workflow.
4. Deliver the actual requested artifact or working implementation. Never substitute a screenshot for editable source or functional behavior. For print, consider physical size, margins, bleed, resolution, font coverage, and production constraints. For UI, consider touch targets, contrast, keyboard access, mobile layout, and meaningful interaction.
5. Review at relevant sizes; fix issues. Use impeccable for UI review when useful, not as a mandatory print review. Report actual skills used and material limitations in one short sentence. Distinguish observed tests from proposed checks.
6. Save work in the current project or explicitly requested target; never change unrelated repositories. Preserve original sources, attribution, and licenses; do not assume public images are licensed for reuse.

## Safety
Third-party scripts, executable downloads, hooks and dependency installers must not run blindly. Inspect the relevant code and network destinations and obtain approval for new executable downloads. Do not disclose credentials, private assets or unrelated repository contents. If a tool or dependency is missing, proceed with safe available methods and report the limitation.

## Examples (natural language, not required trigger words)
- "帮我做一张生咖宣传海报" / "生誕カフェの告知ポスターを作って" → editorial/graphic exploration, not frontend.
- "做一个能互动的电子宠物网页" / "Build an interactive pet site" → working frontend, optional theme and review.
- "把界面改成千禧年复古风格" / "Y2K風のUIにして" → design-language, optional UI review.
- "给故事做一张人物关系图" / "人物相関図を作って" → diagram-design.
- "这个网页看起来太像AI做的" → impeccable, targeted changes.
- "修复登录按钮不提交的问题" → ordinary debugging unless visual changes are requested.
