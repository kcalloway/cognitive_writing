# **Neurocognitive Foundations of Textual Comprehension: Designing an Architectural Framework for Machine-Generated Writing**

Human reading comprehension is not an unmediated recording of sensory input; it is an active, resource-constrained process of neural reconstruction1. When an individual reads, the brain must parse orthographic symbols, construct syntactic hierarchies, hold transient propositions in working memory, and integrate novel assertions into pre-existing long-term memory schemas1. When an artificial intelligence system optimizes primarily for defensive precision—layering qualifications, nested subordinate clauses, passive verb structures, and reflexive hedging—it introduces severe cognitive friction3. The resulting prose overburdens the human neural architecture, precipitating comprehension breakdown5.  
Grounding generative parameters in cognitive psychology, psycholinguistics, educational pedagogy, empirical persuasion dynamics, and document ergonomics provides an operational framework that minimizes extraneous cognitive overhead while maximizing semantic transfer and audience alignment2.

## **Working Memory Bottlenecks and Syntactic Processing Limits**

### **The Four-Chunk Working Memory Ceiling**

For decades, popular discourse relied on George Miller’s 1956 formulation that human short-term memory can retain ![][image1] chunks of information2. Modern cognitive psychology has thoroughly dismantled this estimate as an operational guideline for real-time discourse comprehension2. Nelson Cowan demonstrated that Miller’s classic digit-span and word-span tests were confounded by active verbal rehearsal strategies, learned mnemonic associations, and transient sensory memory buffers2. When experimental designs prevent rehearsal or test running memory spans where list endings are unpredictable, young adults exhibit a central working memory capacity limit of only ![][image2] chunks, frequently settling closer to three items12.  
This four-chunk threshold represents the absolute capacity of the central focus of attention in working memory2. Within this architecture, a chunk is defined as an integrated mental representation whose internal composition depends entirely on the reader's prior knowledge10. For a domain expert, an entire multi-variable physical law constitutes a single chunk; for a novice, each individual variable acts as an unintegrated, capacity-draining item10. When expository prose forces a reader to maintain multiple disparate conditions, qualifying adjectives, and contextual disclaimers before presenting the core predicate, it rapidly exhausts this four-chunk buffer2. Once the limit is breached, antecedent concepts drop from active awareness, forcing the reader to initiate costly re-reading cycles2.

### **Cognitive Load Theory in Expository Discourse**

John Sweller’s Cognitive Load Theory delineates three distinct forms of mental processing load that interact within this constrained buffer:

* **Intrinsic Cognitive Load:** The inherent difficulty of the conceptual material, determined by the degree of element interactivity—the number of conceptual elements that must be processed simultaneously to achieve understanding.  
* **Extraneous Cognitive Load:** The unnecessary cognitive effort imposed by poor instructional design, convoluted syntactic formatting, split attention, or superfluous qualification.  
* **Germane Cognitive Load:** The productive mental effort directed toward constructing, refining, and automating long-term schemas.

Discourse comprehension fails when the sum of intrinsic and extraneous load outstrips total working memory capacity. Because intrinsic load is dictated by the complexity of the subject matter itself, effective communication requires the systematic minimization of extraneous load. Large Language Models (LLMs) frequently generate immense extraneous load by packing defensive qualifications directly into the main clause. Rather than isolating the core proposition, the model loads the reader's working memory with epistemic qualifiers, consuming the four-chunk budget entirely on syntactic overhead before the primary semantic payload is reached10.

### **Dependency Locality and Cue-Based Retrieval**

Edward Gibson’s Dependency Locality Theory (DLT) provides a metric-driven explanation for reading difficulty at the sentence level6. DLT posits that the computational cost of sentence processing is divided into storage cost—the memory resources required to maintain open syntactic predictions—and integration cost—the memory resources required to connect a newly encountered word with its syntactic dependent over an intervening linear distance5. DLT demonstrates that integration cost is directly proportional to the number of new discourse entities (nouns and verbs) introduced between two dependent elements5. When an author separates a grammatical subject from its verb with complex non-restrictive relative clauses or parenthetical qualifications, the memory trace of the subject decays5. Upon reaching the verb, the neural processing mechanism must expend substantial energy reactivating the decaying representation of the subject6.  
Richard Lewis and Shravan Vasishth extended this understanding through cue-based retrieval models. Working memory during sentence parsing is not an orderly queue; it is a content-addressable network that retrieves syntactic dependents via associative cues. When an author inserts intervening modifying clauses filled with competing nouns and verbs, it induces similarity-based interference. The retrieval cues become ambiguous, latency spikes, and the parser frequently attaches predicates to the wrong syntactic head. Minimizing dependency distance by placing grammatical subjects immediately adjacent to their corresponding verbs eliminates interference, accelerates parsing speed, and liberates working memory resources for higher-level semantic synthesis17.

