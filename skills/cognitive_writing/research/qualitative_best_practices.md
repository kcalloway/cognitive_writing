# Qualitative Best Practices (Working Notes)

Status: temporary. This file collects style and usage guidance that the skill follows but that the [research synthesis](cognitive_science_for_clear_writing.md) does not establish. It will be replaced by a researched synthesis of style guides, editorial practice, and usage authorities.

## How the two tracks relate

The skill follows two sets of guidance:

1. **Empirical guidance** comes from studies of comprehension, memory, and reading behavior, summarized in the research synthesis.
2. **Qualitative guidance** comes from editorial practice and usage conventions. It addresses problems the studies do not reach, such as how to punctuate a sentence so its structure is unambiguous.

When the two conflict, the empirical guidance wins. A qualitative rule may refine how the skill applies an empirical finding, but it may not override one. A requested house style overrides both, except where following it would make the text inaccurate. Each qualitative rule adopted into the skill is listed in [evidence and editorial choices](deviations_from_research.md) with its status.

## Open topics

### Punctuation for structure

**Observed problem.** Skill output overloads commas. A single sentence uses commas to separate list items, join clauses, and set off an aside, so the reader cannot tell which phrase attaches where. Semicolon-separated lists also appear without an introducing colon, so the first semicolon reads as a clause joint and the next item as a subjectless clause.

Example from output:

> The fixes bind the account to the session, at CRM and billing; keep secrets out of the reply context; and cap call length, at ingress.

**Current rule.** Mark boundaries the reader cannot infer:

- Set off an interruption with paired dashes when it carries the sentence's logic, with parentheses when it is a skippable aside, and with commas only when it is short, contains no commas or "and", and has no other commas nearby.
- Join two closely related full clauses with a semicolon. Split them when the second starts a new step or either is long.
- Introduce a semicolon-separated list with a colon after a complete clause. Use a bulleted list when no complete clause fits or the items are long.
- Allow one level of interruption per sentence, and close every pair.
- When splitting a sentence, carry its connective and attribution into the new sentence. Added after a probe showed splits dropping "though" and turning "citing X" into "because of X". The connective rule fixed the dropped contrast (0/2 to 2/2 runs). Attribution needed two changes: a split-sentence example in the punctuation reference kept "citing" in one of two runs, and a Preserve Meaning rule alone kept it in both runs but lost the contrast in both. With both in place, both runs kept the contrast and the attribution. Two samples per revision cannot rule out chance; rerun with more samples before treating any revision as better.

The operational version is in [punctuation for structure](../references/punctuation_for_structure.md).

**Relation to the empirical track.** The synthesis supports making relations between ideas recoverable and reducing avoidable rereading. It does not test specific punctuation marks. This rule is therefore an editorial convention that serves an empirical goal, not a finding.

**Questions for the research pass.**

- What do major style guides (Chicago, AP, Microsoft, Google developer documentation) say about dashes versus parentheses for interruptions, and about serial semicolons?
- Is there reading research on punctuation and garden-path or attachment ambiguity that would move this rule to the empirical track?
- How should the skill handle dashes, given that some house styles and AI-text detectors discourage them? The current rule falls back to parentheses or a split sentence.
