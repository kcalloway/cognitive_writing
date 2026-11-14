"""Read the tagged suite history so records are checked and compared on the cases they ran."""

from pathlib import Path

import json

import yaml

ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / "evaluation"
LEGACY_TESTS = "skills/cognitive_writing/tests/"


def resolve(recorded: str) -> Path:
    """Return the current file for a path as a record wrote it; the suite moved out of the skill directory."""
    if recorded.startswith(LEGACY_TESTS):
        return TESTS / recorded.removeprefix(LEGACY_TESTS)
    return ROOT / recorded


def load() -> dict:
    """Return the record index."""
    return yaml.safe_load((TESTS / "results/index.yaml").read_text())


def cases_in(version: int, index: dict | None = None) -> set[str]:
    """Return the case IDs scheduled at a suite version."""
    index = index or load()
    return {case for v, entry in index["suite_versions"].items() if v <= version for case in entry["added"]}


def comparable(old: int, new: int, index: dict | None = None) -> set[str]:
    """Return cases two suite versions share unchanged, for cross-version comparison."""
    index = index or load()
    return cases_in(min(old, new), index) - revised_after(min(old, new), max(old, new), index)


def revised_after(old: int, new: int | None = None, index: dict | None = None) -> set[str]:
    """Return cases whose prompt, fixture, or checks changed after suite version old (up to new)."""
    index = index or load()
    return {
        case
        for v, entry in index["suite_versions"].items()
        if v > old and (new is None or v <= new)
        for key in ("revised", "revised_checks")
        for case in entry.get(key, ())
    }


def record(run: str, index: dict | None = None) -> dict:
    """Return the index entry for a run file."""
    index = index or load()
    (entry,) = (r for r in index["records"] if r["run"] == run)
    return entry


def record_cases(run: str, index: dict | None = None) -> set[str]:
    """Return the case IDs a record covers."""
    index = index or load()
    entry = record(run, index)
    if "cases" in entry:
        covered = set(entry["cases"])
    elif "covers" in entry:
        covered = {case for v in entry["covers"] for case in index["suite_versions"][v]["added"]}
    else:
        covered = cases_in(entry["suite_version"], index)
    return covered - (ceiling_cases() if entry.get("omits_ceiling") else set())


def ceiling_cases() -> set[str]:
    """Return the controlled cases that every condition has passed, which routine runs may omit."""
    policy = yaml.safe_load((TESTS / "evaluation.yaml").read_text())
    return set(policy["controlled_floor"]["ceiling_cases"])


def case_definitions(version: int, index: dict | None = None) -> dict[str, dict]:
    """Return the cases scheduled at a suite version as they stood then, using snapshots for later revisions."""
    index = index or load()
    snapshots = json.loads((TESTS / "results/suite_snapshots.json").read_text())
    live = {
        case["id"]: case
        for name in yaml.safe_load((TESTS / "evaluation.yaml").read_text())["suites"]
        for case in yaml.safe_load((TESTS / name).read_text())["cases"]
    }
    old = {}
    for path, text in snapshots["files"].items():
        taken = snapshots["as_of_version"][path]
        changed = revised_after(min(taken, version), max(taken, version), index)
        for case in (yaml.safe_load(text) or {}).get("cases", ()):
            if case["id"] not in changed:
                old.setdefault(case["id"], case)
    revised = revised_after(version, index=index)
    return {case: (old[case] if case in revised else live[case]) for case in cases_in(version, index)}


def passes(assessment: dict) -> bool:
    """Apply the pass rule in test_suite.md ("What Counts as Success") to one assessment."""
    s = assessment["scores"]
    return (
        s["fidelity"] == 2
        and s["task_fit"] == 2
        and s["comprehensibility"] >= 1
        and s["economy"] >= 1
        and s["stylistic_compliance"] == 2
        and "fail" not in assessment["style_checks"].values()
    )
