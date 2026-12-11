# Revision Issues

Issues that may call for a change to the skill, its tests, or the evaluation method. Each entry says what we saw, where the evidence is, and what would resolve it. Results and methods themselves live in [the test suite notes](../evaluation/test_suite.md); this file tracks only what is still open.

**Status values:** *open* (needs a decision or a change), *watch* (seen once; act if it recurs), *planned* (agreed, not started), *deferred* (agreed to wait).

| # | Issue | Area | Status |
| :-- | :-- | :-- | :-- |
| 1 | "Not known" restated as "does not exist" | Skill guidance | open |
| 2 | When editing mode should ask about blank fields | Skill guidance and case check | open |
| 3 | Added benefits in persuasive writing | Skill guidance | open |
| 4 | Added approval gates | Skill guidance | open |
| 5 | Invented actor in an edit | Skill guidance | watch |
| 6 | Simplification that overstates for novices | Skill guidance | open |
| 7 | Lead-ins and repetition | Skill guidance | watch (mostly fixed) |
| 8 | Graders count in-document open questions as asking | Evaluation method | open |
| 9 | Comma-pair check stricter than the rule it tests | Case check | open |
| 10 | Generator instructions differ between regression records | Evaluation method | open |
| 11 | Harder challenge cases | Test suite | planned |
| 12 | Two-turn harness with a simulated author | Test harness | deferred |
| 13 | Single grader and small samples | Evaluation method | open |
| 14 | Pass/fail style checks missed a clarity regression | Evaluation method | resolved |
| 15 | Separate reviewers and a manager | Skill guidance | adopted |

## Skill guidance

### 1. "Not known" restated as "does not exist"

**Seen:** the last recurring `adr` fault under the mode guidance. The facts say "No throughput benchmark or rollout owner is known"; outputs write "No throughput benchmark exists" or "No rollout owner has been assigned". It caused every candidate 3 mode failure in `results/mode_iteration_run.json` (2 of 18), and candidate 2's in the second grading pass.

**Why it matters:** "not known to the writer" and "does not exist" are different claims. A reader may act on the second, for example by commissioning a benchmark that already exists.

**Possible revision:** add a clause to the shared rule in Preserve Meaning First: report the state of knowledge the source gives, not the state of the world. Rerun `adr` three times per condition. Watch that the clause does not make outputs hedge facts the source states plainly.

### 2. When editing mode should ask about blank fields

**Seen:** in `ask_owner_gap`, candidate 3 asked about every blank cell in the requested table (schema owner, load-test owner, backfill status). Graders in both records marked those questions unneeded; only the runbook owner, which the note itself flags ("Someone needs to update the runbook"), counted as needed. The full regression scored one of these replies down for over-asking.

**The question:** the user requested an owner column for every row, so under the current rule each blank owner is "information the request calls for". The graders read the request more narrowly: ask about gaps the source signals as open, and mark other blanks "not stated".

**Possible revision:** decide which reading we want, then align `references/writing_modes.md` (Editing row) and `ask_owner_gap` check 3 to it. The case check and the guidance currently disagree, so one of them has to move.

### 3. Added benefits in persuasive writing

**Seen:** `persuasion` failed under both the old skill and the mode guidance in `results/mode_regression_run.json`. Both added benefits the evidence did not give: low cost, an isolation benefit, a role for the ORM. `open_persuasion` showed the same pattern under the old skill.

**Why it matters:** persuasion pulls toward stronger claims, which is the direction the shared rule forbids. The supplied-facts mode does not say how to argue persuasively from limited evidence.

**Possible revision:** add a sentence or example to the supplied-facts row: argue from the supplied evidence and state any further benefit as something to test. Confirm on `persuasion` and `open_persuasion` with several runs.

### 4. Added approval gates

**Seen:** "needs to be verified before the move is approved" (candidate 2, `adr`, `mode_iteration_run.json`), and "Unresolved before approval" (old skill, `adr__1`, `mode_regression_run.json`). These are less frequent under the mode guidance, but they persist.

**Recurred** in `results/style_regression_run.json`: "Before adopting the index" (`expert_depth__1`) adds an adoption gate and status the facts do not give. The shared rule already names "gate", so a fix would need an example, not a new rule.

### 5. Invented actor in an edit

**Seen:** "After **we** shortened the retry interval" where the source says "the retry interval changed" (`fresh_retry__2`, candidate, `mode_regression_run.json`). The other repeat passed. The source's "Our recommendation" makes "we" a plausible reading, which is why this is a watch item.

**Act if:** invented actors recur in `fresh_retry`, `implicit_actor`, or `unknown_actor`. The shared rule already forbids inventing actors, so recurrence would point to a missing example in the editing guidance.

### 6. Simplification that overstates for novices

**Seen:** "it stays leader only as long as it keeps in contact with a majority" (`open_novice__1`, candidate, `mode_regression_run.json`). This overstates Raft: a cut-off leader keeps believing it is leader. The other repeat passed. An earlier record had the opposite novice fault (undefined Raft terms).

**Recurred** in `results/style_regression_run.json`: `open_novice__1` again says a leader "keeps its job only while it can reach a majority", and `novice__1` opens with a claim the facts do not make. `open_plain_answer` and `open_persuasion` show the same pattern for experts (every sort reads all rows; type checking catches every query). **Possible revision:** in Fit the Reader, simplify by omitting detail, never by stating a stronger or more general rule than the true one.

### 7. Lead-ins and repetition

