# **Neurocognitive Foundations of Textual Comprehension: Designing an Architectural Framework for Machine-Generated Writing**

Human reading comprehension is not an unmediated recording of sensory input; it is an active, resource-constrained process of neural reconstruction [1]. When an individual reads, the brain must parse orthographic symbols, construct syntactic hierarchies, hold transient propositions in working memory, and integrate novel assertions into pre-existing long-term memory schemas [1]. When an artificial intelligence system optimizes primarily for defensive precision—layering qualifications, nested subordinate clauses, passive verb structures, and reflexive hedging—it introduces severe cognitive friction [3]. The resulting prose overburdens the human neural architecture, precipitating comprehension breakdown [5].  
Grounding generative parameters in cognitive psychology, psycholinguistics, educational pedagogy, empirical persuasion dynamics, and document ergonomics provides an operational framework that minimizes extraneous cognitive overhead while maximizing semantic transfer and audience alignment [2].

## **Working Memory Bottlenecks and Syntactic Processing Limits**

### **The Four-Chunk Working Memory Ceiling**

For decades, popular discourse relied on George Miller’s 1956 formulation that human short-term memory can retain 7 ± 2 chunks of information [2]. Later work has largely replaced this estimate [2]. (Miller himself offered the figure partly tongue-in-cheek [11].) Nelson Cowan argued that Miller’s classic digit-span and word-span tests were confounded by active verbal rehearsal strategies, learned mnemonic associations, and transient sensory memory buffers [2]. When experimental designs prevent rehearsal or test running memory spans where list endings are unpredictable, young adults exhibit a central working memory capacity limit of only 4 ± 1 chunks, frequently settling closer to three items [12].  
Cowan treats this figure as the capacity of the focus of attention [2]. The exact limit is still debated: slot models posit a fixed number of items, while resource models posit a shared pool that degrades gradually as load rises [44]. Within this architecture, a chunk is defined as an integrated mental representation whose internal composition depends entirely on the reader's prior knowledge [10]. For a domain expert, an entire multi-variable physical law constitutes a single chunk; for a novice, each individual variable acts as an unintegrated, capacity-draining item [10]. When expository prose forces a reader to maintain multiple disparate conditions, qualifying adjectives, and contextual disclaimers before presenting the core predicate, it rapidly exhausts this four-chunk buffer [2]. Once the limit is breached, antecedent concepts drop from active awareness, and the reader has to re-read [2].  
**Caveat: long-term working memory.** Cowan's estimates come from list-recall tasks, not from reading connected text. Ericsson and Kintsch showed that skilled readers get around the span limit: they encode what they read into long-term memory structures that stay reachable through retrieval cues [45]. This explains how readers follow paragraphs far longer than four items. The practical consequence: the four-chunk limit bites hardest when material is *unconnected* to what the reader knows or to the preceding text. Coherent text that links each new idea to stored knowledge lets the reader offload it; disconnected lists of conditions do not. Treat "four chunks" as a warning about unintegrated material, not a hard count of words or clauses.

### **Cognitive Load Theory in Expository Discourse**

John Sweller’s Cognitive Load Theory delineates three distinct forms of mental processing load that interact within this constrained buffer:

* **Intrinsic Cognitive Load:** The inherent difficulty of the conceptual material, determined by the degree of element interactivity—the number of conceptual elements that must be processed simultaneously to achieve understanding.  
* **Extraneous Cognitive Load:** The unnecessary cognitive effort imposed by poor instructional design, convoluted syntactic formatting, split attention, or superfluous qualification.  
* **Germane Cognitive Load:** The productive mental effort directed toward constructing, refining, and automating long-term schemas.

Sweller later revised the model: germane load is no longer treated as a separate, additive type, but as the working memory the learner devotes to intrinsic load [46]. CLT's load measures, mostly self-report ratings, have also been criticized as hard to validate [47]. The core prescription survives these revisions.

Comprehension fails when intrinsic and extraneous load together exceed what working memory can handle. Writers cannot change intrinsic load without changing the subject, so they should cut extraneous load. LLMs often add extraneous load by packing defensive qualifications into the main clause. The reader then spends working memory on qualifiers before reaching the claim [10].

### **Dependency Locality and Cue-Based Retrieval**

Edward Gibson’s Dependency Locality Theory (DLT) provides a metric-driven explanation for reading difficulty at the sentence level [6]. DLT posits that the computational cost of sentence processing is divided into storage cost—the memory resources required to maintain open syntactic predictions—and integration cost—the memory resources required to connect a newly encountered word with its syntactic dependent over an intervening linear distance [5]. In DLT, integration cost grows with the number of new discourse referents (roughly, nouns and verbs) introduced between two dependent words [5]. When an author separates a subject from its verb with relative clauses or parenthetical qualifications, the subject's activation decays, and reconnecting it at the verb takes measurably longer, especially in center-embedded structures [5].  
Richard Lewis and Shravan Vasishth extended this account with cue-based retrieval. In their model, the parser does not search memory in order; it retrieves earlier words by matching features such as "singular noun, animate". Intervening nouns that share those features can interfere with retrieval. The evidence is more modest than the theory suggests: a Bayesian meta-analysis found clear interference effects mainly in *ungrammatical* sentences, with weak evidence for slowdowns in grammatical ones [50].  
**Locality is not the whole story.** Expectation also matters. Material between a verb and its arguments can sometimes make the verb *easier* to read, because it narrows down what comes next (anti-locality; Konieczny 2000; Vasishth & Lewis 2006) [48, 49]. The safe writing rule is relative, not absolute: keep the main subject and verb reasonably close, and move long modifiers after the verb when you can.

