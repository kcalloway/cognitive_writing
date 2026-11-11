"""Read the tagged suite history so records are checked and compared on the cases they ran."""

from pathlib import Path

import yaml

TESTS = Path(__file__).resolve().parents[1] / "skills/cognitive_writing/tests"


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
    revised = {
        case for v, entry in index["suite_versions"].items() if old < v <= new for case in entry.get("revised", ())
    }
    return cases_in(min(old, new), index) - revised


def record(run: str, index: dict | None = None) -> dict:
    """Return the index entry for a run file."""
    index = index or load()
    (entry,) = (r for r in index["records"] if r["run"] == run)
    return entry


def record_cases(run: str, index: dict | None = None) -> set[str]:
    """Return the case IDs a record covers."""
    index = index or load()
    entry = record(run, index)
    if "covers" in entry:
        covered = {case for v in entry["covers"] for case in index["suite_versions"][v]["added"]}
    else:
        covered = cases_in(entry["suite_version"], index)
    return covered - (ceiling_cases() if entry.get("omits_ceiling") else set())


def ceiling_cases() -> set[str]:
    """Return the controlled cases that every condition has passed, which routine runs may omit."""
    policy = yaml.safe_load((TESTS / "evaluation.yaml").read_text())
    return set(policy["controlled_floor"]["ceiling_cases"])