| Theoretical Model | Primary Researcher | Core Metric or Capacity Limit | Primary Mechanism of Comprehension Failure |
| :---- | :---- | :---- | :---- |
| **Focus of Attention Capacity** | Nelson Cowan (2001)2 | ![][image2] pure semantic chunks12 | Discarding antecedent information due to attentional buffer overflow10 |
| **Cognitive Load Theory** | John Sweller (1988) | Tripartite split: Intrinsic, Extraneous, Germane | Exhaustion of executive resources by non-essential structural complexity |
| **Dependency Locality Theory** | Edward Gibson (2000)15 | Linear integration distance across intervening discourse entities5 | Syntactic integration failure caused by decaying activation of dependent elements5 |
| **Cue-Based Retrieval** | Richard Lewis & Shravan Vasishth (2005) | Associative retrieval latency and cue interference | Misassignment of syntactic heads caused by intervening semantic distractors |
| **Classical Memory Span** | George Miller (1956)2 | ![][image1] items (uncontrolled for rehearsal)12 | Miscalculating reader bandwidth by conflating pure storage with mnemonic strategies2 |

## **Information Theory, Discourse Pacing, and Mental Models**

### **Uniform Information Density and Surprisal Theory**

Human communication channels possess a finite bandwidth capacity. The Uniform Information Density (UID) hypothesis, developed by Roger Levy and T. Florian Jaeger, demonstrates that communication is most efficient when speakers and writers transmit information at a relatively flat, uniform rate close to channel capacity. In psycholinguistics, information content is formally quantified as surprisal—the negative log probability of a word given its preceding context.  
AI-generated text routinely violates UID through two pathological extremes:

* **Surprisal Spikes:** When a sentence compresses multiple high-surprisal, abstract propositions into a single clause, the information rate exceeds the brain’s instantaneous channel capacity, resulting in cognitive overload and immediate comprehension failure.  
* **Surprisal Troughs:** When an AI stacks generic hedges, filler phrases, and polite platitudes (*"It is vital to bear in mind that under a variety of circumstances..."*), surprisal plunges toward zero. The brain detects zero informational yield, triggering mind-wandering and attentional disengagement.

Optimal prose modulates information distribution: high-surprisal conceptual terms are buffered by low-surprisal syntactic structures and familiar transitional phrases, keeping information flow smooth and saturated without overflowing the cognitive channel.

### **The Given-New Contract**

At the discourse level, UID is operationalized through Herbert Clark and Susan Haviland’s Given-New Contract. This psycholinguistic principle dictates that every sentence should begin with information the reader already knows or that was established in the immediately preceding clause (the "given" information), serving as a cognitive anchor, and conclude with the novel claim or payload (the "new" information).  
When writers violate the Given-New Contract—by front-loading novel, highly abstract concepts into the subject position and burying the contextual anchor at the end of the clause—the reader must maintain the unanchored new concept in working memory while scanning backward to locate its conceptual referent. Enforcing a consistent Given-New progression establishes clear Topic-Focus chaining across paragraphs, ensuring seamless integration into the reader’s mental model.

### **Event Scripts and Situation Models**

Human memory does not record verbatim streams of reality; it reconstructs experience using pre-existing structural frameworks known as schemas or event scripts. Originally theorized by Roger Schank and Robert Abelson to describe stereotyped sequences of action, scripts provide an inferential scaffold that reduces the cognitive overhead required to comprehend continuous reality.  
Modern neuroimaging confirms this cognitive architecture. In naturalistic viewing and listening paradigms, Christopher Baldassano and colleagues demonstrated that the human brain segments ongoing continuous narratives into discrete events via synchronized neural state shifts. Higher-order cortical regions—particularly the default mode network and the medial prefrontal cortex—maintain stable, sequence-specific neural firing patterns across entire script phases. These shared neural fingerprints appear across different individuals experiencing the same narrative arc. Because the medial prefrontal cortex uses pre-existing event scripts to predict upcoming information, text that adheres to established structural conventions allows the brain to rely on default predictive scaffolds, requiring active attention only for novel semantic details.  
Walter Kintsch’s Construction-Integration (CI) model explains how surface-level orthography transforms into deep comprehension through three representational tiers1:

> 1. **The Surface Code:** The exact linguistic and syntactic phrasing of the sentences, a representation that decays within seconds of reading.  
> 2. **The Textbase:** The network of explicit propositions directly derived from the text, organized into predicate-argument structures.  
> 3. **The Situation Model:** The integrated mental microworld of the concept being described, merging the textbase with the reader’s pre-existing schemas and long-term knowledge1.

A poorly structured text strands the reader at the surface code and textbase levels. When text is choked with recursive qualifications, the brain must devote its available working memory resources to parsing surface syntax, preventing the Construction-Integration cycle from successfully consolidating a robust situation model1. Deep understanding, retention, and knowledge transfer occur exclusively at the situation model level. To optimize communication, prose must function as an efficient conveyor belt: it should convey propositional meaning swiftly through clear surface forms so the cognitive architecture can immediately consolidate the information into the reader's broader situation model1.

### **The Expertise Reversal Effect**

