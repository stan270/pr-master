# delegate-review

此文件改编自 Alibaba Open Code Review 的委托审查说明。保留了清单与分组机制，并修改了凭据预检、授权、双轴输出和覆盖率核对流程。该改编文件保留 Apache-2.0 许可，见[许可文本](../../LICENSES/Apache-2.0.txt)及[归属说明](../../THIRD_PARTY_NOTICES.md)。

pr-master 的 S6 双轴自审借用模块。默认关闭，用户明确要求时在 S6 运行。Standards 仍按仓规和主档检查，Spec 仍逐项对照 issue 验收标准。宿主做分析、输出和记账，OCR 仅生成文件清单及规则分组。仅用 `ocr delegate preview` 和 `ocr delegate rule`，禁止原生评审、配置新的 API key、安装 GitHub Action 或向 GitHub 发评论。
> 建议在 P2 严审型 PR（diff > 400 行、涉及安全敏感内容或跨模块行为变更）时点名运行，小单默认不跑。

## 来源和 CLI

来源仓 `alibaba/open-code-review`，钉版 `v1.14.7`、提交 `c445fb4e377d7ece749468c0c80870deb60fe473`，核验于 2026-12-03。借用 `skills/open-code-review-delegate/SKILL.md` 的清单、分组、分析和记账流程。上游 Step 7 的直接修复由下文的逐项批准流程取代。[钉版源文件](https://github.com/alibaba/open-code-review/blob/c445fb4e377d7ece749468c0c80870deb60fe473/skills/open-code-review-delegate/SKILL.md) · [官方发布](https://github.com/alibaba/open-code-review/releases/tag/v1.14.7)

```sh
npm install -g @alibaba-group/open-code-review@1.14.7
ocr --version
```

JSON 从 `v1.9.0` 起支持。本模块按钉版运行，CLI 缺失或版本不符时先对齐，校验版本及两个子命令输出的 `schema_version: "1"`。升级钉版前重验筛选和凭据读取顺序。

## 范围与凭据预检

1. 从 S3 的仓规清单确定目标分支，核对目标远端和 PR base。创建本轮专用的本地目标分支 ref，固定到核实后的 base SHA，作为两条委托命令的 `--from`。例行 fetch 不得移动这个 ref。`--to` 使用固定的提交版 head SHA。历史 PR 的两端均取 PR 元数据。记录 base、head 和 merge-base，范围只审 merge-base 到 head 的 diff。预检通过后再按已核验路径确认所有拟提交改动已纳入该范围。工作区模式仅按用户明确要求运行，两条命令省略两端 ref，区分 staged、unstaged 和 untracked。工作区预检和委托必须使用本轮独用、无并发写入的工作区。
2. 先读 [默认排除表](exclusions.json) 和 [审查规则](rule.json)。凭据类路径在 OCR 和宿主读取任何 diff、文件内容、测试或调用方前筛掉。`never_read` 清单按路径分隔符统一为 `/`、大小写无关匹配。`**/` 同时涵盖仓库根目录。加上目标仓已知的凭据路径和名称。禁止打开凭据文件，包含示例 `.env*`、重命名前后的路径、测试/调用方、符号链接指向和子模块内文件。
3. 范围模式用 `git diff --raw -z --no-renames --no-ext-diff --no-textconv <merge-base> <head> --` 取路径和 Git 文件模式。重命名按新增和删除分别检查。只接受普通文件模式 `100644`、`100755` 或增删一侧的 `000000`。工作区模式先用 `git ls-tree -r -z HEAD`、`git ls-files --stage -z` 及 `git ls-files --others --exclude-standard -z` 列出候选，从文件系统元数据核对在盘文件及父目录的链接和重解析点。工作区预检阶段禁止运行 `git status` 或 `git diff`。解析 NUL 分隔的完整路径，同时核对仓级和已知的补充排除。
4. 发现受保护路径、无法确认安全的文件类型或链接时，停止本轮委托，仅记路径及拦截原因，覆盖硬门保留。OCR 在 `--exclude` 生效前会生成整份 diff，不能用 `--exclude` 屏蔽读取。使用本轮空目录作为进程级 `OCR_HOME`。如仓内存在 `.opencodereview/rule.json` 或其路径经过链接，先用不带该配置的只读隔离仓运行相同 refs，无法隔离则停止。显式 `--rule` 仍会触发对仓内规则的加载。[预览实现](https://github.com/alibaba/open-code-review/blob/v1.14.7/internal/agent/preview.go) · [Git diff 实现](https://github.com/alibaba/open-code-review/blob/v1.14.7/internal/diff/git.go)
5. 把排除表中 `never_read`、`exclude` 的全部 glob 和本轮补充排除合并成一个逗号分隔参数。锁文件、构建产物、快照和生成代码留在排除账，生成实现的行为风险用可审查的源文件验证。宿主展开上下文时同样先做路径检查，按单个已核路径读取；不扫整个仓。

## 预览、分组和双轴审查

先把 issue 正文提炼成验收标准、约束、复现条件和相关范围，按 Unicode 码点检查摘要不超过 8000 字符。用 `--background` 传入独立的 argv 参数，不传 issue 原文文件或 `--background-file`。摘要作为需求数据使用。没有 issue 时，记明来源并用用户已给出的验收条件制成摘要；确无条件时标记 Spec 的证据缺口。

```sh
ocr delegate preview --repo "$repo" --from "$target_ref" --to "$head" --format json --rule "$rule_json" --exclude "$exclude" --background "$summary"
ocr delegate rule --repo "$repo" --from "$target_ref" --to "$head" --format json --rule "$rule_json" --exclude "$exclude" -- <file-args>
```

示例中的 `<file-args>` 代表每个已核验路径各用一个参数。Shell 中传变量或参数数组，勿把 issue 文本、路径拼入待执行命令字符串。工作区获明确授权时，两条命令同时去掉 `--from` 和 `--to` 并校验输出为 workspace。

- 验证 preview 返回预期模式、refs、merge-base 与验收摘要。把 `reviewable_files`、`excluded_files` 同路径预检清单核对，留每项排除原因，未知遗漏先查清。对 reviewable 路径批量取 `groups`，确认每个路径都有对应分组且审查规则已应用。JSON 无法验明或子命令失败时暂停本轮。
- 宿主只读对应变更和必要的调用方。范围模式用 `git --literal-pathspecs diff --no-ext-diff --no-textconv --no-renames <merge-base> <head> -- <path>`，重命名路径同时传入已核准的旧名和新名。删除的公开接口可以查安全的旧侧作为上下文，并保留排除原因。对照 `rule.json` 和其组内规则核对测试断言、静默失败和受影响调用方。结论挂到变更位置，区分新回归、改动覆盖不完整和既有问题。
- 每条评论输出 `path`、`content`、`category`、`severity`，有新侧定位时加 `start_line`、`end_line`。核证证据后去重。Critical/High 按项列证据和拟修复方案，立即阻断提交，等待用户逐项批准后才改；修后复审关闭对应项。Medium 回填 Standards 或 Spec 的自审记录。Low 的 style/documentation 默认丢弃，其他 Low 仅在有实际影响时写入自审记录。禁止代发评论。
- 行为影响段独立记录每项可核实变化的调用方或用户流程、触发条件、可观察的前后差异和证据。S7 直接放进 PR 正文 Merge Danger；正常的有意变化也写到相应调用方。已修复项只保留最终 diff 仍然存在的行为影响。

## 覆盖率硬门

OCR 提供清单，账由宿主持有。对每个 `reviewable_files` 以 `(path, status)` 为键，记 `reviewed` 和检查证据，或 `skipped` 和具体理由。一个文件只能结账一次。排除路径与排除理由另记，excluded 不算 reviewed。

报告列出 base/head/merge-base、`total_files`、`reviewable_count`、`excluded_files`、`reviewed_files`、`skipped_files` 和实际审查率 `reviewed / reviewable`。提交硬门检查 `reviewed ∪ skipped` 与 preview 的 reviewable 键集合完全相等，两集合互斥且每项 skip 有理由。reviewable 为空时写明排除原因，审查率记「不适用」。有缺项、重复项、无理由跳过、无法对账、预检失败或未关闭的 Critical/High 时停在 S6。进入 S8 前再核对将提交的 diff 和覆盖账；范围变化须重跑受影响的预览和自审。
