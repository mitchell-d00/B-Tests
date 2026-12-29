"""Build the static B-Tests API entry points from the canonical tracked inventory."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path, PurePosixPath
from urllib.parse import quote

from tools.build_test_index import ROOT, catalog

BASE = "https://raw.githubusercontent.com/mitchell-d00/B-Tests/main/"
OUTPUTS = (".well-known/b-tests.json", "api/v1/index.json",
           "api/v1/collections.json", "api/v1/artifacts.jsonl")


def location(path):
    return BASE + quote(path, safe="/")


def render(root, index):
    workflows = json.loads((root / "research/api-workflows.json").read_text())["workflows"]
    files = {row["path"]: row for row in index["files"]}
    for workflow in workflows:
        for field in ("guide", "contract", "evidence", "original_bug", "input"):
            if field in workflow:
                name = workflow[field]
                path = PurePosixPath(name)
                if path.is_absolute() or ".." in path.parts or name not in files:
                    raise ValueError("workflow references an unindexed file: " + name)
                workflow[field + "_url"] = location(name)
    artifacts = []
    for name, row in sorted(files.items()):
        data = (root / name).read_bytes()
        item = {"path": name, "collection": row["collection"], "kind": row["role"],
                "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "url": location(name)}
        if "title" in row:
            item["title"] = row["title"]
        artifacts.append(item)
    serialized = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in artifacts)
    manifest = {
        "schema": "b-tests-api-index-v1", "author": "Mitchell D. McPhetridge",
        "interface": "Static read-only JSON/JSONL in the public GitHub repository; no API server is required.",
        "entrypoint": location("api/v1/index.json"),
        "coverage": index["scope"], "counts": index["counts"],
        "artifacts": {"url": location("api/v1/artifacts.jsonl"), "format": "jsonl",
                      "sha256": hashlib.sha256(serialized.encode()).hexdigest(), "records": len(artifacts)},
        "collections": location("api/v1/collections.json"),
        "full_metadata": location("research/test-inventory.jsonl"),
        "test_index": location("research/test-index.json"),
        "findings": location("evaluation/findings-index.json"),
        "papers": location("docs/papers/README.md"),
        "scope_and_attribution": location("docs/COMPARISON_SCOPE.md"),
        "pinning": {"resolve_main": "https://api.github.com/repos/mitchell-d00/B-Tests/commits/main",
                    "procedure": "Resolve a revision, then use that same commit instead of main in all raw URLs. Verify artifact hashes. The catalog digest identifies indexed bytes, not every possible remote resource."},
        "application": ["Find a collection, artifact or workflow; read its guide and declared contract.",
                        "Check the source revision, recorded execution status, prerequisites and original failures.",
                        "Use the declared command or Python interface within the task's actual authorization.",
                        "Preserve first outputs and report scope, failures and unrun work separately."],
        "workflows": workflows,
        "limits": ["Indexing is discovery, not execution, authority or validation.",
                   "Commands are documented recipes with explicit placeholders; the API never executes them.",
                   "Git-indexed repository files are covered; archive members are discoverable one layer deep through full_metadata, not certified extracted inputs.",
                   "Private files, inaccessible implementations and external destinations are outside this inventory."]}
    discovery = {"schema": "b-tests-discovery-v1", "name": "B-Tests", "api": manifest["entrypoint"],
                 "guide": location("docs/API_INDEX.md"), "read_only": True}
    by_collection = defaultdict(list)
    for row in artifacts:
        by_collection[row["collection"]].append(row)
    pages = {}
    collections = {"schema": "b-tests-collections-v1", "collections": []}
    for row in index["collections"]:
        members = by_collection[row["path"]]
        slug = hashlib.sha256(row["path"].encode()).hexdigest()[:16]
        names = ["api/v1/collections/{}-{:04d}.json".format(slug, n + 1)
                 for n in range((len(members) + 249) // 250)]
        for n, name in enumerate(names):
            pages[name] = {"schema": "b-tests-artifact-page-v1", "collection": row["path"],
                           "page": n + 1, "page_count": len(names),
                           "artifacts": members[n * 250:(n + 1) * 250],
                           "next": location(names[n + 1]) if n + 1 < len(names) else None}
        collections["collections"].append(dict(row,
            entry_point_urls=[location(name) for name in row["entry_points"]],
            artifact_pages=[location(name) for name in names]))
    encode = lambda obj: json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    return {OUTPUTS[0]: encode(discovery), OUTPUTS[1]: encode(manifest),
            OUTPUTS[2]: encode(collections), OUTPUTS[3]: serialized,
            **{name: encode(page) for name, page in pages.items()}}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    generated = render(ROOT, catalog(ROOT))
    stale = []
    existing_pages = set((ROOT / "api/v1/collections").glob("*.json"))
    obsolete = existing_pages - {ROOT / name for name in generated}
    if args.check:
        stale.extend(str(path.relative_to(ROOT)) for path in sorted(obsolete))
    else:
        for path in obsolete:
            path.unlink()
    for name, content in generated.items():
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if stale:
        parser.exit(1, "Stale API index: " + ", ".join(stale) + ". Regenerate tools.build_api_index.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