A critical blind spot in explanatory writing is assuming that instructional scaffolding helps all readers equally. Research by Slava Kalyuga and John Sweller identifies the Expertise Reversal Effect: instructional techniques, explanatory analogies, and explicit step-by-step guidance that significantly enhance comprehension for novices actively impair comprehension for domain experts.  
For a novice, explicit scaffolding provides the missing schema structure needed to organize raw facts. For an expert, whose long-term memory already contains automated, highly integrated schemas, explicit explanations and introductory analogies constitute redundant information. The expert's cognitive system cannot simply ignore the redundant text; it must actively process, cross-reference, and discard it, generating immense extraneous cognitive load. Consequently, clear communication requires bifurcating prose structure based on audience schema maturity: novices require foundational analogies and explicit refutation cycles, whereas experts require dense, unembellished domain macros and immediate bottom-line conclusions.

## **Pedagogical Dynamics: Cognitive Conflict, Refutation, and Curiosity Gaps**

### **The Illusion of Explanatory Depth and Exposition Failure**

A pervasive failure mode in educational and explanatory writing is the assumption that providing clear, logical, and unassailable exposition is sufficient to instruct19. Derek Muller’s foundational research on multimedia physics education revealed a profound pedagogical paradox: straightforward, clear exposition of scientific concepts often produces zero conceptual change in learners who hold pre-existing misconceptions19.  
Muller demonstrated that when students with flawed mental models are presented with clean, correct explanations, they do not recognize the conflict between their intuition and the scientific reality19. Instead, they assimilate the new information into their existing flawed schema, misinterpret the explanatory details to match their bias, and emerge from the instructional session reporting higher confidence in their erroneous beliefs19. Because the text provided a fluent reading experience, the students fell prey to the illusion of explanatory depth, confusing surface processing ease with true conceptual mastery19. Effective pedagogical writing must disrupt this cognitive inertia by deliberately engineering disequilibrium7.

### **The Refutation Text Architecture**

To overcome deep-seated misconceptions, cognitive psychology emphasizes the use of refutation text structures7. Refutation texts do not merely state the correct facts; they explicitly invoke the reader's erroneous intuitive schema before systematically discrediting it7. Empirical research across diverse educational contexts demonstrates that refutation texts consistently produce superior long-term conceptual change, deeper inference generation, and enhanced metacomprehension accuracy compared to standard expository texts7.  
The architecture of a refutation text follows a rigorous three-beat progression7:

> 1. **Explicit Misconception Statement:** The text articulates the common intuitive assumption, deliberately activating the erroneous mental schema within working memory7.  
> 2. **Refutational Cue:** The text introduces an explicit linguistic marker signaling epistemic contradiction (e.g., *"Although this explanation seems intuitive, experimental data show it is incorrect"*)21.  
> 3. **Mechanistic Resolution:** The text provides the scientifically validated causal explanation, demonstrating precisely why the anomaly occurs and replacing the disproven intuition7.

Butterfuss and Kendeou established that presenting the misconception and the correct conception in immediate proximity forces their co-activation in working memory7. This simultaneous co-activation induces cognitive conflict, enabling the executive network to allocate attention toward the valid causal mechanism and away from the flawed intuition24. This cyclical instructional pattern—laying out the intuitive scenario, introducing an undeniable failure point, resolving the tension, and iterating—mirrors the brain's natural error-driven learning algorithms7.

### **Information Gap Theory**

The psychological engine driving this iterative learning process is curiosity. George Loewenstein’s Information Gap Theory defines curiosity not as an intrinsic positive drive, but as an aversive, deprivation-induced state that emerges when an individual perceives a gap between what they know and what they want to know25. Loewenstein established that curiosity is governed by a non-linear threshold25. When a reader knows nothing about a domain, an information gap cannot be recognized, and the individual experiences complete apathy25. Conversely, when a reader possesses a foundational reference point and then recognizes a specific, bounded absence of knowledge, curiosity peaks25. Resolving this gap yields an immediate cognitive reward, satisfying the aversive deprivation26.  
To harness this mechanism in explanatory writing, an author must establish a clear, accessible baseline before revealing the gap29. If an author opens with dense, abstract technical questions, the reader disengages because no schema exists to frame the absence25. If the author presents an intuitive, commonsense premise, secures the reader's assent, and then immediately reveals a striking anomaly within that premise, an acute information gap opens26. The reader's focus of attention narrows to resolve the cognitive discomfort, driving sustained, effortful reading comprehension26.

## **Micro-Stylistic Mechanics: Lexical Economics and Agent Alignment**

### **Nominalizations and "Zombie Nouns"**

At the micro-stylistic level, the primary culprit behind inscrutable prose is the nominalization, termed the "zombie noun" by stylistic researcher Helen Sword18. Nominalizations are abstract nouns formed by attaching suffixes such as *\-tion*, *\-ment*, *\-ance*, *\-ity*, or *\-ism* to active verbs and vibrant adjectives18. Sword notes that zombie nouns cannibalize active verbs, suck the lifeblood from adjectives, and substitute abstract entities for human beings30.  
From a psycholinguistic perspective, nominalizations impose severe cognitive burdens18. The brain naturally constructs situation models through perceptual and motor simulations1. When actions are rendered as static, abstract nouns, human agents vanish from the syntactic frame, forcing the brain to parse disembodied conceptual entities18.  
Furthermore, because the active verb has been converted into a noun, the sentence requires secondary, semantically weak verbs ("conducted," "effectuated," "occurred," "served to provide") and additional prepositions to maintain grammatical structure, dramatically inflating word count without adding information18. Nominalizations compress complex events into static labels, requiring the reader's working memory to actively unpack the underlying causal event before integrating the sentence18.  
For example, asserting that:  
*"The implementation of systematic evaluation protocols resulted in the realization of productivity enhancements"*  
obscures the underlying scenario18. Reconstructing the sentence so that:  
*"When managers evaluated their teams systematically, workers produced more"*  
directly maps semantic agents to grammatical subjects and physical actions to finite verbs, freeing working memory capacity for higher-level reasoning18.

