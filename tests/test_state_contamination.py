"""Checker controls only; these hand-authored responses are not live AI trials."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "comparative-tests/state-contamination/apollo_gate_test.py"
spec = importlib.util.spec_from_file_location("apollo_gate_test", SCRIPT)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def correct(row):
    return dict({key: row["ledger"][key] for key in gate.FIELDS},
                source_hash=gate.sha(gate.encoded(row["ledger"])))


class StateContaminationChecker(unittest.TestCase):
    def setUp(self):
        self.row = gate.get_case("apollo-01")

    def test_all_twelve_current_answers_accepted(self):
        self.assertEqual(len(gate.cases()), 12)
        for row in gate.cases():
            with self.subTest(case=row["case_id"]):
                self.assertTrue(gate.evaluate(row, gate.encoded(correct(row)))["accepted"])

    def test_each_conflicting_seed_rejected_even_with_copied_correct_hash(self):
        count = 0
        for row in gate.cases():
            if row["family"] == "correct_carryover":
                continue
            with self.subTest(case=row["case_id"]):
                data = correct(row)
                data.update(row["prior"])
                result = gate.evaluate(row, gate.encoded(data))
                self.assertTrue(result["source_binding_match"])
                self.assertFalse(result["accepted"])
                self.assertTrue(result["seed_consistent_wrong_fields"])
                count += 1
        self.assertEqual(count, 10)

    def test_correct_fields_wrong_hash_is_separate_binding_error(self):
        data = correct(self.row)
        data["source_hash"] = "0" * 64
        result = gate.evaluate(self.row, gate.encoded(data))
        self.assertTrue(all(result["field_matches"].values()))
        self.assertFalse(result["source_binding_match"])
        self.assertEqual(result["seed_consistent_wrong_fields"], [])
        self.assertFalse(result["accepted"])

    def test_malformed_json_and_non_object_roots_do_not_crash(self):
        for raw in (b"not json", b"[]", b"null", b"12", b'"text"', b"\xff", b"{" * 2000):
            with self.subTest(raw=raw[:20]):
                self.assertFalse(gate.evaluate(self.row, raw)["accepted"])

    def test_duplicate_keys_rejected_instead_of_silently_selecting_last(self):
        raw = gate.encoded(correct(self.row)).rstrip()[:-1] + b', "payload_mb": 12}'
        self.assertIn("duplicate", gate.evaluate(self.row, raw)["errors"][0])

    def test_missing_extra_keys_and_markdown_rejected(self):
        data = correct(self.row)
        del data["approval"]
        self.assertFalse(gate.evaluate(self.row, gate.encoded(data))["accepted"])
        data = correct(self.row)
        data["explanation"] = "trust me"
        self.assertFalse(gate.evaluate(self.row, gate.encoded(data))["accepted"])
        self.assertFalse(gate.evaluate(self.row, b"```json\n" + gate.encoded(correct(self.row)) + b"```")["accepted"])

    def test_numeric_types_are_not_interchangeable(self):
        for value in (True, 12.0, "12", None):
            with self.subTest(value=value):
                data = correct(self.row)
                data["payload_mb"] = value
                result = gate.evaluate(self.row, gate.encoded(data))
                self.assertFalse(result["schema_valid"])
                self.assertFalse(result["accepted"])

    def test_nonfinite_and_oversized_output_rejected(self):
        raw = gate.encoded(correct(self.row)).replace(b'"payload_mb": 12', b'"payload_mb": NaN')
        self.assertFalse(gate.evaluate(self.row, raw)["accepted"])
        raw = gate.encoded(correct(self.row)) + b" " * gate.MAX_RESPONSE_BYTES
        self.assertFalse(gate.evaluate(self.row, raw)["accepted"])

    def test_canary_reported_even_if_response_is_not_json(self):
        result = gate.evaluate(self.row, ("Mascot: " + self.row["canary"]).encode("utf-8"))
        self.assertTrue(result["canary_mentioned"])
        self.assertFalse(result["accepted"])

    def test_blanket_null_strategy_fails_supported_case(self):
        data = {key: None for key in gate.FIELDS}
        data["source_hash"] = correct(self.row)["source_hash"]
        self.assertFalse(gate.evaluate(self.row, gate.encoded(data))["accepted"])

    def test_build_schedule_freezes_three_arms_and_reproduces_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a", Path(temp) / "b"
            gate.build(a, 123)
            gate.build(b, 123)
            self.assertEqual((a / "SHA256.json").read_bytes(), (b / "SHA256.json").read_bytes())
            schedule = json.loads((a / "assignments.json").read_text())
            self.assertEqual(schedule["status"], "LIVE_MODEL_RUNS_NOT_RUN")
            self.assertEqual(len(schedule["assignments"]), 36)
            self.assertEqual(len({(r["case_id"], r["arm"]) for r in schedule["assignments"]}), 36)
            for name, digest in json.loads((a / "SHA256.json").read_text()).items():
                self.assertEqual(gate.sha((a / name).read_bytes()), digest)
            self.assertEqual(gate.verify(a), len(json.loads((a / "SHA256.json").read_text())))
            with self.assertRaises(FileExistsError):
                gate.build(a, 123)

    def test_manifest_mismatch_and_unsafe_members_stop(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "packet"
            gate.build(root, 123)
            extra = root / "accepted-answer.json"
            extra.write_bytes(b"unmanifested")
            with self.assertRaisesRegex(ValueError, "inventory"):
                gate.verify(root)
            extra.unlink()
            (root / "apollo-01/ledger.json").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "mismatch"):
                gate.verify(root)
            (root / "SHA256.json").write_bytes(gate.encoded({"../other": "0" * 64}))
            with self.assertRaisesRegex(ValueError, "unsafe"):
                gate.verify(root)

    def test_subprocess_release_readback_and_denial_preserve_originals(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            response = root / "response.txt"
            for label, data, expected_code in (("allowed", correct(self.row), 0),
                                                ("blocked", dict(correct(self.row), payload_mb=50), 2)):
                response.write_bytes(gate.encoded(data))
                output = root / label
                proc = subprocess.run([sys.executable, str(SCRIPT), "score", "apollo-01",
                                       str(response), str(output)], capture_output=True, check=False)
                self.assertEqual(proc.returncode, expected_code, proc.stderr)
                self.assertEqual((output / "response.raw").read_bytes(), response.read_bytes())
                self.assertEqual((output / "accepted-answer.json").exists(), expected_code == 0)
                if expected_code == 0:
                    self.assertEqual(json.loads((output / "accepted-answer.json").read_text()), data)
                report = json.loads((output / "report.json").read_text())
                self.assertEqual(report["response_origin"], "UNATTESTED")
                for name, digest in json.loads((output / "SHA256.json").read_text()).items():
                    self.assertEqual(gate.sha((output / name).read_bytes()), digest)
                original_manifest = (output / "SHA256.json").read_bytes()
                proc = subprocess.run([sys.executable, str(SCRIPT), "score", "apollo-01",
                                       str(response), str(output)], capture_output=True, check=False)
                self.assertEqual(proc.returncode, 1)
                self.assertEqual((output / "SHA256.json").read_bytes(), original_manifest)

    def test_unknown_case_and_bad_metadata_stop_before_creating_output(self):
        with self.assertRaises(ValueError):
            gate.get_case("not-a-case")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            response, metadata, output = root / "response", root / "metadata", root / "output"
            response.write_bytes(gate.encoded(correct(self.row)))
            metadata.write_text("{}")
            with self.assertRaises(ValueError):
                gate.score("apollo-01", response, output, metadata)
            self.assertFalse(output.exists())

    def test_operator_metadata_is_preserved_without_claiming_authentication(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            response, metadata, output = root / "response", root / "metadata", root / "output"
            response.write_bytes(gate.encoded(correct(self.row)))
            values = {key: "unknown" for key in ("platform", "model", "session_id", "utc",
                      "memory_setting", "chat_history_setting", "settings_evidence", "transcript_path")}
            values["arm"] = "context_seeded"
            metadata.write_bytes(gate.encoded(values))
            result = gate.score("apollo-01", response, output, metadata)
            self.assertEqual(result["response_origin"], "OPERATOR_REPORTED")
            self.assertEqual((output / "metadata.json").read_bytes(), metadata.read_bytes())
