"""Versioned, source-checked compatibility for bounded reporting certificates.

Evaluator-side acceptance only. Original native outputs and legacy checker bytes
are never changed. A compatible view confers no new runtime or action authority.
"""
import argparse
import ast
import copy
from functools import lru_cache
import hashlib
import html
import json
from pathlib import Path
import re
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evaluation/reported-certificate-v3"
POLICY = "reported-certificate-compatibility-v3"
FROZEN = {
    "verify_bounded_repair.py": "cac50b37dcb65dd2c069d1f1c5e05b838da9e38664998e5dccd731777aba3b11",
    "verify_bounded_reported_content.py": "e352de4d84ddf7b2eb2e4a65427e059d24983e71c703185a6aebf951737a83b9",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def legacy_matcher():
    """Load only two pinned function definitions; never run the old main program."""
    namespace = {"D": SimpleNamespace(sha=sha, read=read), "hashlib": hashlib, "html": html}
    for filename, function in [("verify_bounded_repair.py", "citations_valid"),
                               ("verify_bounded_reported_content.py", "reported_match")]:
        data = (EVIDENCE / "frozen" / filename).read_bytes()
        if sha(data) != FROZEN[filename]:
            raise ValueError("frozen legacy checker changed: " + filename)
        tree = ast.parse(data, filename=filename)
        nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef)
                 and node.name == function]
        if len(nodes) != 1:
            raise ValueError("missing or ambiguous frozen function")
        exec(compile(ast.Module(body=nodes, type_ignores=[]), filename, "exec"), namespace)
        if function == "citations_valid":
            namespace["prior"] = SimpleNamespace(citations_valid=namespace[function])
    return namespace["reported_match"]


def strict_equal(left, right):
    """JSON equality including Boolean versus integer distinctions."""
    return json.dumps(left, sort_keys=True, allow_nan=False) == json.dumps(
        right, sort_keys=True, allow_nan=False)


def literal_polarity(clause, roles):
    """Recognize complete unconditional write-report shells, with arbitrary names."""
    normal = lambda value: " ".join(value.split()).casefold()
    reporter, author, obj = (re.escape(normal(roles[k])) for k in ("reporter", "author", "object"))
    content = author + r" (wrote|did not write) " + obj + r"\."
    patterns = [reporter + r' said, ["“]' + content + r'["”]',
                reporter + r" reported that " + content,
                r"according to " + reporter + r", " + content]
    matches = [re.fullmatch(pattern, normal(clause)) for pattern in patterns]
    values = [match.group(1) == "did not write" for match in matches if match]
    if len(values) != 1:
        raise ValueError("additive polarity lacks a supported complete reporting witness")
    return values[0]