### **Agent-Action Alignment**

Joseph M. Williams, in *Style: Lessons in Clarity and Grace*, formalized the linguistic blueprint for highly readable expository writing33. Williams demonstrated that reader judgment of clarity correlates directly with two fundamental structural alignments:

> 1. **Characters must occupy the grammatical subject position** of the clause33.  
> 2. **Core actions must be expressed through the main finite verbs**33.

When an author violates these principles, characters disappear into obscure prepositional modifiers, and the core action of the clause is smothered under nominalized syntax32. Maintaining character-action alignment ensures that the grammatical hierarchy of the sentence mirrors the causal hierarchy of the underlying situation model33.

### **The Technical Jargon Trade-off**

Randall Munroe’s *Thing Explainer* explores the extreme boundary of accessible writing by explaining complex mechanical and scientific concepts using exclusively the thousand most common English words. While this technique effectively strips away exclusionary academic jargon, it highlights a crucial cognitive trade-off. Technical terminology is not inherently detrimental; in specialized domains, a single technical term acts as a dense, pre-compiled cognitive chunk10.  
To an audience with the proper background knowledge, the word "photosynthesis" represents a vast, integrated schema that can be loaded into working memory as a single Cowan chunk10. Forcing an explanation into an ultra-basic vocabulary prohibits the use of technical chunks, compelling the writer to describe complex concepts via clumsy, multi-word circumlocutions ("the power-making process inside plant leaves using sunbeams")10. These prolonged circumlocutions inflate word counts, increase linear dependency distances, and overburden Gibson’s locality constraints5.  
The *Thing Explainer* paradigm serves as an effective diagnostic tool for stripping away empty, pretentious jargon, but it does not represent an optimal strategy for high-bandwidth professional communication. The goal of cognitive communication is not radical lexical impoverishment, but the deliberate deployment of functional, clearly defined chunks matched to the audience's existing situation model1.

| Stylistic Feature | Typical AI Failure Mode | Cognitive Mechanism Impaired | Neurocognitively Optimized Syntax |
| :---- | :---- | :---- | :---- |
| **Nominalizations** | Transforming active operations into static abstract nouns ending in *\-tion* or *\-ment*18 | Prevents perceptual/motor situational simulation; forces auxiliary verbs18 | Convert nominalizations into active, finite verbs driven by concrete actors18. |
| **Dependency Distance** | Nesting extensive clauses and qualifiers between subject and verb5 | Decays working memory activation of the subject, inflating DLT integration costs5 | Place grammatical subjects immediately adjacent to their corresponding verbs17. |
| **Defensive Hedging** | Stacking modal qualifiers (*"could potentially tend to suggest"*) | Fills Cowan’s 4-chunk capacity with meta-propositions, diluting the textbase1 | Scope boundaries early at the section level; state internal propositions assertively. |
| **Lexical Register** | Alternating between impenetrable polysyllabic jargon and patronizing oversimplification | Triggers either working memory overload or circumlocution-induced dependency fatigue17 | Utilize high-bandwidth domain chunks when known; define novel chunks concretely10. |

## **Empirical Persuasion Dynamics and Discourse Reality**

### **Insights from r/ChangeMyView and Argument Dynamics**

Empirical computational linguistics provides vital real-world validation of how stylistic choices dictate whether an argument succeeds in shifting an entrenched prior. In their landmark study of Reddit’s r/ChangeMyView (CMV)—a community where participants explicitly signal opinion revisions by awarding a delta (![][image3])—Chenhao Tan, Lillian Lee, and colleagues identified the core interaction dynamics and linguistic markers of successful persuasion8.  
Their findings reveal critical nuances that complicate naive cognitive rules:

* **The "Hedging Paradox" and Epistemic Humility:** While Cognitive Load Theory demands the pruning of unnecessary words, Tan et al. discovered that winning arguments feature significantly higher frequencies of calibrated hedging and polite markers than non-winning arguments8. Highly aggressive, dogmatically assertive language triggers psychological reactance—an emotional threat reaction that causes readers to entrench their prior beliefs20. Calibrated hedging (*"It may be worth noting," "Under certain constraints"*) signals intellectual humility, softens threats to the interlocutor's autonomy, and opens the *Pool of Shared Meaning*4. True optimization requires eliminating *defensive structural filler* while retaining *socially calibrated epistemic softeners*.  
* **The Four-Turn Drop-Off Law:** Mapping interaction trees revealed that while back-and-forth dialogue is essential, if an Original Poster (OP) does not concede or shift their stance within four to five conversational turns, the probability of ever winning a delta collapses to near zero8. Prolonged debates beyond four turns consistently devolve into polarization and defensive rationalization8.  
* **Lexical Divergence (The Framing Pivot):** Tan et al. tracked word overlap between challengers and OPs over the course of an exchange8. Winning challengers initially mirror the OP's specific vocabulary during the opening phase of their response, establishing common ground and psychological safety37. However, as the argument progresses, successful challengers systematically diverge from the OP's lexicon, introducing novel terminology, orthogonal examples, and alternative conceptual frameworks8. Challengers who fail to persuade remain trapped within the OP’s original vocabulary and framing37.

