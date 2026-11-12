"""Tie the targeted punctuation probe to the inputs it evaluated."""

import hashlib
import json
from pathlib import Path
import unittest

import yaml

from suite_index import case_definitions, record, record_cases


class PunctuationProbeRecordTests(unittest.TestCase):
    """Tie the targeted punctuation probe to the inputs it evaluated."""

    def setUp(self) -> None:
        """Load the probe cases, outputs, and assessments."""
        self.root = Path(__file__).resolve().parents[2]
        self.skill = self.root / "skills/cognitive_writing"
        self.tests = self.skill / "tests"
        covered = record_cases("punctuation_probe_run.json")
        defined = case_definitions(record("punctuation_probe_run.json")["suite_version"])
        self.cases = [defined[case] for case in sorted(covered)]
        self.run = json.loads((self.tests / "results/punctuation_probe_run.json").read_text())
        self.scores = json.loads((self.tests / "results/punctuation_probe_scores.json").read_text())["assessments"]

    def test_recorded_inputs_match_their_sources(self) -> None:
        """Tie the probe's case and fixture hashes to the files it ran on.

        The live skill guard moved to the newest record that pins the skill
        (see test_iteration_records); this record keeps only its inputs.
        """
        hashes = self.run["metadata"]["source_sha256"]
        snapshot = json.loads((self.tests / "results/suite_snapshots.json").read_text())["files"]
        inputs = {relative: digest for relative, digest in hashes.items() if "/tests/" in relative}
        self.assertTrue(inputs)
        for relative, expected in inputs.items():
            with self.subTest(path=relative):
                content = snapshot[relative].encode() if relative in snapshot else (self.root / relative).read_bytes()
                self.assertEqual(hashlib.sha256(content).hexdigest(), expected)

    def test_prompts_match_case_sources(self) -> None:
        """Record exactly the user-facing input, without evaluator checks."""
        prompts = {entry["id"]: entry["prompt"] for entry in self.run["prompts"]}
        self.assertEqual(set(prompts), {case["id"] for case in self.cases})
        for case in self.cases:
            parts = (case["prompt"],) + tuple(
                (self.tests / case[key]).read_text() for key in ("fixture",) if key in case
            )
            with self.subTest(case=case["id"]):
                self.assertEqual(prompts[case["id"]], "\n\n".join(parts))

    def test_every_output_has_a_complete_assessment(self) -> None:
        """Require each sample to be scored on every case check, with evidence for failures."""
        checks = {case["id"]: case["checks"] for case in self.cases}
        samples = {(o["case_id"], o["condition"], o["repeat"]) for o in self.run["outputs"]}
        self.assertTrue(all(o["text"].strip() for o in self.run["outputs"]))
        self.assertEqual(set(self.run["metadata"]["conditions"]), {o["condition"] for o in self.run["outputs"]})
        assessed = {(a["case_id"], a["condition"], a["repeat"]): a for a in self.scores}
        self.assertEqual(set(assessed), samples)
        for key, assessment in assessed.items():
            with self.subTest(sample=key):
                self.assertEqual([c["check"] for c in assessment["case_checks"]], checks[key[0]])
                for check in assessment["case_checks"]:
                    self.assertIn(check["status"], {"pass", "fail", "not_applicable"})
                    if check["status"] != "pass":
                        self.assertTrue(check.get("evidence", "").strip())
