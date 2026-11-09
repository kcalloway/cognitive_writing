# Cognitive Science for Clear Writing: Evidence and Practical Heuristics

Reading involves recognizing words, interpreting syntax, retrieving knowledge, and building a representation of what a text means. Cognitive and educational research can inform writing choices, but it does not establish a single optimal style or a validated algorithm for AI writing.

**Evidence status.** This is a selective narrative synthesis, not a systematic review. It combines experiments, theoretical models, observational studies, and writing advice. Recommendations extrapolated from those sources are design hypotheses, not experimentally validated rules for LLM output. Reading speed, comprehension, delayed learning, trust, and persuasion are different outcomes; improving one does not establish improvement in the others. Neither neuroscience terminology nor a citation to a memory model establishes that a particular editing rule works.

## **Working Memory Bottlenecks and Syntactic Processing Limits**

### **Working Memory Capacity Is Task-Dependent**

Cowan's account estimates a central capacity of roughly three to five chunks under conditions that limit rehearsal and grouping [2, 12]. This qualifies the popular use of Miller's 7 ± 2 estimate; it does not establish one universal capacity across memory tasks, ages, or readers. Competing accounts differ over the roles of attention, interference, and shared resources [44]. A chunk is a meaningful grouping, shaped by prior knowledge and the task. Knowing a technical label does not imply that all reasoning about its referent takes one memory slot.

These estimates are not sentence-length limits. Reading also relies on long-term knowledge, contextual predictions, retrieval, and access to the visible text. Ericsson and Kintsch's long-term working memory account describes how skilled performance can use learned retrieval structures [45]. It does not imply that every coherent sentence is automatically offloaded or that unfamiliar material cannot be learned.

**Writing inference:** avoid making readers hold many unresolved conditions before they reach the main claim. Connect unfamiliar ideas to context and make reference easy to recover. Do not count clauses or words as chunks, or diagnose comprehension failure from a four-item threshold.

### **Cognitive Load Theory in Expository Discourse**

An influential earlier formulation of John Sweller’s Cognitive Load Theory distinguishes three types of load:

* **Intrinsic Cognitive Load:** The demand from interacting elements of a task relative to the learner’s existing knowledge, rather than a fixed property of the subject alone.  
* **Extraneous Cognitive Load:** The unnecessary cognitive effort imposed by poor instructional design, convoluted syntactic formatting, split attention, or superfluous qualification.  
* **Germane Cognitive Load:** The productive mental effort directed toward constructing, refining, and automating long-term schemas.

In Sweller’s later formulation, germane load is not treated as a separate, additive type, but as the working memory the learner devotes to intrinsic load [46]. CLT's load measures, mostly self-report ratings, have also been criticized as hard to validate [47]. The core prescription survives these revisions.

Excessive processing demands can hamper learning. Writers can reduce avoidable demands and manage the complexity encountered at each stage through prerequisite instruction, sequencing, and progressive integration [46, 47]. They need not change the overall subject to do this. The classification of particular interventions as intrinsic or extraneous load is debated. Necessary qualifications convey meaning; their placement can be improved without deleting uncertainty or exceptions.

### **Dependency Locality and Cue-Based Retrieval**

Edward Gibson’s Dependency Locality Theory (DLT) provides a metric-driven explanation for reading difficulty at the sentence level [6]. DLT posits that the computational cost of sentence processing is divided into storage cost—the memory resources required to maintain open syntactic predictions—and integration cost—the memory resources required to connect a newly encountered word with its syntactic dependent over an intervening linear distance [5]. In DLT, integration cost grows with the number of new discourse referents (roughly, nouns and verbs) introduced between two dependent words [5]. Long or nested dependencies can increase processing difficulty, but distance alone does not prove a particular decay mechanism or guarantee a slowdown [5, 48, 49].  
Richard Lewis and Shravan Vasishth developed a related but distinct cue-based retrieval account. In their model, the parser does not search memory in order; it retrieves earlier words by matching features such as "singular noun, animate". Intervening nouns that share those features can interfere with retrieval. The evidence is more modest than the theory suggests: a Bayesian meta-analysis found clear interference effects mainly in *ungrammatical* sentences, with weak evidence for slowdowns in grammatical ones [50].  
**Locality is not the whole story.** Expectation also matters. Material between a verb and its arguments can sometimes make the verb *easier* to read, because it narrows down what comes next (anti-locality; Konieczny 2000; Vasishth & Lewis 2006) [48, 49]. The safe writing rule is relative, not absolute: keep the main subject and verb reasonably close, and move long modifiers after the verb when you can.

| Theoretical Model | Primary Researcher | Core Metric or Capacity Limit | Proposed Processing Constraint |
| :---- | :---- | :---- | :---- |
| **Focus of Attention Capacity** | Nelson Cowan (2001) [2] | 4 ± 1 chunks in list-recall tasks [12] | Difficulty maintaining multiple unintegrated items [12] |
| **Long-Term Working Memory** | K. Anders Ericsson & Walter Kintsch (1995) [45] | No fixed span; depends on retrieval structures built from prior knowledge | Weak retrieval cues can make earlier information harder to access [45] |
| **Cognitive Load Theory** | John Sweller (1988; revised 2010) [46] | Intrinsic and extraneous load (germane folded into intrinsic in 2010) | Working memory spent on non-essential complexity |
| **Dependency Locality Theory** | Edward Gibson (1998, 2000) [15] | Integration cost by number of intervening new discourse referents [5] | Slower integration at the verb after long or nested dependencies [5] |
| **Cue-Based Retrieval** | Richard Lewis & Shravan Vasishth (2005) | Retrieval interference from feature-matching distractors | Slowdowns and occasional misretrieval; strongest evidence in ungrammatical sentences [50] |
| **Classical Memory Span** | George Miller (1956) [2] | Classic span estimate; task and strategy dependent [12] | Not a limit on the number of words or clauses readers can understand |

## **Information Theory, Discourse Pacing, and Mental Models**

### **Uniform Information Density and Surprisal Theory**

Two related but distinct theories apply here:

* **Surprisal theory** (Hale 2001; Levy 2008) is a theory of *comprehension*. A word's surprisal is the negative log probability of that word given its context. Reading time rises with surprisal, roughly in proportion [51, 52, 54]. High surprisal makes reading slower; it does not by itself cause comprehension failure.  
* **The Uniform Information Density (UID) hypothesis** (Jaeger & Levy 2007; Jaeger 2010) is mainly a theory of *production*. It proposes that speakers spread information evenly, for example by keeping the optional "that" in a complement clause when the next words would otherwise be surprising [53]. Its application to writing is an extrapolation.

Two practical editing concerns are consistent with these ideas, but neither is a direct test of them or specific to AI text:

* **Dense clusters:** Several unfamiliar, abstract ideas packed into one clause. Readers may need definitions, examples, or clearer sequencing. Adding predictable filler is not itself a remedy.  
* **Empty stretches:** Stacked hedges, filler and platitudes (*"It is vital to bear in mind that under a variety of circumstances..."*) carry almost no information. That the reader then disengages is plausible, but the studies cited here do not establish it directly.

**Do not generalize from detection to writing quality.** GLTR (2019) used token-probability patterns to help identify generated text in its evaluated setting [62]. It does not establish that all LLM output has uniformly low surprisal, that modern systems mainly produce filler, or that surprising wording improves comprehension. Model probabilities also need not match a particular reader’s expectations. Optimize for useful, accurate content; predictable wording can help convey unfamiliar ideas.

