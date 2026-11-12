# Structure Templates

Choose sections that serve the task. Follow the user's template or established house style when provided. These structures are editorial conventions, not experimentally established sequences. Omit unknown optional metadata; do not invent approval, owners, dates, or evidence to fill a template.

## Architecture Decision Record

Use for a design decision or proposal. A common shape is:

```markdown
# [Decision or proposal]

Status: [Known status; distinguish proposed from accepted]

## Context
[The problem, relevant evidence, and constraints. Distinguish an observed symptom from a suspected cause.]

## Decision
[The choice or proposed choice and how it relates to the evidence. A cause the evidence does not establish is an assumption to validate, not the rationale.]

## Alternatives Considered
[Relevant alternatives and trade-offs. Use paragraphs, lists, or a comparison table as useful.]

## Consequences
[Benefits, costs, limitations, and unresolved questions. Do not describe a proposed mitigation as already implemented.]

## Validation or rollout
[Include only when useful: proposed checks or steps, clearly separated from completed actions.]
```

Do not suppress a material design uncertainty because the audience is expert. A proposal to move a batch job off a shared server that slowed down should say what the evidence shows (the job runs on that server) and treat “the job causes the slowdown” as an assumption to validate. Even when validated, the move need not remove every slowdown.

## Decision Memo

Open with the requested decision, supported cost information, and main reason. Explain the relevant evidence and trade-offs. End with the next action or unresolved decision. A short memo may need no headings or table.

A budget saving can be available *toward* an expense without being sufficient to cover it. If rates or duration are unknown, keep affordability open and propose obtaining quotes rather than making up a hiring plan.

## Explanation and Refutation

For an ordinary explanation, answer the question and connect the idea to an example or boundary condition where useful.

For a relevant misconception:

1. Identify the belief fairly, without implying the reader holds it unless the context supports that.
2. Explicitly state what is incorrect and why the counterevidence matters.
3. Give the correct explanation nearby so the reader has a usable alternative.

Refutation is not restricted to novices, and experts do not automatically need it. Misaligned priorities or uncertain trade-offs need discussion rather than a “wrong belief” setup. Curiosity is optional; do not manufacture suspense before an urgent answer.

## Instructions and Learning

Use numbered steps for an ordered procedure. Keep prerequisites and branches with the actions they govern. A dependent sequence is still a valid list. Make stopping conditions explicit in text.

For instructional material, an optional application question followed by a separate answer can help the reader check understanding. Keep exercises out of ordinary lookup answers unless requested. The presence of a question does not prove durable learning; that requires evaluation after a delay.
