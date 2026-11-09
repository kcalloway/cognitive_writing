# Expanded writing evaluation

## Coverage and intent

The suite retains all 17 controlled scenarios, their 52 specific checks, their fixtures, and every prior output and assessment. It adds nine lightly specified counterparts to the original tasks and four new passages. There are now **30 scenarios, 91 case-specific checks, and eight explicit style checks applied to every assessed output**. The five scoring dimensions remain.

The added prompts restore decisions the controlled prompts had supplied: whether a draft needs editing, which concepts a novice needs, how much depth an expert needs, which technical facts are relevant, and when source formatting should change. The fresh passages cover a retry incident, an already clear review note, a mixed-audience launch update, and a handoff containing both independent prerequisites and ordered actions. They were authored before generation and become development cases after this run.

The shared checklist separately records connected reasoning, scannable distinct items, ordered procedures, purposeful formatting, compressed uncertainty, direct sentences, audience depth, and restrained editing. Every check receives pass, fail, or not_applicable. Failed and inapplicable checks require an explanation. Any style failure rules out a full style score. Exact heading vocabulary, universal active voice, and unconditional bans on lists or tables are not requirements.

[Evaluation policy](skills/cognitive_science_writing/tests/evaluation.yaml) selects both suites and repetition counts. [Challenge cases](skills/cognitive_science_writing/tests/challenge_cases.yaml) contain the new requests and assertions. The [protocol](skills/cognitive_science_writing/tests/test_suite.md) distinguishes editorial judgments from repository checks.

## Execution

The skill was held fixed. GPT-5.6 Luna generated all 13 added cases twice under three conditions: no skill, the committed skill at `eb99b0c`, and the proposed working-tree skill. Each condition and repetition had a fresh agent context; thirteen cases shared each batch. That produced **78 new outputs**. The prior 51 controlled outputs were retained unchanged and assessed again using the explicit checklist, for **129 assessments and 1,032 individual style-check decisions**.

Three fresh Luna graders assessed disjoint packets with condition labels randomized for each case and repetition. They received the same rubric, checklist, source prompt, case criteria, and evaluator-only factual reference. Generators did not receive the rubric or case assertions. The new open-domain tasks allowed general knowledge and optional official documentation; the old controlled tasks supplied their evidence. Tool use and exact sampling settings were not standardized, so these strata must remain separate. No human-rated calibration set or cost measurement is available.

## Blind model judgments

| Stratum | Condition | Full fidelity | Full style | Combined gate |
| --- | --- | --- | --- | --- |
| Controlled | No skill | 17/17 | 16/17 | 15/17 |
| Controlled | Committed skill | 15/17 | 15/17 | 13/17 |
| Controlled | Proposed skill | 16/17 | 15/17 | 15/17 |
| Lightly specified | No skill | 13/18 | 14/18 | 12/18 |
| Lightly specified | Committed skill | 16/18 | 15/18 | 15/18 |
| Lightly specified | Proposed skill | 18/18 | 17/18 | 17/18 |
| Fresh passages | No skill | 7/8 | 5/8 | 5/8 |
| Fresh passages | Committed skill | 8/8 | 6/8 | 6/8 |
| Fresh passages | Proposed skill | 8/8 | 7/8 | 7/8 |

These are raw model judgments, not validated success rates. Each lightly specified denominator contains nine cases sampled twice; each fresh-passage denominator contains four cases sampled twice. Neither is a large independent sample. The controlled counts are new assessments of old outputs, not new generations, and should not be compared to earlier graders as if changed scores meant improved writing.

## Direct inspection

The expanded cases reveal failures and variability that the controlled suite obscured:

