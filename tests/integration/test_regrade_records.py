"""Validate the mode-check regrade of stored outputs for the inference focus cases."""

import hashlib
import json
import unittest

import yaml

from suite_index import TESTS, record


class ModeRegradeRecordTests(unittest.TestCase):
    """Tie each regraded sample to a stored output and to the live checks it was graded on."""

    def setUp(self) -> None:
        """Load the regrade record, its source records, and the live policy."""
        self.regrade = json.loads((TESTS / "results/mode_regrade.json").read_text())
        self.meta = self.regrade["metadata"]
        self.policy = yaml.safe_load((TESTS / "evaluation.yaml").read_text())
        self.mode_of = {case: mode for mode, cases in self.policy["modes"]["cases"].items() for case in cases}
        self.cases = {
            case["id"]: case
            for name in self.policy["suites"]
            for case in yaml.safe_load((TESTS / name).read_text())["cases"]
        }

    def test_index_tags_the_focus_cases(self) -> None:
        """The index entry covers exactly the regraded cases."""
        self.assertEqual(set(record("mode_regrade.json")["cases"]), set(self.meta["focus_cases"]))

    def test_every_stored_focus_output_is_regraded_once(self) -> None:
        """Require each stored output of a focus case, with its exact text, and nothing else."""
        expected = {}
        for name in self.meta["source_records"]:
            for output in json.loads((TESTS / "results" / name).read_text())["outputs"]:
                if output["case_id"] in self.meta["focus_cases"]:
                    ref = (name, output["case_id"], output["condition"], output.get("repeat", 1))
                    expected[ref] = hashlib.sha256(output["text"].encode()).hexdigest()
        actual = {
            (k["record"], k["case_id"], k["condition"], k["repeat"]): k["text_sha256"]
            for k in self.regrade["key"].values()
        }
        self.assertEqual(len(actual), len(self.regrade["key"]))
        self.assertEqual(actual, expected)

    def test_grades_use_the_live_checks(self) -> None:
        """Fail if a mode check or revised case check changes without a new regrade."""
        for mode, text in self.meta["mode_checks"].items():
            self.assertEqual(self.policy["modes"]["checks"][mode], text)
        for case, checks in self.meta["case_checks"].items():
            self.assertEqual(self.cases[case]["checks"], checks)

    def test_grades_are_complete_with_evidence(self) -> None:
        """One grade per sample, with evidence for every failure."""
        grades = {g["sample_id"]: g for g in self.regrade["grades"]}
        self.assertEqual(len(grades), len(self.regrade["grades"]))
        self.assertEqual(set(grades), set(self.regrade["key"]))
        for sid, g in grades.items():
            case = self.regrade["key"][sid]["case_id"]
            with self.subTest(sample=sid):
                self.assertEqual(g["case_id"], case)
                self.assertEqual(g["mode"], self.mode_of[case])
                self.assertIs(type(g["asked"]), bool)
                checks = [g["mode_check"], *g["case_checks"]]
                self.assertEqual([c["check"] for c in g["case_checks"]], self.meta["case_checks"].get(case, []))
                for check in checks:
                    self.assertIn(check["status"], {"pass", "fail"})
                    if check["status"] == "fail":
                        self.assertTrue(check["evidence"].strip())
