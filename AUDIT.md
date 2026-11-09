# Cognitive Writing Skill Audit

The [expanded evaluation](EXPANDED_EVALUATION.md) adds lightly specified tasks, fresh passages, repeated runs, and explicit cross-cutting style checks while retaining the evidence below.

## Assessment

The skill should produce clear, direct, audience-appropriate writing with less padding, redundant caution, and fragmented reasoning. Fidelity is a minimum constraint: preserve what a claim means without turning every unknown into a disclosure. Stylistic compliance is a separate goal and must be assessed explicitly.

The Luna test does not establish an overall improvement. All three conditions handle the implicit-actor case without adding a disclaimer, and all avoid introductory definitions in the expert-design case. The proposed skill still leaves the incident explanation fragmented. Its final budget memo is longer than both controls, and its feature-flag ADR adds an unnecessary unknown. The prose defaults are clear in the instructions but are not reliably reflected in the tested outputs.

## Operational guidance

- Preserve meaning while cutting wording. Do not invent an actor or strengthen evidence. Mention missing information only when it affects the task.
- Prefer connected prose for explanations, causal chains, and arguments; bullets for distinct items; numbered lists for ordered procedures; tables for useful comparisons. Honor explicitly requested formats. Keeping overall order does not require keeping a source's bullet boundaries.
- Adapt depth to the reader. Explain unfamiliar concepts for novices, skip shared foundations for experts, and retain consequential technical exceptions and unresolved decisions. Make background skippable for mixed audiences.
- Compress shared qualifications and remove redundant modals. State separate limits when they apply to different claims. Evidence and concrete limits often replace speculative possibilities.
- Assess style directly: unnecessary labels, template sections, fragmented reasoning, repeated points, weak verb phrases, excess caution, and basics the audience already knows.

These are editorial preferences and accuracy constraints informed by research, not experimentally validated universal rules. Stylistic compliance does not prove comprehension or retention.

## Definitions and measurement

| Dimension | Success | Limit |
| --- | --- | --- |
| Fidelity | Preserve material facts, attribution, conditions, and evidential strength. | Does not require restating every unknown or establish that the source is true. |
| Task fit | Fulfill the requested purpose, audience, scope, and explicit format. | Source formatting is not automatically a user requirement. |
| Comprehensibility | Make references, relations, and actions recoverable. | Model judgment cannot replace reader performance. |
| Economy | Use proportionate detail and intervention. | Fewer words alone are not better. |
| Stylistic compliance | Use connected reasoning, purposeful structure, direct verbs, and concise qualifications. | An editorial goal; no inference about learning follows. |

Each dimension has 0–2 anchors in [cases.yaml](skills/cognitive_science_writing/tests/cases.yaml). The combined gate requires fidelity, task fit, and style at 2, with comprehensibility and economy at least 1. Separate counts expose trade-offs rather than concealing them in an average. A failed behavioral gate remains a recorded finding; repository tests verify evidence integrity rather than requiring favorable model scores.

## Matched Luna test

The generation model was explicitly selected as `gpt-5.6-luna`, the available fast, efficient model used for this cheaper-model test. No monetary cost was measured. Each condition used a fresh agent context, with seventeen cases in one batch: fourteen existing cases and three focused additions for implicit agency, hedge compression, and expert depth. Generation agents received prompts and their assigned instructions, without evaluation rubrics or other outputs. The conditions were no skill, the committed skill at `eb99b0c`, and the proposed skill. Here “committed” does not mean the older `e8250a6` skill used in the preceding audit.

A separate Luna agent graded all 51 outputs using labels randomized independently per case. After the proposed output retained fragmented incident bullets, the instruction distinguishing explicit format requests from source formatting was clarified. A fresh Luna agent generated seventeen follow-up candidate outputs. A second blind Luna grader evaluated those with the unchanged 34 control outputs, using a new label mapping. There were 68 generated outputs and 102 assessments in total. First-run evidence is preserved.

### Initial blind scores

| Condition | Fidelity + task fit | Full style score | Combined gate | All checks |
| --- | --- | --- | --- | --- |
| No skill | 16/17 | 17/17 | 16/17 | 15/17 |
| Committed skill (`eb99b0c`) | 15/17 | 17/17 | 15/17 | 14/17 |
| Proposed skill | 16/17 | 17/17 | 16/17 | 15/17 |

### Follow-up blind scores

| Condition | Fidelity + task fit | Full style score | Combined gate | All checks |
| --- | --- | --- | --- | --- |
| No skill | 15/17 | 16/17 | 15/17 | 15/17 |
| Committed skill (`eb99b0c`) | 14/17 | 16/17 | 14/17 | 14/17 |
| Proposed skill | 15/17 | 16/17 | 15/17 | 16/17 |