### **The Given-New Contract**

Haviland and Clark's work concerns how readers connect information presented as given to an accessible antecedent or inference [55]. Beginning with familiar information and moving toward new information is a useful writing heuristic, not a requirement that every sentence start with old material. Given information can come from shared knowledge rather than the immediately preceding sentence.

Use familiar anchors where they clarify the connection. New topics, contrastive focus, and direct answers can appropriately come first. Information structure also depends on language and context; an English prose convention should not be treated as a universal neurological rule.

### **Event Scripts and Situation Models**

Human memory does not record verbatim streams of reality; it reconstructs experience using pre-existing structural frameworks known as schemas or event scripts. Originally theorized by Roger Schank and Robert Abelson to describe stereotyped sequences of action, scripts provide an inferential scaffold that reduces the cognitive overhead required to comprehend continuous reality.  
Neuroimaging is consistent with this account. In fMRI studies of people watching and listening to narratives, Christopher Baldassano and colleagues found that activity patterns in higher-order regions shift at event boundaries and stay stable within an event [56]. These patterns are similar across individuals. A follow-up study found that the medial prefrontal cortex and related regions carry representations of familiar script types, such as restaurant or airport sequences, across different stories [57]. (fMRI measures blood-oxygen signals, not neural firing.) These studies used narratives. Extending them to expository writing conventions is this document's own inference: text that follows a predictable structure plausibly lets readers rely on expectations and save attention for new content. Event Segmentation Theory (Zacks and colleagues) is the main behavioral framework behind this idea.  
Discourse-comprehension research distinguishes three levels of representation, often discussed alongside Kintsch’s Construction-Integration (CI) model [1]. These are not three serial brain stages, and the CI model concerns construction and integration of meaning rather than a complete account of visual word recognition:

> 1. **The Surface Code:** The exact linguistic and syntactic phrasing of the sentences. Memory for exact wording usually fades quickly, though not completely.  
> 2. **The Textbase:** A representation of the text’s propositions and their relations, including inferences needed for local coherence.
> 3. **The Situation Model:** The integrated mental microworld of the concept being described, merging the textbase with the reader’s pre-existing schemas and long-term knowledge [1].

A poorly structured text can leave the reader stuck at the surface code and textbase. When text is full of nested qualifications, readers spend working memory parsing syntax, and less remains for building a situation model [1]. Inference, problem-solving and transfer to new situations depend mainly on the situation model. Recall of what the text said draws more on the textbase.  
**Ease is not the same as learning.** Smooth surface processing helps, but it is not the goal in itself. McNamara and colleagues found that readers with high prior knowledge learned *more* from a less cohesive text, on some measures, consistent with the possibility that suitable gaps encouraged inference [58]. The Muller findings below show that exposition alone can yield less learning than misconception-based instruction. Make the syntax accessible and offer purposeful conceptual practice when learning is the goal. This is not a reason to introduce ambiguity or remove necessary explanations.

### **The Expertise Reversal Effect**

A critical blind spot in explanatory writing is assuming that instructional scaffolding helps all readers equally. Research by Slava Kalyuga, Paul Ayres, Paul Chandler and John Sweller identifies the Expertise Reversal Effect: techniques that help novices, such as worked examples, integrated explanations and step-by-step guidance, lose their benefit for experts and can hurt them [59]. In many studies the benefit shrinks to zero rather than fully reversing.  
For a novice, explicit scaffolding provides structure they lack. For a knowledgeable reader, some of the same material may be redundant and impose unnecessary processing demands. Prose structure should therefore depend on the audience's knowledge: novices often benefit from definitions, examples and explicit causal steps, while experts may need less background. Expertise is specific to a topic and task; it does not make definitions or examples universally redundant.  
**Mixed or unknown audiences.** Many real audiences are mixed or unknown. A sensible default is to lead with the conclusion, define terms briefly in passing (for example in an appositive), and put extended background where experts can skip it.

## **Pedagogical Dynamics: Cognitive Conflict, Refutation, and Curiosity Gaps**

### **When Clear Exposition Fails**

Clear presentation is not sufficient to guarantee conceptual change. In a randomized study of 364 first-year physics students, Muller and colleagues compared exposition with versions that explicitly discussed misconceptions [86]. Refutation and dialogue treatments produced larger learning gains; low-prior-knowledge students benefited most, but higher-prior-knowledge students were not disadvantaged. This is evidence from multimedia physics instruction, not a universal result for written explanations.

Readers’ impressions of clarity should therefore be checked against what they can explain or apply. This concern is related to, but distinct from, the illusion of explanatory depth: people can overestimate how well they understand a mechanism [60]. Neither result establishes fluency as the sole cause of misunderstanding.

### **The Refutation Text Architecture**

To overcome deep-seated misconceptions, cognitive psychology emphasizes the use of refutation text structures [7]. Refutation texts do not merely state the correct facts; they explicitly invoke the reader's erroneous intuitive schema before systematically discrediting it [7]. A meta-analysis found a moderate average learning benefit across 44 independent comparisons (N = 3,869; Hedges’ g = 0.41) [24]. This supports refutation as an option for relevant misconceptions, not a guarantee of durable change, transfer, or accurate self-assessment in every setting.  
A common refutation structure has three components [7, 24]:

> 1. **Explicit Misconception Statement:** The text articulates the common intuitive assumption, deliberately activating the erroneous mental schema within working memory [7].  
> 2. **Refutational Cue:** Explicitly state that the misconception is incorrect and connect the correction to evidence [24].
> 3. **Mechanistic Resolution:** The text provides the scientifically validated causal explanation, demonstrating precisely why the anomaly occurs and replacing the disproven intuition [7].

Kendeou and O'Brien's Knowledge Revision Components (KReC) framework explains why proximity matters [63]. In this framework, old knowledge can remain available after correction. Co-activation can help readers connect the correction to the misconception, and the new explanation can compete during later retrieval [7]. Revision and retrieval are not guaranteed. A meta-analysis of between-subjects experiments found a moderate overall advantage for refutation texts [24].

### **Information Gap Theory**

Loewenstein's information-gap account proposes that noticing a gap between current and desired knowledge can motivate curiosity [25]. Litman distinguishes deprivation-related curiosity from interest in exploration [64]. Kang and colleagues found an inverted-U relation between confidence in knowing trivia answers and curiosity in their task [65]. This does not establish that beginners are apathetic or that every explanation needs a deliberately withheld answer.

**Writing inference:** establish enough context for a question to matter, explain why it matters, and resolve it. A question, worked example, or surprising observation can help when relevant. Curiosity depends on the person and situation, and novelty can attract interest even without substantial domain knowledge.

For reference material or urgent decisions, provide the answer early. Curiosity-based openings are optional teaching devices, not prerequisites for learning or permission to delay information the reader needs.

## **Micro-Stylistic Mechanics: Lexical Economics and Agent Alignment**

### **Nominalizations and "Zombie Nouns"**

A common source of hard-to-read prose is the nominalization, which Helen Sword called the "zombie noun" [18]. A nominalization is a noun made from a verb or adjective, often with a suffix such as *\-tion*, *\-ment*, *\-ance* or *\-ity* (*implement → implementation*, *able → ability*). Sword argues that zombie nouns displace verbs and replace people with abstractions [30].  
The costs come mainly from what nominalizations remove. The person doing the action often disappears ("an evaluation was conducted" — by whom?). The sentence needs weak verbs ("conducted", "occurred", "resulted in") and extra prepositions to stay grammatical, which adds words without adding information [18]. The reader must also reconstruct the event that the noun compresses [18]. One popular explanation, that readers understand sentences by mentally simulating actions, is contested: a preregistered multi-lab study failed to replicate the action-sentence compatibility effect, a key piece of evidence for it [67].  
**Nominalizations also do legitimate work.** Halliday calls this "grammatical metaphor" [66]:

