"""Discovery covers indexed artifacts without executing or upgrading status."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.build_api_index import render
from tools.build_test_index import catalog
from tools.btests_api import search


class ApiIndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / "research").mkdir(); (self.root / "evaluation/example").mkdir(parents=True)
        (self.root / "evaluation/example/README.md").write_text("# Example certificate\nRead the source.\n")
        (self.root / "evaluation/example/results.json").write_text('{"status":"NOT_RUN"}\n')
        self.workflow = {"id": "example", "title": "Certificate example", "kind": "prepared_protocol",
                         "guide": "evaluation/example/README.md", "evidence": "evaluation/example/results.json",
                         "commands": ["DO_NOT_EXECUTE"], "scope": "NOT_RUN"}
        self.save_workflows()
        (self.root / "private-untracked.txt").write_text("Not in public inventory")
        subprocess.run(["git", "add", "research", "evaluation"], cwd=self.root, check=True)

    def save_workflows(self):
        (self.root / "research/api-workflows.json").write_text(json.dumps({"workflows": [self.workflow]}))

    def generate(self):
        contents = render(self.root, catalog(self.root))
        for name, text in contents.items():
            p = self.root / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)
        return contents

    def test_every_indexed_source_has_correct_hash_and_url(self):
        generated = self.generate()
        entries = [json.loads(line) for line in generated["api/v1/artifacts.jsonl"].splitlines()]
        self.assertEqual({row["path"] for row in entries},
                         {row["path"] for row in catalog(self.root)["files"]})
        for row in entries:
            self.assertEqual(row["sha256"], hashlib.sha256((self.root / row["path"]).read_bytes()).hexdigest())
            self.assertTrue(row["url"].endswith(row["path"]))
        self.assertNotIn("private-untracked.txt", {row["path"] for row in entries})
        paged = [item for name, text in generated.items() if name.startswith("api/v1/collections/")
                 for item in json.loads(text)["artifacts"]]
        self.assertEqual({r["path"] for r in paged}, {r["path"] for r in entries})

    def test_status_and_commands_are_metadata_only(self):
        manifest = json.loads(self.generate()["api/v1/index.json"])
        self.assertEqual(manifest["workflows"][0]["scope"], "NOT_RUN")
        result = search(self.root, "certificate")
        self.assertEqual(result["executed_commands"], 0)
        self.assertEqual(result["results"][0]["type"], "application_workflow")

    def test_missing_or_traversing_recipe_links_are_rejected(self):
        for bad in ["missing.md", "../outside.md"]:
            self.workflow["guide"] = bad; self.save_workflows()
            with self.assertRaisesRegex(ValueError, "unindexed"):
                render(self.root, catalog(self.root))

    def test_generation_does_not_index_its_own_outputs(self):
        first = self.generate()
        subprocess.run(["git", "add", ".well-known", "api"], cwd=self.root, check=True)
        self.assertEqual(first, render(self.root, catalog(self.root)))

    def test_search_limits_and_collection_filter(self):
        self.generate()
        self.assertEqual(len(search(self.root, "example", limit=1)["results"]), 1)
        result = search(self.root, "example", collection="evaluation/example")
        self.assertTrue(all(r["type"] == "artifact" for r in result["results"]))
        for limit in [0, 101]:
            with self.assertRaises(ValueError): search(self.root, "example", limit=limit)


if __name__ == "__main__":
    unittest.main()
