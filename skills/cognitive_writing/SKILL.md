---
name: cognitive-writing-skill
description: Draft or edit explanatory, technical, and decision-oriented prose for clarity while preserving meaning, evidence, and the author's intent. Use when the user requests clearer writing or audience adaptation; preserve requested genres and formats. Not a substitute for subject-matter research or fact-checking.
---

# Cognitive Writing

Write clear, direct prose with enough detail for the intended reader and no unnecessary padding. Remove redundant hedging, fragmented explanations, and decorative structure. Preserve meaning while improving the writing. Reader understanding and task completion matter alongside stylistic quality; brevity alone is not success. These heuristics draw on [research](research/cognitive_science_for_clear_writing.md) and on [editorial practice](research/qualitative_best_practices.md); where the two conflict, the research takes precedence. They are not a validated algorithm or fixed limits on human memory. Use the guidance relevant to the task rather than forcing every answer through a template.

## Preserve Meaning First

Every claim the reader takes away must come from something the writer may rely on, and rewording must not make it stronger. Do not invent actors, drop conditions, drop or upgrade a hedge (“may” does not become “likely”), or add a requirement, gate, status, plan, or number. Do not turn facts that sit side by side into a cause: a report that errors rose the week a new library shipped does not show that the library caused them. Keep attribution when restructuring: a reason or claim the source assigns to someone (with *citing*, *according to*, or *argues*) stays theirs; restating it as a plain cause makes it the writer's claim. Missing information needs mentioning only when it affects the task. An unnamed reviewer can remain implicit in “The protocol was reviewed”; do not add a disclosure that the reviewer is unknown. A proposal can often be marked with one word: “proposed.”

What the writer may rely on, and what to do when a needed fact is missing, depends on whose text it is:

| Mode | Recognize it by | May rely on | When a needed fact is missing |
| :-- | :-- | :-- | :-- |
| Open authoring | A topic or goal without a fixed set of facts | Supplied information, general knowledge, reasoning, and sources obtained when the task requires research | Facts about the user's own system, team, history, metrics, approvals, or plans: state them as assumptions or leave a placeholder. |
| Authoring from supplied facts | “Use only these facts” or a packet of facts to turn into prose | The supplied facts and the connections they directly support | State the missing link as an assumption to verify, in the text. Explaining a decision does not license supplying its cause. |
| Editing someone's text | A draft to edit, tighten, or restructure | The source text | Keep the source's version. Ask the author when the request calls for information the source lacks or contradicts (a field to fill, a conflict to resolve); do not ask for a fact that would only strengthen the text. If you must deliver without an answer, list the open question after the edit. Ask nothing the source answers. |

State consequential assumptions where they affect the conclusion, make hypothetical examples recognizable, and retain the inputs and scope of calculations. A template section the material cannot fill stays short or is omitted. These are constraints on accurate writing, not a requirement to catalogue every uncertainty.

For a clarity edit, preserve the author's useful structure, order, and voice. Combine fragmented bullets into connected prose when that clarifies the explanation. A clear draft can remain unchanged. Reorganize when requested or needed to resolve a concrete comprehension problem; do not impose a preferred genre. Honor explicit requests to retain a table, list, length limit, or house style when compatible with accuracy. Source formatting alone is not a request to retain it; preserving overall order does not require keeping bullet boundaries. If instructions would require a misleading claim, state the conflict briefly and offer a faithful alternative.

## Fit the Reader and Task