* **Back-reference:** "This reduction cut costs" turns the previous clause into a short given subject, which can connect new information to an accessible antecedent.  
* **Technical terms:** Many are nominalizations (*photosynthesis*, *inflation*, *regression*, *encryption*) and can efficiently refer to familiar concepts.  
* **Lexicalized nouns:** A suffix match alone cannot diagnose a problem. Familiar nouns include *nation*, *government*, *information*, *mechanism*, *attention*, *ability*.

The target is a nominalization that **hides an actor or an action** and needs a **weak verb** to carry it. Suffix matching alone cannot determine whether a revision would help.  
For example, asserting that:  
*"The implementation of systematic evaluation protocols resulted in the realization of productivity enhancements"*  
obscures the underlying scenario [18]. Reconstructing the sentence so that:  
*"When managers evaluated their teams systematically, workers produced more"*  
puts the people in the subject position and the actions in the verbs [18]. This version is valid only if the source establishes those actors and actions. The original does not identify managers, teams, or workers, so inserting them would otherwise invent facts. A more conservative edit is: *"Implementing systematic evaluation protocols improved productivity."* This retains the original causal claim without validating it; if the evidence supports only association, that claim also needs qualification.

### **Agent-Action Alignment**

Joseph M. Williams, in *Style: Lessons in Clarity and Grace*, set out a practical model of readable expository writing [33]. *Style* is a craft manual built on teaching experience, not a set of experiments. Williams argued that readers judge prose clear when it follows two alignments:

> 1. **Put central characters in the grammatical subject position when it helps** [33].  
> 2. **Express core actions through main verbs when it helps** [33].

When an author violates these principles, characters disappear into obscure prepositional modifiers, and the core action of the clause is smothered under nominalized syntax [32]. Character-action alignment can clarify an event, but grammar is not a direct map of causality. Passive voice can preserve topic continuity or accurately leave an unknown actor unspecified (*"The samples were contaminated"*). Do not invent an agent or turn an association into a cause to satisfy an active-voice preference.

### **The Technical Jargon Trade-off**

Technical terms can efficiently refer to familiar concepts. For unfamiliar audiences, introduce a term with a plain explanation and a concrete example when useful. Keep the term available so readers can recognize it elsewhere.

Restricted-vocabulary writing, such as Randall Munroe’s *Thing Explainer*, illustrates a trade-off between familiar words and precise labels. It is not experimental evidence that circumlocutions violate dependency-locality constraints, or that a technical concept occupies exactly one working-memory chunk. Choose vocabulary by the reader’s knowledge and task, and check whether simplification preserves distinctions.

| Stylistic Feature | Possible Writing Problem | Interpretation | Editing Heuristic |
| :---- | :---- | :---- | :---- |
| **Nominalizations** | Turning actions into nouns that hide the actor, carried by weak verbs (*"conducted an evaluation"*) [18] | Reader must reconstruct who did what; extra words carry no information [18] | Rewrite actor-hiding nominalizations with a person or thing as subject and a real verb. Keep technical terms, lexicalized nouns, and back-references to the prior clause [66]. |
| **Dependency Distance** | Nesting long clauses and qualifiers between subject and verb [5] | Slower integration at the verb; more retrieval interference [5] | Keep the main subject and verb close; move long modifiers after the verb. No fixed word limit [48, 49]. |
| **Defensive Hedging** | Stacking modal qualifiers (*"could potentially tend to suggest"*) | Spends working memory on qualifiers instead of the claim [1] | State uncertainty in proportion to the evidence, at the scope of each affected claim. Do not strip hedges from claims that are actually uncertain. |
| **Lexical Register** | Alternating between impenetrable polysyllabic jargon and patronizing oversimplification | May require unfamiliar vocabulary knowledge or unnecessary explanation; no distinct “dependency fatigue” mechanism is established here | Use familiar domain terms; explain unfamiliar ones. |

## **Coherence Relations and Connectives**

Readers do not store a text as a list of separate claims. They connect sentences into a network of relations such as cause, contrast, condition, example and sequence. The situation model is built from these links. Comprehension depends heavily on how easily the reader can recover them.

### **Connectives Signal Relations**

Connectives make those relations explicit: *because*, *so*, *therefore*, *but*, *although*, *for example*, *then*. Experiments show measurable effects:

* **Causal connectives** such as *because* facilitated reading of the second clause but increased sentence wrap-up time in Millis and Just (1994). They also improved responses to comprehension questions. A faster local reading time need not mean less processing overall [77].  
* **Explicit relation markers** produced faster processing but did not improve recall in Sanders and Noordman (2000). Their experiment compared problem–solution and list relations [78].  
* **Referential cohesion** makes entity links easier to recover. Coh-Metrix measures features of cohesion [79]; its tool-description paper does not by itself establish a causal benefit for low-knowledge readers. Reader-by-text interactions are better supported by experimental work such as [58].

The expertise caveat applies here too: readers with high prior knowledge can benefit from *less* explicit text because they fill gaps themselves [58]. Even so, causal and contrastive links that change the meaning should almost always be explicit.

### **Implications for Machine Writing**

* **Formatting can obscure or reveal links.** Fragmentary bullets may hide relationships, a concern in Tufte’s critique of slides [80]. But lists can contain complete sentences and explicit connectives, and headings can clarify an argument. Choose the format that preserves the reasoning; this critique is not experimental evidence against lists in general.  
* **Use connectives that carry a real relation.** "Moreover", "Additionally" and "Furthermore" signal addition, which can be a legitimate relation. Prefer connectives that say *how* two sentences relate (*because*, *so*, *but*, *which means*), and use them only when that relation actually holds.  
* **Keep reference clear.** Introduce a term once and keep using it. Avoid "elegant variation" (switching synonyms for the same thing), which makes readers wonder whether a new entity has appeared. Use "this"/"it" only when the referent is unambiguous; otherwise name it ("this delay").  
* **Vary sentence length.** A rigid “one proposition per sentence” rule can produce choppy text, though short sentences can still have explicit relations. Combining two closely related clauses with a connective often reads more clearly than two short sentences.
* **Expect models to drift toward dense syntax.** Clark, Martin and Mahowald (2026) compared text from nine frontier and near-frontier models with human writing [87]. All nine used more low-frequency n-grams and more inanimate subjects with animate verbs ("the update decided"). Most also used longer dependencies, more stacked nouns, and more reduced object relatives in conversation. These are the features linked to processing difficulty under dependency locality, surprisal, and agent-action alignment. The authors attribute the drift to training objectives: optimization for math, code, and reasoning may reward information density over successful communication. That explanation is a hypothesis. Their supporting evidence is a proof of concept in which fine-tuning under a length penalty moved a model away from human-like patterns; they did not analyze code training data directly. For this skill, the finding justifies checking model drafts specifically for these features rather than assuming fluent output is easy to process.

## **Empirical Persuasion Dynamics and Discourse Reality**

### **Insights from r/ChangeMyView and Argument Dynamics**

