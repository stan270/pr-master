# pr-master public edition

Optional Chinese translation · [中文使用说明](README.zh-CN.md)

Use one agent for a GitHub open-source contribution, from finding issues and verifying them before starting through fixes, self-review, PR submission, review and CI follow-up, and recording a merge or closure. After an interruption, resume from the local ledger or a PR link.

## Installation

1. Unpack `pr-master.zip` and keep the complete `pr-master/` directory. For Codex, place it under `.agents/skills/` in the working directory so the final path is `.agents/skills/pr-master/SKILL.md`. For other hosts supporting Agent Skills, follow their directory conventions. For installation and invocation, see the [Codex documentation](https://learn.chatgpt.com/docs/build-skills) and [Agent Skills specification](https://agentskills.io/specification).
2. Have Python 3.10+, Git, and tools that can access `github.com` ready. The full workflow also requires a persistent working directory. When using GitHub CLI, sign in from your own session with `gh auth login --hostname github.com` and confirm that Git push credentials use the same account. [GitHub CLI login instructions](https://cli.github.com/manual/gh_auth_login)
3. Invoke `$pr-master` explicitly in Codex. If the skills list has yet to refresh, reopen the session in that working directory. The public edition is now called `pr-master` and will conflict with a separately installed personal edition of the same name on your machine.

## Start your first task or resume work

If you have no issue yet and want to try small projects proactively, start with [Repo Gardener](https://github.com/stan270/repo-gardener). Once you confirm the problem and the maintainer welcomes a PR, bring the issue to pr-master.

- `$pr-master Find a suitable GitHub issue for me. Show me a few candidates with evidence first.`
- `$pr-master Help me work on this issue: https://github.com/OWNER/REPO/issues/123.`
- `$pr-master Continue my last task.` You can also include the PR link or the absolute ledger path provided earlier.

The agent initializes the ledger on first use with a verified account. The default path is `~/.pr-master/github.com/<login>/ledger.json`. If the host restricts that directory, use a persistent directory you confirm and keep using the absolute path provided the first time. The ledger lives outside the installation directory and target repository, so you can replace the entire skill directory on upgrade and keep using the same ledger.

Before external writes, the agent verifies the actual identity, target, and authorization. If a response is interrupted, recovery first reads back the actual comment, branch, or PR result before handling pending actions. With only GitHub read access on the current host, you can start with discovery and status checks. Review timing depends on the target repository. After closing the session, invoke the skill again to resume.

Before starting, you can read the [skill entry point](SKILL.md). The ledger helper provides `--help` and operates only on local files.

Before updating or distributing, you can check against the [fixed regression scenarios](references/benchmark.md).
