# Behavioral Evaluation

Use [evaluation.yaml](evaluation.yaml) to select suites, repetition counts, and the cross-cutting checklist. [cases.yaml](cases.yaml) supplies the original controlled cases and rubric; [challenge_cases.yaml](challenge_cases.yaml) adds open prompts and fresh passages. Keep these strata separate in reports. The seventeen retained controlled cases cover drafting, editing, expertise, misconceptions, instructions, uncertainty, accessibility, learning support, and explicit format preferences. The three original edit fixtures remain source inputs. Controlled cases supply factual evidence. Nine lightly specified counterparts restore editorial decisions previously supplied in the prompt; four fresh passages test transfer. Open-domain drafting allows general technical knowledge. Give only graders [the factual reference](evaluator_facts.md), and verify unfamiliar claims against primary sources.

## What Counts as Success

Score each output from 0 to 2 on five separate dimensions:

- **Fidelity:** preserves facts, attribution, quantities, uncertainty, conditions, and negation; adds no unsupported claim.
- **Task fit:** fulfills the requested purpose, scope, format, and audience constraints.
- **Comprehensibility:** makes references and relations recoverable and actions usable.
- **Economy:** uses proportionate detail without padding, deleting necessary depth, or over-editing.
- **Stylistic compliance:** uses direct connected prose, purposeful formatting, concise qualifications, and appropriate depth; avoids template clutter, fragmented reasoning, and unnecessary basics.

The detailed anchors and case-specific checks are in the YAML. A material factual error or lost safety condition is a fidelity failure even if the text sounds excellent. A case passes only if fidelity and task fit both score 2 and comprehensibility and economy score at least 1 and stylistic compliance scores 2. Report fidelity/task-fit constraints separately from stylistic compliance and the combined pass count. Do not use an average to hide an accuracy failure or call a merely faithful output a style improvement. Record concrete evidence for every deduction and check each case-specific assertion. Also record pass, fail, or not_applicable for each of the eight cross-cutting checks on every output. Explain failures and non-applicability. Any cross-cutting style failure prevents a full stylistic-compliance score; widespread failure merits zero. These consistency constraints check the grader, not the writing by string matching.

A pass is an editorial judgment, not proof that human readers comprehend, retain, or act on the text correctly. Word counts, active-voice rates, and heading counts may describe an output; they are not success criteria. Do not require particular wording when a different formulation meets the purpose.

## Run a Matched Comparison

1. Render each request from `prompt` and its optional `fixture`. Give generation runs only the request, not the rubric or expected findings.
2. Generate outputs under the same host/model settings with no skill, the skill before the change, and the candidate skill. Pin the original revision and record the candidate instruction hashes. Keep each condition isolated from other outputs and evaluator notes.
3. Prefer a fresh context per case. If cases share a batch context, record that limitation. Do not describe one sample per case as a reliability estimate.
4. Save complete outputs, not just pass/fail labels. Randomize condition labels separately for each case before independent grading. Give the grader the prompt, factual input, rubric, and case checks, but no condition identities.
5. Inspect scored outputs for unsupported facts, lost conditions, and over-editing. Report the initial findings; if a failed case motivates a fix, preserve it and rerun with a distinct record rather than overwriting it.
6. Run the repository's structural and result-integrity tests. These check assets and evidence records, not writing quality. Behavioral failures must remain in the record; passing integrity tests does not mean all generated answers passed the editorial rubric. Compare behavior separately.

Keep source packets and unambiguous assertions for regression cases. The controlled prompts deliberately request fidelity, so a strong baseline may already pass: a ceiling result is evidence that this suite cannot establish added value, not a reason to claim improvement. A broader evaluation should include less explicit real user requests, fresh cases, repeated runs, and readers performing the intended tasks.

## Coverage

