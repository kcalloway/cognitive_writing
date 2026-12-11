# Cognitive Writing

An agent skill for drafting and editing explanatory, technical, and decision-oriented prose. It makes writing clearer for its reader while keeping what the writing claims (it shouldn't add facts, drop conditions, or turn a hedge into a certainty).

The guidance draws on [research on reading comprehension](skills/cognitive_writing/research/cognitive_science_for_clear_writing.md) and on [editorial practice](skills/cognitive_writing/research/qualitative_best_practices.md). Where the two conflict, the research takes precedence, and the [deviations](skills/cognitive_writing/research/deviations_from_research.md) file records each place the skill goes beyond the evidence.

## Example

Asked to "tighten this update for the team channel":

> I want to be upfront and transparent that these results are preliminary. In our staging test, which, to be clear, was only staging, the new compression setting appears to have possibly reduced payload size by about 30%. It's worth noting again that this was staging and production traffic could differ. We also saw, though again this is just staging, a CPU increase of roughly 5% on the encoder hosts. To reiterate, none of this has been verified in production, so please treat these numbers with appropriate caution and keep in mind they are not final.

The skill's output in the latest test run:

> Preliminary staging results for the new compression setting: payload size appears to have dropped by about 30%, and CPU on the encoder hosts rose by roughly 5%. None of this has been verified in production, where traffic could differ, so treat these numbers as provisional.

The staging caveat now appears once and covers both numbers, and the stacked hedge ("appears to have possibly") is cut down to "appears".

## What it does

The core rule is **preserve meaning first**: a rewrite may not invent actors, drop conditions, upgrade hedges, turn coincidence into cause, or add requirements and plans. What the writer may rely on depends on the kind of work (writing on an open topic, writing from supplied facts, or editing someone else's draft), and so does what to do when a needed fact is missing.

Within that constraint, the skill fits depth to the reader (novice, expert, or mixed) and format to the task, e.g. finding a fact, following steps, making a decision, or evaluating an argument. At the sentence level it makes actors and relations explicit, keeps references unambiguous, compresses stacked hedges, and uses punctuation to mark structure the reader can't infer.

It works in passes: write, check meaning, then tighten. Tightening comes last because checking accuracy tends to leave the text padded with caveats (in testing, a variant that rechecked meaning after tightening was more faithful but read stiffer).

It is not a fact-checker or a substitute for subject-matter research.

## Low- and high-fidelity passes

The checking can be done in one of two ways:

| Pass | Who checks the draft | Cost |
| :-- | :-- | :-- |
| Low fidelity | The writing agent checks its own draft for meaning, then tightens it. | One agent |
| High fidelity | Three subagents. A meaning reviewer compares the draft with its source, a cold reader sees only the draft and its intended reader, and a manager that did not write the draft decides what to change. | About four times the tokens |

When the host can run subagents (Claude Code can), the high-fidelity pass is the default for everything except a one-line answer. In a full test it cut unsupported claims: 79 of 81 samples kept full fidelity, against 71 for the low-fidelity pass. Its effect on clarity was too small to measure.

To choose a pass, say so in the request:

```text
Low-fidelity pass, please. Tighten this update for the team channel: ...
```

Asking for a high-fidelity pass applies it to a one-line answer too. The skill falls back to the low-fidelity pass when the host cannot run subagents or a launch fails, for example because too many subagents are already running.

## Install

**Claude Code** (as a plugin):

```text
/plugin install cognitive-writing --marketplace kcalloway/cognitive-writing
```

On Claude Code versions before 2.1.275, add the marketplace first:

```text
/plugin marketplace add kcalloway/cognitive-writing
/plugin install cognitive-writing@cognitive-writing
```

**Other agents** (Codex, Cursor, and others that read skills):

```sh
npx skills add kcalloway/cognitive-writing
```

**Manual:** copy `skills/cognitive_writing/` into your host's skills directory, such as `~/.claude/skills/`. For claude.ai, zip that directory and upload it as a custom skill.

The host loads the skill for writing and editing requests that match its description. In Claude Code you can also call it directly as `/cognitive-writing:cognitive-writing`.

## Repository layout

| Path | Contents |
| :-- | :-- |
| `skills/cognitive_writing/` | The skill: `SKILL.md`, the reference guides it loads when needed, and the research it is based on. Only this directory is installed. |
| `evaluation/` | Behavioral test cases, fixtures, grading policy, and recorded runs. [test_suite.md](evaluation/test_suite.md) describes the protocol and every result. Reports on the earliest runs are in `evaluation/history/`. |
| `tests/` | Python checks for the skill's assets and the integrity of recorded runs. |
| `project_management/` | [Open issues](project_management/revision_issues.md) being considered for future revisions. |

## How it was tested

The evaluation suite has 49 cases: 17 controlled cases, 18 challenge cases (open prompts and fresh passages), and 14 style cases. The style cases come from a [taxonomy](evaluation/style_cases.yaml) of 30 faults named in the research or in the skill's style rules, and every fault has at least one case. The model writing the outputs never sees the rubric. Graders score each output blind on fidelity, task fit, comprehensibility, economy, and style, then compare the versions' outputs side by side for clarity.

The latest full run compared the current skill with an earlier version on 81 paired samples. Graders preferred the current skill's output for clarity 52 times and the earlier version's 29 times (sign test, p = 0.014). The current skill's outputs passed every check in 61 samples, against 54 for the earlier version. The [test suite notes](evaluation/test_suite.md) give the details, including what failed and the known limits: one model family, mostly one grader per sample, and no tests with human readers.

To run the structural and record-integrity checks (Python 3.10 or later):

```sh
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests -v
```

These checks confirm that assets exist, links resolve, and recorded runs match the files they were made from. They do not call a model or judge writing quality. To run a behavioral comparison, follow the protocol in [test_suite.md](evaluation/test_suite.md).

## License

[MIT](LICENSE)
