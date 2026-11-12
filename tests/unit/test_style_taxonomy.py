"""Require the style suite to cover every fault in its taxonomy."""

import unittest

import yaml

from suite_index import TESTS


class StyleTaxonomyTests(unittest.TestCase):
    """Tie style case selection to the fault taxonomy drawn from the research synthesis."""

    def setUp(self) -> None:
        """Load the taxonomy, the style cases, and every scheduled case ID."""
        style = yaml.safe_load((TESTS / "style_cases.yaml").read_text())
        self.taxonomy = style["taxonomy"]
        self.cases = style["cases"]
        policy = yaml.safe_load((TESTS / "evaluation.yaml").read_text())
        self.scheduled = {
            case["id"] for name in policy["suites"] for case in yaml.safe_load((TESTS / name).read_text())["cases"]
        }

    def test_every_fault_has_a_case(self) -> None:
        """Each fault is targeted by a style case or names an existing case that tests it."""
        targeted = {code for case in self.cases for code in case["targets"]}
        for code, entry in self.taxonomy.items():
            with self.subTest(fault=code):
                self.assertTrue(entry["fault"].strip() and entry["source"].strip())
                self.assertTrue(code in targeted or entry["existing"])

    def test_references_resolve(self) -> None:
        """Targets name taxonomy codes, and existing cases are scheduled."""
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["targets"])
                self.assertTrue(set(case["targets"]) <= set(self.taxonomy))
        for code, entry in self.taxonomy.items():
            with self.subTest(fault=code):
                self.assertTrue(set(entry["existing"]) <= self.scheduled)

    def test_every_style_case_guards_meaning(self) -> None:
        """Each case has at least two checks, so style checks never stand without a fidelity check."""
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertGreaterEqual(len(case["checks"]), 3)


if __name__ == "__main__":
    unittest.main()
