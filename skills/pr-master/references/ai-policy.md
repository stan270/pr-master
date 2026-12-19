# AI policy checks and registry

Many open-source projects have specific rules for AI-assisted contributions, ranging from outright bans to conditional acceptance. An available issue alone is insufficient. Even a great fit can be closed and damage the account's reputation if repository rules prohibit AI. Apply this independent pre-work gate alongside S2 verification in [Discovery and selection](sourcing.md).

## What to check

Check the target repository in this order.

1. CONTRIBUTING and equivalent contribution guidance.
2. Dedicated AI policy files (such as AI_POLICY files at the root).
3. PR templates (often containing disclosure format requirements and links to external rules).
4. Repository agent instructions such as AGENTS and CLAUDE.
5. External contribution rules or documentation sites linked from these files. Bans may appear only there and escape repository-only checks.

## Handling the five categories

| Category | Criterion | Action |
| --- | --- | --- |
| Prohibited | Explicit ban on AI- or agent-generated contributions, human-only submissions, or a requirement that design and implementation be entirely human work (for example, banning AI from design decisions, or requiring line-by-line explanation to prove the author personally made every design trade-off) | Drop immediately and add to the registry's exclusion list. Never claim, start, or recommend again. |
| Human review | AI assistance is explicitly permitted, but submission requires human review beforehand, or a human who takes responsibility for the public text (PR body, replies, commit messages) | Workable, but change the submission chain: do the fix and verification locally as usual, then hand the contributor a plain-language brief (the problem, what changed and why, what was verified, and the risks). The contributor personally reviews it, writes the public text in their own words, and confirms the final version before anything is submitted. Never write the final public text for them and submit it directly. |
| Disclosure | AI assistance permitted with disclosure in a prescribed format | Implement every format requirement for this repository before submission. After publication, read back the body and commit messages to verify disclosure. Formats differ across repositories. Never use a universal script. |
| Conditional acceptance | AI assistance welcome with conditions (such as author ability to explain changes, a cap on concurrent PRs, or signed commits) | Check every condition and submit only when all are satisfied. Read back after publication to confirm. |
| No policy | No AI provisions within the checked scope | Proceed normally and record the checked scope in the registry. |

Avoid misclassification in any direction. A general responsibility statement requiring authors to explain their changes, take responsibility, and self-test before submission counts as conditional acceptance. A statement triggers prohibition only when it requires design and implementation to be entirely human (no AI in design decisions, line-by-line explanation to prove personal authorship). One contribution misclassified the latter as conditional acceptance and attempted to work around it with human-written text. The maintainer still closed it because AI made the design decisions. These conditions conflict structurally with AI design and implementation. Never downgrade them. Conversely, do not upgrade a human-review requirement into a prohibition: when a repository explicitly allows AI assistance and only gates the submission step (human review first, human-owned public text), classify it as human review, not prohibited. Entries already on the exclusion list are not reclassified automatically by this category; recheck the original policy text and reclassify only with the user's approval.

Common disclosure formats include an AI assistance statement at the start of the body, a fixed marker on the last line of the commit message, model, version, and tool details in a designated template section, or just the tool name. Check the target's exact wording instead of guessing from these examples. Actual requirements can conflict. Some repositories require a marker but prohibit naming specific tools, while others require the model and version. Always follow the current repository's text.

## Sensitivity without a written policy

Before classifying as “no policy,” also check actual maintainer/collaborator statements on LLM/AI contributions in the repository's PRs, issues, and reviews over the last 90 days. Report scope, hit count, original links, and check date. Even for no statements, give scope and hit count. Never give an unqualified pass without verification. Treat negative statements like “core functionality cannot be handed directly to an LLM” or “review has negative returns” as AI sensitivity and update the registry. Never downgrade for lack of written policy.

Likewise, always mark reimplementation of previously reverted core functionality via a new code path high risk. An open issue, a suggested direction, and passing CI cannot establish an unqualified pass. Even fully green CI can still lead to negative review for combining LLM work on core functionality with a new path.

## Registry

Keep one local row per checked repository with repository, category, disclosure format or conditions (key points from the original), source file or link, and check date. Use it as follows.

- At S0/S1, consult the registry first and eliminate prohibited candidates immediately.
- At S2, check and register unknown repositories on the spot. Cite existing classifications directly for registered repositories.
- When sources change (updated contribution guidance, policy files, or PR templates), recheck that repository and update the date. Discard the old conclusion.
- Record only wording actually verified in the source. Never assign categories from impressions.

## When maintainers ask

If a maintainer asks about AI use in a PR or issue, answer truthfully without concealment or evasions. If repository rules were indeed violated, apologize, proactively close the PR, and add the repository to the exclusion list to avoid repeating the violation.
