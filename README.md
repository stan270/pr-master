# pr-master

[![Dario HP and phase](https://stan270.github.io/mitnc-world-3d/art/badge.svg)](https://stan270.github.io/mitnc-world-3d/)

**An open issue is not an available issue.**

pr-master is an Agent Skill that checks whether a GitHub issue is actually worth starting before your agent writes code, posts a claim, or opens a pull request.

It stops the workflow when the evidence says stop:

- another contributor or pull request already covers the issue, including closed or merged work that is easy to miss from the issue page;
- maintainer comments, the issue timeline, or the target branch show that the problem has already been handled;
- the repository prohibits AI-assisted contributions, or its disclosure and participation conditions have not been met;
- external contributors cannot create pull requests in that repository.

If the issue passes, pr-master carries the same evidence discipline through the fix: repository rules first, reproduction before changes, checks tied to the actual commit, unverified items stated plainly, and a local ledger that can resume the work in a fresh session.

This is not a bulk-PR generator. Searches and verification are read-only. Claims, pushes, pull requests, and review replies require your approval or an explicit, scoped authorization.

## Try a read-only check

From your project root, install the skill for Codex with GitHub CLI or `npx`.

```bash
gh skill install stan270/pr-master pr-master --agent codex --scope project
```

```bash
npx skills add stan270/pr-master --skill pr-master -a codex -y --copy
```

Then give Codex an issue you are considering:

```text
$pr-master Check whether I can take this issue: <issue URL>
Use GitHub read access only. Check overlapping open, closed, and merged
pull requests, the issue timeline and comments, the repository's AI
contribution policy, and whether external contributors can open PRs.
Return a GO or STOP verdict with evidence links and the time checked.
```

The result is a decision, not a pile of search results:

```text
Verdict: STOP
Why: A merged pull request already implements this issue; the issue was
left open.
Evidence: <issue timeline> · <merged PR> · <maintainer comment>
AI policy: Disclosure required
PR access: Open to external contributors
Checked: <date and time>
Next step: Do not claim or implement this issue.
```

Looking for an existing issue? Ask pr-master to find candidates first. It still has to verify the selected issue before any claim or code change.

If you want to try out small projects and don’t have an issue yet, start with [Repo Gardener](https://github.com/stan270/repo-gardener). Once you’ve confirmed the issue and the maintainer welcomes a PR, bring the issue back to pr-master.

## One merged example

[Waveform Playlist #1053](https://github.com/naomiaro/waveform-playlist/pull/1053) shows the evidence format in a real merged PR: what was checked, which tests ran, and which local build limitation remained. The maintainer also made a follow-up correction before merging, and the PR keeps that history visible.

That example demonstrates the workflow, not a merge rate. pr-master cannot make a repository accept a change; it is designed to prevent avoidable collisions, policy violations, and unsupported claims before they reach a maintainer.

## Install and invoke on other agents

The same Agent Skills bundle is used across clients. For `npx`, replace `AGENT` with the value in the table and run the command from your project root.

```bash
npx skills add stan270/pr-master --skill pr-master -a AGENT -y --copy
```

On December 14, 2026, we installed `pr-master` in six separate Git projects with `gh skill install --from-local --scope project`. A dash marks targets we did not retest. The earlier installation and runtime checks used the old name `pr-master-public`.

| Agent | `-a` value or manual install | How to invoke | `pr-master` local check | Earlier verification |
|---|---|---|---|---|
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `codex` | `$pr-master` | Install and explicit invocation verified in 0.177.1. With the user-level `pr-master` isolated, Codex read the project copy. | Install and discovery verified. [Offline PR and resume check](https://github.com/stan270/pr-master/pull/1) |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | `/pr-master` | Installed | CLI discovery verified in 2.1.100. Native invocation, live GitHub read, and fresh-session ledger resume verified with the VS Code extension 2.1.337 and [DeepSeek Flash](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/). |
| [Cursor / Grok Build](https://docs.grok.com/build/agents-window/skills) | `cursor` for desktop. For Grok Build Terminal UI, copy the bundle to `.grok/skills/` | Select `/pr-master` on desktop, or ask the terminal agent to use the skill by name | Installed for Cursor | Desktop-target install verified. Grok Build CLI 2.0.13 discovered the skill in a user skills directory. Sign-in needed for the live check and ledger resume. |
| [Antigravity](https://antigravity.google/docs/skills) | `antigravity` or `antigravity-cli` | `/pr-master` in the App or CLI TUI | — | Both install targets verified. Native discovery, live GitHub read, and fresh-session ledger resume verified in Antigravity Desktop 2.38.0. |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) | Copy the bundle to `.dsh/skills/` or `.agents/skills/` | Ask the agent to use `pr-master` by name | — | Native discovery, live GitHub read, and fresh-session ledger resume verified in DeepSeek Harness 0.2.2-rc.1 on Windows in headless mode. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini-cli` | Use `/skills list` to check discovery, then ask for `pr-master` by name | Installed | Install and discovery verified in a trusted workspace |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `github-copilot` for CLI. For [VS Code Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), the documented project path is `.github/skills/` | Choose `/pr-master` | Installed | CLI-target install verified |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | Ask the agent to use `pr-master` | Installed | Install verified |
| [Kimi Code CLI](https://moonshotai.github.io/kimi-code/en/customization/skills) | `kimi-code-cli` | `/skill:pr-master` | — | Install verified |
| [Windsurf / Devin Local](https://docs.devin.ai/desktop/devin-local/customizations#skills) | `windsurf` | `/pr-master` | — | Windsurf-target install verified |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | `qwen-code` | `/pr-master` | — | Install verified |
| [Trae CN](https://developer.volcengine.com/articles/7599247471944400923) | `trae-cn` | Select the skill in chat or ask for it by name | — | Install verified |

For DeepSeek Harness or any manual install, unpack the [v0.3.1 ZIP](https://github.com/stan270/pr-master/releases/download/v0.3.1/pr-master.zip) and copy the complete `pr-master/` folder into your client's project skill directory. For example, in DeepSeek Harness, run this from the project root after replacing `path/to/pr-master` with the extracted folder.

```bash
python -c "from shutil import copytree; copytree('path/to/pr-master', '.dsh/skills/pr-master')"
```

Installation checks confirm the skill and its supporting files were copied. Discovery, GitHub reads, and ledger resume are reported separately as they are tested. Full workflows require the Git, Python, storage, and GitHub capabilities below.

The December 5, 2026 smoke test under the old name used [Waveform Playlist issue #1048](https://github.com/naomiaro/waveform-playlist/issues/1048) and [PR #1053](https://github.com/naomiaro/waveform-playlist/pull/1053). We checked live GitHub state with public GET requests, saved a checkpoint in a disposable local ledger, and recovered the checkpoint and rechecked GitHub in a fresh session.

## From issue to follow-up

Start with a search, a specific issue, or an existing PR. The table shows the full workflow for a new contribution.

| Stage | What happens |
|---|---|
| **S0–S1 · Find and shortlist** | Search GitHub with read access. Recommend candidates with links, reasons they fit, and current repository activity. |
| **S2 · Verify** | Recheck the issue status and claims, read all comments and timeline cross-references, and search the target repository by issue number for overlapping open, closed, and merged PRs. Inspect the target branch when relevant. |
| **S3 · Check the rules** | Read the repository’s contribution, branch, and CI requirements. If a claim comment is needed, draft it for approval and recheck the issue before posting. |
| **S4 · Reproduce and fix** | Reproduce the issue where applicable, make a scoped change, and capture a baseline when the change calls for one. |
| **S5 · Run checks** | Run the applicable local tests and checks. Record anything that still needs remote CI. |
| **S6 · Self-review** | Review repository standards and issue requirements separately. Recheck any fixes before moving on. |
| **S7 · Draft the PR** | Explain what changed, link the evidence, and state what remains unverified. |
| **S8 · Submit with approval** | Get separate approval to push and to open the PR. Recheck the issue and overlapping work before each action, where applicable. |
| **S9 · Handle review and CI** | Read the review threads and CI logs. Get approval for each reply or thread resolution the agent performs. |
| **S10 · Record the outcome** | Record whether the PR merged, closed, or is still waiting. Check any issue expected to close and save a checkpoint for resuming. |

## Setup and resume

Install with `gh` or `npx`. For a manual install from a checkout, copy the entire `skills/pr-master/` directory to the project skill directory documented for your client. The full workflow requires Git, Python 3.10+, GitHub access, and a writable directory that persists between sessions. [v0.3.1 ZIP](https://github.com/stan270/pr-master/releases/download/v0.3.1/pr-master.zip) · [Setup guide](https://github.com/stan270/pr-master/blob/main/skills/pr-master/README.md)

To pin the Codex install to v0.3.1, run this command.

```bash
npx --yes skills add https://github.com/stan270/pr-master/tree/v0.3.1/skills/pr-master --skill pr-master -a codex -y --copy
```

The ledger is stored per GitHub account at `~/.pr-master/github.com/<login>/ledger.json` by default. Before an approved GitHub write, the agent checks the account, target, and authorization and records the pending action. After an interruption, it checks GitHub before retrying. To resume, invoke `pr-master` in your client and ask to continue your last PR, or provide a PR link or ledger path. [Ledger guide](https://github.com/stan270/pr-master/blob/main/skills/pr-master/references/ledger.md)

## Optional Chinese setup guide

[中文使用说明](skills/pr-master/README.zh-CN.md)

## License and archive

Original project material is licensed under MIT + NO CLAUDE (MITNC-1.0): MIT-style terms for everyone except Anthropic and Claude (excluded parties under Section 2). Third-party material retains its own license terms. [MITNC license](https://github.com/stan270/pr-master/blob/main/LICENSE) · [Third-party notices](https://github.com/stan270/pr-master/blob/main/THIRD_PARTY_NOTICES.md) · [v0.1.0 archive (`pr-master`)](https://github.com/stan270/pr-master/tree/v0.1.0)
