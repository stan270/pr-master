# pr-master 公开版

> 如有差异，以[英文版](README.md)为准。

用同一个 Agent 完成 GitHub 开源贡献。从搜集 issue、开工验真、修复和自审，到提交 PR、跟进评审与 CI、记录合并或关闭结果。中断后可用本地台账或 PR 链接恢复。

## 安装

1. 解压 `pr-master.zip`，保留完整的 `pr-master/` 目录。在 Codex 中，把它放到工作目录的 `.agents/skills/` 下，最终路径是 `.agents/skills/pr-master/SKILL.md`。其他支持 Agent Skills 的宿主按各自的目录规则安装。安装和调用方式见 [Codex 文档](https://learn.chatgpt.com/docs/build-skills) 和 [Agent Skills 规范](https://agentskills.io/specification)。
2. 准备 Python 3.10+、Git，以及可访问 `github.com` 的工具。完整流程还需要一个可持久保存的工作目录。使用 GitHub CLI 时，从自己的会话运行 `gh auth login --hostname github.com` 完成登录，并确认 Git 的推送凭据使用同一账号。[GitHub CLI 登录说明](https://cli.github.com/manual/gh_auth_login)
3. 在 Codex 中显式调用 `$pr-master`。如果技能列表还未刷新，重开该工作目录中的会话。公开版现名为 `pr-master`，与本机另装的同名个人版会冲突。

## 开第一单或恢复进度

还没有现成的 issue，想主动试用小项目，可以先用 [Repo Gardener](https://github.com/stan270/repo-gardener)。确认问题且维护者欢迎提交 PR 后，再把 issue 交给 pr-master。

- `$pr-master 帮我找一个适合的 GitHub issue，先给我几个有证据的候选。`
- `$pr-master 帮我做这个 issue：https://github.com/OWNER/REPO/issues/123。`
- `$pr-master 继续上一单。` 也可附 PR 链接或此前给出的台账绝对路径。

首次用已核验账号启动时，Agent 会初始化台账。默认路径是 `~/.pr-master/github.com/<login>/ledger.json`。宿主限制该目录时，使用你确认的持久目录，之后沿用首次给出的绝对路径。台账在安装目录和目标仓之外，升级时替换整个技能目录即可继续用同一份账。

Agent 会在外部写入前核对实际身份、目标和授权。响应中断时，恢复先回读实际评论、分支或 PR 结果，再处理待确认动作。若当前宿主只具备 GitHub 读取权限，可以先做搜集和状态核对。维护者的评审时点由目标仓决定，关闭会话后可重新调用技能续跑。

开始前可查看 [技能入口](SKILL.md)；台账 helper 自带 `--help`，仅操作本地文件。

更新或分发前可以按[固定回归场景](references/benchmark.md)验收。