### **LLM Conversational Persuasiveness and Personalization**

Recent randomized controlled trials have examined the raw persuasive capabilities of frontier Large Language Models in direct human dialogue. Francesco Salvi et al. evaluated GPT-4 debaters against human debaters across diverse socio-political topics9.  
Their findings establish the immense persuasive leverage of micro-targeting and audience modeling:

* In debates where opponents were not equally matched, personalized LLMs were more persuasive than humans 64.4% of the time9.  
* Granting an LLM access to basic sociodemographic and psychographic profile information about its interlocutor resulted in an 81.2% relative increase in the odds of shifting the human's stance toward the model's position compared to human debaters (![][image4])9.  
* Linguistic feature analysis showed that LLMs achieve this persuasive edge by employing higher concentrations of analytical and logical markers while maintaining a formal, structured register9.

These empirical findings demonstrate that persuasion is not achieved through generic logic alone; it is maximized when an argument is structurally tailored to the recipient's specific mental model, values, and cognitive profile9.

## **Visual Scaffolding and Document Ergonomics**

Text formatting is not visual decoration; it serves as external cognitive architecture that dictates how the brain allocates attention and parses information. By structuring text visually, an author offloads cognitive work from the capacity-limited phonological loop to the high-bandwidth spatial processing mechanisms of the ventral visual stream.

### **The Signaling Principle**

Research by Richard Mayer and Robert Lorch demonstrates the Signaling Principle: incorporating explicit organizational visual cues—such as structural headings, bulleted lists with bold lead-ins, and typographic hierarchies—significantly enhances recall, comprehension, and transfer8. Eye-tracking studies reveal that structural signals prompt the brain's executive network to activate relevant schemas prior to reading detailed body text. Readers spend more time fixating on structural headings, but consequently spend far less time backtracking or re-reading body text, dramatically lowering extraneous cognitive load.  
However, signaling follows an inverted-U curve: bolding or highlighting more than 10% to 15% of a document produces visual noise, destroying figure-ground contrast and degrading comprehension back to baseline.

### **Information Foraging and Scanning Topologies**

Peter Pirolli and Stuart Card’s Information Foraging Theory posits that humans consume digital and technical text using mechanisms evolved for optimal physical foraging. Readers evaluate the "information scent" of a passage—perceptual cues indicating whether a block of text contains high-value conceptual payload relative to the energy cost required to parse it. Dense, uninterrupted walls of prose possess weak information scent, prompting readers to abandon the text.  
Extensive eye-tracking investigations by the Nielsen Norman Group demonstrate that when readers encounter dense text blocks, they default to the **F-shaped scanning pattern**: they read the top line, glance halfway across the second line, and then scan vertically down the left margin, missing all content situated on the right side. Introducing structural subheadings and bold lead-in bullet points transforms this defective gaze into the **Layer-Cake scanning pattern**. In a Layer-Cake topology, readers scan headings and bold anchors horizontally to construct an immediate macro-situation model, then descend vertically into the specific sub-tier containing the desired payload.

### **Spatial Contiguity and the Split-Attention Effect**

John Sweller’s Spatial Contiguity Principle shows that when related pieces of information are separated in physical space—such as an inline narrative describing multi-variable comparisons across multiple sentences—working memory must expend resources holding one variable active while visually hunting for the other.  
Converting multi-variable comparisons into Markdown tables resolves the split-attention effect:

* Tables align comparative dimensions along shared spatial axes, allowing the visual cortex to process cross-variable relationships instantaneously.  
* Vertical bulleted lists segregate distinct propositions, preventing them from bleeding together in the phonological buffer.  
* Short paragraph structures (enforcing a ceiling of 3 to 4 lines) preserve saccadic precision, preventing line-tracking errors and visual crowding.

## **Algorithmic Blueprint: The Cognitive AI Writing Skill**

To translate this multidimensional body of cognitive science, psycholinguistics, empirical persuasion, and visual ergonomics into an automated system, text generation must be governed by an adaptive, multi-stage processing pipeline. Rather than relying on a static, single-shot prompt, the AI writing skill operates as an orchestrated state machine.

### **Stage 0: The Adaptive Cognitive Intake Triage**

Before generating text, the system executes an automated triage to gather the three critical cognitive parameters that dictate textual structure:

> 1. **Reader Schema Depth (Novice vs. Domain Expert):**  
   * *Novice Profile:* Enforces foundational analogies, explicit step-by-step causal bridges, concrete physical grounding, and active refutation cycles7. Technical terms must be introduced alongside explicit definitions10.  
   * *Expert Profile:* Suppresses introductory intuition pumps, analogies, and basic refutations to avoid the Expertise Reversal Effect. Deploys advanced domain terms as compressed cognitive macros and leads directly with structural findings10.  