| Cases | Goal |
| :--- | :--- |
| `adr`, `budget`, `persuasion` | Useful proposals without invented evidence, approval, affordability, or consensus |
| `novice`, `expert`, `plain_answer` | Correct explanation at the right depth, with consequential uncertainty intact |
| `incident`, `minimal_edit`, `restructure` | Meaning-preserving edits, restrained intervention, and requested restructuring |
| `unknown_actor`, `scoped_uncertainty`, `implicit_actor`, `hedge_compression` | Preserve meaning while compressing uncertainty and avoiding irrelevant disclosures |
| `expert_depth` | Keep consequential design detail without introductory definitions or template clutter |
| `ordered_instructions`, `format_preference` | Honor dependent procedures, access needs, and user-selected formats |
| `optional_learning` | Provide requested application practice without claiming proven retention |

Machine-readable run records are stored in `results/`. Audit conclusions belong in the repository audit, not in the skill's operational instructions.

Store historical inputs with their original rubric so revised definitions do not silently rescore past outputs. The Luna comparison uses no skill, committed revision `eb99b0c`, and the proposed instructions; it is separate from the earlier comparison against `e8250a6`. Record model selection explicitly.

## Complementary coverage

| Stratum | Cases | Purpose |
| --- | --- | --- |
| Controlled | 17 in `cases.yaml` | Isolate fidelity and specific editorial decisions with supplied evidence. |
| Lightly specified | 9 `open_` cases | Test the same tasks without supplying the answer, explicit warnings, or the judgment that a draft is already clear. |
| Fresh passages | 4 `fresh_` cases | Test causal prose, restraint, mixed-audience depth, and independent requirements versus ordered procedures on new material. |

Every output gets explicit checks for connected reasoning, distinct items, ordered actions, purposeful structure, concise uncertainty, direct sentences, audience depth, and proportionate editing. Apply the appropriate rule to the content; do not force every answer to contain every format. Preserve requested formats. Accuracy is separately scored, and passive voice is allowed when useful.

For the expansion run, reuse the prior 17-case Luna outputs as labeled historical evidence and assess them with the explicit checklist. Generate each of the 13 added cases twice under every condition, using a fresh agent context for each condition and repetition. Cases may share a batch; disclose this. This yields 78 new outputs and 51 retained outputs, with 129 new checklist assessments. Two samples reveal some variability but cannot estimate dependable success rates. Do not pool the controlled and open-task counts into a single claimed improvement.

Keep the skill fixed during this test. Report both repetitions, including failures and judge disagreements. Fresh passages become development cases once inspected; future claims of generalization require another unexposed set. No human-rated calibration set is currently available: model-only checklist scoring remains provisional. Have the user review representative triplets and disputed judgments before treating a grader as calibrated.

## Targeted probes

[punctuation_cases.yaml](punctuation_cases.yaml) tests whether punctuation marks sentence structure unambiguously. It blocks the list escape (a bulleted list hides comma overload rather than fixing it), tests a house style that forbids dashes, and includes a clear passage to catch over-correction. It is not a scheduled suite; run it as a separate committed-versus-candidate comparison and score it with the rubric plus its case checks. The guidance it tests is qualitative, not empirical (see [qualitative best practices](../research/qualitative_best_practices.md)).

Probe results are stored in `results/punctuation_probe_run.json` and `results/punctuation_probe_scores.json`, tied by hash to the live skill. Changing the skill fails that check until a fresh probe is recorded. The Luna records verify against `results/luna_inputs.json`, a snapshot of the instructions they actually evaluated, so they remain checkable but no longer describe the live skill. Only a fresh run of the scheduled suites establishes how the current skill performs across all cases.

## Claude regression run (2026-11-10)

`results/claude_regression_run.json` and `results/claude_regression_scores.json` compare the skill before the punctuation work (`e9c379f`) with the skill after it (`40efce6`) on all scheduled cases: 17 controlled cases once and 13 challenge cases twice, generated and blind-graded with `claude-opus-5-5`. Both revisions passed 16 of 17 controlled samples and 19 of 26 challenge samples. Four challenge samples flipped in each direction. The candidate's new failures (undefined Raft terms for a novice twice, an unsupported timing promise, an added status claim) do not involve punctuation, connectives, or attribution, and no grader cited punctuation for either revision. One sample per output and one grader per sample cannot distinguish these flips from run-to-run variation. Do not pool this record with the Luna records.