Large-scale observational data shows which features accompany successful persuasion. Chenhao Tan, Vlad Niculae, Cristian Danescu-Niculescu-Mizil and Lillian Lee studied Reddit's r/ChangeMyView (CMV), where original posters (OPs) award a delta (Δ) to replies that change their view [8].  
**Scope.** CMV users choose to post views they are open to changing. The data is observational, and the linguistic features predict persuasion only modestly. Treat the findings as correlations in a self-selected population, not causal rules.

The full paper supports narrower conclusions than a general persuasion recipe:

* **Hedging:** Successful replies had more hedge tokens (Table 3), but this result did not retain significance in the equal-length truncated comparison. This does not establish an independent benefit from adding hedges [8].
* **Exchange length:** Very long exchanges rarely succeeded in this sample. Selection effects prevent a causal stopping rule [8].
* **Word overlap:** Lower content-word overlap on normalized measures predicted success; stopword findings depended on metric and length control. Section 4.2.3 did examine overlap across reply quarters: both successful and unsuccessful replies began more similarly to the original post. It did not validate a successful “mirror, then pivot” intervention [8].

These findings suggest hypotheses for testing, not instructions to change wording irrespective of meaning. Calibrate uncertainty to evidence, not to a predicted persuasion reward.

### **LLM Conversational Persuasiveness and Personalization**

Salvi and colleagues compared humans and GPT-4 in short, structured debates (N = 900) [42]. Personalized GPT-4 exceeded the human baseline: odds of higher post-debate agreement increased by 81.2% (95% CI: 26.0%–160.7%). This is not an 81.2-percentage-point improvement or the percentage of participants persuaded. The reported 64.4% is a model-based comparison conditional on unequal persuasiveness, not a raw debate win rate.

The direct personalized-versus-unpersonalized GPT-4 comparison yielded p = 0.0678 (rounded to 0.07), with a 48.7% estimated odds increase and a 95% CI from −2.9% to 127.6% [81]. The study therefore does not establish that personalization itself caused the advantage over humans. A significant comparison with one baseline and a non-significant comparison with another do not establish a significant difference between the two treatments.

The endpoint was short-term reported agreement, not factual accuracy, comprehension, durable belief change, or decision quality. The study motivates concern about persuasion capabilities; it does not validate demographic targeting as a clear-writing technique.

## **Visual Scaffolding and Document Ergonomics**

Formatting helps readers see how a text is organized and decide where to spend attention. Headings, lists and tables show structure that the reader would otherwise have to infer from the prose.

### **The Signaling Principle**

Research by Robert Lorch and Richard Mayer supports the signaling principle: cues such as headings, previews, summaries and typographic emphasis improve memory for a text's structure and main ideas [69, 74]. A meta-analysis found moderate benefits for retention and smaller ones for transfer [70]. The benefit is smaller for readers who already know the domain [70], and signaling helps most when a text's structure is not otherwise obvious [69].  
**Over-signaling.** Emphasis works by contrast, so heavy bolding weakens every individual cue. No study sets a precise limit. Emphasize sparingly, only for things the reader must not miss.

### **Information Foraging and Scanning Topologies**

Peter Pirolli and Stuart Card's Information Foraging Theory models information seeking with ideas from optimal foraging in ecology [71]. Readers follow "information scent", cues that suggest a passage holds what they want, and weigh it against the cost of reading. Unclear labels and structure can make it harder to judge where useful information is located.  
Nielsen Norman Group eye-tracking studies of web pages found that users often scan in an **F-shaped pattern**: across the top, partly across a little lower, then down the left edge. They describe this as one of several patterns and the result of weak formatting [72]. When pages have clear subheadings, users more often show a **layer-cake pattern**: they scan the headings and drop into the section they need [72].  
**Scope.** This research describes people *scanning web pages* for something specific. A reader working through a chat answer or an argument from top to bottom is in a different situation. Formatting for scanning helps reference material and long documents. It does less for short answers and can break up reasoning that needs to flow (see *Coherence Relations and Connectives*).

### **Spatial Contiguity and the Split-Attention Effect**

The split-attention effect (Chandler & Sweller 1991) shows that when learners must mentally combine information from separate sources, such as a diagram and a separate block of text, placing the sources together improves learning [73]. Mayer calls the design rule the spatial contiguity principle [74]. The research concerns *physically separated sources*, such as diagrams and their labels. Applying it to tables versus prose is an analogy, not a tested result:

* **Tables** help when the reader needs to look up or compare specific values across several items and attributes. Cognitive fit theory (Vessey 1991) finds that tables suit lookup of exact values, graphs suit trends, and the right format depends on the task [75]. Complex causal explanations may need accompanying prose. Tables can still contain short explanations, exceptions, and comparison criteria.  
* **Lists** suit steps, options, or requirements, including ordered steps that depend on each other. Preserve needed conditions and causal links inside or between items. Fragmentation, not list syntax itself, is the concern [80].  
* **Paragraph length** helps readers find their place and spot topic changes. Line length is a separate layout variable studied in screen reading [76]; this does not establish that paragraph length has no effect on navigation or line tracking. A paragraph should cover one idea; a 3–4 line limit is a style preference, not a research finding.

## **Algorithmic Blueprint: The Cognitive AI Writing Skill**

The following is a proposed editorial workflow. The cited studies do not compare it with a single prompt or establish that an orchestrated state machine is necessary. Use the simplest process that meets the task, and evaluate the result with readers.

### **Stage 0: Establish Audience, Task, and Evidence**

1. **Audience:** Use stated or demonstrated topic knowledge, language familiarity, and access needs. Do not force readers into a fixed novice/expert binary. Make background skippable for mixed audiences.
2. **Task:** Decide whether readers need to find a fact, follow instructions, understand a mechanism, compare options, or evaluate an argument. Combine formats when needed.
3. **Evidence and disagreement:** Identify what is known, uncertain, disputed, or missing. Use refutation only for a relevant, demonstrably false belief; disagreement about values, priorities, or costs is not automatically a misconception.
4. **Constraints:** Preserve factual meaning, source attribution, conditions, quantities, and uncertainty. Do not infer private traits or assume objections that the audience has not expressed.

Select an architecture below only if it fits. An ordinary explanation without a misconception can simply state the idea, explain it, give an example, and note its limits.

### **Stage 1: Macro-Structural Phasing**

Three possible structures are outlined below; they are not an exhaustive taxonomy:

#### **Architecture A: The Refutation / Conceptual Change Triad (For Relevant Misconceptions)**

* **Beat 1 (Activate Intuition):** State the common intuitive assumption clearly, validating why it appears plausible [7].  
* **Beat 2 (Explicit Correction):** State explicitly what is incorrect and present the relevant counterevidence. An anomaly alone may not make the correction clear [7, 24].  
* **Beat 3 (Mechanistic Causal Resolution):** Present the validated scientific or systemic mechanism in immediate proximity, so the reader has a usable alternative explanation [7].

#### **Architecture B: The Persuasive Framing Pivot (For Belief Revision / CMV Dynamics)**

* **Beat 1 (Establish Common Ground):** Early in the piece, restate the reader's position and premises fairly, in terms they would accept, and acknowledge what is reasonable in it (*"Given Y, concluding X makes sense"*) as an editorial practice. Reactance theory offers a possible rationale, not direct validation of this opening [68].  
* **Beat 2 (Reframe):** Introduce evidence, variables or framings the reader has not considered, using new terms where they help. The CMV association does not justify changing accurate terminology merely to reduce word overlap [8].  
* **Beat 3 (Focus):** Prioritize the trade-offs relevant to the reader’s decision while retaining material objections and exceptions. In a multi-turn conversation, recognize when further rounds are unlikely to help; the CMV decline over several rounds is a correlation in conversations, not a turn limit for documents [8].

