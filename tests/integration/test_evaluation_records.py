"""Check that behavioral assessments are complete and tied to actual inputs."""

import hashlib
import json
from pathlib import Path
import unittest

import yaml


class EvaluationRecordTests(unittest.TestCase):
    """Validate recorded evidence without treating scores as human outcomes."""

    def setUp(self) -> None:
        """Load case definitions, generated outputs, and independent assessments."""
        self.root = Path(__file__).resolve().parents[2]
        self.skill = self.root / "skills/cognitive_science_writing"
        self.config_path = self.skill / "tests/cases.yaml"
        self.inputs = json.loads((self.skill / "tests/results/committed_inputs.json").read_text())
        self.config = yaml.safe_load(self.inputs["cases_yaml"])
        self.run = json.loads((self.skill / "tests/results/matched_run.json").read_text())
        self.assessments = json.loads((self.skill / "tests/results/blind_scores.json").read_text())["assessments"]

    def test_all_conditions_have_complete_outputs(self) -> None:
        """Require one nonempty recorded output for each case and condition."""
        expected = {case["id"] for case in self.config["cases"]}
        self.assertEqual(set(self.run["outputs"]), {"baseline", "original", "revised"})
        for condition, outputs in self.run["outputs"].items():
            with self.subTest(condition=condition):
                self.assertEqual(set(outputs), expected)
                self.assertTrue(all(isinstance(output, str) and output.strip() for output in outputs.values()))

    def test_recorded_prompts_match_sources(self) -> None:
        """Detect stale prompts or omitted fixture content in an evaluation."""
        recorded = {item["id"]: item["prompt"] for item in self.run["prompts"]}
        self.assertEqual(len(recorded), len(self.config["cases"]))
        for case in self.config["cases"]:
            parts = (case["prompt"],) + tuple(
                (self.skill / "tests" / case[key]).read_text()
                for key in ("fixture",) if key in case
            )
            with self.subTest(case=case["id"]):
                self.assertEqual(recorded[case["id"]], "\n\n".join(parts))

    def test_candidate_and_case_hashes_match(self) -> None:
        """Prevent a changed instruction set from inheriting a stale result."""
        for relative, expected in self.run["metadata"]["candidate_sha256"].items():
            with self.subTest(path=relative):
                actual = hashlib.sha256(self.inputs["instructions"][relative].encode()).hexdigest()
                self.assertEqual(actual, expected)
        self.assertEqual(
            hashlib.sha256(self.inputs["cases_yaml"].encode()).hexdigest(),
            self.run["metadata"]["input_sha256"],
        )

    def test_blinding_key_is_a_complete_permutation(self) -> None:
        """Ensure every anonymous label resolves to exactly one condition."""
        self.assertEqual(set(self.run["blind_key"]), {case["id"] for case in self.config["cases"]})
        for mapping in self.run["blind_key"].values():
            self.assertEqual(set(mapping), {"A", "B", "C"})
            self.assertEqual(set(mapping.values()), set(self.run["outputs"]))

    def test_assessments_are_complete_and_supported(self) -> None:
        """Require anchored scores, case checks, and a rationale for every output."""
        cases = {case["id"]: case for case in self.config["cases"]}
        expected = {(case_id, label) for case_id in cases for label in ("A", "B", "C")}
        actual = tuple((item["case_id"], item["label"]) for item in self.assessments)
        self.assertEqual(set(actual), expected)
        self.assertEqual(len(actual), len(expected))
        for item in self.assessments:
            with self.subTest(case=item["case_id"], label=item["label"]):
                self.assertEqual(set(item["scores"]), set(self.config["rubric"]))
                self.assertTrue(all(type(score) is int and score in range(3) for score in item["scores"].values()))
                self.assertEqual(len(item["checks"]), len(cases[item["case_id"]]["checks"]))
                self.assertTrue(all(type(check) is bool for check in item["checks"]))
                self.assertTrue(item["rationale"].strip())
                self.assertTrue(all(item["checks"]) or min(item["scores"].values()) < 2)

    def test_initial_comparison_is_preserved(self) -> None:
        """Retain first-run outputs and assessments when the candidate is revised."""
        results = self.skill / "tests/results"
        initial = json.loads((results / "initial_matched_run.json").read_text())
        initial_scores = json.loads((results / "initial_blind_scores.json").read_text())["assessments"]
        self.assertEqual(initial["prompts"], self.run["prompts"])
        for condition in ("baseline", "original"):
            self.assertEqual(initial["outputs"][condition], self.run["outputs"][condition])
        expected = {(case["id"], label) for case in self.config["cases"] for label in ("A", "B", "C")}
        actual = tuple((item["case_id"], item["label"]) for item in initial_scores)
        self.assertEqual(set(actual), expected)
        self.assertEqual(len(actual), len(expected))


class CheaperModelRecordTests(EvaluationRecordTests):
    """Check the current matched run independently of historical rubric versions."""

    def setUp(self) -> None:
        """Load current instructions and the explicitly selected cheaper model run."""
        super().setUp()
        paths = (self.skill / "SKILL.md", *sorted((self.skill / "references").glob("*.md")))
        self.inputs = {
            "cases_yaml": self.config_path.read_text(),
            "instructions": {str(path.relative_to(self.root)): path.read_text() for path in paths},
        }
        self.config = yaml.safe_load(self.inputs["cases_yaml"])
        self.run = json.loads((self.skill / "tests/results/luna_run.json").read_text())
        self.assessments = json.loads((self.skill / "tests/results/luna_scores.json").read_text())["assessments"]

    def test_initial_comparison_is_preserved(self) -> None:
        """Ensure the new comparison uses a distinct model and an identified control."""
        self.assertEqual(self.run["metadata"]["generation_model"], "gpt-5.6-luna")
        self.assertEqual(self.run["metadata"]["control_revision"], "eb99b0c")
        self.assertEqual(self.run["metadata"]["condition_models"], {
            condition: "gpt-5.6-luna" for condition in self.run["outputs"]
        })


class InitialCheaperModelRecordTests(EvaluationRecordTests):
    """Keep the first Luna result verifiable after a targeted instruction correction."""

    def setUp(self) -> None:
        """Use the initial run's own instruction and rubric snapshot."""
        super().setUp()
        results = self.skill / "tests/results"
        self.inputs = json.loads((results / "luna_initial_inputs.json").read_text())
        self.config = yaml.safe_load(self.inputs["cases_yaml"])
        self.run = json.loads((results / "luna_initial_run.json").read_text())
        self.assessments = json.loads((results / "luna_initial_scores.json").read_text())["assessments"]

    def test_initial_comparison_is_preserved(self) -> None:
        """Require unchanged controls and prompts across the targeted follow-up."""
        final = json.loads((self.skill / "tests/results/luna_run.json").read_text())
        self.assertEqual(self.run["prompts"], final["prompts"])
        for condition in ("baseline", "original"):
            self.assertEqual(self.run["outputs"][condition], final["outputs"][condition])
