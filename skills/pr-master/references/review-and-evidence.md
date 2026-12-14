# 选档、自审和 PR 证据

先报档和理由，变化后复核档位。仓规、实际范围和风险始终适用。

| 档位 | 触发条件与检查 |
| --- | --- |
| P3 小单 | 约十行以内的文档、配置或无行为变化的一行修正。保留适用的验真、仓规、验证和批准。可用一次通读分别核对两轴，正文简短。 |
| P2 严审 | 大于约 400 行，涉及鉴权、安全、持久数据、迁移，或目标仓审查要求严格。先审上下文、架构影响和约束，再逐语言审 diff、边界、性能和测试。变更过大时提出可以独立审查和验证的拆分。 |
| P1 证据 | 用户可见 UI 或运行时行为变化。用可复跑场景记录前后操作、输入、环境和实际 SHA，并把 evidence 与 invariant 对应。 |
| P0 标准 | 其他改动。做轻量双轴自审和对应的测试、证据与风险说明。 |

P2 同时涉及行为变化时保留 P1 所需证据。测试或视觉基线与实际版本不同，要复跑受影响的场景。可用独立工作树或其他隔离环境获取真正的 before。附件发布前核对隐私，公开截图应使用干净数据。附图经许可使用目标仓认可的托管方式；图路径更新时避免缓存继续显示旧版本。

## S6 两轴

- 两轴审查使用同一 base 或 merge-base 和 head。未提交时标识实际审查的工作区 diff。记录规范来源和 issue 或已确认的验收来源。
- Standards 看目标仓规定和兼容的既有范式。核对每个受影响的接口与调用方、构建和测试方式、可维护性与项目约束。
- Spec 对照 issue 或用户定义的行为，检查触发条件、验收项、越界改动和未覆盖路径。每个发现给严重度、定位、观察证据和建议修复范围。
- Critical 或 High 分项报告；获对应批准后修补，重跑受影响检查并复审。无法核实的风险写明证据缺口。标准流程由当前 Agent 完成。
- 小单与流水线批量执行时可用轻量自审代替正式两轴报告：以目标仓测试全绿、逐行核对 diff 是否恰好实现 issue 规格为准，并如实记录采用的口径；正式两轴保留给 P2 与明确要求严审的单。

## S7 正文

先用仓库模板。通用正文可包含 Summary、Evidence、Verification 和 Risk。Verification 复用 S5 的检查结果，环境受阻项写原因，待 CI 项写对应检查，测试勾选项按实测结果填写。风险说明涉及用户、行为、回滚和变更范围时写清具体影响。P3 可压成改动摘要和验证一行。P1 加改动图或短说明、同一场景前后表、约束到测试的映射和必要的 UI 截图，不同证据之间明确可比版本。

仅在预期并适用由合并关闭 issue 时用 `Fixes #N` 等关闭语法。只引用时提供 issue 号或链接。发布后回读正文和附件。

## 方法来源

本技能使用公开流程参考中的做法，面向单 Agent 编排重新编写。

- 双轴自审和提交前检查参考 [mattpocock/skills](https://github.com/mattpocock/skills/tree/fe3b143d81)。
- 分阶段审查参考 [awesome-skills/code-review-skill](https://github.com/awesome-skills/code-review-skill/tree/4850184dfd)。
- 场景证据、图片和评审闭环参考 [create-pr-with-evidence-skill](https://github.com/luoling8192/create-pr-with-evidence-skill/tree/ae59b8b557) 与 [pr-evidence](https://github.com/ArefMozafari/pr-evidence/tree/cb8c053d31)。
- 写入前复查和仓规参考 [OSS-Skills](https://github.com/chiruu12/OSS-Skills/tree/ade4b2c004ea7af801381c56e5706158f278d15d/skills)。
- 同场景证据和线程处理参考 [tomzx/agents](https://github.com/tomzx/agents/tree/8bf95a57c08c1e9626b5c3fea1b4d74ae5273717) 与 [claude-code-plugins](https://github.com/melodic-software/claude-code-plugins/tree/4b29ae72153bfdd17c8ab4fed083f4f96cb70fae)。
