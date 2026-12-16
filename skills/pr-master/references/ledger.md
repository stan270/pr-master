# 本地台账与续跑

## 初始化

从当前 Skill 目录找到 [scripts/ledger.py](../scripts/ledger.py)，在任意目录用其绝对路径调用。下例中的 `ledger.py` 指该脚本。已有任务优先沿用此前的绝对台账路径。默认路径为 `~/.pr-master/github.com/<login>/ledger.json`，登录名按小写归一。宿主沙盒未开放默认位置时，可用 `--path PATH` 指到经授权、跨会话可读写的持久目录。把实际路径写进交接信息。

```text
python ledger.py --login LOGIN init
python ledger.py --login LOGIN --path PATH show
```

按当前实际 GitHub 账号选账。无账号时可公开只读查资料。台账初始化失败时保留旧文件并说明阻塞原因。远端写入依赖可用的持久台账。同一本账只由一个会话执行远端写入；其他会话可以只读检查。脚本的修订号保护本地文件更新。离开会话时保留台账位置，后续无需迁移 Skill 文件。

## 保存任务

```text
python ledger.py --login LOGIN --path PATH put --revision N --input item.json
```

每次写前从 `show` 或上次成功返回结果取当前 `revision`。遇到修订冲突先重读当前数据，基于实际状态合并。输入为 UTF-8 JSON 文件，并包含完整任务信息。由脚本管理的 `receipts` 和 `pending_action` 在普通任务更新时由原记录延续。

```json
{
  "id": "issue-example-widgets-42",
  "repo": "example/widgets",
  "issue": 42,
  "pr": null,
  "stage": "S1",
  "status": "candidate",
  "verified_at": "2026-12-04T02:00:00Z",
  "work": null,
  "next": "等用户选题，然后进入 S2 核对"
}
```

`id` 是单条任务的稳定标识。已有关联 issue 时按 `repo + issue` 查重。对已发布记录以 `repo + PR number` 标识远端 PR。`issue` 可为 null。`pr` 已知时存 `number` 和 `url`。`work` 包含绝对工作目录、base/head、已验证版本、证据位置等正在使用的信息。存少量必要的链接和摘要，以免把环境细节、私有资料和凭据带入台账。

候选进 `candidate`，选定后进 `active`，暂缺候选核查证据用 `needs_recheck`。未认领也未动工的候选在改选后可回到候选池。已有 PR 且回读确认后进 `submitted`，合并或关闭进 `merged` 或 `closed`。只有用户明确放弃才标 `abandoned` 并长期去重。等待原因和恢复点放在 `next`，用 `stage` 标明下一道关卡。确认撞单时写明证据并移出候选池。记录中的状态要区分临时缺证据、已提交和永久排除。

自有发现未提交前用稳定本地 id，提交拿到 issue 编号后仍沿用原 id、只补 `issue` 字段，绝不换成编号 id 拆账。`issue_submitted` 和 `issue_closed` 必须带 issue 编号、不要求 PR；维护者自修用 `issue_closed`＋`outcome: maintainer_fixed` 结案。`submitted / merged / closed` 仍是 PR 状态，必须带 PR。信任优先字段（新条目必填，旧条目下次触碰时补）：`layer`（relationship / new_project / large_repo_opportunity）、`channel`（A/B/C/D）、`channel_evidence`（证据链接与查证日期）、`prior_interaction`（本人既往合并或实质回应；没有写 none）、`investment_gate`（issue_only / awaiting_response / pr_approved / do_not_submit）、`outcome`（substantive_response / confirmed / maintainer_fixed / invited_fix / merged / closed / silent，未终态可省略）。更新既有条目时若新 JSON 省略这些字段，脚本自动保留旧值。不要把机器人评论记成维护者回应。

用户要求排除某个仓或 issue 时，用 `exclude --revision N --input exclusion.json`。输入包含 `repo`、`reason`，以及可省略的 `issue` 编号。省略或设为 `null` 表示整个仓。例如 `{"repo":"example/widgets","issue":42,"reason":"用户选择跳过此单"}`。本次重新评估前先核对用户意图。

## 写前登记，写后回读

```text
python ledger.py --login LOGIN --path PATH prepare TASK_ID --revision N --input action.json
python ledger.py --login LOGIN --path PATH resolve TASK_ID --revision N --action-id ACTION_ID --input receipt.json
```