| Theoretical Model | Primary Researcher | Core Metric or Capacity Limit | Primary Mechanism of Comprehension Failure |
| :---- | :---- | :---- | :---- |
| **Focus of Attention Capacity** | Nelson Cowan (2001) [2] | 4 ± 1 chunks in list-recall tasks [12] | Losing earlier information when unintegrated items exceed the limit [10] |
| **Long-Term Working Memory** | K. Anders Ericsson & Walter Kintsch (1995) [45] | No fixed span; depends on retrieval structures built from prior knowledge | Text that is not connected to prior knowledge or earlier text cannot be offloaded [45] |
| **Cognitive Load Theory** | John Sweller (1988; revised 2010) [46] | Intrinsic and extraneous load (germane folded into intrinsic in 2010) | Working memory spent on non-essential complexity |
| **Dependency Locality Theory** | Edward Gibson (1998, 2000) [15] | Integration cost by number of intervening new discourse referents [5] | Slower integration at the verb after long or nested dependencies [5] |
| **Cue-Based Retrieval** | Richard Lewis & Shravan Vasishth (2005) | Retrieval interference from feature-matching distractors | Slowdowns and occasional misretrieval; strongest evidence in ungrammatical sentences [50] |
| **Classical Memory Span** | George Miller (1956) [2] | 7 ± 2 items (uncontrolled for rehearsal) [12] | Miscalculating reader bandwidth by conflating pure storage with mnemonic strategies [2] |

## **Information Theory, Discourse Pacing, and Mental Models**

### **Uniform Information Density and Surprisal Theory**

Two related but distinct theories apply here:

* **Surprisal theory** (Hale 2001; Levy 2008) is a theory of *comprehension*. A word's surprisal is the negative log probability of that word given its context. Reading time rises with surprisal, roughly in proportion [51, 52, 54]. High surprisal makes reading slower; it does not by itself cause comprehension failure.  
* **The Uniform Information Density (UID) hypothesis** (Jaeger & Levy 2007; Jaeger 2010) is mainly a theory of *production*. It proposes that speakers spread information evenly, for example by keeping the optional "that" in a complement clause when the next words would otherwise be surprising [53]. Its application to writing is an extrapolation.

Together they suggest two failure patterns in AI text:

* **Dense clusters:** Several unfamiliar, abstract ideas packed into one clause. Each is costly to process, and the reader has no low-cost words in between to catch up.  
* **Empty stretches:** Stacked hedges, filler and platitudes (*"It is vital to bear in mind that under a variety of circumstances..."*) carry almost no information. That the reader then disengages is plausible, but no surprisal study shows it directly.

**LLM text tends toward the second failure.** Language models generate high-probability words, so their output has unusually low and uniform surprisal. Detection tools exploit this pattern [62]. The problem with typical LLM prose is predictability and sameness, not overload. Good prose places unfamiliar terms inside familiar sentence frames, but it also says something the reader could not have predicted.

### **The Given-New Contract**

Susan Haviland and Herbert Clark's Given-New Contract (1974) predates UID and does not derive from it [55]. It parallels older Prague School work on theme and rheme (functional sentence perspective). The principle holds that every sentence should begin with information the reader already knows or that was established in the immediately preceding clause (the "given" information), serving as a cognitive anchor, and conclude with the novel claim or payload (the "new" information).  
When writers violate the Given-New Contract—by front-loading novel, highly abstract concepts into the subject position and burying the contextual anchor at the end of the clause—the reader must maintain the unanchored new concept in working memory while scanning backward to locate its conceptual referent. Enforcing a consistent Given-New progression establishes clear Topic-Focus chaining across paragraphs, ensuring seamless integration into the reader’s mental model.

### **Event Scripts and Situation Models**

Human memory does not record verbatim streams of reality; it reconstructs experience using pre-existing structural frameworks known as schemas or event scripts. Originally theorized by Roger Schank and Robert Abelson to describe stereotyped sequences of action, scripts provide an inferential scaffold that reduces the cognitive overhead required to comprehend continuous reality.  
Neuroimaging is consistent with this account. In fMRI studies of people watching and listening to narratives, Christopher Baldassano and colleagues found that activity patterns in higher-order regions shift at event boundaries and stay stable within an event [56]. These patterns are similar across individuals. A follow-up study found that the medial prefrontal cortex and related regions carry representations of familiar script types, such as restaurant or airport sequences, across different stories [57]. (fMRI measures blood-oxygen signals, not neural firing.) These studies used narratives. Extending them to expository writing conventions is this document's own inference: text that follows a predictable structure plausibly lets readers rely on expectations and save attention for new content. Event Segmentation Theory (Zacks and colleagues) is the main behavioral framework behind this idea.  
Walter Kintsch’s Construction-Integration (CI) model explains how surface-level orthography transforms into deep comprehension through three representational tiers [1]:

