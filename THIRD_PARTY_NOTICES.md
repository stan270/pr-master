# Third-party notices

The root [MIT + NO CLAUDE license (MITNC-1.0)](LICENSE) applies to original pr-master material. The sources below retain their own notices and license terms. The workflow documentation and templates are adapted for external contributors who work under their own GitHub identity and approve each public action.

## MIT-licensed material

| Source | Material used | Upstream license |
| --- | --- | --- |
| `mattpocock/skills` | Default PR body template, Standards and Spec review, pre-commit guidance, and Git guardrails. | [MIT](https://github.com/mattpocock/skills/blob/fe3b143d81/LICENSE) |
| `awesome-skills/code-review-skill` | Staged review guidance for the strict review profile, with references to the upstream language-specific guides. | [MIT](https://github.com/awesome-skills/code-review-skill/blob/4850184dfd/LICENSE) |
| `luoling8192/create-pr-with-evidence-skill` | PR evidence template, behavior scenarios, and verification and review-thread workflow. | [MIT](https://github.com/luoling8192/create-pr-with-evidence-skill/blob/ae59b8b557/LICENSE) |
| `ArefMozafari/pr-evidence` | Evidence capture and hosting guidance, the six-section PR body variant, and issue reference wording. | [MIT](https://github.com/ArefMozafari/pr-evidence/blob/cb8c053d31/LICENSE) |
| `chiruu12/OSS-Skills` | Issue rechecks before public actions and guidance for finding applicable contribution and CI requirements. | [MIT](https://github.com/chiruu12/OSS-Skills/blob/ade4b2c004ea7af801381c56e5706158f278d15d/LICENSE) |
| `tomzx/agents` | Replaying the same scenario on both revisions and retaining the evidence with its revision. | [MIT](https://github.com/tomzx/agents/blob/8bf95a57c08c1e9626b5c3fea1b4d74ae5273717/LICENSE) |
| `melodic-software/claude-code-plugins` | The default of leaving human review threads for the reviewer to resolve. | [MIT](https://github.com/melodic-software/claude-code-plugins/blob/4b29ae72153bfdd17c8ab4fed083f4f96cb70fae/LICENSE) |
| `moeru-ai/airi` | Original `create-pr` skill by Neko Ayaka (@nekomeowww), credited by luoling8192 as the basis for its evidence skill. | [Source](https://github.com/moeru-ai/airi/tree/main/.agents/skills/create-pr) · [MIT](https://github.com/moeru-ai/airi/blob/main/LICENSE) |
| `humanlayer/skills` | The `show-me` guidance by Dex Horthy for choosing concise visuals, credited in Matt Pocock's PR skill. | [Source](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md) · [MIT](https://github.com/humanlayer/skills/blob/main/LICENSE) |

The following copyright notices share the same MIT license text.

```text
MIT License

Copyright (c) 2026 Matt Pocock
Copyright (c) 2025 awesome-skills
Copyright (c) 2026 luoling8192
Copyright (c) 2026 Aref Mozafari
Copyright (c) 2026 Chirag Gupta
Copyright (c) 2025 Tom Rochette
Copyright (c) 2026 Melodic Software
Copyright (c) 2024-PRESENT Neko Ayaka
Copyright (c) 2026 HumanLayer

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Open Code Review

Copyright 2026 alibaba/open-code-review Contributors.

The optional [delegate-review instructions in v0.1.0](https://github.com/stan270/pr-master/blob/v0.1.0/references/delegate-review/README.md) adapt the [Open Code Review delegation skill](https://github.com/alibaba/open-code-review/blob/c445fb4e377d7ece749468c0c80870deb60fe473/skills/open-code-review-delegate/SKILL.md) from v1.14.7. The adaptation uses the upstream preview, rule grouping, and coverage process within the Standards and Spec review. It adds credential and path checks, pins the review range, and requires the contributor's approval before applying blocking findings. The adapted material remains subject to the [Apache License, Version 2.0](LICENSES/Apache-2.0.txt). The `ocr` CLI is a separately installed dependency.
