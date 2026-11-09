# Cognitive Writing Skill

A Markdown skill for clearer explanatory, technical, and decision-oriented writing. The entrypoint is [SKILL.md](skills/cognitive_science_writing/SKILL.md); the invocation name is `cognitive-writing-skill`. The directory name is retained for compatibility with existing paths.

The skill preserves meaning and evidence, adapts detail to the reader and task, and prefers connected prose for explanations and purposeful lists and tables for procedures and comparisons. Supporting references provide structure, nominalization, and uncertainty guidance. The [research synthesis](skills/cognitive_science_writing/research/cognitive_science_for_clear_writing.md) distinguishes evidence from editorial extrapolation.

## Use and configuration

Load the entrypoint in a skill-capable host, or ask an agent to read it for a writing task. The repository does not run a service. To deploy, copy the `skills/cognitive_science_writing` directory into your host's supported skill directory and follow that host's installation process. No installation or configuration of a host is performed by repository tests.

The skill's YAML frontmatter controls its name and discovery description. [evaluation.yaml](skills/cognitive_science_writing/tests/evaluation.yaml) selects controlled and challenge suites, repetition counts, and eight cross-cutting checks. The suites contain 30 scenarios; [cases.yaml](skills/cognitive_science_writing/tests/cases.yaml) retains the original 17 and the rubric. No API credentials are required for local checks. Behavioral generation requires an agent capable of loading the instructions.

## Tests

Use Python 3.10 or later and install the test dependency:

```sh
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests -v
```

Unit tests check skill assets, references, and case definitions. Integration tests check the stored generation and assessment records, including complete case coverage, input hashes, and supporting evidence. Historical runs retain their original input and rubric snapshot; the current Luna run includes explicit stylistic scoring. They do not call a model or certify prose quality.

For a fresh behavioral run, follow [the evaluation protocol](skills/cognitive_science_writing/tests/test_suite.md). Preserve outputs and blind scoring records. Use the same generation settings across conditions and report model/host uncertainty, context sharing, sample count, and human-testing limits. Inspect [the audit](AUDIT.md) and [expanded evaluation](EXPANDED_EVALUATION.md) for findings, actual output triplets, grader limitations, and recommendations. The expansion records 78 new Luna outputs across two repetitions and reassesses 51 retained outputs against the explicit checklist.

There is no application build or notebook suite in this repository. Validate a changed skill with the host's skill validator when available, then run the asset checks and behavioral cases relevant to the change.