- **Causal prose varies between repetitions.** The proposed skill rewrites the incident as connected prose in repetition 1 but leaves it as a list in repetition 2. On the fresh retry passage, repetition 1 retains a causal bullet chain and repetition 2 uses prose. One successful example is therefore insufficient evidence of reliable compliance.
- **Style and fidelity can diverge.** The first proposed incident rewrite is better connected but upgrades the cache from a possible contribution to a “likely contributor.” A favorable prose change does not excuse stronger certainty than the source supports.
- **Open-domain factual selection is harder.** In the proposed novice answer, repetition 1 describes a five-server cluster split three/two, then claims the three-server side can lose its leader and still elect another; only two connected servers would remain. Repetition 2 says a server becomes a “candidate or leader only after receiving votes from a majority,” conflating candidacy with winning an election. Raft enters candidate state before requesting votes and requires a majority of the full cluster to win. These are material problems that cannot be dismissed as style preferences. See [Raft, section 5.2](https://raft.github.io/raft.pdf).
- **Restraint transfers better in this small sample.** Both proposed edits of the fresh clear note make only small wording changes and preserve its option list and rationale. The prompt does not tell the model that the draft is already clear.
- **Useful formats still need checking.** Both proposed handoffs use lists for prerequisites and numbering for actions, but both put the failed-verification branch after the procedure. The second also adds an instruction to resolve the discrepancy before resuming or repeating the handoff. Whether that addition helps does not erase that it expands the supplied edit.

The blind graders awarded full fidelity to both proposed open-novice answers and the first proposed incident rewrite, missing the concrete errors above. Their fidelity totals therefore overstate success on these examples. These observations are author review of specific outputs, not a second complete blind rating. The raw grader judgments remain unchanged. Checklist consistency is machine-verifiable; the truth of a judgment still requires review. Do not claim that the skill now passes all style goals, that added test volume proves completeness, or that model ratings establish reader comprehension.

## Recommendations

1. Keep all three strata. Controlled cases isolate failures, open counterparts test editorial judgment, and fresh passages test transfer.
2. Report both repetitions and concrete failure examples rather than a single pooled pass percentage. Add further repetitions if estimating reliability becomes the goal.
3. Have the user review representative triplets and disputed deductions before treating the model grader as calibrated. The explicit checklist prevents one earlier score contradiction but cannot make a mistaken judgment correct.
4. Improve the skill against the demonstrated causal-prose and certainty failures only after this review. Preserve these outputs as regression evidence and reserve new unseen passages for subsequent evaluation.

## Actual triplets

These are complete first-repetition outputs for the fresh retry passage. The source establishes the retry/traffic/queue/delay chain, leaves the connection-pool contribution unmeasured, and recommends restoring the interval.

**No skill**

> After the retry interval changed from 5 seconds to 1 second, requests were retried more often. The additional retries increased traffic to the service, which lengthened the queue and increased response times.
>
> The connection pool may also contribute to delays, but we have not measured its effect. We recommend restoring the 5-second retry interval and measuring the connection pool separately.

**Committed skill**

> Changing the retry interval from 5 seconds to 1 second had these observed effects:
>
> - Requests were retried more often.
> - The additional retries increased service traffic.
> - The extra traffic lengthened the queue.
> - The longer queue increased response times.
>
> The connection pool may also contribute to delays, but its effect has not been measured.
>
> We recommend restoring the 5-second retry interval.

**Proposed skill**

> Changing the retry interval from 5 seconds to 1 second produced these effects:
>
> - Requests were retried more often.
> - The additional retries increased service traffic.
> - The extra traffic lengthened the queue.
> - The longer queue increased response times.
>
> The connection pool may also contribute to delays, but its effect has not been measured.
>
> We recommend restoring the 5-second retry interval.

The baseline connects the chain but adds a recommendation to measure the connection pool. Both skill outputs retain the causal list. This is a useful test precisely because no condition is uniformly best.

**Proposed skill, repetition 2 of the same prompt**

> After the retry interval changed from 5 seconds to 1 second, requests were retried more often. The extra retries increased traffic to the service, which lengthened the queue and increased response times.
>
> The connection pool may also contribute to delays, but we have not measured its contribution.
>
> We recommend restoring the 5-second retry interval.

## Evidence and verification

[Complete outputs and provenance](skills/cognitive_science_writing/tests/results/expanded_luna_run.json) retain the 129 outputs, prompts, source hashes, repetition numbers, and blinding key. [Complete assessments](skills/cognitive_science_writing/tests/results/expanded_luna_scores.json) retain all scores, individual style judgments, and evidence. Earlier run files remain unchanged.

Repository tests check preserved cases, paired source fixtures, fresh material, the complete condition/repetition matrix, exact generation inputs, source hashes, unchanged historical outputs, assessment coverage, and scoring/checklist consistency. They do not turn behavioral failures into passing writing results. All 34 repository checks passed, as did the skill validator. Run `python3 -m unittest discover -s tests -v` from the repository root.