#### **Architecture C: The Executive BLUF Matrix (For Decision Makers)**

* **Beat 1 (Bottom Line Up Front):** Deliver the core recommendation, decision outcome, or critical finding early when the task calls for it. BLUF is a professional convention, not a result established by the cited cognitive studies.  
* **Beat 2 (Options and Trade-offs):** When several options are compared on the same attributes, use a table [75]. Explain the reasoning behind the recommendation in prose.  
* **Beat 3 (Next Steps):** List concrete next steps, and put background material after the main content or in an appendix when that helps navigation.

### **Stage 2: Micro-Syntactic and Lexical Engine**

During sentence generation, apply these heuristics. Each is a tendency to follow, not a hard threshold:

* **Subject-Verb Proximity:** Keep the main subject and its verb close. When a long modifier separates them, move it after the verb or into a separate sentence. No fixed word limit [48, 49].  
* **Agent-Action Alignment:** Where possible, make the people or things that act the grammatical subjects, and express the main actions as verbs [33].  
* **Nominalization Check:** Flag a nominalization only when it **hides an actor or action** and is carried by a **weak verb** (*conduct, perform, make, occur, result in, provide*). Rewrite those with a real subject and verb. **Do not** flag technical terms (*photosynthesis*, *encryption*), lexicalized nouns (*information*, *government*, *mechanism*), or nominalizations that refer back to the previous clause as given information (*"This reduction…"*) [66].  
* **Calibrated Hedging:** Cut stacked, defensive qualifiers (*"It should be understood that it might potentially be the case that"*). State uncertainty at the scope of each affected claim, in proportion to the evidence (*"The evidence supports two interpretations"*). Never remove a hedge from a claim that is actually uncertain.  
* **Given-New Progression:** Connect new information to accessible context; familiar-to-new order is one useful default, not a rule for every sentence [55].  
* **Explicit Relations:** When one sentence explains, contrasts with or follows from another, say so with a connective that names the relation (*because, so, but, although*). Use additive connectives when addition is the intended relation; remove them when redundant [77, 78].  
* **Consistent Reference:** Keep one term per concept, and name the referent instead of "this" or "it" when it could be ambiguous [79].

### **Stage 3: Formatting Pass**

Format to fit the content and the reading situation. Do not apply a fixed visual template:

* **Headings:** Use headings in long documents and reference material that readers will scan or come back to. Short answers and continuous arguments usually need none. Choose informative headings: a conclusion, topic, or reader question can be appropriate.  
* **Lists:** Use lists for steps, options, and requirements. Preserve conditions and logical links, using complete sentences or accompanying prose where needed [80].  
* **Bold:** Use bold sparingly, for the few things the reader must not miss. Consistent bold lead-ins can help scanning; use them when they provide useful labels. They are not reliable evidence of machine authorship.  
* **Paragraphs:** One idea per paragraph. Keep paragraphs short in on-screen and scannable text, but don't split a single line of reasoning into fragments to meet a length limit [76].  
* **Tables:** Use a table when the reader needs to compare or look up values across several items and attributes [75]. Even a small table can help comparison. Include prose when the reasoning or exceptions cannot be understood from the cells alone.

| System Parameter | Algorithmic Directive | Cognitive Science & Empirical Rationale |
| :---- | :---- | :---- |
| **Attentional Chunking** | Avoid making the reader hold several unconnected conditions or qualifiers before the main claim. Link each new idea to something already established. | Capacity estimates depend on task [12]; knowledge and retrieval structures support extended comprehension [45]. |
| **Syntactic Proximity** | Keep the main subject and verb close; move long modifiers after the verb. No fixed word limit. | Reduces DLT integration cost [5]; expectation effects mean distance is not always harmful [48, 49]. |
| **Nominalization Check** | Rewrite nominalizations that hide an actor and need a weak verb. Keep technical terms, lexicalized nouns and back-references. | Restores who-did-what (Williams; Sword) [18, 33] while keeping grammatical metaphor's cohesive uses [66]. |
| **Information Density** | Cut empty filler; spread unfamiliar concepts out instead of packing them into one clause; preserve useful information. | Surprisal predicts reading cost [51, 52]; it is not a standalone measure of usefulness or writing quality. |
| **Thematic Flow** | Connect new claims to accessible context; use given-to-new order where helpful. | Given-New Contract (Haviland & Clark) [55]. |
| **Coherence** | Mark causal and contrastive relations with explicit connectives; keep reference consistent; preserve the reasoning in any format. | Connectives can aid processing; recall effects vary [77, 78]; reader knowledge moderates effects of cohesion [58]. |
| **Pedagogical Cycle** | For entrenched misconceptions, use the refutation triad (Misconception → Explicit correction → Explanation). | Co-activating the old and new ideas lets the reader notice the conflict (KReC) [63]; misconception-based instruction outperformed exposition in a physics study [86]. |
| **Curiosity Management** | In conceptual explanations, set an accessible baseline before revealing a gap, and close the gap promptly. Not for decision documents. | Curiosity peaks with partial knowledge (Loewenstein; Kang et al.) [25, 65]. |
| **Epistemic Calibration** | Cut defensive filler; state uncertainty at the scope of each affected claim. | Uncertainty communication has direct experimental evidence [85]; hedge counts in CMV are confounded by length [8]. |
| **Reframing** | State the reader's position fairly, then bring in new evidence and framings. | Normalized content-word overlap correlated with persuasion, but no reframing intervention was tested [8]. |
| **Expertise Tuning** | Adjust explanations to demonstrated topic knowledge; for mixed audiences, conclusion first with brief definitions in passing. | Expertise Reversal Effect (Kalyuga et al.) [59]. |
| **Formatting** | Choose format by content: headings for long or scannable documents, lists for parallel items, tables for lookup across items and attributes, sparing bold. | Signaling helps when structure is not otherwise obvious [69, 70]; cognitive fit [75]; fragmentation can obscure relations, but lists can preserve them [80]. |

## **Accessibility, Learning, and Verification**

### **Reader Diversity and Accessible Delivery**

Domain expertise is only one dimension. Language familiarity, literacy, disability, reading conditions, and assistive technology can change what is accessible. Much of the cited evidence concerns particular educational tasks or English-language settings; it does not establish equal effects across languages and populations. Restaurant and airport scripts, for example, should not be assumed to be familiar to everyone.

W3C cognitive-accessibility guidance recommends clear words, literal language, manageable instructions, and unambiguous formatting [83]. Its supplemental guidance is a design resource, not a controlled experiment or a claim that every recommendation is required for WCAG conformance. In web delivery, meaningful heading structure supports navigation, including through assistive technology [84]. Check the rendered output, not only its Markdown source. Ask representative readers to try it; no single simplified version meets every access need.

### **Learning Requires More Than Fluent Exposition**

For instructional material, consider opportunities to retrieve and apply the idea. Karpicke and Blunt found benefits from retrieval practice on later comprehension and inference questions about science texts [82]. A practical adaptation is an optional closed-text explanation or application question followed by an answer and corrective feedback. The exact adaptation is a design proposal, not something tested by that study. Do not add quizzes to a lookup answer or claim that clearer prose alone guarantees retention.

