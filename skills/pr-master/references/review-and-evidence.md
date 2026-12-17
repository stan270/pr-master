# Level selection, self-review, and PR evidence

Report the level and rationale first and reassess after changes. Repository rules, actual scope, and risk always apply.

| Level | Triggers and checks |
| --- | --- |
| P3 Small | Documentation or configuration within about ten lines, or a one-line correction without behavior changes. Retain applicable verification, repository rules, validation, and approval. You may check both axes separately in one read and keep the body short. |
| P2 Strict review | More than about 400 lines, authentication or authorization, security, persistent data, migrations, or strict target review requirements. Review context, architectural impact, and constraints first, then diff, boundaries, performance, and tests by language. For oversized changes, propose independently reviewable and verifiable splits. |
| P1 Evidence | User-visible UI or runtime behavior changes. Use repeatable scenarios to capture before/after steps, inputs, environment, and actual SHA. Map evidence to each invariant. |
| P0 Standard | Other changes. Perform lightweight two-axis self-review and provide corresponding tests, evidence, and risk notes. |

For P2 behavior changes retain required P1 evidence. Rerun affected scenarios when test or visual baselines differ from the actual version. Use a separate worktree or another isolated environment to obtain a genuine before state. Check attachments for privacy before publication. Use clean data in public screenshots. With permission, host images by a method the target repository accepts. When updating image paths, avoid caches continuing to show older versions.

## S6 two axes

- Use the same base or merge-base and head for both axes. For uncommitted work, identify the actual working tree diff reviewed. Record sources for standards and the issue or confirmed acceptance criteria.
- Standards covers target rules and compatible existing patterns. Check each affected interface and caller, build and test methods, maintainability, and project constraints.
- Spec checks triggers, acceptance items, out-of-scope changes, and uncovered paths against issue or user-defined behavior. Give severity, location, observed evidence, and suggested fix scope for each finding.
- Report Critical or High findings individually. Patch after corresponding approval, rerun affected checks, and review again. Specify evidence gaps for unverifiable risks. The current agent completes the standard process.
- For small tasks and batched pipeline runs, lightweight self-review may replace a formal two-axis report. Require fully green target repository tests and a line-by-line diff check for exact implementation of the issue specification. Record the approach honestly. Reserve formal two-axis review for P2 and explicitly requested strict reviews.

## S7 body

Use the repository template first. A generic body may include Summary, Evidence, Verification, and Risk. Reuse S5 results in Verification. Explain environment blockers, name checks awaiting CI, and fill test checkboxes according to actual results. Specify concrete impacts for risks involving users, behavior, rollback, and change scope. P3 can condense to a change summary and one verification line. For P1 add a change diagram or short explanation, a before/after table for the same scenario, a mapping from constraints to tests, and necessary UI screenshots. Identify comparable versions across evidence.

Use closing syntax such as `Fixes #N` only when closure on merge is expected and applicable. For reference only, give the issue number or link. Read back the body and attachments after publication.

## Method sources

This skill adapts practices from public workflow references, rewritten for single-agent orchestration.

- Two-axis self-review and pre-submission checks draw on [mattpocock/skills](https://github.com/mattpocock/skills/tree/fe3b143d81).
- Staged review draws on [awesome-skills/code-review-skill](https://github.com/awesome-skills/code-review-skill/tree/4850184dfd).
- Scenario evidence, images, and review follow-through draw on [create-pr-with-evidence-skill](https://github.com/luoling8192/create-pr-with-evidence-skill/tree/ae59b8b557) and [pr-evidence](https://github.com/ArefMozafari/pr-evidence/tree/cb8c053d31).
- Pre-write rechecks and repository rules draw on [OSS-Skills](https://github.com/chiruu12/OSS-Skills/tree/ade4b2c004ea7af801381c56e5706158f278d15d/skills).
- Same-scenario evidence and thread handling draw on [tomzx/agents](https://github.com/tomzx/agents/tree/8bf95a57c08c1e9626b5c3fea1b4d74ae5273717) and [claude-code-plugins](https://github.com/melodic-software/claude-code-plugins/tree/4b29ae72153bfdd17c8ab4fed083f4f96cb70fae).
