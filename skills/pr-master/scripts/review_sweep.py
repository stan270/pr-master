import sys
LOGIN = sys.argv[1] if len(sys.argv) > 1 else None
if not LOGIN:
    sys.exit("usage: review_sweep.py <github-login> [ledger.json path]")
import json, time, urllib.request, urllib.error

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent":"pr-review-sweep","Accept":"application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r), None
    except urllib.error.HTTPError as e:
        try: msg = json.load(e.read()).get("message","")
        except Exception: msg = str(e)
        return None, f"HTTP {e.code}: {msg}"
    except Exception as e:
        return None, str(e)

lst, err = get("https://api.github.com/search/issues?q=type:pr+author:" + LOGIN + "+state:open&per_page=100")
if err: print("SEARCH FAILED:", err); raise SystemExit
prs = []
for i in lst["items"]:
    repo = i["repository_url"].split("repos/")[1]
    prs.append((repo, i["number"]))
print(f"OPEN_PRS {len(prs)}")
limited = False
for repo, n in prs:
    if limited:
        print(f"{repo}#{n} | NOT_CHECKED rate-limit"); continue
    pr, e1 = get(f"https://api.github.com/repos/{repo}/pulls/{n}")
    if e1:
        print(f"{repo}#{n} | ERROR {e1}")
        if "rate limit" in e1: limited = True
        continue
    sha = pr["head"]["sha"]
    revs, e2 = get(f"https://api.github.com/repos/{repo}/pulls/{n}/reviews?per_page=100")
    checks, e3 = get(f"https://api.github.com/repos/{repo}/commits/{sha}/check-runs?per_page=100")
    latest = {}
    if revs:
        for r in revs:
            if r["state"] != "PENDING":
                latest[r["user"]["login"]] = (r["state"], r["submitted_at"][:10])
    rev_str = "; ".join(f"{u}:{s}@{d}" for u,(s,d) in latest.items()) or "no-reviews"
    if checks is not None:
        runs = checks.get("check_runs", [])
        done = [r for r in runs if r["status"] == "completed"]
        bad = [r["name"] for r in done if r["conclusion"] in ("failure","timed_out","action_required")]
        pend = len(runs) - len(done)
        ci = f"checks {len(done)}/{len(runs)} done, fail={bad if bad else 0}, pending={pend}"
        if any(r["conclusion"] == "action_required" for r in done): ci += " ACTION_REQUIRED"
    else:
        ci = f"checks unknown ({e3})"
    print(f"{repo}#{n} | upd {pr['updated_at'][:10]} | mergeable={pr.get('mergeable_state')} | comments={pr.get('comments')} review_comments={pr.get('review_comments')} | {rev_str} | {ci}")
    time.sleep(0.3)

# --- ledger reconciliation: flag open PRs with no ledger item ---
import os
LEDGER = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/.pr-master/github.com/" + LOGIN + "/ledger.json")
ledger_keys = set()
try:
    led = json.load(open(LEDGER))
    for it in led.get("items", []):
        _pr = it.get("pr") or {}
        if _pr.get("number") and it.get("repo"):
            ledger_keys.add((it["repo"], _pr["number"]))
except Exception as e:
    print("LEDGER READ FAILED:", e)
missing = [f"{r}#{n}" for r, n in prs if (r, n) not in ledger_keys]
print("\nMISSING_LEDGER:", ", ".join(missing) if missing else "none")