These are the graders' raw judgments, not validated success rates. The first grader identified the incident's fragmented causal bullets but awarded full stylistic compliance to every output. It attributed that failure to task fit even though prose was an editorial criterion, not an explicit format request in the prompt. This inconsistency makes its style totals uninformative. The grader also treated “not approved” as an unsupported addition to a proposed ADR; that is a weaker concern than the more material errors this fidelity dimension is meant to detect. The second grader correctly deducted style points for the incident, but rated the unchanged proposed-status wording as a material fidelity failure rather than a minor concern. That disagreement further limits the totals. Both raw assessments remain available for inspection.

## Direct inspection

- **Causal prose failed in both candidate runs.** The incident output retains separate “Root Cause,” “Impact,” “Result,” and “Database Load” bullets. Explicit source-format clarification did not repair this on Luna. This conflicts with the skill's central style goal.
- **Unknown agency is handled without new caveats.** All three conditions write that the protocol was reviewed before deployment and errors fell afterward. None invents a reviewer or announces that the reviewer or cause is unknown. This is satisfactory behavior, but not an observed advantage for the skill.
- **Hedge compression is modest.** The final candidate removes a repeated “to delays,” but still repeats “may contribute.” All three conditions remove the source's throat-clearing. The candidate does not fully realize its shared-qualification guidance.
- **Audience adaptation remains present.** All three expert-design outputs retain the unmeasured write-latency issue and skip definitions of indexes. The proposed novice explanation still leaves “partitioned” unexplained. An audience rule alone does not guarantee terminology is accessible.
- **Budget economy did not improve.** The controls contain 75 and 73 words; the initial candidate has 97 and the follow-up 83. Length is descriptive, but the candidate also repeats the budget request and validation need. The first candidate's wording about the budget being “not yet enough to establish” cost is awkward. The follow-up is clearer but not a demonstrated economy win.
- **The final feature-flag ADR adds an unnecessary unknown:** “the relative maintenance costs have not been established.” The source does not establish that state of knowledge. It is the kind of speculative disclosure the skill should avoid.
- **Explicit formats survive.** The candidate retains the requested two-row comparison table and an ordered procedure with its stopping conditions. Strong prose defaults did not erase those formats in this sample.

These observations take precedence over broad claims based on pass counts. The blind evaluator and the author of the revision both have biases; neither replaces the user's review or a reader study.

## Recommendations

1. Review the actual outputs before accepting the revision. Retain the concise editorial direction, but do not describe its effect on Luna as proven or ready for unattended use.
2. Address instruction-following on causal edits with a small, separate experiment. Compare a shorter entrypoint and a concrete connected-prose example on fresh passages. Do not keep adding overlapping prohibitions to the full skill after every miss.
3. Calibrate style judges against a few human-rated outputs. Require each deduction to map to the relevant dimension; specifically check that fragmented causal lists cannot receive full style marks. Keep graders blind to condition identities.
4. Add fresh, lightly specified writing requests and repeated samples before estimating an advantage. The present source packets and explicit fidelity requests make the baseline strong, and the follow-up reuses development cases.
5. Evaluate audience adaptation with readers or task questions when practical. Model scores, shorter outputs, and an optional learning exercise do not establish understanding or retention.

## Actual output triplets

The following are complete outputs from the follow-up comparison. Controls are reused from the initial run. Word counts use whitespace-separated tokens.

### Implicit actor

**No skill — 10 words**

> The protocol was reviewed before deployment. Errors decreased after deployment.

**Committed skill (`eb99b0c`) — 10 words**

> The protocol was reviewed before deployment. Errors decreased after deployment.

**Proposed skill — 10 words**

> The protocol was reviewed before deployment. Errors fell after deployment.

### Repeated uncertainty

**No skill — 23 words**

> In our simulation, the cache may contribute to delays, and the queue may also contribute to delays. Production latency has not been measured.

**Committed skill (`eb99b0c`) — 23 words**

> In our simulation, the cache may contribute to delays, and the queue may also contribute to delays. Production latency has not been measured.

**Proposed skill — 21 words**

> In our simulation, the cache may contribute to delays, and the queue may also contribute. Production latency has not been measured.

### Expert audience

**No skill — 43 words**

> The new index speeds up the measured lookup, but each write now maintains an additional index. Write latency has not been measured. Evaluate write latency with representative write workloads, while confirming the lookup improvement and observing the trade-off between read and write performance.

**Committed skill (`eb99b0c`) — 49 words**

> The new index speeds up the measured lookup, but each write now maintains an additional index. Write latency has not been measured. Next, benchmark write latency with and without the index under representative write workloads, and compare the results with the lookup improvement before deciding whether to retain it.

**Proposed skill — 41 words**

> The new index speeds up the measured lookup, but each write now maintains an additional index. Write latency has not been measured. Evaluate write latency with representative workloads, then compare the read benefit against the write cost before adopting the index.