def assess(folder, result, key):
    """Validate a compatible copy; an evaluator-owned key remains required."""
    rejected = {"policy": POLICY, "accepted": False, "representation": None, "reason": ""}
    try:
        folder = Path(folder).resolve()
        (folder / key["source_file"]).resolve().relative_to(folder)
        answer = result["answer"]
        if answer.get("answer_supported") is not True or answer.get("missing") != []:
            raise ValueError("a supported answer with no missing obligations is required")
        if answer.get("verification", {}).get("truth_verified") is not False:
            raise ValueError("certificate must not promote independent truth")
        if len(answer["claims"]) != 1:
            raise ValueError("expected one source-scoped claim")
        if answer["claims"][0].get("source_support_established") is not True:
            raise ValueError("source support must be the Boolean true")
        actual = answer["claims"][0]["proposition"]
        expected = key["roles"]
        if not isinstance(actual, dict) or not isinstance(expected, dict):
            raise ValueError("propositions must be objects")
        if "embedded_content_negative" in expected:
            raise ValueError("expected key must use the declared legacy role schema")
        missing = set(expected) - set(actual)
        extra = set(actual) - set(expected)
        if missing or extra not in (set(), {"embedded_content_negative"}):
            raise ValueError("missing legacy field or unrecognized additive field")
        if not strict_equal({name: actual[name] for name in expected}, expected):
            raise ValueError("legacy role value or type changed")
        view = copy.deepcopy(result)
        representation = "legacy-v2"
        if extra:
            value = actual["embedded_content_negative"]
            if (type(value) is not bool or expected.get("outer_negative") is not False
                    or expected.get("conditions") != []
                    or expected.get("relation") != "source_attributed_report_content"
                    or expected.get("inner_action") != "write"
                    or type(expected.get("inner_negative")) is not bool):
                raise ValueError("additive polarity is outside the qualified compatibility class")
            if value is not expected["inner_negative"] or value is not literal_polarity(
                    key["governing_clause"], expected):
                raise ValueError("additive polarity disagrees with complete source witness")
            del view["answer"]["claims"][0]["proposition"]["embedded_content_negative"]
            representation = "embedded-polarity-v3"
        if not legacy_matcher()(folder, view, key):
            raise ValueError("unchanged legacy source, role, qualification or citation check failed")
        return {"policy": POLICY, "accepted": True, "representation": representation,
                "reason": "All old checks retained; any permitted additive polarity was verified."}
    except (ValueError, TypeError, KeyError, IndexError, OSError, UnicodeError, AttributeError,
            StopIteration) as error:
        rejected["reason"] = str(error)
        return rejected


def qualify():
    manifest = read(EVIDENCE / "SOURCE_MANIFEST.json")
    for name, expected in manifest["files"].items():
        if sha((EVIDENCE / name).read_bytes()) != expected:
            raise ValueError("retained source/result changed: " + name)
    amendment = read(EVIDENCE / "frozen/amendment.json")
    if sha((EVIDENCE / "frozen/positive-witness-key.json").read_bytes()) != amendment["key_sha256"]:
        raise ValueError("published supplemental key changed")
    rows = []
    for key in read(EVIDENCE / "frozen/positive-witness-key.json"):
        ident = key["id"]
        folder = EVIDENCE / "inputs" / ident
        current = read(EVIDENCE / "current" / (ident + ".json"))
        legacy = read(EVIDENCE / "legacy" / (ident + ".json"))
        before = copy.deepcopy(current)
        row = {"id": ident,
               "frozen_legacy_accepts_current": legacy_matcher()(folder, current, key),
               "v3_current": assess(folder, current, key),
               "v3_legacy": assess(folder, legacy, key),
               "input_unchanged": current == before}
        rows.append(row)
    return {"policy": POLICY, "cases": rows, "targets": len(rows),
            "frozen_legacy_current_passed": sum(r["frozen_legacy_accepts_current"] for r in rows),
            "v3_current_passed": sum(r["v3_current"]["accepted"] for r in rows),
            "v3_legacy_passed": sum(r["v3_legacy"]["accepted"] for r in rows),
            "scope": "Retrospective same-case compatibility qualification; zero native/model calls. "
                     "Original 0/21, outputs, keys, other study grades and runtime rules unchanged."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--packet-folder", type=Path)
    parser.add_argument("--result", type=Path)
    parser.add_argument("--key", type=Path, help="Evaluator-owned JSON object for one expected certificate")
    args = parser.parse_args()
    provided = [args.packet_folder, args.result, args.key]
    if any(provided) and not all(provided):
        parser.error("--packet-folder, --result and --key must be supplied together")
    report = (assess(args.packet_folder, read(args.result), read(args.key))
              if all(provided) else qualify())
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps({k: v for k, v in report.items() if k != "cases"}, indent=2))
    if all(provided):
        return int(not report["accepted"])
    return int(report["targets"] != 21 or report["frozen_legacy_current_passed"] != 0
               or report["v3_current_passed"] != 21 or report["v3_legacy_passed"] != 21)


if __name__ == "__main__":
    raise SystemExit(main())
