# PR 正文模板

目标仓有 PR 模板时以仓模板为骨架，把下面的证据节与风险节补进去；仓规矩（S3 清单）永远优先。

## 默认模板（P0/P3 用；源 MP pr 三节式 + EV 的 Verification 段）

```markdown
## Summary

<最小视图：一张图说清改动——伪代码 / 调用树 / 文件树 / Mermaid / diff 片段，选最小够用的一种>

<两三句文字说明：改什么、为什么>

## Evidence

- **Before:** <截图 / 失败的测试输出 / 复现片段>
  **After:** <截图 / 通过的测试输出>

## Verification

- <跑过的测试与检查，逐项写命令与结果；没跑的写明未验证及原因>

## Merge Danger

**Door:** <one-way（难回滚） / two-way（易回滚）>
**Blast Radius:** <一词概括影响面>

<可选：一两句潜在连带影响；含破坏性变更时写在这里，写清谁受影响>

<按本页「关闭语义」和仓规填写 issue 关联（如适用）>
```

P3 极速小单可压缩为：Summary 两三句（按需关联 issue）＋Verification 一行。其余节免。

写法纪律（源 MP）：
- Summary 的图示只放回答「改了什么」必需的节点/文件/调用，不堆全量。
- Evidence 分级：截图 S 级（视觉改动且环境允许时）；执行证据 A 级（测试/控制台输出，要给出确切的那条由红转绿）。
- P0 正文的 Merge Danger 写明 Door 与 Blast Radius，哪怕答案是「two-way / 无」。
- S6 启用 delegate-review 且发现行为变化时，把它的行为影响段直接放在 Merge Danger 的 Door 和 Blast Radius 下面。保留每项的调用方或用户流程、触发条件、前后差异和证据，未验证项照实标注。适用于各正文变体，目标仓已有风险节时用该节承载。

## P1 变体（EV 合同式，行为/UI 改动用）

在默认模板基础上增/换：
- `## Change map`：模块级对照表（Module | Before | After | Description），第一列用模块/领域名，不用原始文件列表。
- `## Architecture and behavior`：行为场景逐个列（稳定 ID），状态变化给状态图、顺序变化给时序图，Before/After 成对且抽象层级一致；每个场景必须在正文中被覆盖或标注未验证，不许静默省略。
- `## Boundaries and risks`：不变量映射表（Invariant | Failure mode | Protection | Evidence or gap），区分已验证事实/假设/未验证条件。
- `## Visual changes`：Before/After 双列表格（图行在上、场景名行在下），图走 M1 托管路径。
- 现有 `## Verification` 节复用 S4 的场景记录，列出可复跑的步骤与关键输入，并给出前后可观察结果。

## 六节式变体（PE，目标仓偏好清单式正文时用）

1. Task summary
2. Scope of work（checklist）
3. Testing instructions
4. Screenshots（UI 改动的 before/after 表放这里）
5. Breaking changes（yes/no 及内容）
6. Documentation / links

## 关闭语义（源 PE）

- 计划合并时关闭同仓 issue，且 PR 目标为仓库默认分支时，可用 `Fixes #NN`（或 Closes/Resolves）。其他情况按仓规关联，合并后回读结果。 [GitHub 关闭关键词规则](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
- 只是关联不想关：`tracked in #NN` 或直接 `#NN` 引用。
- S7 核对引用语义。S10 回读实际状态。