> 1. **The Surface Code:** The exact linguistic and syntactic phrasing of the sentences. Memory for exact wording usually fades quickly, though not completely.  
> 2. **The Textbase:** The network of explicit propositions directly derived from the text, organized into predicate-argument structures.  
> 3. **The Situation Model:** The integrated mental microworld of the concept being described, merging the textbase with the reader’s pre-existing schemas and long-term knowledge [1].

A poorly structured text can leave the reader stuck at the surface code and textbase. When text is full of nested qualifications, readers spend working memory parsing syntax, and less remains for building a situation model [1]. Inference, problem-solving and transfer to new situations depend mainly on the situation model. Recall of what the text said draws more on the textbase.  
**Ease is not the same as learning.** Smooth surface processing helps, but it is not the goal in itself. McNamara and colleagues found that readers with high prior knowledge learned *more* from a less cohesive text, because the gaps made them generate inferences [58]. The Muller findings below show that fluent exposition can produce confident misunderstanding. Make the *syntax* easy, but leave the reader the *conceptual* work when the goal is learning rather than lookup.

### **The Expertise Reversal Effect**

A critical blind spot in explanatory writing is assuming that instructional scaffolding helps all readers equally. Research by Slava Kalyuga, Paul Ayres, Paul Chandler and John Sweller identifies the Expertise Reversal Effect: techniques that help novices, such as worked examples, integrated explanations and step-by-step guidance, lose their benefit for experts and can hurt them [59]. In many studies the benefit shrinks to zero rather than fully reversing.  
For a novice, explicit scaffolding provides structure they lack. For an expert, the same material is redundant. The expert still has to read it and check it against what they know, which adds extraneous load. Prose structure should therefore depend on the audience's knowledge: novices need definitions, examples and explicit causal steps, while experts need the conclusion early and domain terms without explanation.  
**Mixed or unknown audiences.** Many real audiences are mixed or unknown. A sensible default is to lead with the conclusion, define terms briefly in passing (for example in an appositive), and put extended background where experts can skip it.

## **Pedagogical Dynamics: Cognitive Conflict, Refutation, and Curiosity Gaps**

### **When Clear Exposition Fails**

A common assumption in explanatory writing is that a clear, logical explanation is enough to teach [19]. Derek Muller's doctoral research on physics teaching videos challenged this assumption [61]. For students who already held misconceptions, a clear, correct explanation often produced little conceptual change [19].  
Muller found that these students did not notice the conflict between their intuition and the explanation. They read the new information as agreeing with what they already believed. They rated the clear videos as clear and easy, and left more confident but no more correct [19]. Students who watched videos that first stated and then addressed common misconceptions found them more confusing but learned more [61].  
This is a fluency effect: the ease of processing the text was mistaken for understanding it. It is related to, but distinct from, the *illusion of explanatory depth* (Rozenblit & Keil 2002), in which people overestimate how well they understand how something works [60]. Writing meant to change a misconception must surface the conflict explicitly [7].

### **The Refutation Text Architecture**

To overcome deep-seated misconceptions, cognitive psychology emphasizes the use of refutation text structures [7]. Refutation texts do not merely state the correct facts; they explicitly invoke the reader's erroneous intuitive schema before systematically discrediting it [7]. Empirical research across diverse educational contexts demonstrates that refutation texts consistently produce superior long-term conceptual change, deeper inference generation, and enhanced metacomprehension accuracy compared to standard expository texts [7].  
The architecture of a refutation text follows a rigorous three-beat progression [7]:

> 1. **Explicit Misconception Statement:** The text articulates the common intuitive assumption, deliberately activating the erroneous mental schema within working memory [7].  
> 2. **Refutational Cue:** The text introduces an explicit linguistic marker signaling epistemic contradiction (e.g., *"Although this explanation seems intuitive, experimental data show it is incorrect"*) [21].  
> 3. **Mechanistic Resolution:** The text provides the scientifically validated causal explanation, demonstrating precisely why the anomaly occurs and replacing the disproven intuition [7].

Kendeou and O'Brien's Knowledge Revision Components (KReC) framework explains why proximity matters [63]. The old idea is never erased. When the misconception and the correct explanation are active together, readers notice the conflict and link the new explanation to the old idea. Over time, the new explanation wins the competition for retrieval [7]. A meta-analysis of between-subjects experiments found a moderate overall advantage for refutation texts [24].

### **Information Gap Theory**

The psychological engine driving this iterative learning process is curiosity. George Loewenstein's Information Gap Theory describes curiosity as an aversive feeling of deprivation that arises when a person notices a gap between what they know and what they want to know [25]. Later work treats this as only one kind of curiosity. Litman separates *deprivation* curiosity, the itch to close a specific gap, from *interest* curiosity, the pleasure of exploring [64]. Loewenstein proposed that curiosity rises with partial knowledge rather than with knowledge in general [25]. Kang and colleagues found curiosity highest when people were moderately confident they knew an answer (an inverted U) [65]. When a reader knows nothing about a domain, an information gap cannot be recognized, and the individual experiences complete apathy [25]. Conversely, when a reader possesses a foundational reference point and then recognizes a specific, bounded absence of knowledge, curiosity peaks [25]. Resolving this gap yields an immediate cognitive reward, satisfying the aversive deprivation [26].  
To harness this mechanism in explanatory writing, an author must establish a clear, accessible baseline before revealing the gap [29]. If an author opens with dense, abstract technical questions, the reader disengages because no schema exists to frame the absence [25]. If the author presents an intuitive, commonsense premise, secures the reader's assent, and then immediately reveals a striking anomaly within that premise, an acute information gap opens [26]. The reader's attention narrows on resolving the anomaly, which keeps them reading [26].  
**Limits.** A curiosity gap delays the answer, which conflicts with Bottom Line Up Front. Use gaps for conceptual explanation, not for decision documents or reference material. A gap must be closed promptly and in full; gaps left open or closed weakly are clickbait and cost trust.

