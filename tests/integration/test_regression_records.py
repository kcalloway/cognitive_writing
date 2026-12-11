"""Validate the Claude regression runs of the full scheduled suites."""

import hashlib
import json
from pathlib import Path
import unittest

import yaml

from suite_index import TESTS, resolve, ceiling_cases, passes, record, record_cases


class ClaudeRegressionRecordTests(unittest.TestCase):
    """Check coverage, blinding, and input integrity without requiring favorable scores."""

    RUN = "claude_regression_run.json"
    SCORES = "claude_regression_scores.json"

    def setUp(self) -> None:
        """Load the policy, run, and assessments."""
        self.root = Path(__file__).resolve().parents[2]
        self.tests = TESTS
        self.policy = yaml.safe_load((self.tests / "evaluation.yaml").read_text())
        covered = record_cases(self.RUN)
        self.suites = {
            name: [case for case in yaml.safe_load((self.tests / name).read_text())["cases"] if case["id"] in covered]
            for name in self.policy["suites"]
        }
        self.run = json.loads((self.tests / "results" / self.RUN).read_text())
        self.scores = json.loads((self.tests / "results" / self.SCORES).read_text())["assessments"]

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
        snapshots = json.loads((self.tests / "results/suite_snapshots.json").read_text())
        version = record(self.RUN)["suite_version"]
        snapshot = {
            path: text for path, text in snapshots["files"].items() if snapshots["as_of_version"][path] >= version
        }
        for relative, expected in self.run["metadata"]["input_sha256"].items():
            content = snapshot[relative].encode() if relative in snapshot else resolve(relative).read_bytes()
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


    def test_ceiling_cases_pass_under_every_condition(self) -> None:
        """A ceiling case that fails under any condition must leave the ceiling list."""
        for s in self.scores:
            case = s["sample_id"].rsplit("__", 1)[0]
            if case in ceiling_cases():
                with self.subTest(sample=s["sample_id"], label=s["label"]):
                    self.assertTrue(passes(s), f"{case} failed; remove it from ceiling_cases")