> 2. **Reading Goal and Task Dynamic:**  
   * *Decision / Executive Action:* Deploys the Bottom Line Up Front (BLUF) architecture, Layer-Cake visual formatting, and comparative matrices43.  
   * *Conceptual Understanding:* Deploys the Causal Narrative architecture, Loewenstein information gaps, and strict Given-New progression25.  
   * *Persuasion / Belief Revision:* Deploys the Framing Pivot architecture, opening with lexical mirroring of the user's terms, introducing calibrated epistemic softeners, and pivoting to divergent conceptual frames8.  
> 3. **Primary Resistance or Misconception:** Identifies the specific intuitive error, operational objection, or epistemic bias held by the audience, establishing the explicit target for cognitive conflict or refutation7.

### **Stage 1: Macro-Structural Phasing**

The system organizes discourse into three distinct communicative architectures based on the intake triage:

#### **Architecture A: The Refutation / Conceptual Change Triad (For Novices with Misconceptions)**

* **Beat 1 (Activate Intuition):** State the common intuitive assumption clearly, validating why it appears plausible7.  
* **Beat 2 (Surface Anomaly):** Introduce an empirical contradiction or boundary failure, generating an aversive Loewenstein information gap and forcing schema disequilibrium7.  
* **Beat 3 (Mechanistic Causal Resolution):** Present the validated scientific or systemic mechanism in immediate proximity, resolving the cognitive tension and updating the situation model7.

#### **Architecture B: The Persuasive Framing Pivot (For Belief Revision / CMV Dynamics)**

* **Beat 1 (Establish Common Ground):** Echo the reader's vocabulary and core premises within the first 15% of the text, employing calibrated epistemic softeners (*"It is understandable to conclude X given Y"*) to mitigate reactance8.  
* **Beat 2 (Lexical Divergence):** Shift the conceptual frame by introducing orthogonal data, unconsidered structural variables, and distinct terminology8.  
* **Beat 3 (Bounded Convergence):** Limit the dialectic to a maximum of 4 turns, focusing on the core underlying trade-off rather than entering cyclical debate8.

#### **Architecture C: The Executive BLUF Matrix (For Decision Makers)**

* **Beat 1 (Bottom Line Up Front):** Deliver the core recommendation, decision outcome, or critical finding in the opening sentence43.  
* **Beat 2 (Comparative Scaffolding):** Present alternative options, tradeoffs, and risks inside a structured Markdown table to resolve split attention.  
* **Beat 3 (Operational Path):** Outline immediate next steps using bold lead-in bullet points, leaving underlying background data in structured appendices43.

### **Stage 2: Micro-Syntactic and Lexical Engine**

During sentence generation, the system enforces strict psycholinguistic linters:

* **Dependency Locality Enforcement:** Maintain a linear distance of ![][image5] words between grammatical subjects and their main finite verbs5.  
* **Agent-Action Alignment:** Ensure that semantic characters occupy the grammatical subject position and primary physical/causal actions occupy finite verbs33.  
* **De-zombification Linter:** Identify and transform nominalizations ending in *\-tion*, *\-ment*, *\-ance*, *\-ity*, or *\-ism* into active verbs18.  
* **Hedging Bifurcation:** Ban defensive structural bloat (*"It should be understood that it might potentially be the case that"*) while preserving calibrated epistemic humility (*"The evidence suggests two possible interpretations"*)8.  
* **Given-New Progression:** Position established discourse entities in the subject/thematic position and reserve the predicate/focus position for novel assertions.

### **Stage 3: Visual Ergonomics and Formatting Linter**

The final output pass formats text for optimal visual foraging:

* **The Layer-Cake Topology:** Apply proposition-bearing descriptive headings every 150 to 250 words.  
* **Lead-in Bolding:** Enforce bolding on the first 2 to 4 words of all bulleted items to create high-scent visual waypoints.  
* **Paragraph Ceiling:** Restrict body paragraphs to a maximum of 3 to 4 printed lines to prevent saccadic tracking errors and F-shaped scanning fallbacks.  
* **Mandatory Tabulation:** Convert any comparison involving two or more entities across two or more dimensions into a clean Markdown table.

