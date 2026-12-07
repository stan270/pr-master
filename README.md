# pr-master

<img align="right" src="docs/social-preview.png" alt="pr-master. Verify GitHub issues before you code. Prepare pull requests backed by evidence." width="320">

An Agent Skill for open-source contributors. Verify GitHub issues before you start, prepare pull requests backed by evidence, and resume work from a local ledger.

## Try it in Codex

Run this in the project where you want to use the skill.

```bash
npx skills add stan270/pr-master --skill pr-master-public -a codex -y --copy
```

For a fixed version, use the v0.2.1 command.

```bash
npx --yes skills add https://github.com/stan270/pr-master/tree/v0.2.1/pr-master-public --skill pr-master-public -a codex -y --copy
```

Then paste this into Codex.

```text
$pr-master-public Find one small documentation issue in an active open-source
repository. Check whether it is still open, whether anyone is working on it,
and whether a pull request already covers it. Show me the evidence links and
when you checked. Use GitHub read access only.
```

Already have an issue? Run `$pr-master-public Check whether I can take this issue: <issue URL>`.

## A real PR example

In Waveform Playlist, the author checked a migration spec against the implementation and updated it to reflect shipped behavior. The PR description explains the evidence, records the checks that ran, and notes a local build limitation. The maintainer made a follow-up correction before merging. Open the PR and look for **Evidence** and **Verification**. [Waveform Playlist #1053](https://github.com/naomiaro/waveform-playlist/pull/1053)

## Install and invoke on other agents

The same Agent Skills bundle is used across clients. In the project where you want to use it, replace `AGENT` with the value in the table.

```bash
npx skills add stan270/pr-master --skill pr-master-public -a AGENT -y --copy
```

| Agent | `-a` value or manual install | How to invoke | Verification |
|---|---|---|---|
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `codex` | `$pr-master-public` | Install and discovery verified. [Offline PR and resume check](https://github.com/stan270/pr-master/pull/1) |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | `/pr-master-public` | CLI discovery verified in 2.1.100. Native invocation, live GitHub read, and fresh-session ledger resume verified with the VS Code extension 2.1.337 and [DeepSeek Flash](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/). |
| [Cursor / Grok Build](https://docs.grok.com/build/agents-window/skills) | `cursor` for desktop. For Grok Build Terminal UI, copy the bundle to `.grok/skills/` | Select `/pr-master-public` on desktop, or ask the terminal agent to use the skill by name | Desktop-target install verified. Grok Build CLI 2.0.13 discovered the skill in a user skills directory. Sign-in needed for the live check and ledger resume. |
| [Antigravity](https://antigravity.google/docs/skills) | `antigravity` or `antigravity-cli` | `/pr-master-public` in the App or CLI TUI | Both install targets verified. Native discovery, live GitHub read, and fresh-session ledger resume verified in Antigravity Desktop 2.38.0. |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) | Copy the bundle to `.dsh/skills/` or `.agents/skills/` | Ask the agent to use `pr-master-public` by name | Native discovery, live GitHub read, and fresh-session ledger resume verified in DeepSeek Harness 0.2.2-rc.1 on Windows in headless mode. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini-cli` | Use `/skills list` to check discovery, then ask for `pr-master-public` by name | Install and discovery verified in a trusted workspace |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `github-copilot` for CLI. For [VS Code Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), the documented project path is `.github/skills/` | Choose `/pr-master-public` | CLI-target install verified |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | Ask the agent to use `pr-master-public` | Install verified |
| [Kimi Code CLI](https://moonshotai.github.io/kimi-code/en/customization/skills) | `kimi-code-cli` | `/skill:pr-master-public` | Install verified |
| [Windsurf / Devin Local](https://docs.devin.ai/desktop/devin-local/customizations#skills) | `windsurf` | `/pr-master-public` | Windsurf-target install verified |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | `qwen-code` | `/pr-master-public` | Install verified |
| [Trae CN](https://developer.volcengine.com/articles/7599247471944400923) | `trae-cn` | Select the skill in chat or ask for it by name | Install verified |

For DeepSeek Harness or any manual install, unpack the [v0.2.1 ZIP](https://github.com/stan270/pr-master/releases/download/v0.2.1/pr-master-public.zip) and copy the complete `pr-master-public/` folder into your client's project skill directory. For example, in DeepSeek Harness, run this from the project root after replacing `path/to/pr-master-public` with the extracted folder.

```bash
python -c "from shutil import copytree; copytree('path/to/pr-master-public', '.dsh/skills/pr-master-public')"
```

Installation checks confirm the skill and its supporting files were copied. Discovery, GitHub reads, and ledger resume are reported separately as they are tested. Full workflows require the Git, Python, storage, and GitHub capabilities below.

The December 5, 2026 smoke test used [Waveform Playlist issue #1048](https://github.com/naomiaro/waveform-playlist/issues/1048) and [PR #1053](https://github.com/naomiaro/waveform-playlist/pull/1053). We checked live GitHub state with public GET requests, saved a checkpoint in a disposable local ledger, and recovered the checkpoint and rechecked GitHub in a fresh session.

## From issue to follow-up

Start with a search, a specific issue, or an existing PR. The table shows the full workflow for a new contribution.

| Stage | What happens |
|---|---|
| **S0–S1 · Find and shortlist** | Search GitHub with read access. Recommend candidates with links, reasons they fit, and current repository activity. |
| **S2 · Verify** | Recheck the issue status, claims, maintainer comments, and overlapping PRs. Inspect the target branch when relevant. |
| **S3 · Check the rules** | Read the repository’s contribution, branch, and CI requirements. If a claim comment is needed, draft it for approval and recheck the issue before posting. |
| **S4 · Reproduce and fix** | Reproduce the issue where applicable, make a scoped change, and capture a baseline when the change calls for one. |
| **S5 · Run checks** | Run the applicable local tests and checks. Record anything that still needs remote CI. |
| **S6 · Self-review** | Review repository standards and issue requirements separately. Recheck any fixes before moving on. |
| **S7 · Draft the PR** | Explain what changed, link the evidence, and state what remains unverified. |
| **S8 · Submit with approval** | Get separate approval to push and to open the PR. Recheck the issue and overlapping work before each action, where applicable. |
| **S9 · Handle review and CI** | Read the review threads and CI logs. Get approval for each reply or thread resolution the agent performs. |
| **S10 · Record the outcome** | Record whether the PR merged, closed, or is still waiting. Check any issue expected to close and save a checkpoint for resuming. |

## Setup and resume

The install command uses `npx`. For a manual install, copy the entire `pr-master-public/` directory to the project skill directory documented for your client. The full workflow requires Git, Python 3.10+, GitHub access, and a writable directory that persists between sessions. [v0.2.1 ZIP](https://github.com/stan270/pr-master/releases/download/v0.2.1/pr-master-public.zip) · [Setup guide](https://github.com/stan270/pr-master/blob/main/pr-master-public/README.md)

The ledger is stored per GitHub account at `~/.pr-master/github.com/<login>/ledger.json` by default. Before an approved GitHub write, the agent checks the account, target, and authorization and records the pending action. After an interruption, it checks GitHub before retrying. To resume, invoke `pr-master-public` in your client and ask to continue your last PR, or provide a PR link or ledger path. [Ledger guide](https://github.com/stan270/pr-master/blob/main/pr-master-public/references/ledger.md)

## 中文快速开始

在 Codex 中安装后，输入 `$pr-master-public 帮我找一个适合做的开源文档 issue，核对有没有人接手或已有 PR，给我证据链接和核查时间。只读 GitHub。` 已有目标可以直接贴 issue 链接。接续上一单可以贴 PR 链接或台账路径。 [中文使用说明](https://github.com/stan270/pr-master/blob/main/pr-master-public/README.md)

## License and previous version

Original project material is MIT licensed. Third-party material retains its own license terms. [MIT license](https://github.com/stan270/pr-master/blob/main/LICENSE) · [Third-party notices](https://github.com/stan270/pr-master/blob/main/THIRD_PARTY_NOTICES.md) · [Previous version v0.1.0](https://github.com/stan270/pr-master/tree/v0.1.0)