## **Micro-Stylistic Mechanics: Lexical Economics and Agent Alignment**

### **Nominalizations and "Zombie Nouns"**

A common source of hard-to-read prose is the nominalization, which Helen Sword called the "zombie noun" [18]. A nominalization is a noun made from a verb or adjective, often with a suffix such as *\-tion*, *\-ment*, *\-ance* or *\-ity* (*implement → implementation*, *able → ability*). Sword argues that zombie nouns displace verbs and replace people with abstractions [30].  
The costs come mainly from what nominalizations remove. The person doing the action often disappears ("an evaluation was conducted" — by whom?). The sentence needs weak verbs ("conducted", "occurred", "resulted in") and extra prepositions to stay grammatical, which adds words without adding information [18]. The reader must also reconstruct the event that the noun compresses [18]. One popular explanation, that readers understand sentences by mentally simulating actions, is contested: a preregistered multi-lab study failed to replicate the action-sentence compatibility effect, a key piece of evidence for it [67].  
**Nominalizations also do legitimate work.** Halliday calls this "grammatical metaphor" [66]:

* **Back-reference:** "This reduction cut costs" turns the previous clause into a short given subject, which is exactly what the Given-New Contract asks for.  
* **Technical terms:** Many are nominalizations (*photosynthesis*, *inflation*, *regression*, *encryption*) and work as single chunks for readers who know them.  
* **Lexicalized nouns:** Most suffix matches are not zombie nouns at all: *nation*, *government*, *information*, *mechanism*, *attention*, *ability*.

The target is a nominalization that **hides an actor or an action** and needs a **weak verb** to carry it. Suffix matching alone mostly finds false positives.  
For example, asserting that:  
*"The implementation of systematic evaluation protocols resulted in the realization of productivity enhancements"*  
obscures the underlying scenario [18]. Reconstructing the sentence so that:  
*"When managers evaluated their teams systematically, workers produced more"*  
puts the people in the subject position and the actions in the verbs [18]. Note that the rewrite also adds information the original hid: who evaluated whom.

### **Agent-Action Alignment**

Joseph M. Williams, in *Style: Lessons in Clarity and Grace*, set out a practical model of readable expository writing [33]. *Style* is a craft manual built on teaching experience, not a set of experiments. Williams argued that readers judge prose clear when it follows two alignments:

> 1. **Characters must occupy the grammatical subject position** of the clause [33].  
> 2. **Core actions must be expressed through the main finite verbs** [33].

When an author violates these principles, characters disappear into obscure prepositional modifiers, and the core action of the clause is smothered under nominalized syntax [32]. Maintaining character-action alignment ensures that the grammatical hierarchy of the sentence mirrors the causal hierarchy of the underlying situation model [33].

### **The Technical Jargon Trade-off**

Randall Munroe’s *Thing Explainer* explores the extreme boundary of accessible writing by explaining complex mechanical and scientific concepts using exclusively the thousand most common English words. While this technique effectively strips away exclusionary academic jargon, it highlights a crucial cognitive trade-off. Technical terminology is not inherently detrimental; in specialized domains, a single technical term acts as a dense, pre-compiled cognitive chunk [10].  
To an audience with the proper background knowledge, the word "photosynthesis" represents a vast, integrated schema that can be loaded into working memory as a single Cowan chunk [10]. Forcing an explanation into an ultra-basic vocabulary prohibits the use of technical chunks, compelling the writer to describe complex concepts via clumsy, multi-word circumlocutions ("the power-making process inside plant leaves using sunbeams") [10]. These prolonged circumlocutions inflate word counts, increase linear dependency distances, and overburden Gibson’s locality constraints [5].  
The *Thing Explainer* paradigm serves as an effective diagnostic tool for stripping away empty, pretentious jargon, but it does not represent an optimal strategy for high-bandwidth professional communication. The goal of cognitive communication is not radical lexical impoverishment, but the deliberate deployment of functional, clearly defined chunks matched to the audience's existing situation model [1].

| Stylistic Feature | Typical AI Failure Mode | Cognitive Mechanism Impaired | Neurocognitively Optimized Syntax |
| :---- | :---- | :---- | :---- |
| **Nominalizations** | Turning actions into nouns that hide the actor, carried by weak verbs (*"conducted an evaluation"*) [18] | Reader must reconstruct who did what; extra words carry no information [18] | Rewrite actor-hiding nominalizations with a person or thing as subject and a real verb. Keep technical terms, lexicalized nouns, and back-references to the prior clause [66]. |
| **Dependency Distance** | Nesting long clauses and qualifiers between subject and verb [5] | Slower integration at the verb; more retrieval interference [5] | Keep the main subject and verb close; move long modifiers after the verb. No fixed word limit [48, 49]. |
| **Defensive Hedging** | Stacking modal qualifiers (*"could potentially tend to suggest"*) | Spends working memory on qualifiers instead of the claim [1] | Hedge in proportion to the evidence, once, at the right scope. Do not strip hedges from claims that are actually uncertain. |
| **Lexical Register** | Alternating between impenetrable polysyllabic jargon and patronizing oversimplification | Triggers either working memory overload or circumlocution-induced dependency fatigue [17] | Utilize high-bandwidth domain chunks when known; define novel chunks concretely [10]. |

