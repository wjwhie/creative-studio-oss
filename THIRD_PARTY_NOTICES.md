# Third-party notices

Creative Studio's original coordinator, installer, packaging glue and documentation are separate from the following upstream projects. All third-party names, copyright notices, source files and licenses remain with their respective rights holders.

The following top-level LICENSE files were read at the exact pinned commits during the 2026-12-14 release review:

| Upstream | Pin | License |
| --- | --- | --- |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) | 952435f63acece7d2fcb4b4d3c1786c1c43603e0 | MIT |
| [Impeccable](https://github.com/pbakaus/impeccable) | 446a8aa66ce04ca9cfc5290c8b6352507cb57942 | Apache-2.0 |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | 28471cd234817497e551aac4bbbdd4120ea800ef | MIT |
| [claude-artisan](https://github.com/ara-mkr/claude-artisan) | ae6d3add319e7be885f8b02fc0feec8085b0bfc1 | MIT |

See skills.lock.json for source paths and additional notice files. The installer retains the upstream license files; the separate development edition's full plugin builder additionally creates an upstream blob manifest and preserves original text where host-specific metadata is adapted. The taste-skill Claude-specific hook is removed from active metadata; the full builder also enables implicit invocation in agent metadata. These are adaptations by Creative Studio, not changes endorsed by the upstream authors.

A top-level repository license is not proof that every embedded image, font, binary, reference asset or dependency can be redistributed. This source-only candidate does not distribute the full third-party archive. Audit asset-specific rights and Apache notice/modification obligations before distributing any assembled bundle. Do not apply the original-project license to third-party materials.
