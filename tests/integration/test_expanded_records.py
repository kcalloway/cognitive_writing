"""Validate expanded evidence coverage and explicit checklist grading."""

import hashlib
import json
from pathlib import Path
import unittest

import yaml

from suite_index import case_definitions, record, record_cases


class ExpandedRecordTests(unittest.TestCase):
    """Check evidence integrity without requiring favorable writing scores."""

    def setUp(self) -> None:
        """Load the policy, output matrix, and anonymous assessments."""
        self.root = Path(__file__).resolve().parents[2]
        self.directory = self.root / "skills/cognitive_writing/tests"
        self.policy = yaml.safe_load((self.directory / "evaluation.yaml").read_text())
        covered = record_cases("expanded_luna_run.json")
        defined = case_definitions(record("expanded_luna_run.json")["suite_version"])
        self.suites = {
            name: [
                defined[case["id"]] for case in yaml.safe_load((self.directory / name).read_text())["cases"]
                if case["id"] in covered
            ]
            for name in self.policy["suites"]
        }
        self.cases = {case["id"]: case for cases in self.suites.values() for case in cases}
        self.rubric = yaml.safe_load((self.directory / "cases.yaml").read_text())["rubric"]
        self.run = json.loads((self.directory / "results/expanded_luna_run.json").read_text())
        self.assessments = json.loads((self.directory / "results/expanded_luna_scores.json").read_text())["assessments"]

    def test_output_matrix_covers_every_scheduled_sample(self) -> None:
        """Require all conditions and repetitions, including the retained controls."""
        expected = {
            (case["id"], repeat, condition)
            for suite, cases in self.suites.items()
            for case in cases
            for repeat in range(1, self.policy["repeats"][suite] + 1)
            for condition in self.policy["conditions"]
        }
        actual = tuple((entry["case_id"], entry["repeat"], entry["condition"]) for entry in self.run["outputs"])
        self.assertEqual(set(actual), expected)
        self.assertEqual(len(actual), len(expected))
        self.assertTrue(all(entry["text"].strip() for entry in self.run["outputs"]))
        self.assertEqual(self.run["metadata"]["generation_model"], self.policy["generation_model"])

    def test_generation_prompts_contain_only_user_inputs(self) -> None:
        """Match exact prompts and source fixtures, excluding evaluator-only criteria."""
        prompts = {entry["id"]: entry["prompt"] for entry in self.run["prompts"]}
        self.assertEqual(set(prompts), set(self.cases))
        for case in self.cases.values():
            parts = (case["prompt"],) + tuple(
                (self.directory / case[key]).read_text() for key in ("fixture",) if key in case
            )
            with self.subTest(case=case["id"]):
                self.assertEqual(prompts[case["id"]], "\n\n".join(parts))

    def test_current_sources_match_recorded_hashes(self) -> None:
        """Tie results to actual instructions, case definitions, and evidence sources."""
        hashes = self.run["metadata"]["source_sha256"]
        snapshot = json.loads((self.directory / "results/luna_inputs.json").read_text())["instructions"]
        snapshot |= json.loads((self.directory / "results/suite_snapshots.json").read_text())["files"]
        policy_then = yaml.safe_load(snapshot["skills/cognitive_writing/tests/evaluation.yaml"])
        required = {
            "skills/cognitive_writing/SKILL.md",
            *(str((self.directory / name).relative_to(self.root)) for name in (
                *policy_then["suites"], "evaluation.yaml", "evaluator_facts.md",
            )),
        }
        self.assertTrue(required.issubset(hashes))
        for relative, expected in hashes.items():
            with self.subTest(path=relative):
                content = (
                    snapshot[relative].encode() if relative in snapshot
                    else (self.root / relative).read_bytes()
                )
                self.assertEqual(hashlib.sha256(content).hexdigest(), expected)

    def test_retained_outputs_are_not_silently_rewritten(self) -> None:
        """Preserve the original 51 outputs while allowing explicit new assessments."""
        prior = json.loads((self.directory / "results/luna_run.json").read_text())
        mapping = {"baseline": "baseline", "committed": "original", "proposed": "revised"}
        retained = tuple(entry for entry in self.run["outputs"] if entry["origin"] == "luna_run.json")
        self.assertEqual(len(retained), 3 * len(self.suites["cases.yaml"]))
        for entry in retained:
            with self.subTest(case=entry["case_id"], condition=entry["condition"]):
                self.assertEqual(entry["text"], prior["outputs"][mapping[entry["condition"]]][entry["case_id"]])

    def test_anonymous_assessments_are_complete(self) -> None:
        """Require one assessment per sample and a valid hidden condition mapping."""
        keys = self.run["blind_key"]
        samples = {f'{entry["case_id"]}__{entry["repeat"]}' for entry in self.run["outputs"]}
        self.assertEqual(set(keys), samples)
        for mapping in keys.values():
            self.assertEqual(set(mapping), {"A", "B", "C"})
            self.assertEqual(set(mapping.values()), set(self.policy["conditions"]))
        expected = {(sample, label) for sample in samples for label in ("A", "B", "C")}
        actual = tuple((entry["sample_id"], entry["label"]) for entry in self.assessments)
        self.assertEqual(set(actual), expected)
        self.assertEqual(len(actual), len(expected))

    def test_checklist_scores_have_consistent_evidence(self) -> None:
        """Reject a full style score alongside a failed style check, and missing reasons."""
        for entry in self.assessments:
            case_id = entry["sample_id"].rsplit("__", 1)[0]
            with self.subTest(sample=entry["sample_id"], label=entry["label"]):
                self.assertEqual(set(entry["scores"]), set(self.rubric))
                self.assertTrue(all(type(value) is int and value in range(3) for value in entry["scores"].values()))
                self.assertEqual(len(entry["case_checks"]), len(self.cases[case_id]["checks"]))
                self.assertTrue(all(type(value) is bool for value in entry["case_checks"]))
                self.assertEqual(set(entry["style_checks"]), set(self.policy["cross_cutting_checks"]))
                self.assertTrue(set(entry["style_checks"].values()).issubset(self.policy["grading"]["statuses"]))
                failed = tuple(key for key, status in entry["style_checks"].items() if status == "fail")
                explained = tuple(key for key, status in entry["style_checks"].items() if status != "pass")
                self.assertTrue(all(entry["style_evidence"].get(key, "").strip() for key in explained))
                self.assertTrue(not failed or entry["scores"]["stylistic_compliance"] < 2)
                self.assertTrue(all(entry["case_checks"]) or min(entry["scores"].values()) < 2)
                self.assertTrue(entry["rationale"].strip())