## **Coherence Relations and Connectives**

Readers do not store a text as a list of separate claims. They connect sentences into a network of relations such as cause, contrast, condition, example and sequence. The situation model is built from these links. Comprehension depends heavily on how easily the reader can recover them.

### **Connectives Signal Relations**

Connectives make those relations explicit: *because*, *so*, *therefore*, *but*, *although*, *for example*, *then*. Experiments show measurable effects:

* **Causal connectives** ("…, *because* …") speed up reading of the following clause and improve memory and answers to questions about it (Millis & Just 1994) [77].  
* **Marked relations** are processed faster and recalled better than the same relation left implicit, especially for causal and contrastive relations (Sanders & Noordman 2000) [78].  
* **Referential cohesion**, repeating or clearly referring back to the same entities across sentences, helps low-knowledge readers most. Coh-Metrix research tracks it as a main predictor of difficulty [79].

The expertise caveat applies here too: readers with high prior knowledge can benefit from *less* explicit text because they fill gaps themselves [58]. Even so, causal and contrastive links that change the meaning should almost always be explicit.

### **Implications for Machine Writing**

* **Formatting can cut the links.** Converting reasoning into bullets or headings removes the connectives and leaves the reader to rebuild the relations. Tufte's critique of slide bullets makes the same argument: hierarchical fragments hide causal structure [80]. Arguments, explanations and trade-offs belong in connected prose.  
* **Use connectives that carry a real relation.** "Moreover", "Additionally" and "Furthermore" signal only that more follows, and LLMs overuse them. Prefer connectives that say *how* two sentences relate (*because*, *so*, *but*, *which means*), and use them only when that relation actually holds.  
* **Keep reference clear.** Introduce a term once and keep using it. Avoid "elegant variation" (switching synonyms for the same thing), which makes readers wonder whether a new entity has appeared. Use "this"/"it" only when the referent is unambiguous; otherwise name it ("this delay").  
* **Vary sentence length.** "One proposition per sentence" produces choppy text whose relations are invisible. Combining two closely related clauses with a connective often reads more clearly than two short sentences.

## **Empirical Persuasion Dynamics and Discourse Reality**

### **Insights from r/ChangeMyView and Argument Dynamics**

Large-scale observational data shows which features accompany successful persuasion. Chenhao Tan, Vlad Niculae, Cristian Danescu-Niculescu-Mizil and Lillian Lee studied Reddit's r/ChangeMyView (CMV), where original posters (OPs) award a delta (Δ) to replies that change their view [8].  
**Scope.** CMV users choose to post views they are open to changing. The data is observational, and the linguistic features predict persuasion only modestly. Treat the findings as correlations in a self-selected population, not causal rules.

> **To verify:** The three bullets below have not been checked against the paper's full text. Confirm them before the skill relies on them.

* **Hedging:** Persuasive replies contained *more* hedges than unsuccessful ones [8]. One plausible reading is that hedged claims are easier to accept and less likely to provoke reactance, the defensive response to perceived threats to one's freedom (Brehm 1966) [68]. This argues for removing *defensive filler* while keeping *calibrated* hedges.  
* **Diminishing returns in long exchanges:** The chance of a delta drops sharply after several back-and-forth rounds with the OP [8]. This is a correlation. Long threads may simply select for OPs who were never going to change their minds. It describes conversations, not single documents.  
* **Word overlap with the OP:** Persuasive replies tended to share function words with the OP but use *different content words*, bringing in new vocabulary and framing rather than repeating the OP's [8]. Whether persuaders first echo the OP's vocabulary and then diverge is a plausible hypothesis that the paper does not test.

### **LLM Conversational Persuasiveness and Personalization**

A randomized controlled trial by Francesco Salvi and colleagues (published in *Nature Human Behaviour*, 2025) had GPT-4 debate humans on socio-political topics in short, structured online debates [9, 42].

* When GPT-4 had basic demographic information about its opponent, it was more persuasive than a human in 64.4% of the debates where the two sides were not equally persuasive [9].  
* Personalized GPT-4 increased the odds of moving the opponent toward its position by 81.2% compared with human-human debates (p < 0.01) [9].  
* **Without personalization, GPT-4 did not differ significantly from humans.** The advantage came from tailoring, not from argument quality alone [9].  
* GPT-4's arguments used more analytical language and a more formal register than humans' arguments [9].

Tailoring an argument to the reader's knowledge, values and concerns makes it more effective. The authors present this mainly as a *risk* of AI persuasion at scale, not as a technique to use.

## **Visual Scaffolding and Document Ergonomics**

Formatting helps readers see how a text is organized and decide where to spend attention. Headings, lists and tables show structure that the reader would otherwise have to infer from the prose.