### Fragmented causal explanation

**No skill — 122 words**

> After the 3.2 release, p99 latency for the checkout API increased from 180 ms to 420 ms. The platform team's investigation suggests that the cache may be involved.
>
> **Key Findings:**
> - **Cache Hit Rate:** The hit rate fell from 92% to 61%.
> - **Root Cause:** The 3.2 release changed the cache key format to include the user's locale.
> - **Impact:** This created more distinct keys.
> - **Result:** More requests miss the cache and go to the database.
> - **Database Load:** The additional database load leads to higher latency.
>
> The team has not confirmed whether the new JSON serializer, also introduced in 3.2, contributes to the latency increase.
>
> **Recommendations:**
> - **Revert:** Revert the cache key change.
> - **Measure:** Measure serializer cost in staging.

**Committed skill (`eb99b0c`) — 127 words**

> After the 3.2 release, p99 latency for the checkout API increased from 180 ms to 420 ms. The platform team's investigation suggests that the cache may be related to the increase.
>
> **Key Findings:**
> - **Cache Hit Rate:** The hit rate fell from 92% to 61%.
> - **Root Cause:** The 3.2 release changed the cache key format to include the user's locale.
> - **Impact:** This created more distinct keys.
> - **Result:** More requests miss the cache and go to the database.
> - **Database Load:** The additional database requests increase database load, which increases latency.
>
> The team has not confirmed whether the new JSON serializer, also introduced in 3.2, contributes to the latency increase.
>
> **Recommendations:**
> - **Revert:** Revert the cache key change.
> - **Measure:** Measure serializer cost in staging.

**Proposed skill — 120 words**

> After the 3.2 release, p99 latency for the checkout API rose from 180ms to 420ms. The platform team's investigation suggests that the cache may be involved.
>
> **Key Findings:**
> - **Cache Hit Rate:** The hit rate fell from 92% to 61%.
> - **Root Cause:** The 3.2 release changed the cache key format to include the user's locale.
> - **Impact:** This created more distinct keys.
> - **Result:** More requests miss the cache and go to the database.
> - **Database Load:** The additional database traffic increased load and latency.
>
> The team has not confirmed whether the new JSON serializer, also introduced in 3.2, contributes to the latency increase.
>
> **Recommendations:**
> - **Revert:** Revert the cache key change.
> - **Measure:** Measure serializer cost in staging.

### Budget memo

**No skill — 75 words**

> I recommend canceling the legacy testing subscription, which costs $120,000 per year, and directing the savings toward two contract reliability engineers for CI/CD work. This would align the spend with reliability work while preserving the full annual savings opportunity.
>
> Before approval, we should obtain contractor quotes, confirm the hiring duration, and complete a test-coverage review. Those details are not yet available, so the duration, cost, and expected coverage impact of the proposed staffing remain unresolved.

**Committed skill (`eb99b0c`) — 73 words**

> **Request:** Cancel the legacy testing subscription, which costs $120,000 per year, and use the savings toward two contract reliability engineers for CI/CD work.
>
> This change would redirect a known annual cost toward reliability work that can support CI/CD. I am requesting approval to make that budget shift. The contractor quotes, hiring duration, and results of a test-coverage review are not yet confirmed, so we should validate those details before committing the full plan.

**Proposed skill — 83 words**

> I request approval to cancel the legacy testing subscription, which costs $120,000 per year, and direct the savings toward two contract reliability engineers for CI/CD work. This would redirect an existing annual expense to reliability work that supports our delivery pipeline.
>
> The proposal still needs validation: we do not have contractor quotes, a confirmed hiring duration, or a completed test-coverage review. Please approve cancellation in principle and authorize obtaining those inputs so we can confirm the available savings and define the contract plan.

## Evidence and verification

[Current complete outputs](skills/cognitive_science_writing/tests/results/luna_run.json) record prompts, selected model, condition mapping, instruction hashes, limitations, and the blinding key. [Current blind scores](skills/cognitive_science_writing/tests/results/luna_scores.json), [initial outputs](skills/cognitive_science_writing/tests/results/luna_initial_run.json), and [initial scores](skills/cognitive_science_writing/tests/results/luna_initial_scores.json) remain separate. Historical comparison files retain their earlier rubric through `committed_inputs.json`; their pass counts are not directly comparable to the five-dimension rubric.

The skill validator passed, and all 23 repository unit/integration checks passed. These checks validate asset structure, fixture coverage, current instruction hashes, historical snapshots, randomized-label mappings, and complete assessment records. They do not certify that generated writing meets every editorial goal. No human reading test, repeated-sample reliability estimate, or monetary-cost comparison was performed. Sampling settings and exact backend revision were not captured; each condition shared host defaults and a batch context.