### **Accuracy, Uncertainty, and Success Criteria**

A rewrite must preserve who did what, quantifiers, negation, conditions, causality, and evidential strength. Unknown agents should stay unknown. If two claims have different uncertainties, each may need its own qualification. Numerical estimates may need ranges and limitations; experiments on uncertainty communication found that numerical ranges generally did not substantially reduce trust in the studied settings [85]. Trust is nevertheless distinct from understanding or accuracy.

Readability scores, word counts, subjective ease, and AI-detection scores are insufficient success criteria. A practical evaluation should compare alternative drafts for the intended audience and task:

* **Lookup or action:** Can readers find the answer and execute the relevant steps accurately?
* **Understanding:** Can they explain the central claim and distinguish it from a plausible error?
* **Learning:** Can they recall and apply it after a delay?
* **Judgment:** Can they identify the evidence, uncertainty, and material trade-offs, whether or not they agree?

These are proposed evaluation criteria. The workflow has not been validated by the studies summarized here. Retain a simple baseline, measure errors as well as speed, and inspect whether a revision helps one audience while hurting another.

## **Conclusion and Operational Synthesis**

The evidence supports treating comprehension as an interaction among text, task, and reader knowledge. It motivates clearer reference, manageable dependencies, useful structure, and appropriate explanations. It does not justify universal sentence formulas, mandatory curiosity gaps, or claims of effortless learning.

Apply the editing heuristics with judgment, preserve factual meaning and uncertainty, and check whether readers can accomplish the intended task. The proposed AI writing workflow remains a design hypothesis until evaluated directly.

#### **Works cited**