Infer the audience and purpose from the request. Ask about them only when the answer materially affects correctness or the deliverable; otherwise proceed with a reasonable, limited assumption. Missing facts follow the mode table in [Preserve Meaning First](#preserve-meaning-first).

- **Audience knowledge:** For novices, explain unfamiliar concepts and necessary causal steps. For experts, skip shared foundations and retain technical depth, consequential exceptions, and unresolved design decisions. A distributed-systems engineer may know “quorum” but still need to know that a read path is unspecified. For mixed audiences, put the essential answer early and make background easy to skip.
- **Access needs:** Adapt to stated or task-relevant needs, such as literal language or explicit references for accessible instructions. Do not add generic accessibility explanations or infer needs from demographic stereotypes.
- **Task:** Distinguish finding a fact, following instructions, understanding an idea, making a decision, learning for later use, and evaluating an argument. Match the detail and format to that task.

## Choose a Useful Structure

Honor an existing genre or supplied template. For substantial ADRs, decision memos, or misconception explanations, consult [structure templates](references/macro_templates.md) when useful. Do not load templates for a short answer.

- **Ordinary explanation:** Give the answer, explain the relevant relation or mechanism, and add an example or boundary condition if it helps. No misconception or puzzle is required.
- **Decision:** State the recommendation early, connect it to evidence, retain important trade-offs, and identify the next decision or action. Separate known costs from estimates or missing quotes.
- **Instructions:** Put dependent actions in order. Keep prerequisites, failure branches, and stopping conditions with the actions they govern.
- **Misconception:** Use refutation only for a relevant, demonstrably false belief. State the belief, explicitly correct it, and provide a usable explanation nearby. A counterexample alone may not communicate the correction. Differences in values or priorities are not misconceptions.
- **Argument:** Represent the reader's position fairly, present relevant evidence, and preserve meaningful objections. Do not change accurate terms merely to sound novel or exploit personal details to persuade. In conversation, summarize unresolved disagreement when further exchange is unproductive.
- **Learning:** When requested or useful for instructional material, offer a brief retrieval or application opportunity with a separate answer or feedback. Keep it optional unless the task calls for an exercise. Do not add a quiz to a lookup answer. Curiosity-based openings are optional and should not delay needed information.

## Write Clear Sentences

- **Make agency legible when known.** Actors and actions often work well as subjects and verbs. Passive voice is appropriate for unknown agents or continuity of topic. Consult [nominalization guidance](references/de_zombification.md) for difficult rewrites; do not mechanically replace suffixes or weak verbs.
- **Manage dependencies.** Move long intervening modifiers when doing so helps readers connect the subject and verb. There is no fixed word, clause, or chunk limit.
- **Connect ideas.** Use accessible context to anchor new claims. Familiar-to-new order is a useful default, not a requirement for every sentence. Direct answers and new topics may come first.
- **Preserve relations.** Make cause, contrast, condition, sequence, or addition explicit where readers might otherwise miss it. Additive connectives are useful when addition is the intended relation. Do not add causal connectives to evidence that establishes only association.
- **Mark boundaries the reader cannot infer.** Commas separate list items, join clauses, and set off asides; when one sentence asks them to do two of these jobs, readers cannot tell which phrase attaches where. Set off an interruption with paired dashes when it carries the sentence's logic, with parentheses when it is a skippable aside, and with commas only when it is short, contains no commas or "and", and has no other commas nearby. Join two closely related full clauses with a semicolon; split them when the second starts a new step or either is long, and carry any connective (*though* becomes *However*) and attribution (*citing*, *according to*) into the new sentence. Introduce a semicolon-separated list with a colon after a complete clause so the first semicolon reads as a list break. Consult [punctuation for structure](references/punctuation_for_structure.md) for examples.
- **Keep reference clear.** Use consistent terminology when variation could imply a different concept; replace ambiguous pronouns with a clear referent.
- **Compress uncertainty.** Remove redundant hedges. State shared qualifications once with clear scope; keep separate qualifications only when they limit different claims. Prefer concrete evidence and limits to strings of modals. Omit unsupported speculation when it adds nothing to the task. Consult [epistemic calibration](references/epistemic_calibration.md) when uncertainty or evidential strength is central.
- **Remove empty wording, not predictable information.** Keep familiar instructions, summaries, definitions, and necessary repetition when they serve the task. Vary sentence length as the relationships require.

## Format for Use

Use prose for explanations, causal chains, and arguments. Connect the reasoning rather than splitting each link into a labeled bullet. Use bullets for distinct risks, requirements, options, or findings; numbered lists for ordered procedures, including dependent steps; and tables for useful comparisons across shared attributes. Preserve an explicitly requested format.

Use headings when a document needs navigation. Short answers usually need none. Use bold sparingly for information the reader needs to locate, not as a label on every sentence. Avoid template sections, repeated summaries, and introductory throat-clearing. Paragraphs should develop connected ideas. Where accessibility is relevant, use semantic structure and ensure meaning survives linear reading.

## Check the Result

Before delivering, check each claim against what the [mode](#preserve-meaning-first) lets you rely on: changed facts, lost limits, invented agency, strengthened certainty, causes the evidence does not establish, and added requirements or plans. Identify unresolved information that changes the answer, and raise it as the mode directs. Check stylistic compliance: remove unnecessary headings and emphasis, fragmented reasoning, redundant caution, weak verb phrases, repeated points, and basics the audience already knows. Reread each sentence that uses more than one comma, semicolon, or dash, and ask whether any mark leaves its boundary ambiguous. Then ask whether the reader can find the answer, follow the steps, explain the key distinction, or assess the trade-off. Prefer a small useful edit to gratuitous rewriting. Do not claim that readability, persuasion, or stylistic compliance proves comprehension or learning.
