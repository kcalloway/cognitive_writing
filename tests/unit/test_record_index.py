"""Check that run records are tagged with the suite version they measured."""

import json
from pathlib import Path
import unittest

import yaml

from suite_index import TESTS, cases_in, ceiling_cases, comparable, load, record_cases, revised_after


class RecordIndexTests(unittest.TestCase):
    """Keep the suite history, the live cases, and the stored records consistent."""

    def setUp(self) -> None:
        """Load the policy, index, and live cases."""
        self.policy = yaml.safe_load((TESTS / "evaluation.yaml").read_text())
        self.index = load()
        self.current = self.policy["suite_version"]
        self.live = {
            case["id"]: case
            for name in self.policy["suites"]
            for case in yaml.safe_load((TESTS / name).read_text())["cases"]
        }

    def test_current_version_matches_live_cases(self) -> None:
        """Require every scheduled case to be tagged with the version that added it."""
        self.assertEqual(self.current, max(self.index["suite_versions"]))
        self.assertEqual(cases_in(self.current, self.index), set(self.live))
        added = [case for entry in self.index["suite_versions"].values() for case in entry["added"]]
        self.assertEqual(len(added), len(set(added)))

    def test_every_results_file_belongs_to_a_record(self) -> None:
        """Reject untagged results and records that point at missing files."""
        listed = {name for entry in self.index["records"] for name in entry["files"]}
        stored = {path.name for path in (TESTS / "results").glob("*.json")}
        self.assertEqual(listed, stored)
        for entry in self.index["records"]:
            with self.subTest(run=entry["run"]):
                self.assertIn(entry["run"], entry["files"])
                self.assertIn(entry["suite_version"], self.index["suite_versions"])
                self.assertTrue(record_cases(entry["run"], self.index).issubset(set(self.live)))

    def test_records_are_within_the_retention_window(self) -> None:
        """Fail when a suite version advances far enough that old records should be evicted."""
        oldest = self.current - self.policy["records"]["retain_suite_versions"] + 1
        for entry in self.index["records"]:
            with self.subTest(run=entry["run"]):
                self.assertGreaterEqual(entry["suite_version"], oldest)

    def test_snapshotted_cases_are_unchanged_in_the_live_suite(self) -> None:
        """Older records stay comparable only if the cases they ran still exist unchanged."""
        snapshots = json.loads((TESTS / "results/suite_snapshots.json").read_text())
        snapshot = snapshots["files"]
        self.assertEqual(set(snapshots["as_of_version"]), set(snapshot))
        for relative, text in snapshot.items():
            revised = revised_after(snapshots["as_of_version"][relative], index=self.index)
            for case in yaml.safe_load(text).get("cases", ()):
                with self.subTest(path=relative, case=case["id"]):
                    if case["id"] not in revised:
                        self.assertEqual(self.live[case["id"]], case)
        old_policy = yaml.safe_load(snapshot["skills/cognitive_writing/tests/evaluation.yaml"])
        for key in ("cross_cutting_checks", "grading"):
            with self.subTest(key=key):
                self.assertEqual(self.policy[key], old_policy[key])
        # Later versions may add suites; the suites older records ran keep their order and repeats.
        self.assertEqual(self.policy["suites"][: len(old_policy["suites"])], old_policy["suites"])
        for name, repeats in old_policy["repeats"].items():
            with self.subTest(suite=name):
                self.assertEqual(self.policy["repeats"][name], repeats)

    def test_comparison_excludes_revised_cases(self) -> None:
        """Cases whose checks changed in place are not compared across that change."""
        self.assertNotIn("incident", comparable(1, 4, self.index))
        self.assertIn("adr", comparable(1, 4, self.index))
        self.assertNotIn("adr", comparable(4, 5, self.index))
        self.assertEqual(comparable(3, 4, self.index), cases_in(3, self.index))

    def test_scheduled_fixtures_are_contained(self) -> None:
        """Every scheduled fixture exists inside the fixtures directory and is non-empty."""
        root = (TESTS / "fixtures").resolve()
        for case in self.live.values():
            if "fixture" in case:
                path = (TESTS / case["fixture"]).resolve()
                with self.subTest(case=case["id"]):
                    self.assertTrue(path.is_relative_to(root))
                    self.assertTrue(path.read_text().strip())

    def test_ceiling_cases_are_controlled_cases(self) -> None:
        """Only controlled cases can be scheduled less often."""
        controlled = {case["id"] for case in yaml.safe_load((TESTS / "cases.yaml").read_text())["cases"]}
        self.assertTrue(ceiling_cases() <= controlled)
        self.assertNotIn("adr", ceiling_cases())

    def test_ceiling_cases_run_regularly(self) -> None:
        """Fail when too many consecutive records skip the always-passing controlled cases."""
        limit = self.policy["controlled_floor"]["max_consecutive_omissions"]
        streak = 0
        for entry in self.index["records"]:
            if entry.get("regrade_only"):
                continue  # grades stored outputs; schedules no cases
            streak = 0 if ceiling_cases() <= record_cases(entry["run"], self.index) else streak + 1
            with self.subTest(run=entry["run"]):
                self.assertLessEqual(streak, limit)

    def test_every_case_has_one_mode_with_a_check(self) -> None:
        """Each case is graded against exactly one writing mode."""
        modes = self.policy["modes"]
        self.assertEqual(set(modes["cases"]), set(modes["checks"]))
        assigned = [case for cases in modes["cases"].values() for case in cases]
        self.assertEqual(len(assigned), len(set(assigned)))
        self.assertEqual(set(assigned), set(self.live))
        self.assertTrue(all(check.strip() for check in modes["checks"].values()))