> 1. Kintsch's CI Model of Comprehension \| PDF \| Perception \- Scribd, [https\://www\.scribd.com/document/883175122/Kintsch-2005-Overview-of-Top-Down-and-Bottom-Up-Effects-CI](https://www.scribd.com/document/883175122/Kintsch-2005-Overview-of-Top-Down-and-Bottom-Up-Effects-CI)  
> 2. Cowan, N. (2001). The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences*, 24(1), 87–114; discussion 114–185. [Publisher paper](https://doi.org/10.1017/S0140525X01003922).
> 3. Mastering Executive Persuasion Techniques \| PDF \- Scribd, [https\://www\.scribd.com/document/600388724/Change-the-way-you-persuade](https://www.scribd.com/document/600388724/Change-the-way-you-persuade)  
> 4. Lessons from Kerry Patterson \- Antoine Buteau, [https\://www\.antoinebuteau.com/lessons-from-kerry-patterson/](https://www.antoinebuteau.com/lessons-from-kerry-patterson/)  
> 5. The Dependency Locality Theory: A Distance-Based ... \- TedLab, [https\://tedlab.mit.edu/tedlab\_website/researchpapers/Gibson\_2000\_DLT.pdf](https://tedlab.mit.edu/tedlab_website/researchpapers/Gibson_2000_DLT.pdf)  
> 6. The dependency locality theory: A distance-based ... \- ResearchGate, [https\://www\.researchgate.net/publication/247829094\_The\_dependency\_locality\_theory\_A\_distance-based\_theory\_of\_linguistic\_complexity](https://www.researchgate.net/publication/247829094_The_dependency_locality_theory_A_distance-based_theory_of_linguistic_complexity)  
> 7. (PDF) Refutation Texts Compensate for Detrimental Effects of, [https\://www\.researchgate.net/publication/329661199\_Refutation\_Texts\_Compensate\_for\_Detrimental\_Effects\_of\_Misconceptions\_on\_Comprehension\_and\_Metacomprehension\_Accuracy\_and\_Support\_Transfer](https://www.researchgate.net/publication/329661199_Refutation_Texts_Compensate_for_Detrimental_Effects_of_Misconceptions_on_Comprehension_and_Metacomprehension_Accuracy_and_Support_Transfer)  
> 8. Winning Arguments: Interaction Dynamics and Persuasion, [https\://www\.cs.cornell.edu/\~cristian/pdfs/winning\_arguments.pdf](https://www.cs.cornell.edu/~cristian/pdfs/winning_arguments.pdf)  
> 9. On the Conversational Persuasiveness of Large Language Models, [https\://www\.researchgate.net/publication/381186642\_On\_the\_Conversational\_Persuasiveness\_of\_Large\_Language\_Models\_A\_Randomized\_Controlled\_Trial](https://www.researchgate.net/publication/381186642_On_the_Conversational_Persuasiveness_of_Large_Language_Models_A_Randomized_Controlled_Trial)  
> 10. Is working memory seven items or four? What Cowan found, [https\://news.fermi.ai/great-minds/nelson-cowan-four-chunks](https://news.fermi.ai/great-minds/nelson-cowan-four-chunks)  
> 11. The Magical Number Seven, Plus or Minus Two \- Wikipedia, [https\://en.wikipedia.org/wiki/The\_Magical\_Number\_Seven,\_Plus\_or\_Minus\_Two](https://en.wikipedia.org/wiki/The_Magical_Number_Seven,_Plus_or_Minus_Two)  
> 12. The Magical Mystery Four: How is Working Memory Capacity ... \- PMC, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC2864034/](https://pmc.ncbi.nlm.nih.gov/articles/PMC2864034/)  
> 13. Simplifying the Complex: Capacity Limits of Short-term Memory and, [https\://www\.thatfigtree.com/reflection-blog/simplifying-the-complex-capacity-limits-of-short-term-memory-and-its-implications-for-consumer-decision-making](https://www.thatfigtree.com/reflection-blog/simplifying-the-complex-capacity-limits-of-short-term-memory-and-its-implications-for-consumer-decision-making)  
> 14. Magical Mystery Four: Working Memory Limits \| PDF \- Scribd, [https\://www\.scribd.com/document/732810011/COWAN-N-How-Is-Working-Memory-Capacity-Limited-and-Why](https://www.scribd.com/document/732810011/COWAN-N-How-Is-Working-Memory-Capacity-Limited-and-Why)  
> 15. A distance-based theory of linguistic complexity. \- Semantic Scholar, [https\://www\.semanticscholar.org/paper/The-dependency-locality-theory%3A-A-distance-based-of-Gibson/53558f89cdf5027c29d2b81cd1f8465d01c2b3a2](https://www.semanticscholar.org/paper/The-dependency-locality-theory%3A-A-distance-based-of-Gibson/53558f89cdf5027c29d2b81cd1f8465d01c2b3a2)  
> 16. Linguistic complexity: locality of syntactic dependencies \- PubMed, [https\://pubmed.ncbi.nlm.nih.gov/9775516/](https://pubmed.ncbi.nlm.nih.gov/9775516/)  
> 17. A Cognitive Approach to Syntax: Dependency Grammar \- YouTube, [https\://www\.youtube.com/watch?v=S134LyV4Ojg](https://www.youtube.com/watch?v=S134LyV4Ojg)  
> 18. Words to watch for: zombie nouns \- Writing Short is Hard, [https\://shortishard.com/2018/03/28/words-to-watch-for-zombie-nouns/](https://shortishard.com/2018/03/28/words-to-watch-for-zombie-nouns/)  
> 19. Designing Effective Multimedia for Physics Education \- Bob van Vliet, [https\://www\.bobvanvliet.com/notes/designing-effective-multimedia-for-physics-education/](https://www.bobvanvliet.com/notes/designing-effective-multimedia-for-physics-education/)  
> 20. Change the way you persuade \- PubMed, [https\://pubmed.ncbi.nlm.nih.gov/12024759/](https://pubmed.ncbi.nlm.nih.gov/12024759/)  
> 21. How Do We Change Misconceptions Around Dyslexia?, [https\://irrc.education.uiowa.edu/blog/2025/06/how-do-we-change-misconceptions-around-dyslexia](https://irrc.education.uiowa.edu/blog/2025/06/how-do-we-change-misconceptions-around-dyslexia)  
> 22. Using a Refutation Text to Increase Dyslexia Knowledge in CSD, [https\://ir.library.illinoisstate.edu/cgi/viewcontent.cgi?article=1292\&context=tlcsd](https://ir.library.illinoisstate.edu/cgi/viewcontent.cgi?article=1292&context=tlcsd)  
> 23. Full article: Do Reading Goals Make a Difference for Refutation Text, [https\://www\.tandfonline.com/doi/full/10.1080/00220973.2024.2358480](https://www.tandfonline.com/doi/full/10.1080/00220973.2024.2358480)  
> 24. Schroeder, N. L., & Kucera, A. C. (2022). Refutation text facilitates learning: A meta-analysis of between-subjects experiments. *Educational Psychology Review*, 34, 957–987. [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8784251/).
> 25. Loewenstein, G. (1994). The psychology of curiosity: A review and reinterpretation. *Psychological Bulletin*, 116(1), 75–98. [Author-hosted paper](https://www.cmu.edu/dietrich/sds/docs/loewenstein/PsychofCuriosity.pdf).
> 26. The Curiosity Gap Explained: Why Your Brain Demands Answers, [https\://chunks.app/blog/the-curiosity-gap-explained](https://chunks.app/blog/the-curiosity-gap-explained)  
> 27. curiosity \- Carnegie Mellon University, [https\://www\.cmu.edu/dietrich/sds/docs/loewenstein/Curiosity\_IntlHandbookEmotEduc.pdf](https://www.cmu.edu/dietrich/sds/docs/loewenstein/Curiosity_IntlHandbookEmotEduc.pdf)  
> 28. Psychology of Curiosity: Review 1994 \| PDF \- Scribd, [https\://www\.scribd.com/document/921626557/GAP-de-CURIOSIDADE-Loewenstein-George-the-Psychology-of-Curiosity-a-Review-and-Reinterpretation](https://www.scribd.com/document/921626557/GAP-de-CURIOSIDADE-Loewenstein-George-the-Psychology-of-Curiosity-a-Review-and-Reinterpretation)  
> 29. The Science Behind Curiosity \- The Decision Lab, [https\://thedecisionlab.com/insights/society/the-science-behind-curiosity](https://thedecisionlab.com/insights/society/the-science-behind-curiosity)  
> 30. Zombie Nouns \- LSU, [https\://www\.lsu.edu/hss/english/files/university\_writing\_files/item51054.pdf](https://www.lsu.edu/hss/english/files/university_writing_files/item51054.pdf)  
> 31. The Zombie Noun Walk \- Helen Sword, [https\://www\.helensword.com/podcast-transcripts/the-zombie-noun-walk](https://www.helensword.com/podcast-transcripts/the-zombie-noun-walk)  
> 32. WRITING GUIDE \| Nominalizations: “Zombie nouns”, [https\://www\.skagit.edu/wp-content/uploads/2022/11/svcwc\_wg\_nominalizations.pdf](https://www.skagit.edu/wp-content/uploads/2022/11/svcwc_wg_nominalizations.pdf)  
> 33. Review of Style: Lessons in Clarity and Grace By Joseph Williams, [https\://grammarteaching.wordpress.com/2012/04/13/review-of-style-lessons-in-clarity-and-grace-by-joseph-williams/](https://grammarteaching.wordpress.com/2012/04/13/review-of-style-lessons-in-clarity-and-grace-by-joseph-williams/)  
> 34. Style: Some Notes on Clarity and Grace \- The Gospel Coalition, [https\://www\.thegospelcoalition.org/blogs/justin-taylor/style-some-notes-on-clarity-and-grace/](https://www.thegospelcoalition.org/blogs/justin-taylor/style-some-notes-on-clarity-and-grace/)  
> 35. Style: Ten Lessons in Clarity and Grace book by Joseph M. Williams, [https\://www\.thriftbooks.com/w/style-ten-lessons-in-clarity-and-grace\_gregory-g-colomb\_joseph-m-williams/250856/item/5314540/?isbn=0321479351\&idiq=5314540](https://www.thriftbooks.com/w/style-ten-lessons-in-clarity-and-grace_gregory-g-colomb_joseph-m-williams/250856/item/5314540/?isbn=0321479351&idiq=5314540)  
> 36. \[PDF\] Winning Arguments: Interaction Dynamics and Persuasion, [https\://www\.semanticscholar.org/paper/Winning-Arguments%3A-Interaction-Dynamics-and-in-Tan-Niculae/deeb93df329b21eb2975ac3052eaa3ef3466c931](https://www.semanticscholar.org/paper/Winning-Arguments%3A-Interaction-Dynamics-and-in-Tan-Niculae/deeb93df329b21eb2975ac3052eaa3ef3466c931)  
> 37. Winning Arguments: Interaction Dynamics and Persuasion, [https\://web.stanford.edu/class/cs224c/winter2023/slides/winning\_arguments\_0126.pdf](https://web.stanford.edu/class/cs224c/winter2023/slides/winning_arguments_0126.pdf)  
> 38. changemyview \| Welcome to Chenhao Tan's Personal Website\!, [https\://chenhaot.com/papers/changemyview/](https://chenhaot.com/papers/changemyview/)  
> 39. Crucial Conversations \- Sarah Nilsson, [https\://www\.sarahnilsson.org/learn/crucial-conversations/](https://www.sarahnilsson.org/learn/crucial-conversations/)  
> 40. Interaction Dynamics and Persuasion Strategies in Good-faith, [https\://arxiv.org/abs/1602.01103](https://arxiv.org/abs/1602.01103)  
> 41. On the Conversational Persuasiveness of Large Language Models, [https\://arxiv.org/pdf/2403.14380](https://arxiv.org/pdf/2403.14380)  
> 42. Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2025; corrected 2026). On the conversational persuasiveness of GPT-4. *Nature Human Behaviour*, 9, 1645–1653. [Corrected full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12367540/). See correction [81].
> 43. Change the Way You Persuade by Gary A. Williams and Robert B, [https\://doceru.com/doc/1xnsvv0](https://doceru.com/doc/1xnsvv0)


#### **Additional references**

> 44. Oberauer, K., et al. (2016). What limits working memory capacity? *Psychological Bulletin*, 142(7), 758–799.  
> 45. Ericsson, K. A., & Kintsch, W. (1995). Long-term working memory. *Psychological Review*, 102(2), 211–245.  
> 46. Sweller, J. (2010). Element interactivity and intrinsic, extraneous, and germane cognitive load. *Educational Psychology Review*, 22, 123–138.  
> 47. de Jong, T. (2010). Cognitive load theory, educational research, and instructional design: Some food for thought. *Instructional Science*, 38, 105–134. [Full text](https://doi.org/10.1007/s11251-009-9110-0).
> 48. Konieczny, L. (2000). Locality and parsing complexity. *Journal of Psycholinguistic Research*, 29(6), 627–645.  
> 49. Vasishth, S., & Lewis, R. L. (2006). Argument-head distance and processing complexity: Explaining both locality and antilocality effects. *Language*, 82(4), 767–794.  
> 50. Jäger, L. A., Engelmann, F., & Vasishth, S. (2017). Similarity-based interference in sentence comprehension: Literature review and Bayesian meta-analysis. *Journal of Memory and Language*, 94, 316–339.  
> 51. Hale, J. (2001). A probabilistic Earley parser as a psycholinguistic model. *Proceedings of NAACL*.  
> 52. Levy, R. (2008). Expectation-based syntactic comprehension. *Cognition*, 106(3), 1126–1177.  
> 53. Jaeger, T. F., & Levy, R. (2007). Speakers optimize information density through syntactic reduction. *NIPS 19*; Jaeger, T. F. (2010). Redundancy and reduction: Speakers manage syntactic information density. *Cognitive Psychology*, 61(1), 23–62.  
> 54. Smith, N. J., & Levy, R. (2013). The effect of word predictability on reading time is logarithmic. *Cognition*, 128(3), 302–319.  
> 55. Haviland, S. E., & Clark, H. H. (1974). What's new? Acquiring new information as a process in comprehension. *Journal of Verbal Learning and Verbal Behavior*, 13(5), 512–521.  
> 56. Baldassano, C., Chen, J., Zadbood, A., Pillow, J. W., Hasson, U., & Norman, K. A. (2017). Discovering event structure in continuous narrative perception and memory. *Neuron*, 95(3), 709–721.  
> 57. Baldassano, C., Hasson, U., & Norman, K. A. (2018). Representation of real-world event schemas during narrative perception. *Journal of Neuroscience*, 38(45), 9689–9699.  
> 58. McNamara, D. S., Kintsch, E., Songer, N. B., & Kintsch, W. (1996). Are good texts always better? Interactions of text coherence, background knowledge, and levels of understanding in learning from text. *Cognition and Instruction*, 14(1), 1–43.  
> 59. Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.  
> 60. Rozenblit, L., & Keil, F. (2002). The misunderstood limits of folk science: An illusion of explanatory depth. *Cognitive Science*, 26(5), 521–562.  
> 61. Muller, D. A. (2008). *Designing effective multimedia for physics education* (Doctoral dissertation). University of Sydney.  
> 62. Gehrmann, S., Strobelt, H., & Rush, A. M. (2019). GLTR: Statistical detection and visualization of generated text. *ACL: System Demonstrations*, 111–116. [Paper and metadata](https://aclanthology.org/P19-3019/).
> 63. Kendeou, P., & O'Brien, E. J. (2014). The Knowledge Revision Components (KReC) framework. In D. N. Rapp & J. L. G. Braasch (Eds.), *Processing Inaccurate Information*. MIT Press.  
> 64. Litman, J. A. (2005). Curiosity and the pleasures of learning: Wanting and liking new information. *Cognition and Emotion*, 19(6), 793–814.  
> 65. Kang, M. J., Hsu, M., Krajbich, I. M., Loewenstein, G., McClure, S. M., Wang, J. T., & Camerer, C. F. (2009). The wick in the candle of learning: Epistemic curiosity activates reward circuitry and enhances memory. *Psychological Science*, 20(8), 963–973.  
> 66. Halliday, M. A. K., & Martin, J. R. (1993). *Writing Science: Literacy and Discursive Power*. Falmer Press.  
> 67. Morey, R. D., et al. (2022). A pre-registered, multi-lab non-replication of the action-sentence compatibility effect (ACE). *Psychonomic Bulletin & Review*, 29, 613–626.  
> 68. Brehm, J. W. (1966). *A Theory of Psychological Reactance*. Academic Press.  
> 69. Lorch, R. F. (1989). Text-signaling devices and their effects on reading and memory processes. *Educational Psychology Review*, 1(3), 209–234.  
> 70. Schneider, S., Beege, M., Nebel, S., & Rey, G. D. (2018). A meta-analysis of how signaling affects learning with media. *Educational Research Review*, 23, 1–24.  
> 71. Pirolli, P., & Card, S. (1999). Information foraging. *Psychological Review*, 106(4), 643–675.  
> 72. Pernice, K. (2017). F-shaped pattern of reading on the web: Misunderstood, but still relevant (even on mobile). Nielsen Norman Group.  
> 73. Chandler, P., & Sweller, J. (1991). Cognitive load theory and the format of instruction. *Cognition and Instruction*, 8(4), 293–332.  
> 74. Mayer, R. E. (2009). *Multimedia Learning* (2nd ed.). Cambridge University Press.  
> 75. Vessey, I. (1991). Cognitive fit: A theory-based analysis of the graphs versus tables literature. *Decision Sciences*, 22(2), 219–240.  
> 76. Dyson, M. C. (2004). How physical text layout affects reading from screen. *Behaviour & Information Technology*, 23(6), 377–393.  
> 77. Millis, K. K., & Just, M. A. (1994). The influence of connectives on sentence comprehension. *Journal of Memory and Language*, 33(1), 128–147.  
> 78. Sanders, T. J. M., & Noordman, L. G. M. (2000). The role of coherence relations and their linguistic markers in text processing. *Discourse Processes*, 29(1), 37–60. [Publisher abstract](https://doi.org/10.1207/S15326950dp2901_3).  
> 79. Graesser, A. C., McNamara, D. S., Louwerse, M. M., & Cai, Z. (2004). Coh-Metrix: Analysis of text on cohesion and language. *Behavior Research Methods, Instruments, & Computers*, 36(2), 193–202.  
> 80. Tufte, E. R. (2003). *The Cognitive Style of PowerPoint*. Graphics Press.
> 81. Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2026, September 3). Author correction: On the conversational persuasiveness of GPT-4. *Nature Human Behaviour*, 10, 2047. [Correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC13683042/).
> 82. Karpicke, J. D., & Blunt, J. R. (2011). Retrieval practice produces more learning than elaborative studying with concept mapping. *Science*, 331, 772–775. [Abstract](https://pubmed.ncbi.nlm.nih.gov/21252317/). [Author-hosted paper](https://learninglab.psych.purdue.edu/downloads/2011/2011_Karpicke_Blunt_Science.pdf).
> 83. W3C Web Accessibility Initiative. Use clear and understandable content. *Supplemental guidance to WCAG 2*. [Guidance](https://www.w3.org/WAI/WCAG2/supplemental/objectives/o3-clear-content/). Accessed 9 November 2026.
> 84. W3C Web Accessibility Initiative. Page structure tutorial. [Guidance](https://www.w3.org/WAI/tutorials/page-structure/). Accessed 9 November 2026.
> 85. van der Bles, A. M., van der Linden, S., Freeman, A. L. J., & Spiegelhalter, D. J. (2020). The effects of communicating uncertainty on public trust in facts and numbers. *PNAS*, 117(14), 7672–7683. [Paper](https://doi.org/10.1073/pnas.1913678117).
> 86. Muller, D. A., Bewes, J., Sharma, M. D., & Reimann, P. (2008). Saying the wrong thing: Improving learning with multimedia by including misconceptions. *Journal of Computer Assisted Learning*, 24(2), 144–155. [Publisher abstract](https://doi.org/10.1111/j.1365-2729.2007.00248.x).
> 87. Clark, T. H., Martin, M. B., & Mahowald, K. (2026). Why is AI-generated language so hard to understand? *arXiv preprint* arXiv:2610.29162. [Preprint](https://arxiv.org/abs/2610.29162).
