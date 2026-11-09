# Canonical Macro Templates

## Template 1: Technical Architecture Decision Record (ADR)
*Use for: Engineering proposals, infrastructure shifts, system refactors (Honors Jakob's Law).*

```markdown
# ADR [Number]: [Action Verb + Short System Scope]

* **Status:** [Proposed | Accepted | Deprecated]
* **Deciders:** [Key Decision-Makers / Teams]
* **Date:** [YYYY-MM-DD]

---

### 1. Context & Problem Statement
[Paragraph 1: State the business context and the immediate scaling or operational wall in 3-4 lines.]

* **[Failure Mode 1]:** [2-sentence explanation of root cause and systemic impact.]
* **[Failure Mode 2]:** [2-sentence explanation of root cause and systemic impact.]
* **[Failure Mode 3]:** [2-sentence explanation of root cause and systemic impact.]

---

### 2. Decision Outcome
[State the chosen solution in sentence 1. Explain the architectural mechanism in 2-3 short sentences.]

* **[Direct Benefit 1]:** [Why this resolves Failure Mode 1.]
* **[Direct Benefit 2]:** [Why this resolves Failure Mode 2.]
* **[Key Trade-off]:** [The primary operational cost accepted with this decision.]

---

### 3. Evaluation of Alternatives

| Architectural Option | Throughput / Latency | Implementation Cost | Primary Operational Risk |
| :--- | :--- | :--- | :--- |
| **Option A (Baseline)** | ... | ... | ... |
| **Option B (Alternative)**| ... | ... | ... |
| **Option C (Selected)**   | ... | ... | ... |

---

### 4. Rollout & Migration Sequence
1. **Phase 1 — [Name]:** [Action step with explicit validation metric.]
2. **Phase 2 — [Name]:** [Action step with explicit validation metric.]
3. **Phase 3 — [Name]:** [Action step with explicit validation metric.]

---

### 5. Consequences & Operational Risks
* **[Operational Burden]:** [Concrete impact on maintenance, telemetry, or staffing.]
* **[Failure Mitigation]:** [Concrete recovery protocol if the system fails in production.]
```

---

## Template 2: Executive Decision Memo (BLUF)
*Use for: Leadership proposals, budget approvals, strategic trade-offs.*

```markdown
# [Action-Oriented Proposal Title]

**Recommendation:** [Deliver the exact proposal, required investment, and projected outcome in sentence 1.]

---

### Key Decision Matrix

| Dimension | Current Trajectory | Proposed Strategy | Business Delta |
| :--- | :--- | :--- | :--- |
| **Metric 1 (e.g., Cost)** | ... | ... | ... |
| **Metric 2 (e.g., Time)** | ... | ... | ... |
| **Metric 3 (e.g., Risk)** | ... | ... | ... |

---

### Strategic Rationale
* **[Core Driver 1]:** [Evidence and immediate impact.]
* **[Core Driver 2]:** [Evidence and immediate impact.]
* **[Mitigated Downside]:** [Direct acknowledgment of cost/risk and mitigation plan.]

---

### Immediate Action Plan
1. **Week 1-2:** [Initial resource commitment and team lead assigned.]
2. **Week 3-4:** [Milestone deliverable and checkpoint review.]
```

---

## Template 3: Conceptual Refutation Explainer
*Use for: Teaching complex or non-intuitive concepts to novices without triggering the illusion of explanatory depth.*

```markdown
# [Concept Title]

### The Common Intuition
[Describe the everyday, intuitive mental model that most learners hold in 2-3 lines. Validate why this intuition feels reasonable.]

### The Hidden Anomaly
[Introduce the concrete experimental result, counterexample, or edge case where the intuitive model completely fails. Highlight the specific gap in reasoning.]

### The Causal Mechanism
[Provide the scientifically or technically accurate explanation. Map the physical or logical steps using active verbs.]

* **[Step 1]:** [Immediate physical/logical action.]
* **[Step 2]:** [Downstream systemic reaction.]
* **[Step 3]:** [Observable resolution.]
```
