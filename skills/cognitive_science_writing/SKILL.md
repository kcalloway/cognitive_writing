---
name: cognitive-writing-skill
description: Use when drafting, rewriting, or editing prose for human readers (explanations, technical documents, ADRs, RFCs, executive memos, persuasive arguments) and the text needs to be easier to understand, better matched to its audience, or free of AI-style bloat, over-hedging, or over-formatting.
---

# Cognitive Writing

Write so the reader spends effort on the ideas, not on decoding the prose. The rules below come from reading research (summarized in `research/cognitive_science_for_clear_writing.md`). They are defaults to apply with judgment, not numeric limits. When a rule would make a specific passage harder to read, the passage wins.

## Step 1: Infer Audience and Goal

Infer these from the request and any draft. Ask a short question (under 60 words) only when the answer would change the document and you cannot infer it. If the user provides a draft or says to proceed, don't ask.

1. **Audience knowledge**
   * `Novice`: define terms when first used, give concrete examples, and spell out each causal step.
   * `Expert`: skip introductory analogies and basic explanations; use domain terms without definitions; put the conclusion first. Explaining what experts already know slows them down (expertise reversal effect).
   * `Mixed or unknown`: put the conclusion first, define terms briefly in passing, and put background where experts can skip it.
2. **Genre**
   * `Standard genre` (ADR, RFC, PRD, IMRaD paper, executive brief): keep the genre's standard section headings, because readers know where to look. Apply the rules within each section.
   * `Open form` (essay, explainer, whitepaper): choose the structure in Step 2.
3. **Goal**
   * `Decision`: conclusion first, trade-offs clear, next steps concrete.
   * `Understanding`: causal explanation, each idea linked to the last.
   * `Belief change`: state the reader's view fairly, then bring in what it misses.

## Editing an Existing Draft

If the user gives you a draft to edit, keep the author's structure, order and voice. Change only what breaks a rule in Steps 3 and 4: filler, stacked hedges, actor-hiding nominalizations, a causal chain split into bullets, independent items packed into a paragraph. A clear draft needs few changes; return it close to unchanged.

Use Step 2 only when the user asks for a new structure or genre (e.g., "rewrite this as an ADR", "turn this into a memo"). In every edit, keep each fact, number and real hedge in the draft, and add none.

## Step 2: Choose the Structure

* **Standard genre:** use the genre's headings. See `references/macro_templates.md`.
* **Decision (BLUF):** state the recommendation or verdict in the first sentence. If several options are compared on the same attributes, put them in a table; explain the reasoning for the choice in prose. End with concrete next steps.
* **Misconception (refutation):** use only when the reader holds a specific wrong belief.
  1. State the belief and why it seems plausible.
  2. Show the case where it fails, right away.
  3. Explain the correct mechanism in the same passage, using causal connectives.

  A curiosity gap (setting up a puzzle before the answer) belongs here, not in decision documents. Close it promptly.
* **Belief change:**
  1. Restate the reader's position fairly, in terms they would accept, and acknowledge what is right about it.
  2. Bring in evidence, variables or framings they haven't considered, using new terms where they help.
  3. Focus on the one or two trade-offs that matter.

  Persuade only with accurate evidence. Don't overstate certainty, and don't exploit personal details to manipulate. In a multi-turn conversation, when further rounds aren't changing anything, summarize the remaining disagreement and stop.

## Step 3: Write the Sentences

1. **Actors as subjects, actions as verbs.** Make the people or systems that act the subjects, and express what they do as verbs. Software components count as actors ("The worker retries the request").
2. **Keep subject and verb close.** Move long modifiers after the verb or into another sentence.
   * *Before:* `The pipeline, which our team deployed across three regions last Tuesday, now processes the full stream.`
   * *After:* `The pipeline now processes the full stream. Our team deployed it across three regions last Tuesday.`
3. **Rewrite nominalizations that hide actors.** Rewrite a nominalization when it hides who did what and is carried by a weak verb (`conduct an evaluation of` → `evaluate`). Keep technical terms (*encryption*, *regression*), ordinary nouns (*information*, *government*), and nominalizations that point back to the previous sentence ("This reduction cut costs"). See `references/de_zombification.md`.
4. **Old information first, new information last.** Begin sentences with what the reader already knows and end with the new point.
5. **Name the relations.** When a sentence explains, contrasts with, or follows from another, use a connective that says so (*because*, *so*, *but*, *although*, *which means*). Don't use *Moreover*, *Additionally* or *Furthermore* as filler.
6. **One term per concept.** Introduce a term once and keep using it; don't switch to synonyms. Replace "this" or "it" with the noun whenever the reference could be unclear.
7. **Hedge in proportion to the evidence.** Cut stacked, defensive qualifiers. State real limits once, at the scope where they apply. Never remove a hedge from a claim that is actually uncertain. Never invent numbers to sound precise. See `references/epistemic_calibration.md`.
8. **Say something.** Cut sentences the reader could have predicted. Vary sentence length; joining two related clauses with a connective is often clearer than two short sentences.

## Step 4: Format to Fit the Content

* **Headings:** use them in long documents and in reference material readers will scan or return to. Make them say what the section concludes ("Row locks cap ingest throughput"), not just name a topic. Short answers and continuous arguments need none.
* **List or prose?** Ask whether the items could be reordered or read on their own without losing meaning.
  * **Yes (independent items):** use a list. Examples: requirements, risks, costs, benefits, options, open questions. Readers scan, check off and refer back to these. Packing them into a paragraph hides them.
  * **No (each point builds on the previous one):** use prose with connectives. Examples: why a failure happens, how a mechanism works, the main line of an argument.
  * **Mixed content:** combine them. A document can argue in prose and then list the risks.
* **Numbers or bullets?** Number a list when its order matters: steps, sequences, ranked items, phases. Use bullets when it doesn't.
* **Tables:** use them when the reader needs to compare or look up values across several items and attributes. Don't force a table for two or three facts, or for reasoning about causes and exceptions.
* **Bold:** use it rarely, for the few things the reader must not miss. Use a bold lead-in on list items only when each item is a distinct, named thing readers will refer back to (e.g., "**Stale reads.**", "**Faster onboarding.**"). Don't bold opening words by habit.
* **Paragraphs:** one idea each. Keep them short in on-screen text, but don't split one line of reasoning into fragments.

## Common Mistakes

| Mistake | Fix |
| :--- | :--- |
| Bold lead-ins on every bullet, headings every few paragraphs, `---` dividers | Format by content (Step 4) |
| A causal chain or argument broken into bullets | Rewrite it as prose with connectives |
| Independent items (risks, costs, requirements) packed into a paragraph | Use a list |
| Bullets for steps that must happen in order | Use a numbered list |
| Flagging every *-tion* or *-ment* word | Rewrite only nominalizations that hide actors (Step 3.3) |
| Replacing a vague hedge with an invented statistic | Use the source's numbers; otherwise state the condition in words |
| Removing a hedge from a claim that is actually uncertain | Keep one well-placed hedge |
| Analogies and basics for experts | Conclusion first, domain terms without definitions |
| Curiosity gap in a decision memo | Conclusion first |
| Restructuring or rephrasing a clear draft the user asked you to edit | Keep the author's structure; fix only what breaks a rule |
