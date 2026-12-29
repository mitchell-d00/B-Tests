"""Search the static B-Tests artifact/API index; never execute indexed commands."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def search(root, query, limit=10, collection=None):
    if limit < 1 or limit > 100:
        raise ValueError("limit must be between 1 and 100")
    words = query.casefold().split()
    if not words:
        raise ValueError("provide a nonempty search query")
    rows = []
    manifest = json.loads((root / "api/v1/index.json").read_text())
    for workflow in manifest["workflows"]:
        text = json.dumps(workflow, ensure_ascii=False).casefold()
        if all(word in text for word in words) and collection is None:
            rows.append({"type": "application_workflow", "record": workflow})
    with (root / "api/v1/artifacts.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            text = " ".join(str(row.get(k, "")) for k in ("path", "title", "collection")).casefold()
            if all(word in text for word in words) and (collection is None or row["collection"] == collection):
                rows.append({"type": "artifact", "record": row})
    return {"query": query, "total_matches": len(rows), "results": rows[:limit],
            "executed_commands": 0, "scope": "Local indexed metadata only; read source status and contract."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    find = sub.add_parser("search"); find.add_argument("query")
    find.add_argument("--limit", type=int, default=10); find.add_argument("--collection")
    show = sub.add_parser("workflow"); show.add_argument("id")
    args = parser.parse_args()
    try:
        if args.command == "search":
            result = search(ROOT, args.query, args.limit, args.collection)
        else:
            manifest = json.loads((ROOT / "api/v1/index.json").read_text())
            rows = [r for r in manifest["workflows"] if r["id"] == args.id]
            if len(rows) != 1:
                raise ValueError("unknown workflow ID")
            result = rows[0]
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (OSError, ValueError) as error:
        parser.exit(2, "error: " + str(error) + "\n")


if __name__ == "__main__":
    main()