### **The Signaling Principle**

Research by Robert Lorch and Richard Mayer supports the signaling principle: cues such as headings, previews, summaries and typographic emphasis improve memory for a text's structure and main ideas [69, 74]. A meta-analysis found moderate benefits for retention and smaller ones for transfer [70]. The benefit is smaller for readers who already know the domain [70], and signaling helps most when a text's structure is not otherwise obvious [69].  
**Over-signaling.** Emphasis works by contrast, so heavy bolding weakens every individual cue. No study sets a precise limit. Emphasize sparingly, only for things the reader must not miss.

### **Information Foraging and Scanning Topologies**

Peter Pirolli and Stuart Card's Information Foraging Theory models information seeking with ideas from optimal foraging in ecology [71]. Readers follow "information scent", cues that suggest a passage holds what they want, and weigh it against the cost of reading. Text with no visible structure gives weak scent, and searchers move on.  
Nielsen Norman Group eye-tracking studies of web pages found that users often scan in an **F-shaped pattern**: across the top, partly across a little lower, then down the left edge. They describe this as one of several patterns and the result of weak formatting [72]. When pages have clear subheadings, users more often show a **layer-cake pattern**: they scan the headings and drop into the section they need [72].  
**Scope.** This research describes people *scanning web pages* for something specific. A reader working through a chat answer or an argument from top to bottom is in a different situation. Formatting for scanning helps reference material and long documents. It does less for short answers and can break up reasoning that needs to flow (see *Coherence Relations and Connectives*).

### **Spatial Contiguity and the Split-Attention Effect**

The split-attention effect (Chandler & Sweller 1991) shows that when learners must mentally combine information from separate sources, such as a diagram and a separate block of text, placing the sources together improves learning [73]. Mayer calls the design rule the spatial contiguity principle [74]. The research concerns *physically separated sources*, such as diagrams and their labels. Applying it to tables versus prose is an analogy, not a tested result:

* **Tables** help when the reader needs to look up or compare specific values across several items and attributes. Cognitive fit theory (Vessey 1991) finds that tables suit lookup of exact values, graphs suit trends, and the right format depends on the task [75]. Tables do not suit reasoning, causes or exceptions, which need sentences.  
* **Lists** suit parallel, independent items such as steps, options or requirements. They remove the connectives (*because*, *so*, *but*) that carry reasoning, so arguments should stay in prose [80].  
* **Paragraph length** helps readers find their place and spot topic changes. It has no effect on line-tracking accuracy; line length (characters per line) does [76]. A paragraph should cover one idea; a 3–4 line limit is a style preference, not a research finding.

## **Algorithmic Blueprint: The Cognitive AI Writing Skill**

To translate this multidimensional body of cognitive science, psycholinguistics, empirical persuasion, and visual ergonomics into an automated system, text generation must be governed by an adaptive, multi-stage processing pipeline. Rather than relying on a static, single-shot prompt, the AI writing skill operates as an orchestrated state machine.

### **Stage 0: The Adaptive Cognitive Intake Triage**

Before generating text, the system executes an automated triage to gather the three critical cognitive parameters that dictate textual structure:

> 1. **Reader Schema Depth (Novice vs. Domain Expert):**  
   * *Novice Profile:* Enforces foundational analogies, explicit step-by-step causal bridges, concrete physical grounding, and active refutation cycles [7]. Technical terms must be introduced alongside explicit definitions [10].  
   * *Expert Profile:* Suppresses introductory intuition pumps, analogies, and basic refutations to avoid the Expertise Reversal Effect. Deploys advanced domain terms as compressed cognitive macros and leads directly with structural findings [10].  
> 2. **Reading Goal and Task Dynamic:**  
   * *Decision / Executive Action:* Bottom Line Up Front (BLUF); headings if the document is long enough to scan; a table when several options are compared on the same attributes [43].  
   * *Conceptual Understanding:* Deploys the Causal Narrative architecture, Loewenstein information gaps, and strict Given-New progression [25].  
   * *Persuasion / Belief Revision:* Deploys the Framing Pivot architecture, opening with lexical mirroring of the user's terms, introducing calibrated epistemic softeners, and pivoting to divergent conceptual frames [8].  
> 3. **Primary Resistance or Misconception:** Identifies the specific intuitive error, operational objection, or epistemic bias held by the audience, establishing the explicit target for cognitive conflict or refutation [7].

### **Stage 1: Macro-Structural Phasing**

The system organizes discourse into three distinct communicative architectures based on the intake triage:

#### **Architecture A: The Refutation / Conceptual Change Triad (For Novices with Misconceptions)**

* **Beat 1 (Activate Intuition):** State the common intuitive assumption clearly, validating why it appears plausible [7].  
* **Beat 2 (Surface Anomaly):** Introduce an empirical contradiction or boundary failure, generating an aversive Loewenstein information gap and forcing schema disequilibrium [7].  
* **Beat 3 (Mechanistic Causal Resolution):** Present the validated scientific or systemic mechanism in immediate proximity, resolving the cognitive tension and updating the situation model [7].

#### **Architecture B: The Persuasive Framing Pivot (For Belief Revision / CMV Dynamics)**

