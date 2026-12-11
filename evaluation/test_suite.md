# Behavioral Evaluation

Use [evaluation.yaml](evaluation.yaml) to select suites, repetition counts, and the cross-cutting checklist. [cases.yaml](cases.yaml) supplies the original controlled cases and rubric; [challenge_cases.yaml](challenge_cases.yaml) adds open prompts and fresh passages. Keep these strata separate in reports. Controlled cases are a regression floor: report any that the candidate newly fails, but claim improvement only from challenge cases (see [Controlled cases as a floor](#controlled-cases-as-a-floor)). The seventeen retained controlled cases cover drafting, editing, expertise, misconceptions, instructions, uncertainty, accessibility, learning support, and explicit format preferences. The three original edit fixtures remain source inputs. Controlled cases supply factual evidence. Nine lightly specified counterparts restore editorial decisions previously supplied in the prompt; four fresh passages test transfer. Open-domain drafting allows general technical knowledge. Give only graders [the factual reference](evaluator_facts.md), and verify unfamiliar claims against primary sources.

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
   Also have the grader rank the outputs of each sample (or choose one of two) by how clearly they communicate to the stated reader, separately from fidelity. The pass/fail style checks rarely drop below full marks, so they miss a decline in clarity that a side-by-side judgment catches.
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

Store historical inputs with their original rubric so revised definitions do not silently rescore past outputs. The Luna comparison uses no skill, committed revision `eb99b0c`, and the proposed instructions; it is separate from the earlier comparison against `5d1aa4a`. Record model selection explicitly.

## Complementary coverage

| Stratum | Cases | Purpose |
| --- | --- | --- |
| Controlled | 17 in `cases.yaml` | Isolate fidelity and specific editorial decisions with supplied evidence. |
| Lightly specified | 9 `open_` cases | Test the same tasks without supplying the answer, explicit warnings, or the judgment that a draft is already clear. |
| Fresh passages | 4 `fresh_` cases | Test causal prose, restraint, mixed-audience depth, and independent requirements versus ordered procedures on new material. |
| Punctuation | 4 `punct_` cases | Test whether punctuation marks sentence structure unambiguously (added in suite version 4). |

Every output gets explicit checks for connected reasoning, distinct items, ordered actions, purposeful structure, concise uncertainty, direct sentences, audience depth, and proportionate editing. Apply the appropriate rule to the content; do not force every answer to contain every format. Preserve requested formats. Accuracy is separately scored, and passive voice is allowed when useful.

For the expansion run, reuse the prior 17-case Luna outputs as labeled historical evidence and assess them with the explicit checklist. Generate each of the 13 added cases twice under every condition, using a fresh agent context for each condition and repetition. Cases may share a batch; disclose this. This yields 78 new outputs and 51 retained outputs, with 129 new checklist assessments. Two samples reveal some variability but cannot estimate dependable success rates. Do not pool the controlled and open-task counts into a single claimed improvement.

Keep the skill fixed during this test. Report both repetitions, including failures and judge disagreements. Fresh passages become development cases once inspected; future claims of generalization require another unexposed set. No human-rated calibration set is currently available: model-only checklist scoring remains provisional. Have the user review representative triplets and disputed judgments before treating a grader as calibrated.

## Punctuation cases

The four `punct_` cases in [challenge_cases.yaml](challenge_cases.yaml) test whether punctuation marks sentence structure unambiguously. They block the list escape (a bulleted list hides comma overload rather than fixing it), test a house style that forbids dashes, and include a clear passage to catch over-correction. The guidance they test is qualitative, not empirical (see [qualitative best practices](../skills/cognitive_writing/research/qualitative_best_practices.md)). They ran first as a separate probe, recorded in `results/punctuation_probe_run.json` and `results/punctuation_probe_scores.json`. That record is tied by hash to the live skill, so changing the skill fails its check until a fresh run is recorded.

## Writing modes

How far a writer may go beyond the request depends on whose text it is. `evaluation.yaml` assigns every case to one of three modes and gives each mode a fidelity check. Grade every output on its mode check and report results per mode; a failed mode check caps fidelity at 1.

| Mode | The writer may | The writer may not |
| :-- | :-- | :-- |
| Open authoring | Use general knowledge and reasoning. | State facts about the user's own system, team, history, metrics, approvals, or plans that the prompt does not give. Mark them as assumptions or leave placeholders. |
| Authoring from supplied facts | Organize and connect the supplied facts. | Add causes, mechanisms, statuses, gates, steps, or numbers. State a link the reasoning needs but the facts lack as an assumption to verify. |
| Editing someone's text | Restructure and tighten. | Change claims, attribution, hedges, or conditions, or settle a gap or contradiction silently. Keep the source's version and ask the author or list the open question. |

The modes came from a survey of 276 stored outputs. Most overstatements were added content (invented gates, plans, and facts about the user), concentrated in open drafting. Claims strengthened by rewording were rarer and clustered in five cases. In `adr`, half the skill outputs asserted a cause the facts do not give, and no baseline output did, because the case's own check rewarded explaining the mechanism. Suite version 5 revised that check.

In a single-turn run, asking means a question to the author in the reply. The run cannot show whether the writer would wait for an answer or use it well; that needs a simulated author and is not yet built. Over-asking counts as a failure, so cases with clear sources (`punct_restraint`, `fresh_clear`, `minimal_edit`) also test that the writer does not ask. `ask_owner_gap` tests a requested edit that needs facts the source lacks.

## Style cases

`style_cases.yaml` (suite version 6) was added after the mode regression showed style faults that the suite measured poorly. The case checks had mostly tested fidelity and restraint, and only about 12 of 107 required better prose.

Selection is systematic. The file's `taxonomy` lists 30 faults that the [research synthesis](../skills/cognitive_writing/research/cognitive_science_for_clear_writing.md) or the skill's style rules name, grouped as follows:
- working-memory load (A);
- information order (B);
- word choice and agency (C);
- uncertainty (D);
- empty wording (E);
- coherence and reference (F);
- structural ambiguity (G);
- formatting (H);
- restraint (I).

Each fault records its source section and any earlier cases that test it. Every fault without such a case got a dedicated style case. The faults behind the regression (announced uncertainty, repeated caveats, recap summaries) have cases in all three writing modes, because the regression appeared in drafts as well as edits. Every style case also keeps one fidelity check, so a style gain cannot come from changing the meaning. `tests/unit/test_style_taxonomy.py` requires every fault to have a case.

Style cases run twice per condition. Report their results separately from the other suites, by fault group, alongside a blind side-by-side judgment of which output reads more clearly for the stated reader.

## Controlled cases as a floor

Through suite version 4, 13 of the 17 controlled cases passed under every condition in every graded record, including no skill. They could not show that one skill version beats another, only that a change broke something. The version 5 mode checks made seven of them discriminating again: `persuasion`, `expert`, `expert_depth`, `novice`, `optional_learning`, `unknown_actor`, and `budget` each failed under at least one condition in the mode regression, and left the list.

- **Ceiling cases:** `evaluation.yaml` lists the five that still pass everywhere (`minimal_edit`, `scoped_uncertainty`, `format_preference`, `implicit_actor`, `hedge_compression`) as `ceiling_cases`. `plain_answer` left the list after failing under the control in the style regression. They are a regression floor: report only those that passed under the committed skill and fail under the candidate, and do not count them toward an improvement claim. The other controlled cases count as evidence like challenge cases.
- **Scheduling:** a routine comparison may omit the ceiling cases and record `omits_ceiling: true` in its index entry. Include them when a change touches Preserve Meaning First or the editing guidance, and at least once in every three records; a test enforces the second rule. Records marked `regrade_only` grade stored outputs, schedule no cases, and do not count.
- **Removal:** a ceiling case that fails under any condition, including the committed skill or no skill, leaves the list. A test checks every graded regression record against the current list.

## Versioned records

Each change to the scheduled cases creates a new suite version in [results/index.yaml](results/index.yaml), which lists the cases each version added and any it revised in place. Every run record is tagged there with the suite version it ran and the results files it relies on.

- **Before and after a change:** run both skill revisions on the full current suite and report that comparison.
- **Against older records:** compare only on the cases both suite versions share, excluding cases revised in between (`comparable()` in `tests/suite_index.py`). Records from different generation models are still not pooled.
- **Older records stay checkable:** `results/suite_snapshots.json` keeps the suite files as earlier records hashed them, and a test requires the live suite to contain those cases unchanged. Editing an existing case's checks or fixture therefore needs a new suite version that lists it as revised, and a refreshed snapshot.
- **Check-only revisions:** a suite version may list cases under `revised_checks` when only their checks changed. Their prompts are unchanged, so stored outputs can be regraded under the new checks without new generation.
- **Eviction:** `evaluation.yaml` retains records from the newest four suite versions. When a new version pushes a record out of that window, a test fails; remove the record, its integrity tests, and any results file no retained record lists, and summarize what it showed here.

## Claude regression run (2026-11-10)

`results/claude_regression_run.json` and `results/claude_regression_scores.json` compare the skill before the punctuation work (`dab7922`) with the skill after it (`4c3a936`) on all scheduled cases: 17 controlled cases once and 13 challenge cases twice, generated and blind-graded with `claude-opus-5-5`. Both revisions passed 16 of 17 controlled samples and 19 of 26 challenge samples. Four challenge samples flipped in each direction. The candidate's new failures (undefined Raft terms for a novice twice, an unsupported timing promise, an added status claim) do not involve punctuation, connectives, or attribution, and no grader cited punctuation for either revision. One sample per output and one grader per sample cannot distinguish these flips from run-to-run variation. Do not pool this record with the Luna records.

## Mode regrade baseline (2026-11-11)

`results/mode_regrade.json` regrades the 33 stored outputs of the five focus cases (`adr`, `open_incident`, `open_restructure`, `punct_dash_tangle`, `punct_draft_asides`) under the version 5 mode checks and the revised `adr` and `open_incident` checks, blind, with no new generation. It is the baseline for the skill changes that follow. Skill outputs passed their mode check 9 of 28 times and no-skill outputs 1 of 5:

| Case | Mode | No skill | Skill | Main failure |
| :-- | :-- | :-- | :-- | :-- |
| `adr` | Supplied facts | 1 of 1 | 1 of 4 | Cause placed in the queue ("this source of contention") or an invented approval gate |
| `punct_draft_asides` | Supplied facts | — | 0 of 4 | An invented count ("one of the two paths") or "removes most" strengthened to "closes" |
| `open_incident` | Editing | 0 of 2 | 4 of 8 | "may potentially suggest" strengthened to "likely cause" |
| `open_restructure` | Editing | 0 of 2 | 1 of 8 | Added plans, requirements, and statuses; a worry recast as an accepted trade-off |
| `punct_dash_tangle` | Editing | — | 3 of 4 | "citing" turned into "Because of" |

Only one output asked the author anything, and its questions were unnecessary. A first pass disagreed between the `open_incident` hedge check and the editing check on "likely cause"; both checks now say that "likely" is stronger than the source, and `punct_draft_asides` gained a check against invented counts. The 14 affected samples were regraded and the mode-check verdicts held. One model grader and small, mixed-model samples make these counts a baseline for direction, not a rate.

## Mode guidance iteration (2026-11-11)

`results/mode_iteration_run.json` compares the skill before the mode guidance (`98d51fc`) with three revisions, on the five focus cases plus `ask_owner_gap`, three runs each. All three revisions share one rule in Preserve Meaning First and one mode table that the other sections link to. They differ only in when the editing mode asks the author.

| Condition | Editing mode asks when | Mode check passed | Asked (unneeded) |
| :-- | :-- | :-- | :-- |
| Committed | (no mode guidance) | 8 of 18 | 1 (0) |
| Candidate 1 | a needed fact is missing | 13 of 18 | 8 (3) |
| Candidate 2 | the edit cannot be done faithfully without the fact | 15 of 18 | 2 (0) |
| Candidate 3 (adopted) | the request calls for information the source lacks or contradicts, never for a fact that would only strengthen the text | 16 of 18 | 3 (see below) |

Candidate 1 asked in `open_restructure` for a fact that would only have strengthened the text. Candidate 2 stopped that, but it also stopped asking for the runbook owner in `ask_owner_gap`, a column the requested table calls for. Candidate 3 asked in all three `ask_owner_gap` runs and nowhere else. Every question it asked was about a cell the requested table needs. The grader marked two of those replies unneeded; the record notes this as a grading disagreement.

The first blind pass graded the committed skill and candidates 1 and 2 together. A separate grader then graded candidates 2 and 3, and reproduced candidate 2's 15 of 18. Every remaining mode failure in candidates 2 and 3 is in `adr`. All but one restate "no benchmark is known" as "no benchmark exists"; the exception is an added approval gate in candidate 2's first pass. Counted leniently, candidate 3 passed 18 of 18. Three runs per condition show direction, not a rate.

## Mode guidance regression (2026-11-11)

`results/mode_regression_run.json` and `results/mode_regression_scores.json` compare the skill before the mode guidance (`98d51fc`) with the adopted guidance. The run covers all scheduled cases, ceiling cases included: 17 controlled cases once and 18 challenge cases twice. Outputs were blind-graded on the rubric, the case checks, and each case's mode check.

| Measure | Before | Mode guidance |
| :-- | :-- | :-- |
| All checks passed, challenge | 24 of 36 | 28 of 36 |
| All checks passed, controlled cases outside the revised ceiling list | 3 of 11 | 8 of 11 |
| Mode check passed, all samples | 38 of 53 | 49 of 53 |
| Revised ceiling cases passed (floor) | 6 of 6 | 6 of 6 |

The controlled row counts only cases that this record showed to be discriminating. It was computed after they left the ceiling list, so treat it as weaker evidence than the challenge row. Fifteen samples passed only under the mode guidance and six only before. The previous regression, between two nearly identical skills, flipped four samples each way, so single flips are within run-to-run variation. Each of the five challenge regressions passed in the case's other repeat; `budget`, a controlled case, ran once.

Of the six samples that passed before and failed after, two are fidelity faults: an invented actor in `fresh_retry` ("we shortened") and an overstated Raft claim in `open_novice`. Four are style deductions: a throat-clearing lead-in in `budget`, a weak lead-in sentence in `open_incident`, questions repeated at the end of `open_expert`, and over-asking in `ask_owner_gap`. Candidate replies asked six times, and graders marked five of those unneeded. Four of the five are open-question lists inside an ADR or design summary, which graders were told to count as asking. The fifth is the `ask_owner_gap` disagreement described above.

## Style recovery (2026-11-12)

The mode guidance improved fidelity but cost clarity, and the pass/fail style checks did not show it. On the style suite plus the four cases that regressed (`budget`, `open_incident`, `expert_depth`, `open_expert`), graders ranking outputs side by side preferred the skill before the mode guidance (`98d51fc`) over the mode guidance 24 to 12. Both scored the same on the style checklist (30 and 31 of 36 at full style). The mode-guidance outputs were longer (median 95 words against 77) and added trailing notes to the author, placeholders, announcing sentences, and bold labels. No skill ranked last.

`results/style_iteration_run.json` records four candidates, each graded with rankings in the same pass as the old skill:

| Candidate | Change | Result |
| :-- | :-- | :-- |
| A | State each assumption once where it applies; no announcing, closing recap, or note when context settles the reading | Recovered about half the gap (mean rank 2.33 against 2.00 before and 3.00 current) |
| B | A, plus five passes: plan, write, check meaning, edit for style, recheck changed claims | Most faithful (35 of 36 mode checks) but stiffer (mean rank 2.67) |
| C | A, plus the mode table moved to [writing modes](../skills/cognitive_writing/references/writing_modes.md), consulted when a fact is missing or before asking; placeholders only where the user fills them in | Best checklist pass rate (34 of 36), mean rank 2.67 |
| D | C, plus three passes: write, check meaning, tighten (no recheck after tightening) | Tied the old skill head to head, 18 to 18, with 35 of 36 mode checks against 30; adopted |

Splitting the work into passes helped only when the last pass tightened. B's final recheck pulled wording back toward the source.

`results/style_regression_run.json` then compared D with the old skill on all scheduled suites, ceiling cases included (81 samples each), with a forced clarity preference per sample:

| Measure | Before (`98d51fc`) | D |
| :-- | :-- | :-- |
| Preferred for clarity | 29 | 52 |
| Preferred, style suite only | 10 | 18 |
| All checks passed | 54 | 61 |
| Mode check passed | 70 | 76 |
| Full style score | 65 | 68 |

The preference result (52 to 29) would arise by chance about once in seventy comparisons of equal skills (two-sided sign test, p = 0.014). The other rows point the same way but are individually within run-to-run variation. Eleven samples passed only under the old skill. Three repeat known issues: a novice Raft explanation that says a leader keeps its role only while it reaches a majority (`novice`, `open_novice`), and an adoption gate in `expert_depth`. Two are technical overclaims (`open_persuasion`, `open_plain_answer`). The other six are style deductions: three repeated points, a stacked hedge, a decorative bold sentence, and an unneeded question in `style_hidden_actors`. The ceiling case `plain_answer` failed under the old skill and left the list.

## Reviewers and a manager (2026-11-13)

Under D, one agent writes, checks its own meaning, and tightens, and whichever check runs last decides the result. This iteration tested a split: reviewers report problems without rewriting, and only a manager changes the text. A meaning reviewer sees the request, the source, and the draft. A cold reader sees only the draft and one line naming its reader and task. `results/manager_iteration_run.json` stores the candidate skill text and role briefs, every output, both review reports for each draft, the grades, and the rankings.

Three conditions ran on 13 cases where D had struggled (seven from earlier regressions and six style cases), two repeats each:

| Measure | D | Roles in one agent | Roles as subagents |
| :-- | :-- | :-- | :-- |
| All checks passed (of 26) | 11 | 13 | 21 |
| Mode check passed | 23 | 23 | 26 |
| Full style score | 15 | 14 | 21 |
| Mean clarity rank (1 is clearest) | 2.04 | 2.38 | 1.58 |
| Subagent tokens per 13-case repeat | about 56k | about 57k | about 208k |

Paired with D on the same drafts, the subagent version passed 10 samples that D failed and failed none that D passed (two-sided sign test, p = 0.002). Graders ranked it clearer in 18 of 26 samples (p = 0.076). Its meaning reviewer caught both recurring faults that appeared under D: "No throughput benchmark exists" where the facts say none is known (`adr`), and an added adoption gate (`expert_depth`). Taking the roles in one agent did not help; that agent found little to fix in its own draft and ranked less clear than D. The gain appears to come from reviewers working with less context, not from the extra steps.

Limits: the cases were chosen for D's weaknesses, with one grader per sample. The meaning reviewer's list and the graders' mode check both derive from the skill's shared rule. The orchestrator, not the writing agent, launched the subagents. The run was rebuilt from subagent transcripts after its scratch directory was cleared; the rebuilt aggregates match those reported at the time. A full regression of D against the subagent version, with a second grader on disagreements, is the next step.

### Full regression (2026-12-10)

`results/manager_regression_run.json` compared D with the subagent version on all scheduled suites, ceiling cases included (81 samples each). The subagent version's drafts are D's outputs, so each pair is a draft and its reviewed revision.

| Measure | D | Reviewers and manager |
| :-- | :-- | :-- |
| All checks passed | 58 | 69 |
| Full fidelity score | 67 | 79 |
| Mode check passed | 74 | 79 |
| Full style score | 65 | 71 |
| Preferred for clarity | 34 | 47 |

Paired, the subagent version passed 16 samples that D failed, and D passed 5 that it failed (p = 0.027). Fidelity separated most clearly: 13 samples scored full fidelity only under the subagent version and 1 only under D (p = 0.002). The clarity preference leaned the same way but could be chance (p = 0.18). Every ceiling case passed under both.

A second blind grader, with fresh labels, regraded the 21 samples where the conditions differed on the pass rule. It agreed on the winner in 15. Counting only confirmed samples, the subagent version led 12 to 3 (p = 0.035).

Two of D's five wins show a manager fault. Given a cold reader's gap, the manager filled it with material the source did not give: an EXPLAIN checklist in `plain_answer`, and an unneeded question to the author in `fresh_clear`. The other three were style deductions (a kept weak verb, a repeated request, a heavy heading). The candidate costs about 3.8 times the tokens of D.

### Adoption (2026-12-10)

`results/manager_adoption_run.json` holds three graded passes.

- **Manager fix.** A new manager rule says to fill a reviewer's gap only with what the writing mode allows, never by adding a fact, step, tool, or question the source does not give. Rerun three times on the stored drafts and reports, the manager no longer added the EXPLAIN checklist (0 of 3 runs) and added the unneeded question in 1 of 3. Its outputs ranked clearer than the old manager's (mean ranks 2.22 to 2.67 against 3.22), while still adding the novice definitions that open authoring allows.
- **Writer launching the roles, first version.** Given only the skill, a writer launched the reviewers itself and gave each role only its material. It finished each draft as manager itself, and the style gain disappeared (8 of 13 passed against 11 for the orchestrated team), as with the roles in one agent. It also skipped the two novice explanations, which it did not count as a document, edit, or decision.
- **Adopted skill.** The manager became a subagent too, and the roles apply to every draft or edit except a one-line answer. The writer used all three roles on all 13 cases. It passed 10 against 6 for D and 8 for the orchestrated team in the same pass, and kept every mode check. Its outputs ranked clearer than D's (mean rank 2.00 against 2.23; the team 1.77). An intermediate trigger, "longer than a short answer", led the writer to skip every short edit and was not graded.

The skill now keeps the write, check, and tighten passes for hosts without subagents, and [review roles](../skills/cognitive_writing/references/review_roles.md) for hosts with them. The roles cost about 3.8 times the tokens and add a few minutes per batch of replies. The unneeded question to the author (`style_hidden_actors`, `fresh_clear`) is the fault that remains.

### Self-launched full regression (2026-12-10)

`results/self_launch_regression_run.json` ran the adopted skill on all scheduled suites (81 samples), with each writer launching its own reviewers and manager, against the skill before the roles.

| Measure | Before the roles | Adopted skill |
| :-- | :-- | :-- |
| All checks passed | 62 | 70 |
| Full fidelity score | 71 | 79 |
| Mode check passed | 75 | 80 |
| Full style score | 68 | 72 |
| Preferred for clarity | 37 | 44 |

Fidelity is the gain that holds: 9 samples scored full fidelity only under the adopted skill and 1 only under the earlier one (p = 0.02). The pass difference (15 to 7, p = 0.13) and the clarity preference (p = 0.51) could be chance. A second grader on the 22 split samples agreed with the first on 12 and confirmed 9 to 3 (p = 0.15). Every ceiling case passed under both. The clarity gain of the orchestrated version did not carry over to the self-launched one.

The host allows at most 20 concurrent subagents. When seven writers ran at once, three batches could not launch their reviewers and fell back to checking their own drafts, as the skill allows; those batches were rerun one at a time. The losses under the adopted skill were scattered: an added number (`optional_learning`), text addressed to the requester inside an ADR (`adr`), over-editing a clear draft (`fresh_clear`), repetition, a preface of caveats, and undefined terms.

### Low- and high-fidelity passes (2026-12-11)

The skill now names its two ways of checking a draft. The **low-fidelity pass** is the write, check, and tighten passes done by the writer alone; the **high-fidelity pass** uses the review roles. The high-fidelity pass stays the default when subagents are available, and a request can ask for the low-fidelity pass. A failed subagent launch now falls back to the low-fidelity pass explicitly.

`results/pass_selection_run.json` checks only that writers pick the requested pass. Three cases (`expert_depth`, `fresh_clear`, `style_padded_email`) ran once unchanged and once preceded by "Low-fidelity pass, please." Counted from the writer transcripts, all three default writers launched a meaning reviewer, a cold reader, and a manager, and all three low-fidelity writers launched none. The outputs are not graded: the self-launched regression above already compares the two passes, since its control is the low-fidelity pass.

## Evicted records

- **Suite version 2 (evicted at version 6):** `luna_initial_run.json` and its scores and inputs compared no skill, the skill at `eb99b0c`, and a proposed revision on 17 controlled cases with `gpt-5.6-luna`; the [audit](history/AUDIT.md) summarizes them. `luna_run.json` and `luna_scores.json` stay, listed under the expanded Luna record, which reuses their 51 outputs. The evicted files remain in git at `2d17172`.
- **Suite version 1 (evicted at version 5):** `matched_run.json` and `initial_matched_run.json` compared no skill, the skill at `5d1aa4a`, and a revision on the original 14 controlled cases, with an unrecorded model and a rubric without the style score. No skill passed 13 of 14 and both skill versions passed 14 of 14 in each record. The result showed that the controlled cases were near ceiling, not that the skill improved writing.
