"""Validate the focused mode-guidance iteration and pin the live skill to the newest record."""

import collections
import hashlib
import json
from pathlib import Path
import unittest

import yaml

from suite_index import TESTS, case_definitions, load, record, record_cases

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills/cognitive_writing"


def sha(text: str | bytes) -> str:
    """Return the SHA-256 hex digest of text or bytes."""
    return hashlib.sha256(text.encode() if isinstance(text, str) else text).hexdigest()


class LiveSkillPinTests(unittest.TestCase):
    """Fail when the live skill changes without a newer record of it."""

    def test_newest_pinning_record_matches_the_live_skill(self) -> None:
        """The last indexed record with skill hashes must hash the live SKILL.md and references."""
        pinned = None
        for entry in load()["records"]:
            meta = json.loads((TESTS / "results" / entry["run"]).read_text()).get("metadata", {})
            if any(p.endswith("SKILL.md") for p in meta.get("source_sha256", {})):
                pinned = (entry["run"], meta["source_sha256"])
        self.assertIsNotNone(pinned)
        run, hashes = pinned
        live = {
            str(path.relative_to(ROOT)): sha(path.read_bytes())
            for path in (SKILL / "SKILL.md", *(SKILL / "references").glob("*.md"))
        }
        recorded = {path: digest for path, digest in hashes.items() if path in live or "/tests/" not in path}
        self.assertEqual(recorded, live, f"live skill differs from {run}; record a run of the new skill")


class ModeIterationRecordTests(unittest.TestCase):
    """Tie the iteration's outputs and grades to the cases and checks they used."""

    def setUp(self) -> None:
        """Load the record, its cases, and the live policy."""
        self.run = json.loads((TESTS / "results/mode_iteration_run.json").read_text())
        self.meta = self.run["metadata"]
        self.cases = case_definitions(record("mode_iteration_run.json")["suite_version"])
        self.policy = yaml.safe_load((TESTS / "evaluation.yaml").read_text())
        self.mode_of = {case: mode for mode, cases in self.policy["modes"]["cases"].items() for case in cases}

    def test_index_tags_the_iteration_cases(self) -> None:
        """The index entry covers exactly the cases run."""
        self.assertEqual(record_cases("mode_iteration_run.json"), set(self.meta["cases"]))

    def test_prompts_match_case_sources(self) -> None:
        """Record exactly the user-facing input: prompt plus fixture."""
        prompts = {p["id"]: p["prompt"] for p in self.run["prompts"]}
        self.assertEqual(set(prompts), set(self.meta["cases"]))
        for case_id, prompt in prompts.items():
            case = self.cases[case_id]
            parts = [case["prompt"]] + ([(TESTS / case["fixture"]).read_text()] if "fixture" in case else [])
            with self.subTest(case=case_id):
                self.assertEqual(prompt, "\n\n".join(parts).strip())

    def test_every_condition_has_every_case_and_repeat(self) -> None:
        """Each condition has one non-empty output per case and repeat."""
        keys = collections.Counter((o["case_id"], o["condition"], o["repeat"]) for o in self.run["outputs"])
        self.assertTrue(all(o["text"].strip() for o in self.run["outputs"]))
        expected = {
            (case, cond, rep) for case in self.meta["cases"] for cond in self.meta["conditions"] for rep in (1, 2, 3)
        }
        self.assertEqual(set(keys), expected)
        self.assertEqual(max(keys.values()), 1)

    def test_grades_cover_each_pass_and_match_stored_text(self) -> None:
        """Each grading pass grades every output of its conditions once, on the stored text."""
        text = {(o["case_id"], o["condition"], o["repeat"]): sha(o["text"]) for o in self.run["outputs"]}
        by_pass = collections.defaultdict(list)
        for g in self.run["grades"]:
            by_pass[g["grading_pass"]].append(g)
        self.assertEqual(set(by_pass), set(self.meta["grading_passes"]))
        for name, grades in by_pass.items():
            keys = [(g["case_id"], g["condition"], g["repeat"]) for g in grades]
            conditions = {k[1] for k in keys}
            with self.subTest(grading_pass=name):
                self.assertEqual(len(keys), len(set(keys)))
                self.assertEqual(set(keys), {k for k in text if k[1] in conditions})
                for g, key in zip(grades, keys):
                    self.assertEqual(g["text_sha256"], text[key])

    def test_grades_use_the_live_checks_with_evidence(self) -> None:
        """Grades carry the live case checks and mode, and every failure has evidence."""
        for g in self.run["grades"]:
            with self.subTest(sample=(g["grading_pass"], g["case_id"], g["condition"], g["repeat"])):
                self.assertEqual(g["mode"], self.mode_of[g["case_id"]])
                self.assertEqual([c["check"] for c in g["case_checks"]], self.cases[g["case_id"]]["checks"])
                self.assertIs(type(g["asked"]), bool)
                for check in (g["mode_check"], *g["case_checks"]):
                    self.assertIn(check["status"], {"pass", "fail"})
                    if check["status"] == "fail":
                        self.assertTrue(check["evidence"].strip())


if __name__ == "__main__":
    unittest.main()