* **Beat 1 (Establish Common Ground):** Early in the piece, restate the reader's position and premises fairly, in terms they would accept, and acknowledge what is reasonable in it (*"Given Y, concluding X makes sense"*) to reduce reactance [68].  
* **Beat 2 (Reframe):** Introduce evidence, variables or framings the reader has not considered, using new terms where they help. CMV data suggest persuasive replies bring new content words rather than repeating the OP's [8].  
* **Beat 3 (Focus):** Focus on the one or two trade-offs that matter rather than answering every point. In a multi-turn conversation, recognize when further rounds are unlikely to help; the CMV decline over several rounds is a correlation in conversations, not a turn limit for documents [8].

#### **Architecture C: The Executive BLUF Matrix (For Decision Makers)**

* **Beat 1 (Bottom Line Up Front):** Deliver the core recommendation, decision outcome, or critical finding in the opening sentence [43].  
* **Beat 2 (Options and Trade-offs):** When several options are compared on the same attributes, use a table [75]. Explain the reasoning behind the recommendation in prose.  
* **Beat 3 (Next Steps):** List concrete next steps, and put background material after the main content or in an appendix [43].

### **Stage 2: Micro-Syntactic and Lexical Engine**

During sentence generation, apply these heuristics. Each is a tendency to follow, not a hard threshold:

* **Subject-Verb Proximity:** Keep the main subject and its verb close. When a long modifier separates them, move it after the verb or into a separate sentence. No fixed word limit [48, 49].  
* **Agent-Action Alignment:** Where possible, make the people or things that act the grammatical subjects, and express the main actions as verbs [33].  
* **Nominalization Check:** Flag a nominalization only when it **hides an actor or action** and is carried by a **weak verb** (*conduct, perform, make, occur, result in, provide*). Rewrite those with a real subject and verb. **Do not** flag technical terms (*photosynthesis*, *encryption*), lexicalized nouns (*information*, *government*, *mechanism*), or nominalizations that refer back to the previous clause as given information (*"This reduction…"*) [66].  
* **Calibrated Hedging:** Cut stacked, defensive qualifiers (*"It should be understood that it might potentially be the case that"*). Hedge real uncertainty once, at the right scope, in proportion to the evidence (*"The evidence supports two interpretations"*) [8]. Never remove a hedge from a claim that is actually uncertain.  
* **Given-New Progression:** Begin sentences with information the reader already has and end with the new information [55].  
* **Explicit Relations:** When one sentence explains, contrasts with or follows from another, say so with a connective that names the relation (*because, so, but, although*). Avoid empty additive connectives (*Moreover, Additionally, Furthermore*) [77, 78].  
* **Consistent Reference:** Keep one term per concept, and name the referent instead of "this" or "it" when it could be ambiguous [79].

### **Stage 3: Formatting Pass**

Format to fit the content and the reading situation. Do not apply a fixed visual template:

* **Headings:** Use headings in long documents and reference material that readers will scan or come back to. Short answers and continuous arguments usually need none. Headings should say what the section concludes, not just name a topic.  
* **Lists:** Use lists for parallel, independent items (steps, options, requirements). Keep reasoning, explanations and trade-offs in prose so the connectives survive [80].  
* **Bold:** Use bold sparingly, for the few things the reader must not miss. Do **not** bold the opening words of every bullet by default; bold lead-ins on every item are a recognizable sign of machine-written text and weaken emphasis.  
* **Paragraphs:** One idea per paragraph. Keep paragraphs short in on-screen and scannable text, but don't split a single line of reasoning into fragments to meet a length limit [76].  
* **Tables:** Use a table when the reader needs to compare or look up values across several items and attributes [75]. Don't force a table onto comparisons of only two or three points, or onto reasoning about causes and exceptions.

| System Parameter | Algorithmic Directive | Cognitive Science & Empirical Rationale |
| :---- | :---- | :---- |
| **Attentional Chunking** | Avoid making the reader hold several unconnected conditions or qualifiers before the main claim. Link each new idea to something already established. | Unintegrated items are limited to about 4 ± 1 chunks [12]; connected text can be offloaded to long-term working memory [45]. |
| **Syntactic Proximity** | Keep the main subject and verb close; move long modifiers after the verb. No fixed word limit. | Reduces DLT integration cost [5]; expectation effects mean distance is not always harmful [48, 49]. |
| **Nominalization Check** | Rewrite nominalizations that hide an actor and need a weak verb. Keep technical terms, lexicalized nouns and back-references. | Restores who-did-what (Williams; Sword) [18, 33] while keeping grammatical metaphor's cohesive uses [66]. |
| **Information Density** | Cut empty filler; spread unfamiliar concepts out instead of packing them into one clause; say something the reader could not predict. | Surprisal predicts reading cost [51, 52]; LLM text runs predictably low in surprisal [62]. |
| **Thematic Flow** | Begin sentences with given information and end with new information. | Given-New Contract (Haviland & Clark) [55]. |
| **Coherence** | Mark causal and contrastive relations with explicit connectives; keep reference consistent; keep reasoning in prose. | Connectives speed integration and improve recall [77, 78]; cohesion helps low-knowledge readers [79]. |
| **Pedagogical Cycle** | For entrenched misconceptions, use the refutation triad (Misconception → Anomaly → Mechanism). | Co-activating the old and new ideas lets the reader notice the conflict (KReC) [63]; fluent exposition alone can leave misconceptions in place [61]. |
| **Curiosity Management** | In conceptual explanations, set an accessible baseline before revealing a gap, and close the gap promptly. Not for decision documents. | Curiosity peaks with partial knowledge (Loewenstein; Kang et al.) [25, 65]. |
| **Epistemic Calibration** | Cut defensive filler; hedge real uncertainty once, at the right scope. | Persuasive CMV replies contained more hedges (correlational) [8]; matches reactance theory [68]. |
| **Reframing** | State the reader's position fairly, then bring in new evidence and framings. | Persuasive CMV replies used different content words from the OP (correlational; to verify) [8]. |
| **Expertise Tuning** | Leave out introductory analogies and basic refutations for expert readers; for mixed audiences, conclusion first with brief definitions in passing. | Expertise Reversal Effect (Kalyuga et al.) [59]. |
| **Formatting** | Choose format by content: headings for long or scannable documents, lists for parallel items, tables for lookup across items and attributes, sparing bold. | Signaling helps when structure is not otherwise obvious [69, 70]; cognitive fit [75]; formatting that breaks up reasoning removes connectives [80]. |

