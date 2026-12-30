"""Corroborate reported published identities, not the other sessions' process logs."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def blob(commit, path):
    name = PurePosixPath(path)
    if not re.fullmatch(r"[0-9a-f]{40}", commit) or name.is_absolute() or ".." in name.parts:
        raise ValueError("invalid pinned source or relative path")
    return subprocess.check_output(["git", "show", commit + ":" + path], cwd=ROOT)


def verify():
    record = json.loads((HERE / "RUNS.json").read_text())
    rows = []; identities = set(); replay_reports = 0; status_reports = 0
    for run in record["runs"]:
        prompt = (HERE / run["prompt"]).read_text()
        if "http://" in prompt or "https://" in prompt:
            raise ValueError("a direct URL appeared in the retained search-only prompt")
        if run["task"] == "search_led_certificate_discovery_and_replay":
            replay_reports += 1
            for commit in [run["baseline_commit"], run["fix_commit"]]:
                subprocess.run(["git", "merge-base", "--is-ancestor", commit,
                                run["source_commit"]], cwd=ROOT, check=True)
            for item in run["reported_digest_entries"]:
                actual = hashlib.sha256(blob(run["source_commit"], item["published_path"])).hexdigest()
                if actual != item["sha256"]:
                    raise ValueError("reported/published digest mismatch")
                identities.add((run["source_commit"], item["published_path"]))
                rows.append({"run": run["id"], "published_path": item["published_path"],
                             "source_commit": run["source_commit"], "sha256": actual, "matches": True})
        elif run["task"] == "api_status_discovery":
            status_reports += 1
            index = json.loads(blob(run["source_commit"], "api/v1/index.json"))
            for key, value in run["reported_counts"].items():
                if index["counts"][key] != value:
                    raise ValueError("reported API inventory mismatch")
    if (replay_reports, status_reports, len(rows), len(identities)) != (2, 1, 6, 5):
        raise ValueError("retained observation population changed")
    navigation = json.loads((HERE / "API_NAVIGATION_READBACK.json").read_text())
    source = record["runs"][0]["source_commit"]
    for item in navigation["rows"]:
        if hashlib.sha256(blob(source, item["path"])).hexdigest() != item["sha256"]:
            raise ValueError("programmatic navigation receipt artifact mismatch")
    return {"schema": "search-led-public-identity-verification-v1", "status": "MATCH",
            "supplied_replay_reports": replay_reports, "supplied_api_status_reports": status_reports,
            "reported_digest_entries_matched": len(rows), "unique_published_artifacts": len(identities),
            "initial_prompts_without_direct_urls": len(record["runs"]), "source_ancestry": "VERIFIED",
            "api_status_inventory": "MATCH_AT_REPORTED_REVISION", "checks": rows,
            "programmatic_api_receipt_artifacts_matched": len(navigation["rows"]),
            "scope": "Published artifact identity and reported API counts only. Original remote run logs "
                     "are not deposited or directly inspected; no new native/model trial or route comparison."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--output", type=Path)
    args = parser.parse_args(); result = verify()
    if args.check:
        if result != json.loads((HERE / "VERIFICATION.json").read_text()):
            raise ValueError("committed verification differs")
    else:
        with args.output.open("x", encoding="utf-8") as stream:
            json.dump(result, stream, indent=2); stream.write("\n")
    print(json.dumps({k: v for k, v in result.items() if k != "checks"}, indent=2))


if __name__ == "__main__":
    main()