class ModeRegressionRecordTests(ClaudeRegressionRecordTests):
    """The mode-guidance regression: same checks, plus mode grades and a git-pinned control."""

    RUN = "mode_regression_run.json"
    SCORES = "mode_regression_scores.json"

    def test_control_instructions_match_snapshot(self) -> None:
        """The candidate is the skill this record pins; the control names its commit."""
        meta = self.run["metadata"]
        self.assertEqual(meta["instruction_sha256"]["candidate"], meta["source_sha256"])
        self.assertIn("98d51fc", meta["conditions"]["control"])
        self.assertEqual(set(meta["instruction_sha256"]["control"]), set(meta["source_sha256"]))

    def test_every_output_has_a_mode_grade(self) -> None:
        """Each assessment grades its case's mode check, with evidence on failure."""
        for s in self.scores:
            with self.subTest(sample=s["sample_id"], label=s["label"]):
                self.assertIn(s["mode_check"]["status"], {"pass", "fail"})
                if s["mode_check"]["status"] == "fail":
                    self.assertTrue(s["mode_check"]["evidence"].strip())
                    self.assertLessEqual(s["scores"]["fidelity"], 1)
                self.assertIs(type(s["asked"]), bool)
                self.assertIn(s["asked_needed"], {None, True, False} if s["asked"] else {None})

    def test_grading_policy_is_unchanged(self) -> None:
        """Hash the policy sections that shaped generation and grading; scheduling may change."""
        pinned = self.run["metadata"]["policy_sha256"]
        policy = {
            key: {k: self.policy["modes"][k] for k in ("checks", "note")} if key == "modes" else self.policy[key]
            for key in pinned["keys"]
        }
        digest = hashlib.sha256(json.dumps(policy, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        self.assertEqual(digest, pinned["sha256"])


class StyleRegressionRecordTests(ModeRegressionRecordTests):
    """The style recovery regression: the mode regression checks plus a clarity preference per sample."""

    RUN = "style_regression_run.json"
    SCORES = "style_regression_scores.json"

    def test_control_instructions_match_snapshot(self) -> None:
        """The candidate is the pinned skill; the control names its commit and may lack files added since."""
        meta = self.run["metadata"]
        self.assertEqual(meta["instruction_sha256"]["candidate"], meta["source_sha256"])
        self.assertIn("98d51fc", meta["conditions"]["control"])
        self.assertLessEqual(set(meta["instruction_sha256"]["control"]), set(meta["source_sha256"]))

    def test_every_sample_has_one_preference(self) -> None:
        """One forced A/B clarity preference per sample, with a reason."""
        prefs = json.loads((self.tests / "results" / self.SCORES).read_text())["preferences"]
        self.assertEqual(sorted(p["sample_id"] for p in prefs), sorted(self.run["blind_key"]))
        for p in prefs:
            with self.subTest(sample=p["sample_id"]):
                self.assertIn(p["preferred"], {"A", "B"})
                self.assertTrue(p["preference_reason"].strip())


class ManagerRegressionRecordTests(StyleRegressionRecordTests):
    """The reviewer-and-manager regression: the committed skill is the control, and reviews tie to drafts."""

    RUN = "manager_regression_run.json"
    SCORES = "manager_regression_scores.json"

    def test_control_instructions_match_snapshot(self) -> None:
        """The control is the pinned live skill; the candidate adds the role file and stores its text."""
        meta = self.run["metadata"]
        self.assertEqual(meta["instruction_sha256"]["control"], meta["source_sha256"])
        self.assertLessEqual(set(meta["source_sha256"]), set(meta["instruction_sha256"]["candidate"]))
        for path, text in meta["candidate_files"].items():
            with self.subTest(path=path):
                digest = hashlib.sha256(text.encode()).hexdigest()
                self.assertEqual(digest, meta["instruction_sha256"]["candidate"][f"skills/cognitive_writing/{path}"])

    def test_every_candidate_revises_a_reviewed_control_draft(self) -> None:
        """Each sample has both reports on the stored control output."""
        drafts = {
            (o["case_id"], o["repeat"]): hashlib.sha256(o["text"].encode()).hexdigest()
            for o in self.run["outputs"] if o["condition"] == "control"
        }
        reviews = {(r["case_id"], r["repeat"]): r for r in self.run["reviews"]}
        self.assertEqual(set(reviews), set(drafts))
        for k, r in reviews.items():
            with self.subTest(sample=k):
                self.assertEqual(r["draft_sha256"], drafts[k])
                self.assertTrue(all(r[f].strip() for f in ("reader_line", "meaning_report", "cold_report")))

    def test_second_grader_covers_every_pass_disagreement(self) -> None:
        """The second grader regraded exactly the samples where the first grades differ on the pass rule."""
        key = self.run["blind_key"]
        first = {(s["sample_id"], key[s["sample_id"]][s["label"]]): passes(s) for s in self.scores}
        split = {sid for sid in key if first[(sid, "control")] != first[(sid, "candidate")]}
        second = json.loads((self.tests / "results" / self.SCORES).read_text())["second_grader"]
        self.assertEqual(set(second["blind_key"]), split)
        self.assertEqual({(s["sample_id"], s["label"]) for s in second["assessments"]}, {(sid, l) for sid in split for l in "AB"})
        self.assertEqual(sorted(p["sample_id"] for p in second["preferences"]), sorted(split))


class SelfLaunchRegressionRecordTests(ManagerRegressionRecordTests):
    """The adopted skill, self-launched: the candidate is the pinned skill and every case used all three roles."""

    RUN = "self_launch_regression_run.json"
    SCORES = "self_launch_regression_scores.json"

    def test_control_instructions_match_snapshot(self) -> None:
        """The candidate is the pinned skill; the control is the previous record's pinned skill."""
        meta = self.run["metadata"]
        previous = json.loads((self.tests / "results/manager_regression_run.json").read_text())["metadata"]
        self.assertEqual(meta["instruction_sha256"]["candidate"], meta["source_sha256"])
        self.assertEqual(meta["instruction_sha256"]["control"], previous["source_sha256"])

    def test_every_candidate_revises_a_reviewed_control_draft(self) -> None:
        """Replaced: each candidate case has at least one successful launch of every role."""
        launches = self.run["metadata"]["subagent_launches"]
        cases = {f"b{o['batch']}:{o['case_id']}" for o in self.run["outputs"] if o["condition"] == "candidate"}
        self.assertEqual(set(launches), cases)
        for case, roles in launches.items():
            with self.subTest(case=case):
                self.assertTrue(all(roles.get(r, 0) >= 1 for r in ("meaning_reviewer", "cold_reader", "manager")))


class PassSelectionRecordTests(unittest.TestCase):
    """The pass-selection check: default requests launch every role, low-fidelity requests launch none."""

    def setUp(self) -> None:
        """Load the record."""
        self.run = json.loads((TESTS / "results/pass_selection_run.json").read_text())

    def test_index_tags_the_cases_run(self) -> None:
        """The index entry covers exactly the cases run."""
        self.assertEqual(record_cases("pass_selection_run.json"), set(self.run["metadata"]["cases"]))

    def test_each_output_has_its_prompt(self) -> None:
        """Every case ran under both conditions, and the low-fidelity prompt only adds the request line."""
        prompts = {p["id"]: p["prompt"] for p in self.run["prompts"]}
        self.assertEqual(set(prompts), {o["sample_id"] for o in self.run["outputs"]})
        for case in self.run["metadata"]["cases"]:
            with self.subTest(case=case):
                self.assertEqual(prompts[f"{case}__low"], "Low-fidelity pass, please.\n\n" + prompts[f"{case}__default"])

    def test_launches_match_the_requested_pass(self) -> None:
        """Default writers launched all three roles; low-fidelity writers launched no subagents."""
        for out in self.run["outputs"]:
            with self.subTest(sample=out["sample_id"]):
                launches = out["subagent_launches"]
                if out["condition"] == "low":
                    self.assertEqual(launches, [])
                else:
                    self.assertEqual(len(launches), 3)
