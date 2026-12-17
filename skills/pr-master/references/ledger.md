# Local ledger and resume

## Initialization

Locate [scripts/ledger.py](../scripts/ledger.py) in the current skill directory and invoke it by absolute path from any directory. The examples use `ledger.py` for that script. Prefer the previous absolute ledger path for existing tasks. The default is `~/.pr-master/github.com/<login>/ledger.json`, with the login normalized to lowercase. If the host sandbox restricts that location, use `--path PATH` for an authorized persistent directory readable and writable across sessions. Include the actual path in handoffs.

```text
python ledger.py --login LOGIN init
python ledger.py --login LOGIN --path PATH show
```

Choose the ledger for the actual current GitHub account. Without an account, you can use read-only public research. If initialization fails, preserve the old file and explain the blocker. Remote writes depend on a usable persistent ledger. Only one session performs remote writes per ledger. Others may conduct read-only checks. Script revisions protect local file updates. Retain the ledger location on leaving a session. No subsequent skill file migration is needed.

## Saving tasks

```text
python ledger.py --login LOGIN --path PATH put --revision N --input item.json
```

Before each write, obtain the current `revision` from `show` or the last successful result. On revision conflict, reread current data first and merge according to actual state. Input is a UTF-8 JSON file with complete task information. Ordinary task updates carry over script-managed `receipts` and `pending_action` from the original record.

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
  "next": "Wait for the user to select a task, then enter S2 for verification"
}
```

`id` is a stable identifier for one task. For linked issues, deduplicate by `repo + issue`. Identify remote PRs in published records by `repo + PR number`. `issue` may be null. When known, store `number` and `url` in `pr`. Include current details such as absolute working directory, base/head, verified version, and evidence location in `work`. Store only a few necessary links and summaries to keep environment details, private data, and credentials out of the ledger.

Use `candidate` for candidates, `active` after selection, and `needs_recheck` for temporarily missing verification evidence. Unclaimed, unstarted candidates can return to the pool after a selection change. Use `submitted` once a PR exists and readback confirms it, then `merged` or `closed` on merge or closure. Mark `abandoned` and deduplicate long term only on explicit user abandonment. Put the waiting reason and recovery point in `next` and identify the next gate with `stage`. On confirmed overlap, record evidence and remove from the pool. Distinguish temporary evidence gaps, submission, and permanent exclusion in record states.

For your own discoveries use a stable local id before submission. After receiving an issue number, keep that id and fill only `issue`. Never split the ledger by switching to a numbered id. `issue_submitted` and `issue_closed` require an issue number but no PR. Close maintainer fixes with `issue_closed` plus `outcome: maintainer_fixed`. `submitted / merged / closed` remain PR states and require a PR. Trust-first fields are required for new entries and backfilled on next touch for old entries. Use `layer` (relationship / new_project / large_repo_opportunity), `channel` (A/B/C/D), `channel_evidence` (evidence links and check date), `prior_interaction` (your prior merges or substantive responses, otherwise none), `investment_gate` (issue_only / awaiting_response / pr_approved / do_not_submit), and `outcome` (substantive_response / confirmed / maintainer_fixed / invited_fix / merged / closed / silent, optional before terminal state). When updating existing entries, the script automatically retains old values for these fields if omitted from new JSON. Never record bot comments as maintainer responses.

When the user requests exclusion of a repository or issue, use `exclude --revision N --input exclusion.json`. Include `repo`, `reason`, and optionally an `issue` number. Omission or `null` means the entire repository. Example `{"repo":"example/widgets","issue":42,"reason":"User chose to skip this task"}`. Check user intent before reassessing this time.

## Register before writing and read back afterward

```text
python ledger.py --login LOGIN --path PATH prepare TASK_ID --revision N --input action.json
python ledger.py --login LOGIN --path PATH resolve TASK_ID --revision N --action-id ACTION_ID --input receipt.json
```

Wait for user approval, then call `prepare` before sending the request. Use a separate action ID per operation and specify the target precisely enough for GitHub reconciliation. Point `approval_ref` to a retrievable approval message or other verifiable authorization record. You may store a summary or fingerprint of approved content. The example opens a PR. Claims, forks, pushes, replies, and resolve actions each use their own `kind` and `target`.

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
  "expected_result": "Create the user-approved PR in the specified repository with the specified base/head"
}
```

