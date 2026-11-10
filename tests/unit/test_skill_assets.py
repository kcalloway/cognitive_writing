"""Validate skill resources and evaluation inputs without judging prose by regex."""

from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

import yaml


class SkillAssetTests(unittest.TestCase):
    """Check that the skill can be loaded and its evaluation inputs are usable."""

    def setUp(self) -> None:
        """Locate resources relative to this test file."""
        self.root = Path(__file__).resolve().parents[2]
        self.skill = self.root / "skills/cognitive_writing"
        self.config = yaml.safe_load((self.skill / "tests/cases.yaml").read_text())

    def test_frontmatter_is_discoverable(self) -> None:
        """Require supported identity fields with a valid invocation name."""
        frontmatter = (self.skill / "SKILL.md").read_text().split("---", 2)[1]
        metadata = yaml.safe_load(frontmatter)
        self.assertRegex(metadata["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertLessEqual(len(metadata["name"]), 64)
        self.assertTrue(metadata["description"].strip())

    def test_local_instruction_links_resolve(self) -> None:
        """Prevent broken routing from the entrypoint and supporting references."""
        paths = (self.skill / "SKILL.md", *sorted((self.skill / "references").glob("*.md")))
        for path in paths:
            targets = (
                urlsplit(target) for target in re.findall(r"\]\(([^)]+)\)", path.read_text())
            )
            for target in (target for target in targets if not target.scheme and target.path):
                with self.subTest(file=path.name, target=target.path):
                    self.assertTrue((path.parent / target.path).is_file())

    def test_cases_are_unique_and_judgeable(self) -> None:
        """Require prompts and observable checks for every uniquely named case."""
        cases = self.config["cases"]
        ids = tuple(case["id"] for case in cases)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(cases)
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["goal"].strip())
                self.assertTrue(case["checks"])
                self.assertTrue(all(isinstance(check, str) and check.strip() for check in case["checks"]))

    def test_fixtures_are_present_and_contained(self) -> None:
        """Reject missing or out-of-tree fixture inputs."""
        fixture_root = (self.skill / "tests/fixtures").resolve()
        targets = tuple(case["fixture"] for case in self.config["cases"] if "fixture" in case)
        self.assertTrue(targets)
        for target in targets:
            path = (self.skill / "tests" / target).resolve()
            with self.subTest(fixture=target):
                self.assertTrue(path.is_relative_to(fixture_root))
                self.assertTrue(path.read_text().strip())

    def test_rubric_separates_accuracy_from_style(self) -> None:
        """Ensure each scored outcome has defined ordinal anchors."""
        self.assertEqual(set(self.config["rubric"]), {"fidelity", "task_fit", "comprehensibility", "economy", "stylistic_compliance"})
        for definition in self.config["rubric"].values():
            self.assertTrue(all(f"{score}:" in definition for score in range(3)))

    def test_punctuation_probe_is_judgeable_and_separate(self) -> None:
        """Keep the targeted probe valid without adding it to the scheduled suites."""
        tests = self.skill / "tests"
        probe = yaml.safe_load((tests / "punctuation_cases.yaml").read_text())["cases"]
        scheduled = yaml.safe_load((tests / "evaluation.yaml").read_text())["suites"]
        self.assertNotIn("punctuation_cases.yaml", scheduled)
        existing = {case["id"] for case in self.config["cases"]}
        ids = tuple(case["id"] for case in probe)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(existing & set(ids))
        for case in probe:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["checks"])
                if "fixture" in case:
                    path = (tests / case["fixture"]).resolve()
                    self.assertTrue(path.is_relative_to((tests / "fixtures").resolve()))
                    self.assertTrue(path.read_text().strip())