**Seen** under the mode guidance in `mode_regression_run.json`:
- a throat-clearing lead-in ("I want to be direct about them", `budget__1`);
- a weak lead-in sentence ("The suspected mechanism is as follows.", `open_incident__2`);
- questions repeated at the end (`open_expert__2`);
- the known/unknown split restated (`expert_depth__1`).

**Possible cause:** the guidance now asks writers to state assumptions and open questions, and they may be announcing or repeating them. **Outcome:** the style recovery (see issue 14) removed most of it. In the style regression, the remaining deductions were three repeated points, a stacked hedge, and a decorative bold sentence. **Act if:** repetition recurs in the next full run.

## Tests and evaluation method

### 8. Graders count in-document open questions as asking

**Seen:** four of the five "unneeded" questions in `mode_regression_run.json` are open-question lists inside an ADR or design summary (`open_adr`, `open_expert`). The grader instructions said to count "lists open questions for them" as asking. For open authoring, such a list is part of the document, not a question to the user.

**Possible revision:** in the grading instructions and the `modes.note` in `evaluation.yaml`, separate questions addressed to the user from open items that belong in the deliverable. Note that this changes a grading section of `evaluation.yaml`, which the regression record hashes, so it needs a snapshot of that section.

### 9. Comma-pair check stricter than the rule it tests

**Seen:** `punct_draft_asides` check 2 fails "A fix for the resampler, which applies a low-pass filter before scaling, has been drafted" in many runs of every condition, including the committed skill. The [punctuation rule](../skills/cognitive_writing/references/punctuation_for_structure.md) allows commas for a short aside with no other commas nearby, which this sentence arguably meets.

**Possible revision:** either narrow the check to comma pairs that actually collide with nearby commas, or tighten the rule. Right now the check measures a stricter standard than the skill teaches.

### 10. Generator instructions differ between regression records

**Seen:** `claude_regression_run.json` told generators to write only the deliverable. `mode_regression_run.json` told them to write the complete reply, so they could ask questions. Both records note this.

**Possible revision:** fix one generator instruction in `test_suite.md` and use it for all future runs. "Complete reply" is the one that can measure asking.

### 11. Harder challenge cases

**Status:** step 3 of the agreed order, not started. The challenge suite separates conditions better than the controlled cases, but only a few cases (`adr`, `open_incident`, `open_restructure`, `persuasion`) drive most of the differences.

**Next:** draft cases that target the open issues above, such as unknown-versus-absent facts, persuasion from thin evidence, and requested fields the source leaves blank. They would become suite version 6.

### 12. Two-turn harness with a simulated author

**Status:** deferred. Single-turn runs show whether a reply asks, but not whether the writer waits for the answer or uses it. Revisit if issue 2 or other asking behavior needs that evidence.

### 13. Single grader and small samples

**Seen:** most records use one grader per sample and one to three runs per condition. The previous regression flipped four samples each way between two nearly identical skills. The one agreement check, a second grader on candidate 2, matched on the mode check (15 of 18) but disagreed on whether asking was needed.

**Possible revision:** for decisions that rest on a few samples, add a second grader or more repeats on the focus cases, and report agreement.

### 14. Pass/fail style checks missed a clarity regression

**Seen:** after the mode guidance, both skill versions scored about the same on the style checklist (30 and 31 of 36 at full style). But graders ranking outputs side by side preferred the older skill 24 to 12. The checklist almost always scores 2, so it can catch a break but not a decline.

**Resolution:** style comparisons now include a blind side-by-side ranking or forced preference per sample, recorded with the grades (`results/style_iteration_run.json`, `results/style_regression_run.json`). The adopted guidance won that comparison 52 to 29 against the older skill (see the style recovery section of the test suite notes). Keep the preference in every future regression; the checklist stays as the floor.


### 15. Separate reviewers and a manager

**Seen:** in `results/manager_iteration_run.json`, reviewer subagents (a meaning reviewer with the source, a cold reader with only the draft) and a manager that alone rewrites raised all-checks passes from 11 to 21 of 26 over the adopted skill, and ranked clearer in 18 of 26. It fixed issues 1 and 4 where they appeared. The same roles taken by one agent did not help. Cost was about 3.7 times the tokens.

**Full regression** (`results/manager_regression_run.json`): over all 81 scheduled samples, the subagent version passed 69 against 58 (16 to 5 paired, p = 0.027), and a second grader confirmed 12 to 3 on the samples that split. The manager twice filled a gap the cold reader named with material the source did not give (an added EXPLAIN checklist in `plain_answer`, an unneeded question in `fresh_clear`).

**Adopted** (`results/manager_adoption_run.json`): the manager rule now forbids filling a gap with new material, the manager is a subagent too, and the roles apply to every draft or edit except a one-line answer when subagents are available. A writer given only the skill launched all three roles on every case and passed 10 of 13 against 6 for the committed skill.

**Full regression** (`results/self_launch_regression_run.json`): with writers launching their own roles, fidelity improved (9 to 1 paired, p = 0.02), while the pass rate (70 against 62) and clarity gains were not confirmed by the second grader. Hosts cap concurrent subagents (20 here), so parallel writers can fall back to self-checking. The skill now names this the low-fidelity pass and uses it when a launch fails or the user asks for it (`results/pass_selection_run.json`).

**Still open:** the unneeded question to the author recurs under the roles (`style_hidden_actors`, one of three manager runs on `fresh_clear`); see issue 2. The adoption rests on one self-launched run of 13 cases; the next full regression should use the self-launched skill.