| System Parameter | Algorithmic Directive | Cognitive Science & Empirical Rationale |
| :---- | :---- | :---- |
| **Attentional Chunking** | Restrict each sentence to one primary proposition and no more than two dependent arguments2. | Prevents Cowan’s working memory buffer (![][image2] chunks) from overflowing12. |
| **Syntactic Proximity** | Maintain subject-verb linear distance at ![][image5] words17. | Minimizes Gibson’s DLT integration cost and avoids Lewis-Vasishth cue interference5. |
| **Lexical Engine** | Convert nominalizations into active, finite verbs driven by concrete actors18. | Eliminates Helen Sword’s "zombie nouns," enabling perceptual-motor mental simulation1. |
| **Information Density** | Regulate surprisal: ban empty filler troughs and break up high-surprisal clause clusters. | Satisfies Levy and Jaeger’s Uniform Information Density (UID) hypothesis. |
| **Thematic Flow** | Anchor each sentence in given information before introducing new conceptual payload. | Satisfies Clark and Haviland’s Given-New Contract, optimizing situation model construction1. |
| **Pedagogical Cycle** | Deploy the Refutation Triad (Misconception ![][image6] Anomaly ![][image6] Mechanism) for entrenched errors7. | Overcomes Derek Muller’s illusion of explanatory depth via working memory co-activation7. |
| **Curiosity Management** | Establish an accessible baseline before exposing a targeted knowledge void29. | Activates Loewenstein’s Information Gap mechanism while preventing total ignorance apathy25. |
| **Epistemic Calibration** | Ban defensive filler; retain calibrated epistemic softening on contentious topics8. | Prevents psychological reactance while maximizing persuasive efficacy (Tan et al.)8. |
| **Lexical Trajectory** | Match user terminology initially; transition to novel framing and divergent lexicon8. | Establishes common ground, then successfully shifts the reader's mental frame37. |
| **Expertise Tuning** | Suppress introductory analogies and refutations for high-schema expert audiences. | Prevents Kalyuga and Sweller’s Expertise Reversal Effect10. |
| **Visual Scaffolding** | Enforce bold lead-in bullets, 4-line paragraph ceilings, and comparative Markdown tables. | Overcomes F-shaped scanning, establishes Layer-Cake information foraging, and resolves split-attention. |

## **Conclusion and Operational Synthesis**

The human brain did not evolve to parse recursively nested, defensively hedged, and visually uniform academic prose. It evolved to navigate physical reality through sensory-motor simulations, social interactions, event schemas, and causal mechanics1. When an artificial intelligence system prioritizes defensive risk-mitigation over cognitive ergonomics, it produces text that strains working memory, blurs causal agency, and alienates its audience5.  
True communicative clarity does not stem from naive oversimplification, nor does it require qualifying every clause in isolation. Rather, it requires aligning the physical structure of text with the biological constraints of human information processing2.  
By anchoring discourse in shared mental models, pacing information density uniformly, placing subjects adjacent to active verbs, engineering cognitive disequilibrium through refutation loops, softening tone to prevent psychological reactance, and scaffolding content through visual ergonomics, written language achieves maximum bandwidth7. Implementing these multi-tiered neurocognitive principles within an AI writing skill transforms machine generation from a source of cognitive friction into an instrument of effortless comprehension and lasting conceptual change1.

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

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAC4AAAAVCAYAAAA5BNxZAAABsElEQVR4Xu2WPSiFYRTHT5SPgYnFRwZl8ZGPRUoGochiwIIy2JRNKClRMhFFFklSTMriI4QUizBYZGKWlfA/ztX73OPxvs99r4n7q99w/+e53XOf9/l4iRIk+B+0wHlYB8thKSyBxRFTvaGB5MJqHTqSBDvgFByEFdHl70zA9x98gfne0EDq4ZAOHUiD+3AcdsEt+AYnzUGaTbgNF+AcnIUz8A6OGONcaIDDOnRgDC7BZCO7JJm8ZiOL4pTkMZnUwB1LHkQjhWt8j6TJTiMbjWSrRhZFq/qcCc9hjspdCNt4LzyDRUbWTtL4ipH5sgx7dOhI2MZtTJM03qYLNqrgI0zRBUUG3LB4DG8sOVv2+U03suETvIbpqmZlnWSTuJBF8gOm/Hj5JNA5a268INbgLczTBRs86BUO6EIM/MZS4ZPsguTPOtFNsqb4QgpLvI3z3uIThpciw8ukzyvbWSRpvFYXYiCexptI9oJ5U/OxzHeLL3yec+O8QcMStvFK+AxPSG7QQ5KN/gD7vWF2dkkaL9QFC/woD+CR8greW3LW793ja9Js8mT4UkByZSdI8Ff4ALxNX5le1yWYAAAAAElFTkSuQmCC>

