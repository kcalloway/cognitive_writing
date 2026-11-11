"""Validate complementary writing cases without giving generators the rubric."""

import json
from pathlib import Path
import unittest

import yaml

from suite_index import load, revised_after


class ExpandedSuiteTests(unittest.TestCase):
    """Check preservation, pairing, coverage, and evaluation policy."""

    def setUp(self) -> None:
        """Load the configured suites and shared policy."""
        self.directory = Path(__file__).resolve().parents[2] / "skills/cognitive_writing/tests"
        self.policy = yaml.safe_load((self.directory / "evaluation.yaml").read_text())
        self.suites = {
            name: yaml.safe_load((self.directory / name).read_text())["cases"]
            for name in self.policy["suites"]
        }

    def test_cases_are_unique_across_suites(self) -> None:
        """Reject collisions that would overwrite an output or its assessment."""
        cases = tuple(case for suite in self.suites.values() for case in suite)
        ids = tuple(case["id"] for case in cases)
        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["goal"].strip())
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["checks"])
                self.assertTrue(all(check.strip() for check in case["checks"]))

    def test_original_cases_are_preserved(self) -> None:
        """Ensure expansion does not quietly replace the controlled regression cases."""
        snapshot = json.loads((self.directory / "results/luna_initial_inputs.json").read_text())
        original = yaml.safe_load(snapshot["cases_yaml"])["cases"]
        revised = revised_after(2)
        live = {case["id"]: case for case in self.suites["cases.yaml"]}
        self.assertEqual(list(live), [case["id"] for case in original])
        for case in original:
            with self.subTest(case=case["id"]):
                if case["id"] not in revised:
                    self.assertEqual(live[case["id"]], case)

    def test_open_cases_pair_with_original_tasks(self) -> None:
        """Require all nine original tasks and preserve paired editing source material."""
        controlled = {case["id"]: case for case in self.suites["cases.yaml"]}
        paired = tuple(case for case in self.suites["challenge_cases.yaml"] if "pair" in case)
        self.assertEqual({case["pair"] for case in paired}, {
            "adr", "budget", "novice", "expert", "persuasion", "incident",
            "minimal_edit", "restructure", "plain_answer",
        })
        for case in paired:
            with self.subTest(case=case["id"]):
                source = controlled[case["pair"]]
                self.assertNotEqual(case["prompt"], source["prompt"])
                self.assertEqual(case.get("fixture"), source.get("fixture"))

    def test_fresh_passages_are_distinct_and_contained(self) -> None:
        """Verify new material is present and not a renamed controlled fixture."""
        fixture_root = (self.directory / "fixtures").resolve()
        controlled = {
            (self.directory / case["fixture"]).read_text()
            for case in self.suites["cases.yaml"] if "fixture" in case
        }
        added = set(load()["suite_versions"][3]["added"])
        fresh = tuple(
            case for case in self.suites["challenge_cases.yaml"] if "pair" not in case and case["id"] in added
        )
        self.assertEqual(len(fresh), 4)
        for case in fresh:
            path = (self.directory / case["fixture"]).resolve()
            with self.subTest(case=case["id"]):
                self.assertTrue(path.is_relative_to(fixture_root))
                self.assertTrue(path.read_text().strip())
                self.assertNotIn(path.read_text(), controlled)

    def test_policy_requires_explicit_style_checks_and_repetition(self) -> None:
        """Keep the broader checklist and repeated challenge runs independently visible."""
        self.assertEqual(set(self.policy["cross_cutting_checks"]), {
            "connected_reasoning", "distinct_items", "ordered_actions", "purposeful_structure",
            "concise_uncertainty", "direct_sentences", "audience_depth", "proportionate_editing",
        })
        self.assertEqual(set(self.policy["repeats"]), set(self.suites))
        self.assertGreaterEqual(self.policy["repeats"]["challenge_cases.yaml"], 2)
        self.assertTrue(self.policy["grading"]["full_style_requires_no_failures"])
        self.assertTrue(self.policy["grading"]["require_failure_evidence"])
