# Where the Skill Departs From the Research

`SKILL.md` follows `cognitive_science_for_clear_writing.md` in most places. This document records where it doesn't, and why. Each departure falls into one of three groups:

- **Additions:** rules the research doesn't contain, added because testing showed a failure the research doesn't address.
- **Narrowings:** research guidance the skill applies to fewer situations than the research would allow.
- **Omissions:** research guidance the skill deliberately leaves out.

When the research is revised, check each entry here before carrying the change into the skill.

## Summary

| Departure | Type | Reason |
| :--- | :--- | :--- |
| Edits keep the author's structure | Addition | Tests showed the skill restructuring clear drafts |
| Never invent numbers | Addition | LLM-specific failure; the research doesn't cover it |
| Numbered vs. bulleted lists | Addition | Author preference; the research is silent |
| Bold lead-ins allowed for named items | Narrowing | Bold names help readers scan lists of named items |
| Curiosity gaps only in misconception explanations | Narrowing | Conflicts with conclusion-first structure elsewhere |
| Ethics limit on persuasion | Addition | The research describes personalization without limits |
| No rule to flag assumed context | Omission | Tested; judged a readability regression |
| No rule to preserve depth for experts | Omission | Tested; judged a readability regression |
| "Under 60 words" for clarifying questions | Retained heuristic | A usability choice, not a cognitive claim |

## Additions

**Edits keep the author's structure.** The research covers how to write well. It says nothing about editing someone else's draft. Without guidance, the skill applied its writing structure to every edit: asked to edit an already clear note, it moved the recommendation to the top and reworded the reasoning. The skill now keeps the author's structure, order and voice. It fixes only what breaks a rule, and it restructures only when the user asks for a new genre. With this rule, three of three runs left the clear draft nearly unchanged, and the bloated-draft and ADR-restructure tests still produced full rewrites.

**Never invent numbers.** The research's calibration guidance is about hedging. It doesn't anticipate a model that replaces a vague hedge with a confident, made-up statistic. The original skill's own examples did this ("99.99% availability", "94% accuracy"). Because a fabricated number reads as more credible than a hedge, it is worse than the bloat it replaces. The skill uses numbers only from the source or the user, and its examples use placeholders.

**Numbered vs. bulleted lists.** The research says lists suit independent items and prose suits causal chains. It says nothing about numbering. The skill numbers a list when order matters (steps, phases, sequences) and bullets it otherwise. This follows the author's preference and matches common style-guide practice; it isn't a research finding.

**Ethics limit on persuasion.** The research reports that personalized GPT-4 persuaded more effectively than humans (Salvi et al.). It presents tailoring as effective but adds no limit on its use. The skill requires accurate evidence, no overstated certainty, and no use of personal details to manipulate. The study's own authors frame personalization as a risk, and a writing skill shouldn't optimize persuasion beyond what honest argument supports.

## Narrowings

**Bold lead-ins allowed for named items.** The research warns against over-signaling and against bolding by habit. An early version of the skill discouraged bold lead-ins without exception. Reviewing test outputs showed that bold names help in lists where each item is a distinct thing readers refer back to, such as risks in an ADR or edge cases in a design review. The skill now allows bold lead-ins only for such items.

**Curiosity gaps only in misconception explanations.** The research recommends information gaps for conceptual explanation in general. The skill uses them only in the refutation structure. A gap delays the answer, and most of the skill's other structures put the answer first. Limiting gaps to misconception explanations avoids a conflict about which rule wins.

## Omissions

**No rule to flag assumed context.** In testing, outputs sometimes stated guesses about the reader's systems or team as fact ("That table shares a primary with the payment ledger"). A rule requiring placeholders or "Assuming …" flags fixed this. It was removed because the flags made documents longer and harder to read. We accept the risk: the user is the author and can correct a wrong assumption faster than they can read through flagged ones.

**No rule to preserve depth for experts.** A companion rule ("cut padding, not substance") brought back edge cases and open questions that concise outputs had dropped. It was removed for the same reason: the outputs grew longer, and the added material was often not needed. The expertise-reversal guidance already tells the skill to skip basics for experts. It doesn't require exhaustive coverage.

## Retained Heuristic

**"Under 60 words" for clarifying questions.** The research argues against unsourced numeric thresholds, and the skill removed every cognitive threshold for that reason (subject–verb distance, heading frequency, bold percentage, paragraph lines, list length). The 60-word limit stays because it isn't a claim about cognition. It is a usability limit that keeps a clarifying question from turning into a questionnaire. Change it freely if it proves too tight or too loose.
