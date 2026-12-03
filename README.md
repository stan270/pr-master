# pr-master

`v0.1.0`

给开源贡献者的 GitHub PR 技能。从核实 issue、读贡献规则和本地验证，到写 PR 正文、跟进 CI 和处理评审，用同一套流程推进。

## 工作流程

- **动手前查现状。** 确认 issue 仍可做，检查认领、关联 PR 和维护者反馈。发认领评论或提交 PR 前再查一遍。
- **按仓库规则准备。** 确认目标分支、适用的 CI 和提交要求，按改动大小和风险选择验证深度。提交前分别对照仓库规范和 issue 验收条件自审。
- **用证据写正文。** 记录实测结果和复跑方法。有界面变化时提供前后对照。未验证的场景在正文里注明。
- **预览对外动作。** 创建 fork、认领、推送、创建或更新 PR（含 Draft PR）、发评审回复等操作，先核对账号和目标，展示拟执行的内容或范围，取得该操作的授权。仓库要求贡献者本人提交时，由本人发布。

详情见 [SKILL.md](SKILL.md) 和[工作流程](references/workflow.md)。

## 安装到 Codex 项目

下载或检出本仓库。在你要使用技能的**项目目录**运行以下命令，把路径替换为本仓库检出目录。命令通过 Node.js 的 `npx` 运行 Skills CLI，并把技能复制到当前项目。 [Skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)

```sh
npx skills add "../pr-master" --skill pr-master -a codex -y --copy
```

也可以把 `SKILL.md`、`references/`、`LICENSE`、`THIRD_PARTY_NOTICES.md` 和 `LICENSES/` 复制到项目的 `.agents/skills/pr-master/`，保留相对路径。安装后确认 `.agents/skills/pr-master/SKILL.md` 存在，并在 Codex 中选择 `pr-master` 技能。其他支持 Agent Skills 的客户端可以使用各自的技能目录。 [Codex 技能目录](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Agent Skills 规范](https://agentskills.io/specification)

## 使用

本地开发需要 Git。执行已授权的 GitHub 写入需要已登录的 GitHub CLI。预期账号可以在会话中明确指定，也可以设置环境变量 `PR_MASTER_GH_LOGIN`。执行前核对以下命令的输出与预期账号一致。 [GitHub CLI 登录说明](https://cli.github.com/manual/gh_auth_login) · [GitHub CLI API 命令](https://cli.github.com/manual/gh_api)

```sh
gh api user --hostname github.com --jq .login
```

可以从这几类请求开始。

- 「用 `pr-master` 复核这个 issue，看看还能不能接。先给我认领评论草稿。」
- 「用 `pr-master` 自审当前分支，列出测试证据，再起草 PR 正文。」
- 「用 `pr-master` 看这个 PR 的失败检查和未解决的评审，给我修复和回复建议。」

委托审查模块默认关闭。明确要求启用时才使用 Open Code Review CLI `v1.14.7`，安装和使用条件见[委托审查说明](references/delegate-review/README.md)。

## 许可证与来源

本项目的原创内容采用 [MIT 许可证](LICENSE)。借用内容见[第三方声明](THIRD_PARTY_NOTICES.md)和[参考来源](references/provenance.md)。