等待用户批准后，再在发请求前调用 `prepare`。每项操作使用单独的动作 ID，目标对象写到能在 GitHub 对账的粒度。`approval_ref` 指向可以回读的批准消息或其他可核验授权记录。可以保存获批内容的摘要或指纹。以下示例是开 PR，认领、fork、push、回复或 resolve 均使用各自的 `kind` 和 `target`。

```json
{
  "id": "action-open-docs-42-01",
  "kind": "open_pr",
  "actor": "example-user",
  "target": {
    "repo": "example/widgets",
    "base": "main",
    "head": "example-user:docs/fix-example",
    "head_sha": "0123456789abcdef0123456789abcdef01234567"
  },
  "approval_ref": "conversation-approval-reference",
  "approved_at": "2026-12-04T02:05:00Z",
  "expected_result": "在指定仓和 base/head 建立用户批准的 PR"
}
```

只有 `prepare` 写入成功才发出对应请求。回读确认远端结果后，用 `resolve` 登记证据，再以 `put` 更新任务阶段。例如 `{"outcome":"observed","evidence":"https://github.com/example/widgets/pull/43","result":{"number":43,"url":"https://github.com/example/widgets/pull/43"}}`。如果在两步之间中断，先回读已确认的 `receipts` 并据此补齐 `put`，避免把尚未更新的阶段误判成尚未执行。`open_issue` 的 observed 回执另须带 `result.issue` 正整数，脚本据此防拆账。

| 待确认动作 | 先读取 |
| --- | --- |
| 认领或回复 | 对应 issue 或 thread 的评论，核对作者、获批正文、留言起止时间和已知评论 ID。 |
| fork 或 push | fork 所有者与上游仓关系，或正确远端分支实际 SHA。 |
| 开 PR | 目标仓所有状态中是否已有匹配的作者、来源仓和 head、base。核对 PR 实际内容与版本。 |
| 关闭线程或 issue | 具体对象状态，必要时确认对应时间线。 |

超时、断网、进程崩溃和模糊结果一律进入只读对账。已经发生的写入用 `observed` 结账，不再发送。确有证据证明本次动作未发生时，可用 `absent` 记录查询证据，重新查时效和批准后才能再次登记动作。遇到索引延迟、读取不全、多个可能结果或未确认原执行会话是否已结束时，保留待确认并提示恢复条件。读回索引结果仅缺一条记录时，优先核对对象实际状态。

## 标准生命周期模板

一条任务从候选到提交的四步写入，照抄改值即可（`LOGIN` 为台账账号，`N` 为最近一次成功读取的 revision）：

```text
# 1) 建条目（候选过验真、进入实现）
{"id":"OWNER/REPO#123","repo":"OWNER/REPO","issue":123,"stage":"S4","status":"active","branch":"fix/xxx","summary":"一句话任务与验真结论","next":"实现与本地验证"}

# 2) 远端写入前 prepare 登记动作（字段见上文示例：id/kind/actor/target/approval_ref/approved_at/expected_result）

# 3) 写入后回读核实，resolve 结账：outcome 只许 observed / absent，附回读证据

# 4) 结为 submitted（必须带 pr 对象，缺了校验不过）
{"id":"OWNER/REPO#123","repo":"OWNER/REPO","issue":123,"stage":"S9","status":"submitted","branch":"fix/xxx","head_sha":"<sha>","pr":{"number":456,"url":"https://github.com/OWNER/REPO/pull/456"},"summary":"提交与验收摘要","next":"巡检跟进 CI 与评审"}
# 4b) issue-only 结账（沿用稳定本地 id，只补 issue 编号，不要求 PR）
{"id":"local-example-widgets-bug-1","repo":"example/widgets","issue":42,"stage":"S9","status":"issue_submitted","layer":"new_project","channel":"C","channel_evidence":"证据链接与查证日期","prior_interaction":"none","investment_gate":"awaiting_response","summary":"一句话问题与验真结论","next":"等维护者对本条实质回应"}
```

每次写前先读取当前 revision，写后确认无错误再继续；revision 冲突就重读合并，不手工改台账文件、不绕过锁定。

## 台账损坏或只剩链接

```text
python ledger.py --login LOGIN --path PATH recover
```

从最近正常快照恢复前先确认账号与路径。原台账无法解析时保留原件。恢复成功后重新查目标 GitHub 对象，原快照之后已经发生的动作仍要对账。没有有效快照时，可用目标 PR 或 issue 链接重新建立最小记录，并标记丢失的本地证据和授权为未核实。若只剩本地未推送补丁，先查原工作区和分支，避免丢失用户的工作。