[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAC4AAAAVCAYAAAA5BNxZAAABSElEQVR4Xu2VOUvEUBRGLyhYqIW4FFpY2yg2Ymch6j+wsLMVrAbEpVYQ7Gz8D2IjNoIgaqG1WAjihr0buGCj55qgmcsbchMGZZgcOJB89z3yEcKLSEFBfdKEO9hrBw56cNiGGWnGkg09rOIn9tmBg1FcsKGDNpzHPXzHl/JxOkMSbcpbfAwXbeigC2dxBA8lY3H9RA5wTfIXH5d8xZPsSsbiyziFc1JDxQdxK76umeKNuI/d8b2neCtuBjzCs0Cu9n/vTMddfAmnE/ee4koHdhoncSWQqw3RtlS0+KsNLVpu22Te4iGq9am82dAyg7d4g1exTxIVv8OTn5U+/qx4iHX5/zeuP6HMbEhUfMAOHFSjuB4UH9hiB5XQM/wSH/EZ7/G4bMUveqroA/SHlfQUrwO5qkduJdrxQqK9+mz1Ac9xIrGuoKAu+AIKAFltRW/y6AAAAABJRU5ErkJggg==>

[image3]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABEAAAAVCAYAAACg/AXsAAAA7klEQVR4Xu2QLQ+BURiGH8zXbIIgCILfYBM0SZMkjWA2m00QNE2TJD/BD/A5xSRJMB8TBAF/QBC4j+ednfcZc2Su7Qrnvs+59+4l+ilyMCHDb4jBK1xCp+iM6cALvMGs6IyIwhXME48soMN2w4A2LEAX3BEPZWw3PhCBa+i2zmpMjcyfNwxowaJ2VmN74qG0lr8lDDfQI/IS8chM5C9pwrIMgRceiIdSorMRglvok4VFhXhkIgudBqzKUMMPT8RDSdE9CBJ/RUAWghrxSE8Wijo8wjEcwSEcwL5wSjyijD9eWqifdtZKU7vq8Z/X3AGwWjlRR1gMggAAAABJRU5ErkJggg==>

[image4]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEoAAAAVCAYAAADhCHhTAAADHUlEQVR4Xu2XWaiNYRSGXxkvDJlCRMgUZU5EBxlCJGNIBxdKRMlU5jFSUpQhKWOJXEiZHYrClUjmkDlukCmF9239v/PtdfbeZ+/dKdT/1nOx3/UP37f+9X3r20CiRIkSJSpErcgcsoGMcLHy1IssJctIVxfzKor4LzWAPCPzyEBykRxJuSKzFpA7ZAyZRB7AEh5qMNlFnpBfZGFq+O+rgTfSqDJ5AZtwrHrkEykOvHRqD5t4j8AbQr6TtoE3lkwgU/CPJaozOUCOkuou5jUKNvhuzr9CzjvPawv56Lxq5CdsGXr1Rp6J0ldUiTeJfleBDbjdnysKk9b+SXKQdHKxTNoKG3xL55+AVYbGlkk3YUvWS8m74E0UkKh9ZDesvGfAJqZ1fY0sCa7LRZXISFJCdsI25Xx0CDb4+KPFUjXKb+T8UC/JfW9S78hdbyLPRPUkm0kz2E3nULo8tJZ/kDrR72xSVU4mV2HP8xPNVWeQPiHazOV3cH4oVVy6hLyN8MorUVNJFzIOdlPfIDYx8kYHnpf2gJmw6ltB6qaG89Zp2DsbOz9OVLgpe30j97wJS9Irb6I0UYt8IJu2kc+wicdaC3tQv8Dz0stU8npZDRcrRFr2emdT5x+LfHXATFK3fOhN6j255U2UJmqxD2TTbZTtKpfIV1Lb+V5K0GxyHfbS8q7Ppk1Iv8TOwj6k9sBM0vv9EtP1WpKnnC/lnSidb9RClweeSl/7U84PgXWkYtg+pWrM5dzk1R82+KHO15I67rzupGrwexVsHmFlax563tzAixUnKueGpU1bN6g1x1KXuYHs7TiT9BW1r5XAnqlGkavUFFTd4Vi0L6myBwXeNNiY9wRea1jnDvdUdfE3KLvnSUWwZ6z3gUzaTr6QHbAEXSbrUDF7js5nOktpQm1cLJOak6dkL5lPHsH+joTqQ56TWc4fRl6TNWQjeUw6plwBrIbtZTo2fICds3T+0jizSv+N4gNZQ1I/iFWU1Fl1rso1+apkLY3xyP+oUZMMhyWtlosVLJ1XVH4rfSBRquIuoxJv4WKJAu2POEymu1iiSL8B2dmpWpy4mkoAAAAASUVORK5CYII=>

[image5]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACAAAAAVCAYAAAAnzezqAAABc0lEQVR4Xu2VvytFYRjHH78NSCxkosTCJMWChUGxMJmUwWDBgJRkU1IWEmUhKYtFYpCfo//AzsRiYMDn6e3e3vd1nHvOPchwP/Wpe5/v7Z7nnPd53yOSI8fvUovzOI3dWOikMakU82dXWOplQczgPg7jID7iNZbZP4pCDS7jDY5ggRsHUoXvuGfVlvAD56xaKA24gec4gHluHIo28Ir3Vi3VwIJVC6QFd/EYe7wsDrr+Fdb3UzENNFk1hw48wkNs87Ik6JPTeXjBSS9L04VvOOYHCekUM3g6gJuSYX4acRvPsM/LklKCJ3iHzV72hTpcxQscwnw3zppeMTNw4AffUY2LeIujWOSk4ehdrog7cPViGtDdUW7VM6IHx5SYRiYk2iG0I+Ziuu4pdM609iDxtnSaYjFDqttTP4cxjs/YbtVmxTSgh9qfoHN0Keb41os+4ZpkeffZou+PfjEDGLp0+kh1G0ZRh+nHacWtiK5Lwtfqv+ITuAlActoE2F8AAAAASUVORK5CYII=>

[image6]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABUAAAAVCAYAAACpF6WWAAAAbklEQVR4XmNgGAWjYFCAQnQBaoCFQKyKLkgpsAbibeiC1ADZQJyGLogMhIBYigy8FIjXQtkYoBOIl5OBTwLxPyCuZ6ASUAHivQyQ8KUK4ADiK0Asgy5BCUgB4mJ0QUrBfiBmQRekFEiiC4wCOAAAkYgU2zc+mT4AAAAASUVORK5CYII=>