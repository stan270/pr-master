# pr-master

<img align="right" src="docs/social-preview.png" alt="pr-master. Verify GitHub issues before you code. Prepare pull requests backed by evidence." width="320">

An Agent Skill for open-source contributors. Verify GitHub issues before you start, prepare pull requests backed by evidence, and resume work from a local ledger.

## Try it in Codex

Run this in the project where you want to use the skill.

```bash
npx skills add stan270/pr-master --skill pr-master-public -a codex -y --copy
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

The install command uses `npx`. For a manual install, copy the entire `pr-master-public/` directory into your project’s `.agents/skills/` directory. The full workflow requires Git, Python 3.10+, GitHub access, and a writable directory that persists between sessions. [Release ZIP](https://github.com/stan270/pr-master/releases/tag/v0.2.0) · [Setup guide](https://github.com/stan270/pr-master/blob/main/pr-master-public/README.md)

The ledger is stored per GitHub account at `~/.pr-master/github.com/<login>/ledger.json` by default. Before an approved GitHub write, the agent checks the account, target, and authorization and records the pending action. After an interruption, it checks GitHub before retrying. To resume, run `$pr-master-public Continue my last PR` or provide a PR link or ledger path. [Ledger guide](https://github.com/stan270/pr-master/blob/main/pr-master-public/references/ledger.md)

## 中文快速开始

在 Codex 中安装后，输入 `$pr-master-public 帮我找一个适合做的开源文档 issue，核对有没有人接手或已有 PR，给我证据链接和核查时间。只读 GitHub。` 已有目标可以直接贴 issue 链接。接续上一单可以贴 PR 链接或台账路径。 [中文使用说明](https://github.com/stan270/pr-master/blob/main/pr-master-public/README.md)

## License and previous version

Original project material is MIT licensed. Third-party material retains its own license terms. [MIT license](https://github.com/stan270/pr-master/blob/main/LICENSE) · [Third-party notices](https://github.com/stan270/pr-master/blob/main/THIRD_PARTY_NOTICES.md) · [Previous version v0.1.0](https://github.com/stan270/pr-master/tree/v0.1.0)
