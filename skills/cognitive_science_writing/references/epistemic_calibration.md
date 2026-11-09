# Epistemic Calibration

Hedge in proportion to the evidence. Cut **defensive filler**, which signals caution without saying anything. Keep **calibrated qualifiers**, which say exactly where a claim holds and where it stops holding. Calibration serves accuracy first. On r/ChangeMyView, persuasive replies also contained more hedges than unsuccessful ones, a correlation consistent with hedges reducing reactance (Tan et al. 2016).

## Defensive Filler (Cut)

* **What it is:** wording that avoids committing to a claim without stating any limit on it.
* **Markers:** *"It is important to remember that"*, *"under certain conditions it may potentially be observed that"*, *"one could conceivably argue that"*, stacked modals (*"might potentially tend to"*).
* **Cost:** the reader has to work through qualifiers that carry no information.

## Calibrated Qualifiers (Keep)

* **What it is:** a qualifier that states a condition, a trade-off or the strength of the evidence.
* **Markers:** *"Under high write loads, …"*, *"This assumes X; if Y occurs, Z breaks down."*, *"The data fit two explanations."*
* **Benefit:** the reader learns where the claim applies, and the author's credibility survives counterexamples.

## Rules

1. **State limits once, at the right level.** If a condition applies to a whole section, state it at the start of the section rather than hedging every sentence.
2. **Never invent numbers.** Replace a vague hedge with a specific condition. Use figures only when they come from the source or the user; otherwise describe the condition in words.
3. **Never remove a real hedge.** If the evidence is mixed, preliminary or contested, say so once and plainly.
4. **One modal at most.** Use one modal or a stated likelihood, never a stack ("might potentially").
5. **Respond to objections fairly.** State the reasonable logic behind the reader's concern before giving the counter-evidence.

## Examples

Figures in square brackets are placeholders: fill them only from real data.

| Topic | Defensive filler | Calibrated |
| :--- | :--- | :--- |
| **Reliability** | `It should be carefully noted that, under various operating conditions, our infrastructure could potentially experience intermittent disruptions.` | `Our infrastructure stays available under normal load but drops connections during cross-region failovers.` |
| **Tool deprecation** | `One might possibly want to consider the potential drawbacks of continuing to utilize Jenkins.` | `Jenkins served our monolith well, but it has no native Kubernetes support, which slows container delivery.` |
| **Model accuracy** | `It may tentatively be suggested that the classifier demonstrates a tendency toward performance variability.` | `The classifier scores [X]% on the benchmark but drops to [Y]% on noisy production data.` |
| **Answering a belief** | `While your perspective is certainly valid in many respects, it could perhaps be argued that an alternative view might exist.` | `That intuition holds when memory is cheap, but it breaks down once write contention saturates the CPU.` |
| **Real uncertainty** | `This will fix the leak.` (overconfident) | `This probably fixes the leak; we haven't reproduced it under production traffic yet.` |
