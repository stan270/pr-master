# S0 搜集、S1 推荐、S2 验真

## 找候选

优先使用用户给出的仓、技术栈和难度。用户未指定时，查近期新增的文档、测试和边界明确的小修，标签可从 `good first issue`、`help wanted` 和 `documentation` 起步。可结合已在台账里合并过 PR 的仓、GitHub Trending 和按关键词搜索。标签、star 规模及维护活跃度用于排序，实际可做性看问题和仓规。默认交付最多三条，按实查结果报数。

实测经验：热门仓库的标签队列和新报告的问题，常在一天内被报告者本人的配套 PR 占走，标签只能作线索，不能据此判断可做性。可做性更高的来源是维护者自写的、设计已经定稿的问题——规格完整、只缺实现——以及维护活跃的中小仓库。仓库规模只用于排序，不代表可做性；同一仓库先前有过已合并贡献时，维护者处理通常更快，可优先回访。

使用 GitHub CLI 时，可用 `gh search issues --state open --no-assignee --label "good first issue" --limit 20` 找线索。给了仓就加 `--repo OWNER/REPO`。标签为独立查询的筛选条件，按实际项目标签调整。可用具备等价证据的 GitHub API、连接器或页面。搜索索引只能给线索，搜索不到不能证明没有相关 PR。

对拟入选的候选读取 issue 状态、指派人、评论、关联开发记录及同范围开放 PR。必要时翻页。维护者明确已处理、已有有效接手、已有在途同范围贡献或命中用户排除项时，记录依据并跳过。作者身份、维护活跃度和久远的意向可协助判断，有实证再作淘汰。关键接口读取失败或限流后仍无法看到完整证据时，记录待核实和失败原因。可先核实其他候选。

## 推荐与去重

每条推荐写仓、issue 链接、简述、估计耗时、核实时间和依据。展示推荐时现查 `stargazerCount`、`forkCount`、`updatedAt`，例如 `gh repo view OWNER/REPO --json stargazerCount,forkCount,updatedAt,pushedAt`。判断代码近期有无推送时另看 `pushedAt`。未取到必需数据时据实说缺项。缓存默认 12 小时，用于标记待复核，开工前的实时核查仍按 S2 执行。

核对本地 `repo + issue`、用户排除清单及历史终态。正在做或已做的单提示恢复或已有结果。只有用户明确放弃才按长期排除处理。过期候选可在仍有价值时重验，用户明确点名要求重新评估时保留入口。

## 开工验真

选定后重新查 issue 当前状态、指派与全部相关评论，通过 Development 或时间线查关联分支、引用和 PR，再按编号和同义关键词搜目标仓开放 PR，并按编号搜开放 PR 的标题与正文提及，核对是否同范围——报告者的配套 PR 常不出现在 Development 关联里，只看关联栏会漏检。代码类 issue 按实际目标分支核对相关代码与维护者处理信号。将自己的认领和无关 PR 从撞单判据里区分开。输出一条结论和来源链接，结果为可推进、已被处理或待核实。

通读评论还包括两项安全与权限核查：个别仓库会放置明确标注「仅限真人、禁止自动化工具评论或提交」的诱饵 issue，用来识别自动化行为，命中即不互动；另需实测仓库是否限制 PR 创建权限（如仅协作者可开 PR）：该设置没有公开 API，只能用实际写入账号的登录态打开仓库的 PR 列表页或比较页，按页面上的禁用按钮与限制提示确认。未实测视为验真未完成，不得认领或动手；确认受限时先停下，由用户决定放弃还是接受备好分支、发评论请维护者代为开启的降级方式，且须在动手前决定。

CLI 读取入口可用 `gh issue view ISSUE --repo OWNER/REPO --json number,url,state,assignees,comments`，必要时另以 `gh api --paginate 'repos/OWNER/REPO/issues/ISSUE/timeline'` 查完整时间线，或读取页面 Development。用 `gh search prs` 查关键词，再进入实际 PR 核对范围。查询不全时保留待核实状态，相关写入等证据补全。认领、首次 push 与开 PR 前按[执行与收尾](workflow.md)再查。

开工验真还包括 AI 政策核查：候选先过本地 AI 政策登记（见[AI 政策核查与登记](ai-policy.md)），登记为禁止档的直接跳过、不进入验真。未登记的仓在验真时一并查清并定档：查 CONTRIBUTING、专门的 AI 政策文件、PR 模板与 AGENTS 等仓内指引，并顺着其中的链接查项目发布在仓外的贡献规则页。定档结果（禁止／披露／条件欢迎／无政策）写入验真结论；未定档视为验真未完成，不得认领或动手。新查的仓当场回填登记，之后同仓复用，政策文件改版时重查。

[GitHub CLI issue 查询](https://cli.github.com/manual/gh_issue_view) · [GitHub CLI PR 搜索](https://cli.github.com/manual/gh_search_prs) · [GitHub issue 时间线](https://docs.github.com/en/rest/issues/timeline)
