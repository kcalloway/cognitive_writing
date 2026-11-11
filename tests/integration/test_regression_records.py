"""Validate the Claude regression run of the full scheduled suites."""

import hashlib
import json
from pathlib import Path
import unittest

import yaml

from suite_index import record_cases


class ClaudeRegressionRecordTests(unittest.TestCase):
    """Check coverage, blinding, and input integrity without requiring favorable scores."""

    def setUp(self) -> None:
        """Load the policy, run, and assessments."""
        self.root = Path(__file__).resolve().parents[2]
        self.tests = self.root / "skills/cognitive_writing/tests"
        self.policy = yaml.safe_load((self.tests / "evaluation.yaml").read_text())
        covered = record_cases("claude_regression_run.json")
        self.suites = {
            name: [case for case in yaml.safe_load((self.tests / name).read_text())["cases"] if case["id"] in covered]
            for name in self.policy["suites"]
        }
        self.run = json.loads((self.tests / "results/claude_regression_run.json").read_text())
        self.scores = json.loads((self.tests / "results/claude_regression_scores.json").read_text())["assessments"]

    def test_outputs_cover_every_scheduled_sample(self) -> None:
        """Require each case, repeat, and condition exactly once."""
        expected = {
            (case["id"], repeat, condition)
            for suite, cases in self.suites.items()
            for case in cases
            for repeat in range(1, self.policy["repeats"][suite] + 1)
            for condition in self.run["metadata"]["conditions"]
        }
        actual = [(o["case_id"], o["repeat"], o["condition"]) for o in self.run["outputs"]]
        self.assertEqual(len(actual), len(expected))
        self.assertEqual(set(actual), expected)
        self.assertTrue(all(o["text"].strip() for o in self.run["outputs"]))

    def test_case_inputs_are_unchanged(self) -> None:
        """Fail if cases, fixtures, or grading inputs drift from what was run."""
        snapshot = json.loads((self.tests / "results/suite_snapshots.json").read_text())["files"]
        for relative, expected in self.run["metadata"]["input_sha256"].items():
            content = snapshot[relative].encode() if relative in snapshot else (self.root / relative).read_bytes()
            with self.subTest(path=relative):
                self.assertEqual(hashlib.sha256(content).hexdigest(), expected)

    def test_control_instructions_match_snapshot(self) -> None:
        """Tie the control condition to the instruction snapshot of the earlier records."""
        snapshot = json.loads((self.tests / "results/luna_inputs.json").read_text())["instructions"]
        control = self.run["metadata"]["instruction_sha256"]["control"]
        self.assertEqual(set(control), set(snapshot))
        for relative, expected in control.items():
            with self.subTest(path=relative):
                self.assertEqual(hashlib.sha256(snapshot[relative].encode()).hexdigest(), expected)

    def test_blind_assessments_are_complete(self) -> None:
        """Require one assessment per labeled output, with evidence for every deduction."""
        key = self.run["blind_key"]
        for mapping in key.values():
            self.assertEqual(set(mapping), {"A", "B"})
            self.assertEqual(set(mapping.values()), set(self.run["metadata"]["conditions"]))
        graded = [(s["sample_id"], s["label"]) for s in self.scores]
        self.assertEqual(len(graded), len(set(graded)))
        self.assertEqual(set(graded), {(sid, label) for sid in key for label in "AB"})
        checks = set(self.policy["cross_cutting_checks"])
        for s in self.scores:
            with self.subTest(sample=s["sample_id"], label=s["label"]):
                self.assertEqual(set(s["scores"]), {"fidelity", "task_fit", "comprehensibility", "economy", "stylistic_compliance"})
                self.assertEqual(set(s["style_checks"]), checks)
                for name, status in s["style_checks"].items():
                    if status != "pass":
                        self.assertTrue(s["style_evidence"].get(name, "").strip())
                for index, passed in enumerate(s["case_checks"]):
                    if not passed:
                        self.assertTrue(s["case_check_evidence"].get(str(index), "").strip())
