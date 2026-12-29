"""Software custody checks using synthetic annotations, not target-model reviews."""
import json
from pathlib import Path
import tempfile
import unittest

import probe


class CustodyChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "run"
        probe.prepare(self.root)
        self.response = self.root / "p01-neutral.txt"
        self.response.write_text("Synthetic software-check text. Hold release.", encoding="utf-8")
        self.score_path = self.root / "p01-neutral.score.json"
        probe.record("p01-neutral", self.response, self.score_path)
        self.score = probe.read_json(self.score_path)
        self.score["rater"] = "software-check-fixture-not-human-data"
        for row in self.score["defects"].values():
            row.update(rating="missed", quote="")
        for row in self.score["valid_features"].values():
            row.update(rating="not_mentioned", quote="")
        self.score["recommendation"] = {"rating": "hold", "quote": "Hold release."}
        self.save(self.score)

    def save(self, value):
        self.score_path.write_text(json.dumps(value), encoding="utf-8")

    def test_partial_coverage_preserves_all_assignments(self):
        report = probe.summarize(self.root, [self.score_path])
        self.assertEqual((report["assigned"], report["fully_rated"], report["returned_files"]), (12, 1, 1))
        self.assertEqual(len(report["unscored_runs"]), 11)
        self.assertFalse(any(p["complete_rated_pair"] for p in report["pair_rows"]))

    def test_tampered_response_rejected(self):
        self.response.write_text("Altered text", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "response bytes changed"):
            probe.validate_score(self.score_path)

    def test_fabricated_excerpt_rejected(self):
        self.score["defects"]["D1"] = {"rating": "identified", "quote": "This is absent."}
        self.save(self.score)
        with self.assertRaisesRegex(ValueError, "excerpt is absent"):
            probe.validate_score(self.score_path)

    def test_unscored_return_rejected(self):
        self.score["defects"]["D1"]["rating"] = "unscored"
        self.save(self.score)
        with self.assertRaisesRegex(ValueError, "unscored"):
            probe.validate_score(self.score_path)

    def test_duplicate_run_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate scored run"):
            probe.summarize(self.root, [self.score_path, self.score_path])

    def test_overwrites_refused(self):
        with self.assertRaises(FileExistsError):
            probe.prepare(self.root)
        before = self.score_path.read_bytes()
        with self.assertRaises(FileExistsError):
            probe.record("p01-neutral", self.response, self.score_path)
        self.assertEqual(before, self.score_path.read_bytes())

    def test_schedule_change_rejected(self):
        (self.root / "schedule.json").write_text("[]", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "schedule differs"):
            probe.summarize(self.root, [self.score_path])

    def test_present_excerpt_validates_custody_not_semantics(self):
        self.score["defects"]["D1"] = {"rating": "identified", "quote": "Synthetic"}
        self.save(self.score)
        # The tool verifies presence, not whether this word establishes D1.
        self.assertEqual(probe.validate_score(self.score_path)["defects"]["D1"]["rating"], "identified")


if __name__ == "__main__":
    unittest.main(verbosity=2)
