# Structure Templates

These are starting shapes, not forms to fill. Include only the items the content actually has: two failure modes means two, not three. Use prose wherever the content is reasoning.

## Template 1: Architecture Decision Record (ADR)

*Use for engineering decisions. The headings follow Michael Nygard's ADR format plus the widely used Alternatives section. Keep them as-is; readers and tools expect them.*

```markdown
# ADR [Number]: [Decision in a few words, verb first]

Status: [Proposed | Accepted | Superseded by ADR-N]
Date: [YYYY-MM-DD]
Deciders: [Names or teams]

## Context
[The situation and the problem in a short paragraph or two. Name the forces involved: what is breaking, why now, what constrains the choice. Use prose; these forces usually depend on each other.]

## Decision
[First sentence: what we will do. Then explain how it solves the problem in the Context, with explicit causal links ("because", "so").]

## Alternatives Considered
[A table only if several options are compared on the same attributes; otherwise a short paragraph per option and why it was not chosen.]

| Option | [Attribute that mattered] | [Attribute that mattered] | Why not chosen |
| :--- | :--- | :--- | :--- |

## Consequences
[Usually independent items, so list them. Group as needed (e.g., gains, costs and risks, open questions). Include operational costs and how we would detect and recover from failure.]

- [Consequence]

## Rollout (optional)
1. [Step, with how we will know it worked]
```

## Template 2: Executive Decision Memo (BLUF)

*Use for budget requests, approvals and strategic trade-offs.*

```markdown
# [What we propose, as a short statement]

[Sentence 1: the recommendation, what it costs, and the expected result. Sentence 2–3: the main reason.]

## Options
| | Current path | Proposal |
| :--- | :--- | :--- |
| Cost | ... | ... |
| [Other attribute the decider cares about] | ... | ... |

## Why
[One or two short paragraphs connecting the evidence to the recommendation. State the main risk and how we handle it.]

## Next steps
1. [Who does what, by when]
```

## Template 3: Misconception Explainer (Refutation)

*Use when a novice reader holds a specific wrong belief. A clear explanation that never states the belief often leaves the belief in place, because the reader takes the explanation to agree with it.*

```markdown
# [Concept, or the question the reader is asking]

[Paragraph 1 — the belief: state the intuitive model and why it seems reasonable.]

[Paragraph 2 — where it fails: the concrete case, result or counterexample it can't explain. Put it immediately after the belief.]

[Paragraph 3+ — the mechanism: what actually happens, step by step, in prose with causal connectives ("because", "so", "which means"). End by showing how the mechanism explains the failure case.]
```

A numbered list fits the mechanism only if it is a genuine sequence of steps. Even then, write each step as a full sentence that says how it leads to the next.