## **Conclusion and Operational Synthesis**

Readers handle nested, defensively hedged, unstructured prose poorly. They do better with text that names agents and actions, links each idea to the previous one, and makes the causal relations explicit. When an artificial intelligence system prioritizes defensive risk-mitigation over cognitive ergonomics, it produces text that strains working memory, blurs causal agency, and alienates its audience [5].  
True communicative clarity does not stem from naive oversimplification, nor does it require qualifying every clause in isolation. Rather, it requires aligning the physical structure of text with the biological constraints of human information processing [2].  
The principles that hold up best are these:

* start from what the reader already knows;
* keep subjects near their verbs, and keep actors and actions visible;
* make relations between sentences explicit;
* use refutation for entrenched misconceptions;
* hedge in proportion to the evidence;
* format to fit the content and how it will be read.

Treat these principles as defaults to apply with judgment, not as numeric thresholds [7]. Implementing these multi-tiered neurocognitive principles within an AI writing skill transforms machine generation from a source of cognitive friction into an instrument of effortless comprehension and lasting conceptual change [1].

#### **Works cited**

> 1. Kintsch's CI Model of Comprehension \| PDF \| Perception \- Scribd, [https\://www\.scribd.com/document/883175122/Kintsch-2005-Overview-of-Top-Down-and-Bottom-Up-Effects-CI](https://www.scribd.com/document/883175122/Kintsch-2005-Overview-of-Top-Down-and-Bottom-Up-Effects-CI)  
> 2. (PDF) The magical number 4 in short-term memory \- SciSpace, [https\://scispace.com/papers/the-magical-number-4-in-short-term-memory-a-reconsideration-3704b9phuz](https://scispace.com/papers/the-magical-number-4-in-short-term-memory-a-reconsideration-3704b9phuz)  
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
> 24. Refutation Text Facilitates Learning: a Meta-Analysis of ... \- PMC, [https\://pmc.ncbi.nlm.nih.gov/articles/PMC8784251/](https://pmc.ncbi.nlm.nih.gov/articles/PMC8784251/)  
> 25. Information Gap Theory: Loewenstein's Theory of Curiosity, [https\://psychologyfanatic.com/information-gap-theory/](https://psychologyfanatic.com/information-gap-theory/)  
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
> 42. On the conversational persuasiveness of GPT-4 \- IDEAS/RePEc, [https\://ideas.repec.org/a/nat/nathum/v9y2025i8d10.1038\_s41562-025-02194-6.html](https://ideas.repec.org/a/nat/nathum/v9y2025i8d10.1038_s41562-025-02194-6.html)  
> 43. Change the Way You Persuade by Gary A. Williams and Robert B, [https\://doceru.com/doc/1xnsvv0](https://doceru.com/doc/1xnsvv0)







#### **Additional references**

> 44. Oberauer, K., et al. (2016). What limits working memory capacity? *Psychological Bulletin*, 142(7), 758–799.  
> 45. Ericsson, K. A., & Kintsch, W. (1995). Long-term working memory. *Psychological Review*, 102(2), 211–245.  
> 46. Sweller, J. (2010). Element interactivity and intrinsic, extraneous, and germane cognitive load. *Educational Psychology Review*, 22, 123–138.  
> 47. de Jong, T. (2010). Cognitive load theory, educational research, and instructional design: Some food for thought. *Instructional Science*, 38, 105–134.  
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
> 62. Gehrmann, S., Strobelt, H., & Rush, A. M. (2019). GLTR: Statistical detection and visualization of generated text. *Proceedings of ACL: System Demonstrations*.  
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
> 78. Sanders, T. J. M., & Noordman, L. G. M. (2000). The role of coherence relations and their linguistic markers in text processing. *Discourse Processes*, 29(1), 37–60.  
> 79. Graesser, A. C., McNamara, D. S., Louwerse, M. M., & Cai, Z. (2004). Coh-Metrix: Analysis of text on cohesion and language. *Behavior Research Methods, Instruments, & Computers*, 36(2), 193–202.  
> 80. Tufte, E. R. (2003). *The Cognitive Style of PowerPoint*. Graphics Press.
