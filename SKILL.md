---
name: pr-master
description: 帮助外部开源贡献者选择和复核 GitHub issue、遵循目标仓贡献规则、准备修复证据和 PR、跟进评审与 CI。在找 issue、认领、修复、提交前自审、撰写或提交 PR、回复评审时使用。所有对外写入须由用户逐项批准，发布前核对 GitHub 账号和 issue 当前状态。
license: MIT. See THIRD_PARTY_NOTICES.md for third-party material.
compatibility: Requires Git and GitHub access. GitHub CLI authentication is required for write operations. Optional delegated review requires OCR CLI v1.14.7.
metadata:
  version: "0.1.0"
---

# 提 PR 总控（pr-master）

按阶段处理外部开源贡献。用户可以从找 issue 开始，也可以直接进入已有改动的自审、PR 准备或评审跟进。按需查阅 references/ 中对应的阶段规则。

## 贡献与授权规则

1. **动手前独立实时复核**：简报/清单/他人结论都只是线索。选定 issue 后，核对当前状态、指派和认领情况、在途 PR 与维护者的最新说明。必要时克隆目标仓核对代码现状。发现 issue 已处理或由他人负责时，带证据报告结果并暂停。发认领评论和首次提交 PR 前按 S3/S8 再查 issue 与在途 PR。
2. **数字现查现用**：任何候选/推荐必须带目标仓**当场实测的 star 数**（及 fork/更新时间），不引用搜索摘要或旧简报的数字。
3. **对外动作逐项批准**。对创建 fork、push、上传证据、发认领评论、打开或编辑 PR、回复评审、resolve 线程、关闭 issue，展示具体目标及拟执行内容，仅执行用户已批准的动作。
4. **核对 GitHub 账号**。对外操作前，运行 `gh api user --hostname github.com --jq .login`。预期账号由用户明确指定，或从用户设置的 `PR_MASTER_GH_LOGIN` 读取。只有登录与预期一致，且本次动作已获批准时才执行。预期账号缺失、用户指定值与配置冲突、查询失败或登录不一致时，保留已准备的材料，等用户确认账号。认领和 PR 使用同一确认账号。
5. **先读目标仓规矩**：开工前读目标仓的 CONTRIBUTING / CLAUDE.md / AGENTS.md / PR 模板，确认目标分支、标题规范、changeset 和测试命令，并核对适用于本次贡献的 CI 检查、目标分支规则和提交者要求。仓规矩优先于本 skill 的一切默认模板。
6. **证据纪律**：PR 正文里的每个结论要有证据（测试输出、截图、diff 片段）；没验的写「未验证」，不写「已修复/安全/兼容」这类无证据断言。
7. **截图隐私关**：截图是公开发布物，附图前逐帧检查有无账号名、主机名、私人数据；能在干净环境（新浏览器 profile/模拟器）截的绝不用个人环境（借 pr-evidence 模块）。

## 骨架（10 阶段，详版见 references/workflow.md）

| # | 阶段 | 产物 | 关卡 |
|---|---|---|---|
| S1 | 选目标 issue | 候选条目（带实测 star） | 核对认领、在途 PR、维护状态和贡献资格 |
| S2 | 实时复核验真 | 复核结论（open/认领/PR/评论/代码现状） | **不过即停**，报用户换目标（硬规则 1） |
| S3 | 读仓规矩＋认领 | 仓规清单（含适用检查及来源）＋认领评论稿 | 认领稿获批且发前复查通过（规则 1、3、4） |
| S4 | 本地修复 | 改动 + 本地测试红→绿记录 | 先复现后修；UI 改动先在改动分支起点截修前图 |
| S5 | 提交前检查 | pre-commit/commitlint/仓内检查全绿记录 | 红项本地修完才许 push（见 references/workflow.md S5） |
| S6 | 双轴自审 | Standards 报告 + Spec 报告（分开呈现） | Critical/High 逐项列出，用户批准对应项后才修；复审通过后进 S7。仅用户点名时借用 [delegate-review](references/delegate-review/README.md)，启用后覆盖账是提交硬门。 |
| S7 | 写 PR 正文 | 正文稿（模板见 references/pr-body-template.md） | 证据节齐全；未验证项如实标注 |
| S8 | 提交 PR | PR 链接 | 用户批准终稿，且关联 issue 提交前复查通过 |
| S9 | 处理评审/CI | 逐条 thread 回复（带证据）+ CI 红项归因 | CI 红先查日志归因，回复与关闭线程分别获批 |
| S10 | 跟进收尾 | 合并状态与关联 issue 的实际结果 | 合并后按预期关联语义回读 GitHub |

## 选档协议（接单时自动执行，用一句话报明选档与理由，用户可改口）

选档表与各档定义见 references/style-profiles.md，要点：

- **P3 极速小单**：diff ≤ 约 10 行且仅文档/配置/单行修正 → 正文极简，其余关卡不减。
- **P1 证据型**（默认候选）：改动影响用户可见 UI 或运行时行为 → 走证据全流程（行为场景 + before/after + 不变量映射）。
- **P2 严审型**：diff > 400 行，或涉安全/鉴权/数据，或目标仓审查严格 → 自审升级为分阶段全量 + 按语言分册。
- **P0 标准单**：其余一般代码改动 → 双轴自审轻量版 + 三节式正文。
- 优先级：P3 判定先行（命中即 P3）→ 安全/体量命中 P2 → 行为/UI 命中 P1 → 默认 P0。
- 组合规则：1 个主档 + ≤2 个借用模块（M1 证据拍摄、M2 提交前检查、M3 评审 thread 闭环、M4 git 护栏）；只借机制不借立场。
- 冲突裁决顺序：选档跟随任务范围，同时遵循目标仓贡献规则和用户授权。
- 续作/同仓下一单：沿用上一单的主档与已确认的仓规矩清单，不重选、不重读（仓规矩有更新除外）。

## 路由表（按需加载，不要整包读入）

| 需要什么 | 读哪个文件 |
|---|---|
| 每阶段的详细步骤、产物与关卡 | references/workflow.md |
| 风格档定义、选档表、组合与禁配 | references/style-profiles.md |
| PR 正文模板（三节式默认 + 六节式变体） | references/pr-body-template.md |
| 来源钉版（仓/HEAD/日期）与复查方法 | references/provenance.md |
| 改版回归测试（固定考卷） | references/benchmark-set.md |

## 禁配与红线

- P3 极速小单禁配 P2 的全量分阶段自审（体量不匹配，纯属浪费）；P3 只借 M2。
- 证据图禁放进目标仓主历史：截图走 GitHub user-attachments 或不合并的 pr-assets 分支（M1），且永不覆写已发布图片路径（camo 缓存会发旧图）。
- 禁止 `git push --force`、`reset --hard`、`clean -f` 等破坏性命令出现在执行计划里（M4 护栏清单）；确需时先报用户。
- 遇到目标仓要求贡献者本人发布时，交付待发材料给本人。
