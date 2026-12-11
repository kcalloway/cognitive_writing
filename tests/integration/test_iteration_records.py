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


class StyleIterationRecordTests(unittest.TestCase):
    """Tie the style iteration's outputs, grades, and rankings to each other and to the live cases."""

    RUN = "style_iteration_run.json"

    def setUp(self) -> None:
        """Load the record and the live case definitions."""
        self.run = json.loads((TESTS / "results" / self.RUN).read_text())
        self.meta = self.run["metadata"]
        self.cases = case_definitions(record(self.RUN)["suite_version"])

    def test_index_tags_the_cases(self) -> None:
        """The index entry covers exactly the cases run."""
        self.assertEqual(record_cases(self.RUN), set(self.meta["cases"]))

    def test_every_condition_has_every_case_and_repeat(self) -> None:
        """One non-empty output per condition, case, and repeat."""
        keys = collections.Counter((o["case_id"], o["condition"], o["repeat"]) for o in self.run["outputs"])
        expected = {(c, k, r) for c in self.meta["cases"] for k in self.meta["conditions"] for r in (1, 2)}
        self.assertEqual(set(keys), expected)
        self.assertEqual(max(keys.values()), 1)
        self.assertTrue(all(o["text"].strip() for o in self.run["outputs"]))

    def test_each_pass_grades_and_ranks_its_conditions(self) -> None:
        """Every pass grades each output of its conditions once, on the stored text, and ranks every sample."""
        text = {(o["case_id"], o["condition"], o["repeat"]): sha(o["text"]) for o in self.run["outputs"]}
        for name, spec in self.meta["grading_passes"].items():
            with self.subTest(grading_pass=name):
                grades = [g for g in self.run["grades"] if g["grading_pass"] == name]
                keys = [(g["case_id"], g["condition"], g["repeat"]) for g in grades]
                self.assertEqual(len(keys), len(set(keys)))
                self.assertEqual(set(keys), {k for k in text if k[1] in spec["conditions"]})
                for g, k in zip(grades, keys):
                    self.assertEqual(g["text_sha256"], text[k])
                ranks = [r for r in self.run["rankings"] if r["grading_pass"] == name]
                self.assertEqual({(r["case_id"], r["repeat"]) for r in ranks},
                                 {(c, rep) for c in self.meta["cases"] for rep in (1, 2)})
                for r in ranks:
                    self.assertEqual(sorted(r["ranking"]), sorted(spec["conditions"]))

    def test_grades_use_the_live_checks_with_evidence(self) -> None:
        """Grades carry the live case checks, and every failure has evidence."""
        for g in self.run["grades"]:
            with self.subTest(sample=(g["grading_pass"], g["case_id"], g["condition"], g["repeat"])):
                self.assertEqual(len(g["case_checks"]), len(self.cases[g["case_id"]]["checks"]))
                if g["mode_check"]["status"] == "fail":
                    self.assertTrue(g["mode_check"]["evidence"].strip())
                for index, passed in enumerate(g["case_checks"]):
                    if not passed:
                        self.assertTrue(str(g["case_check_evidence"].get(str(index), "")).strip())


class ManagerIterationRecordTests(StyleIterationRecordTests):
    """The review-and-manager iteration: same checks, plus reviews tied to the drafts they reviewed."""

    RUN = "manager_iteration_run.json"

    def test_every_team_draft_has_both_reviews(self) -> None:
        """Each team output revised a stored current draft that has a reader line and both reports."""
        drafts = {(o["case_id"], o["repeat"]): sha(o["text"]) for o in self.run["outputs"] if o["condition"] == "current"}
        reviews = {(r["case_id"], r["repeat"]): r for r in self.run["reviews"]}
        self.assertEqual(set(reviews), {(c, rep) for c in self.meta["cases"] for rep in (1, 2)})
        for k, r in reviews.items():
            with self.subTest(sample=k):
                self.assertEqual(r["draft_sha256"], drafts[k])
                self.assertTrue(all(r[f].strip() for f in ("reader_line", "meaning_report", "cold_report")))

    def test_candidate_files_match_their_hashes(self) -> None:
        """The stored candidate text is the text the manager conditions were given."""
        copied = self.meta["conditions"]["single_manager"]["copy_sha256"]
        for path, text in self.meta["candidate_files"].items():
            with self.subTest(path=path):
                self.assertEqual(sha(text), copied[path])


class ManagerAdoptionRecordTests(unittest.TestCase):
    """The manager fix and self-launch passes: complete grades and rankings on the stored texts."""

    def setUp(self) -> None:
        """Load the record and the case definitions."""
        self.run = json.loads((TESTS / "results/manager_adoption_run.json").read_text())
        self.meta = self.run["metadata"]
        self.cases = case_definitions(record("manager_adoption_run.json")["suite_version"])

    def test_index_tags_the_cases(self) -> None:
        """The index entry covers exactly the cases run."""
        ran = {o["sample_id"].rsplit("__", 1)[0] for o in self.run["outputs"]}
        self.assertEqual(record_cases("manager_adoption_run.json"), ran)

    def test_each_pass_grades_and_ranks_every_output_once(self) -> None:
        """One grade per stored output, on its text, and one full ranking per sample."""
        for name, spec in self.meta["grading_passes"].items():
            with self.subTest(grading_pass=name):
                outs = {(o["sample_id"], o["condition"]): sha(o["text"]) for o in self.run["outputs"] if o["grading_pass"] == name}
                samples = {s for s, _ in outs}
                self.assertEqual(set(outs), {(s, c) for s in samples for c in spec["conditions"]})
                grades = [g for g in self.run["grades"] if g["grading_pass"] == name]
                self.assertEqual(sorted((g["sample_id"], g["condition"]) for g in grades), sorted(outs))
                for g in grades:
                    self.assertEqual(g["text_sha256"], outs[(g["sample_id"], g["condition"])])
                    self.assertEqual(len(g["case_checks"]), len(self.cases[g["sample_id"].rsplit("__", 1)[0]]["checks"]))
                ranks = [r for r in self.run["rankings"] if r["grading_pass"] == name]
                self.assertEqual(sorted(r["sample_id"] for r in ranks), sorted(samples))
                for r in ranks:
                    self.assertEqual(sorted(r["ranking"]), sorted(spec["conditions"]))

    def test_adopted_writer_used_every_role_on_every_case(self) -> None:
        """Under the adopted skill the writer launched a meaning reviewer, a cold reader, and a manager per case."""
        launches = self.meta["grading_passes"]["self_launch_adopted"]["subagent_launches"]
        cases = {o["sample_id"].rsplit("__", 1)[0] for o in self.run["outputs"] if o["grading_pass"] == "self_launch_adopted"}
        self.assertEqual({k.removeprefix("style_") for k in cases}, {k.removeprefix("style_") for k in launches})
        for case, roles in launches.items():
            with self.subTest(case=case):
                self.assertTrue(all(roles.get(r, 0) >= 1 for r in ("meaning_reviewer", "cold_reader", "manager")))
