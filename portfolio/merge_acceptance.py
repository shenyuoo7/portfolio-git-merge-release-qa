import argparse
import json
from pathlib import Path


def expected(pr, reviews, approvals_required):
    latest = {r["user"]["id"]: r["state"] for r in sorted(reviews,key=lambda k:k["id"])
              if r.get("user") and not r.get("dismissed") and r["state"] in
              {"APPROVED","REQUEST_CHANGES","REQUESTED_CHANGES"}}
    latest.pop((pr.get("user") or {}).get("id"), None)
    approvals = sum(state == "APPROVED" for state in latest.values())
    if not pr.get("mergeable"):
        return "conflict"
    if approvals < approvals_required or any(s != "APPROVED" for s in latest.values()):
        return "review_required"
    return "merge_allowed"


def report(case):
    disposition = expected(case["pull_request"],case["reviews"],case["approvals_required"])
    pr = case["observed"]
    sha_ok = not pr.get("merged") or (bool(pr.get("merge_commit_sha")) and
                                      pr["merge_commit_sha"] == case.get("target_sha"))
    return {"expected":disposition,"merged":bool(pr.get("merged")),
            "target_sha_ok":sha_ok,"passed":bool(sha_ok and
            ((disposition == "merge_allowed") == bool(pr.get("merged"))))}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("case",type=Path,nargs="?")
    args = p.parse_args()
    if args.case:
        result = report(json.loads(args.case.read_text(encoding="utf8")))
        print(json.dumps(result,indent=2))
        return not result["passed"]
    pr = {"mergeable":True,"user":{"id":2}}
    review = {"id":1,"user":{"id":3},"state":"APPROVED"}
    approved = {"pull_request":pr,"reviews":[review],"approvals_required":1,
                "observed":{"merged":True,"merge_commit_sha":"sha1"},"target_sha":"sha1"}
    rejected = dict(approved,reviews=[],observed={"merged":False})
    conflict = dict(approved,pull_request=dict(pr,mergeable=False),observed={"merged":False})
    incorrect = dict(approved,target_sha="other")
    rows = list(map(report,[approved,rejected,conflict,incorrect]))
    assert [r["passed"] for r in rows] == [True,True,True,False]
    print(json.dumps(rows,indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
