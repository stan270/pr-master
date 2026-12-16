#!/usr/bin/env python3
"""Local checkpoints for pr-master. This program never calls GitHub."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import tempfile


SCHEMA_VERSION = 1
ACTIVE = {"candidate", "active", "needs_recheck", "submitted", "issue_submitted", "blocked"}
TERMINAL = {"merged", "closed", "issue_closed", "abandoned"}
ISSUE_STATUSES = ("issue_submitted", "issue_closed")
TRUST_FIELDS = ("layer", "channel", "channel_evidence", "prior_interaction", "investment_gate", "outcome")
LOGIN = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,37}[a-z0-9])?")
REPO = re.compile(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+")
STAGE = re.compile(r"S(?:[0-9]|10)")


class LedgerError(Exception):
    pass


class InvalidLedger(LedgerError):
    pass


def require(condition, message):
    if not condition:
        raise InvalidLedger(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def number(value):
    return type(value) is int and value > 0


def repo_name(value):
    return isinstance(value, str) and bool(REPO.fullmatch(value)) and all(
        part not in {".", ".."} for part in value.split("/")
    )


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def action_fields(action, login):
    require(isinstance(action, dict), "expected an action object")
    for field in ("id", "kind", "actor", "approval_ref", "approved_at", "expected_result"):
        require(nonempty(action.get(field)), f"action requires {field}")
    require(action["actor"].lower() == login, "action actor does not match the ledger owner")
    require(isinstance(action.get("target"), dict) and action["target"], "action target must be an object")
    if "payload_sha256" in action:
        digest = action["payload_sha256"]
        require(isinstance(digest, str) and bool(re.fullmatch(r"[a-fA-F0-9]{64}", digest)),
                "payload_sha256 must be a SHA-256 hex digest")


def validate_receipt(receipt):
    require(isinstance(receipt, dict), "expected an action receipt object")
    require(receipt.get("outcome") in ("observed", "absent"), "resolve accepts observed or absent only")
    require(nonempty(receipt.get("evidence")), "resolve requires remote read-back evidence")
    require("result" not in receipt or isinstance(receipt["result"], dict), "result must be an object")


def validate_item(item, login):
    require(isinstance(item, dict), "expected a task object")
    require(nonempty(item.get("id")), "task requires an id")
    require(repo_name(item.get("repo")), "task repo must be owner/repository")
    require(isinstance(item.get("stage"), str) and bool(STAGE.fullmatch(item["stage"])),
            "task stage must be S0 through S10")
    status = item.get("status")
    require(isinstance(status, str) and status in ACTIVE | TERMINAL, "unknown task status")
    issue, pr = item.get("issue"), item.get("pr")
    require(issue is None or number(issue), "issue must be null or a positive issue number")
    require(status not in ISSUE_STATUSES or issue is not None,
            "issue_submitted and issue_closed tasks require an issue")
    if pr is not None:
        require(isinstance(pr, dict) and number(pr.get("number")) and nonempty(pr.get("url")),
                "pr requires number and url")
        url = f"https://github.com/{item['repo']}/pull/{pr['number']}"
        require(pr["url"].lower().rstrip("/") == url.lower(), "PR URL does not match the task repo and number")
    require(status not in {"submitted", "merged", "closed"} or pr is not None,
            "submitted, merged, and closed tasks require a PR")
    pending = item.get("pending_action")
    if pending is not None:
        action_fields(pending, login)
        require(nonempty(pending.get("recorded_at")), "pending action requires recorded_at")
    receipts = item.get("receipts", [])
    require(isinstance(receipts, list), "receipts must be a list")
    action_ids = {pending["id"]} if pending else set()
    for receipt in receipts:
        validate_receipt(receipt)
        action_fields(receipt.get("action"), login)
        require(nonempty(receipt.get("confirmed_at")), "receipt requires confirmed_at")
        action_id = receipt["action"]["id"]
        require(action_id not in action_ids, "duplicate action id in task")
        action_ids.add(action_id)


def exclusion_key(exclusion):
    require(isinstance(exclusion, dict) and repo_name(exclusion.get("repo")),
            "exclusion requires repo as owner/repository")
    issue = exclusion.get("issue")
    require(issue is None or number(issue), "exclusion issue must be null or a positive number")
    require(nonempty(exclusion.get("reason")), "exclusion requires a reason")
    return exclusion["repo"].lower(), issue


def validate_ledger(data, login):
    require(isinstance(data, dict), "ledger must be an object")
    require(type(data.get("schema_version")) is int, "ledger requires an integer schema_version")
    if data["schema_version"] != SCHEMA_VERSION:
        raise LedgerError("unsupported ledger schema version; preserve it and use a matching skill or migration")
    require(isinstance(data.get("owner"), dict), "ledger requires an owner object")
    if data.get("owner") != {"host": "github.com", "login": login}:
        raise LedgerError("ledger owner does not match the authenticated account")
    require(number(data.get("revision")), "ledger revision must be a positive integer")
    require(nonempty(data.get("updated_at")), "ledger requires updated_at")
    require(isinstance(data.get("items"), list), "ledger items must be a list")
    require(isinstance(data.get("exclusions"), list), "ledger exclusions must be a list")
    keys = [exclusion_key(entry) for entry in data["exclusions"]]
    require(len(keys) == len(set(keys)), "duplicate exclusion scope")
    task_ids, issues, prs = set(), set(), set()
    for item in data["items"]:
        validate_item(item, login)
        require(item["id"] not in task_ids, "duplicate task id")
        task_ids.add(item["id"])
        if item.get("issue") is not None and item["status"] in ACTIVE:
            key = item["repo"].lower(), item["issue"]
            require(key not in issues, "issue already has an active task; resume it instead")
            issues.add(key)
        if item.get("pr") is not None:
            key = item["repo"].lower(), item["pr"]["number"]
            require(key not in prs, "PR already belongs to a ledger task")
            prs.add(key)


def read_ledger(path, login):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise InvalidLedger(f"invalid JSON in {path.name}; use recover with a valid backup") from exc
    validate_ledger(data, login)
    return data


@contextmanager
def ledger_lock(path):
    # Keep the lock file so concurrent processes always lock the same file identity.
    with path.open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt

                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise LedgerError("ledger is locked; re-read it after the other transaction ends") from exc
        yield


def atomic_write(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name + ".", delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def commit(path, backup, data, login):
    validate_ledger(data, login)
    content = encode(data)
    # A complete intent must be recoverable from either copy before any caller acts on it.
    atomic_write(backup, content)
    atomic_write(path, content)
    if read_ledger(path, login) != data or read_ledger(backup, login) != data:
        raise LedgerError("ledger write could not be verified; reconcile before changing GitHub")


def recover(path, backup, login):
    saved = read_ledger(backup, login)
    try:
        current = read_ledger(path, login)
    except (FileNotFoundError, InvalidLedger):
        current = None
    if current and current["revision"] >= saved["revision"]:
        raise LedgerError("primary ledger is valid and at least as recent as its backup; kept it intact")
    if path.exists():
        raw = path.read_bytes()
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name + ".preserved.", delete=False) as original:
            original.write(raw)
            original.flush()
            os.fsync(original.fileno())
    atomic_write(path, encode(saved))
    restored = read_ledger(path, login)
    if restored != saved:
        raise LedgerError("restore could not be verified")
    return restored


def load_current(path, backup, login, create):
    try:
        data = read_ledger(path, login)
    except FileNotFoundError:
        if backup.exists():
            raise LedgerError("primary ledger is missing but a backup exists; run recover") from None
        if not create:
            raise LedgerError("ledger not found; initialize it with init") from None
        data = {
            "schema_version": SCHEMA_VERSION, "revision": 1, "owner": {"host": "github.com", "login": login},
            "updated_at": now(), "items": [], "exclusions": [],
        }
        commit(path, backup, data, login)
        return data
    try:
        saved = read_ledger(backup, login)
    except (FileNotFoundError, InvalidLedger):
        return data
    if saved["revision"] > data["revision"]:
        raise LedgerError("backup contains a newer checkpoint; run recover before changing GitHub")
    if saved["revision"] == data["revision"] and saved != data:
        raise LedgerError("primary and backup disagree at the same revision; preserve both for review")
    return data


def parse_input(source):
    if source == "-":
        return json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    return json.loads(Path(source).read_text(encoding="utf-8-sig"))


def check_issue_assignment(items, value, *, observed_issue=None):
    repo = value.get("repo")
    resolving = observed_issue is not None
    issue = observed_issue if resolving else value.get("issue")
    if not number(issue) or not repo_name(repo):
        return
    repo = repo.lower()
    check_pending = not resolving and value.get("status") in ISSUE_STATUSES
    already_assigned = False
    pending_ids = []
    for item in items:
        if item["repo"].lower() != repo:
            continue
        same_task = item["id"] == value.get("id")
        if same_task:
            already_assigned = item.get("issue") == issue
        elif resolving and item.get("issue") == issue:
            raise LedgerError(f"task already records {repo}#{issue}; reuse task id {item['id']!r}")
        for receipt in item.get("receipts", []):
            recorded = receipt.get("result", {}).get("issue")
            if number(recorded) and recorded == issue:
                if not same_task:
                    raise LedgerError(f"receipt already records {repo}#{issue}; reuse task id {item['id']!r}")
                if receipt["outcome"] == "observed":
                    already_assigned = True
        # A pending action with no confirmed number only blocks first claims.
        pending = item.get("pending_action")
        if check_pending and not same_task and pending and pending["kind"] == "open_issue":
            pending_ids.append(item["id"])
    if pending_ids and not already_assigned:
        raise LedgerError(f"pending open_issue in {repo} on {', '.join(pending_ids)}; "
                          "reconcile and reuse the original task id")


def put_item(items, value):
    require(isinstance(value, dict), "put expects a task object")
    previous = next((item for item in items if item["id"] == value.get("id")), None)
    if previous and previous.get("pending_action"):
        raise LedgerError("task has a pending action; reconcile it before changing its checkpoint")
    receipts = previous.get("receipts", []) if previous else []
    require(value.get("pending_action") is None and value.get("receipts", []) in ([], receipts),
            "put cannot change pending actions or receipts; use prepare or resolve")
    value.update(pending_action=None, receipts=receipts)
    check_issue_assignment(items, value)
    if previous is None:
        items.append(value)
    else:
        for field in TRUST_FIELDS:
            if field in previous:
                value.setdefault(field, previous[field])
        items[items.index(previous)] = value


def put_exclusion(exclusions, value):
    repo, issue = exclusion_key(value)
    record = {"repo": repo, "issue": issue, "reason": value["reason"], "recorded_at": now()}
    previous = next((entry for entry in exclusions if exclusion_key(entry) == (repo, issue)), None)
    if previous is None:
        exclusions.append(record)
    else:
        exclusions[exclusions.index(previous)] = record


def change_action(args, data, value, login):
    item = next((task for task in data["items"] if task["id"] == args.task_id), None)
    if item is None:
        raise LedgerError("no task has that id")
    pending = item.get("pending_action")
    if args.command == "prepare":
        action_fields(value, login)
        if pending:
            raise LedgerError("task already has a pending action; reconcile it before sending anything")
        if any(receipt["action"]["id"] == value["id"] for receipt in item.get("receipts", [])):
            raise LedgerError("action id was previously resolved; read the recorded receipt")
        item["pending_action"] = dict(value, actor=login, recorded_at=now())
        return
    if not pending or pending["id"] != args.action_id:
        raise LedgerError("pending action id does not match; re-read the ledger")
    validate_receipt(value)
    # Older receipts may lack the issue number, so enforce it only at resolve time.
    if pending["kind"] == "open_issue" and value["outcome"] == "observed":
        issue = value.get("result", {}).get("issue")
        require(number(issue), "observed open_issue requires result.issue to be a positive integer")
        check_issue_assignment(data["items"], item, observed_issue=issue)
    item.setdefault("receipts", []).append(dict(value, action=pending, confirmed_at=now()))
    item["pending_action"] = None


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--login", required=True, help="GitHub login verified through the current GitHub channel")
    cli.add_argument("--path", type=Path, help="persistent ledger.json path")
    commands = cli.add_subparsers(dest="command", required=True)
    for name in ("init", "show", "recover"):
        commands.add_parser(name)
    for name in ("put", "prepare", "resolve", "exclude"):
        command = commands.add_parser(name)
        if name in {"prepare", "resolve"}:
            command.add_argument("task_id")
        if name == "resolve":
            command.add_argument("--action-id", required=True)
        command.add_argument("--revision", type=int, required=True, help="revision from the last successful read")
        command.add_argument("--input", required=True, help="JSON file or - for UTF-8 stdin")
    return cli


def run(args):
    login = args.login.lower()
    if not LOGIN.fullmatch(login):
        raise LedgerError("invalid GitHub login")
    path = (args.path or Path.home() / ".pr-master" / "github.com" / login / "ledger.json").expanduser().resolve()
    backup = path.with_name(path.name + ".bak")
    if args.command == "init":
        path.parent.mkdir(parents=True, exist_ok=True)
    elif not path.parent.is_dir():
        raise LedgerError("ledger directory not found; initialize it with init")
    with ledger_lock(path.with_name(path.name + ".lock")):
        if args.command == "recover":
            return recover(path, backup, login)
        data = load_current(path, backup, login, args.command == "init")
        if args.command in {"init", "show"}:
            return data
        if args.revision != data["revision"]:
            raise LedgerError(f"stale revision (current {data['revision']}); re-read and re-evaluate")
        value = parse_input(args.input)
        if args.command == "put":
            put_item(data["items"], value)
        elif args.command == "exclude":
            put_exclusion(data["exclusions"], value)
        else:
            change_action(args, data, value, login)
        data.update(revision=data["revision"] + 1, updated_at=now())
        commit(path, backup, data, login)
        return data


def main():
    try:
        output = run(parser().parse_args())
        sys.stdout.buffer.write(encode(output))
    except (LedgerError, OSError, ValueError) as exc:
        print(f"ledger: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