Send the corresponding request only after `prepare` writes successfully. After confirming the remote result by readback, record evidence with `resolve`, then update the task stage with `put`. Example `{"outcome":"observed","evidence":"https://github.com/example/widgets/pull/43","result":{"number":43,"url":"https://github.com/example/widgets/pull/43"}}`. If interrupted between steps, first read confirmed `receipts` and use them to complete `put`, avoiding mistaking a stale stage for an unperformed action. An observed `open_issue` receipt also requires a positive integer `result.issue`, which the script uses to prevent split records.

| Pending action | Read first |
| --- | --- |
| Claim or reply | Comments on the issue or thread. Check author, approved body, comment time window, and known comment IDs. |
| Fork or push | Fork owner's relationship to upstream or actual SHA of the correct remote branch. |
| Open PR | Search all target repository states for matching author, source repository and head, and base. Verify actual PR content and version. |
| Close thread or issue | Specific object state and corresponding timeline when necessary. |

Always enter read-only reconciliation for timeouts, disconnections, process crashes, and ambiguous results. Settle completed writes as `observed` without resending. With positive evidence the action did not occur, record query evidence as `absent` and register another action only after rechecking freshness and approval. For index delays, incomplete reads, multiple possible results, or uncertainty whether the original execution session ended, retain pending status and state recovery conditions. If only one record is missing from index readback, check actual object state first.

## Standard lifecycle template

Copy these four write steps from candidate to submission and substitute values (`LOGIN` is the ledger account and `N` the revision from the latest successful read).

```text
# 1) Create entry (candidate passed verification and enters implementation)
{"id":"OWNER/REPO#123","repo":"OWNER/REPO","issue":123,"stage":"S4","status":"active","branch":"fix/xxx","summary":"One sentence on the task and verification verdict","next":"Implement and verify locally"}

# 2) Register action with prepare before remote write (see example above for id/kind/actor/target/approval_ref/approved_at/expected_result)

# 3) Read back and verify after writing, settle with resolve. Allow only observed / absent for outcome and attach readback evidence

# 4) Settle as submitted (pr object required for validation)
{"id":"OWNER/REPO#123","repo":"OWNER/REPO","issue":123,"stage":"S9","status":"submitted","branch":"fix/xxx","head_sha":"<sha>","pr":{"number":456,"url":"https://github.com/OWNER/REPO/pull/456"},"summary":"Submission and acceptance summary","next":"Monitor and follow up on CI and reviews"}
# 4b) Settle issue-only work (keep the stable local id, add only the issue number, no PR required)
{"id":"local-example-widgets-bug-1","repo":"example/widgets","issue":42,"stage":"S9","status":"issue_submitted","layer":"new_project","channel":"C","channel_evidence":"Evidence link and check date","prior_interaction":"none","investment_gate":"awaiting_response","summary":"One sentence on the problem and verification verdict","next":"Wait for a substantive maintainer response to this item"}
```

Read the current revision before each write and confirm no errors afterward before continuing. On revision conflict, reread and merge. Never edit the ledger manually or bypass locking.

## Damaged ledger or only a link remaining

```text
python ledger.py --login LOGIN --path PATH recover
```

Confirm account and path before recovering from the latest good snapshot. Preserve the original if the ledger cannot be parsed. After successful recovery, recheck target GitHub objects and reconcile actions since the snapshot. Without a valid snapshot, rebuild a minimal record from the target PR or issue link and mark lost local evidence and authorizations unverified. If only a local unpushed patch remains, check the original working directory and branch first to avoid losing user work.
