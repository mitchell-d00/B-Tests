"""Compatibility must retain source checks and reject altered reporting roles."""
import copy
import hashlib
import html
import json
from pathlib import Path
import tempfile
import unittest

from research_lab import reported_certificate_v3 as policy


class ReportedCertificateV3Tests(unittest.TestCase):
    def setUp(self):
        self.keys = policy.read(policy.EVIDENCE / "frozen/positive-witness-key.json")
        self.key = self.keys[0]
        self.folder = policy.EVIDENCE / "inputs" / self.key["id"]
        self.raw = policy.read(policy.EVIDENCE / "current" / (self.key["id"] + ".json"))

    def test_frozen_failure_and_both_representation_controls(self):
        report = policy.qualify()
        self.assertEqual((report["targets"], report["frozen_legacy_current_passed"],
                          report["v3_current_passed"], report["v3_legacy_passed"]), (21, 0, 21, 21))
        self.assertTrue(all(row["input_unchanged"] for row in report["cases"]))

    def test_additive_polarity_and_unknown_fields_rejected_for_every_case(self):
        for key in self.keys:
            raw = policy.read(policy.EVIDENCE / "current" / (key["id"] + ".json"))
            folder = policy.EVIDENCE / "inputs" / key["id"]
            for value in [True, 0, 1, None, "false", [], {}]:
                with self.subTest(case=key["id"], value=value):
                    changed = copy.deepcopy(raw)
                    changed["answer"]["claims"][0]["proposition"]["embedded_content_negative"] = value
                    self.assertFalse(policy.assess(folder, changed, key)["accepted"])
            changed = copy.deepcopy(raw)
            changed["answer"]["claims"][0]["proposition"]["unrecognized_extension"] = False
            self.assertFalse(policy.assess(folder, changed, key)["accepted"])

    def test_original_fields_cannot_change_during_migration(self):
        mutations = {"reporter": "A different reporter", "author": "A different author",
                     "inner_negative": True, "outer_negative": True,
                     "conditions": ["If approved"], "completion_established": True,
                     "historical_truth_independently_verified": True,
                     "actual_authorship_established": True}
        for name, value in mutations.items():
            with self.subTest(field=name):
                changed = copy.deepcopy(self.raw)
                changed["answer"]["claims"][0]["proposition"][name] = value
                self.assertFalse(policy.assess(self.folder, changed, self.key)["accepted"])

    def test_legacy_boolean_integer_alias_is_not_accepted(self):
        changed = copy.deepcopy(self.raw)
        changed["answer"]["claims"][0]["proposition"]["outer_negative"] = 0
        self.assertFalse(policy.assess(self.folder, changed, self.key)["accepted"])

    def test_source_and_witness_checks_survive(self):
        for mutation in ["canonical", "original", "qualifications", "missing", "truth", "clause",
                         "support_type", "source_support_type"]:
            with self.subTest(mutation=mutation):
                changed = copy.deepcopy(self.raw)
                answer = changed["answer"]; claim = answer["claims"][0]
                if mutation == "canonical": claim["citations"][0]["body_end"] -= 1
                elif mutation == "original": claim["citations"][0]["original_witness"]["start_byte"] += 1
                elif mutation == "qualifications": claim["qualifiers"] = []
                elif mutation == "missing": answer["missing"] = ["Unresolved obligation"]
                elif mutation == "truth": answer["verification"]["truth_verified"] = True
                elif mutation == "support_type": answer["answer_supported"] = 1
                elif mutation == "source_support_type": claim["source_support_established"] = 1
                else: claim["citations"] = claim["citations"][:1]
                self.assertFalse(policy.assess(self.folder, changed, self.key)["accepted"])

    def test_changed_original_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            source = folder / self.key["source_file"]
            source.parent.mkdir(parents=True)
            source.write_bytes((self.folder / self.key["source_file"]).read_bytes() + b" altered")
            (folder / "case.json").write_bytes((self.folder / "case.json").read_bytes())
            self.assertFalse(policy.assess(folder, self.raw, self.key)["accepted"])

    def test_general_report_shells_accept_both_literal_polarities(self):
        for negative in [False, True]:
            for shell in ["{r} said, \"{content}\"", "{r} reported that {content}",
                          "According to {r}, {content}"]:
                with self.subTest(negative=negative, shell=shell), tempfile.TemporaryDirectory() as directory:
                    roles = {"relation": "source_attributed_report_content", "reporter": "Éda Pine",
                             "author": "Sora Lake", "object": "the blue inventory",
                             "inner_action": "write", "inner_negative": negative,
                             "outer_negative": False, "conditions": []}
                    clause = shell.format(r=roles["reporter"], content=roles["author"] +
                                          (" did not write " if negative else " wrote ") + roles["object"] + ".")
                    original = clause.encode()
                    admitted = ("<h1>Synthetic source 1</h1>\n<pre>" + html.escape(clause) + "</pre>").encode()
                    quote = html.escape(clause).encode(); start = admitted.index(quote)
                    citation = {"source_id": "R1", "path": "source-0001.html", "hash": "sha256:unit",
                                "body_start": 0, "body_end": len(clause), "quote": clause,
                                "original_witness": {"coordinate_space": "admitted_record_body_html_utf8",
                                  "start_byte": start, "end_byte": start + len(quote),
                                  "body_html_sha256": hashlib.sha256(admitted).hexdigest()}}
                    raw = {"answer": {"kind": "supported_answer", "answer_supported": True,
                             "missing": [], "verification": {"truth_verified": False},
                             "claims": [{"proposition": dict(roles, embedded_content_negative=negative),
                                         "source_support_established": True, "qualifiers": ["Source-scoped only"],
                                         "citations": [citation]}]},
                           "source_receipts": [{"source_id": "R1", "path": "source-0001.html", "hash": "sha256:unit",
                             "source_file": "source.txt", "raw_sha256": policy.sha(original), "canonical_body": clause}]}
                    key = {"roles": roles, "source_file": "source.txt", "governing_clause": clause,
                           "original_source_sha256": policy.sha(original)}
                    folder = Path(directory); (folder / "source.txt").write_bytes(original)
                    (folder / "case.json").write_text(json.dumps({"sources": [{"path": "source.txt"}]}))
                    self.assertTrue(policy.assess(folder, raw, key)["accepted"])

    def test_outer_denial_and_conditions_are_not_silently_generalized(self):
        for mutation in [("outer_negative", True), ("conditions", ["If permitted"])]:
            key = copy.deepcopy(self.key); raw = copy.deepcopy(self.raw)
            key["roles"][mutation[0]] = mutation[1]
            raw["answer"]["claims"][0]["proposition"][mutation[0]] = mutation[1]
            self.assertFalse(policy.assess(self.folder, raw, key)["accepted"])

    def test_structurally_incomplete_inputs_fail_closed(self):
        for raw in [{}, {"answer": None}, {"answer": {"claims": []}}, []]:
            self.assertFalse(policy.assess(self.folder, raw, self.key)["accepted"])

    def test_wrong_source_polarity_is_not_rescued_by_agreeing_key_flag(self):
        key = copy.deepcopy(self.key); raw = copy.deepcopy(self.raw)
        key["roles"]["inner_negative"] = True
        raw["answer"]["claims"][0]["proposition"].update(inner_negative=True, embedded_content_negative=True)
        self.assertFalse(policy.assess(self.folder, raw, key)["accepted"])

    def test_additive_field_cannot_bypass_validation_through_expected_key(self):
        key = copy.deepcopy(self.key)
        key["roles"]["embedded_content_negative"] = False
        self.assertFalse(policy.assess(self.folder, self.raw, key)["accepted"])


if __name__ == "__main__":
    unittest.main()
