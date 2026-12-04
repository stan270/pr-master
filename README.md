# pr-master

`pr-master-public` 是面向 GitHub 开源贡献者的单 Agent 技能。它从搜集 issue 开始，完成验真、修复、验证、自审和 PR 草稿，并在获得相应授权后提交与跟进。会话中断后，可以用本地台账或 PR 链接继续。

## 安装到 Codex 项目

在要使用技能的项目目录中运行。

```sh
npx skills add stan270/pr-master --skill pr-master-public -a codex -y --copy
```

也可以下载仓库，完整复制 [`pr-master-public/`](pr-master-public/) 到项目的 `.agents/skills/`。最终入口为 `.agents/skills/pr-master-public/SKILL.md`。其他支持 Agent Skills 的客户端按各自的目录规则安装。 [Skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) · [Codex 技能目录](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

## 开始使用

准备 Python 3.10+、Git、GitHub 访问工具和一个持久可写目录。执行已授权的 GitHub 写入需要用自己的账号登录。详细条件见[公开版使用说明](pr-master-public/README.md)。

- `$pr-master-public 帮我找一个适合做的 GitHub issue，先列出有证据的候选。`
- `$pr-master-public 帮我做这个 issue`，并附上链接。
- `$pr-master-public 继续上一单`，也可以附 PR 链接或上次记录的台账路径。

默认台账按 GitHub 账号独立保存。向 GitHub 写入前，Agent 核对账号、目标和授权并登记待确认动作。响应中断后先回读 GitHub 实际结果，再决定如何续跑。

## 历史版本和许可证

此前的公开版可在 [`v0.1.0`](https://github.com/stan270/pr-master/tree/v0.1.0) 安装或查阅。本仓库原创内容采用 [MIT 许可证](LICENSE)。借用材料见[第三方声明](THIRD_PARTY_NOTICES.md)。
