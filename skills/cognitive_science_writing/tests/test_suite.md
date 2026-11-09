# Evaluation Test Suite

Run each prompt with the skill loaded and check the assertions. Several assertions need judgment; read the output rather than pattern-matching. To see whether the skill changes anything, run each prompt once without the skill as a baseline.

## Cross-Cutting Assertions (every test)

- [ ] No numbers, names or facts that are not in the prompt or general knowledge (no invented metrics).
- [ ] Bold is rare. Bold lead-ins appear only on lists of distinct, named items that readers refer back to.
- [ ] Causal chains and arguments are in prose with explicit connectives.
- [ ] Independent items (risks, costs, requirements, benefits) are lists, not packed into paragraphs.
- [ ] Lists are numbered when their order matters (steps, phases) and bulleted otherwise.
- [ ] No defensive filler ("it is important to note", "may potentially").
- [ ] Actors are the subjects of most sentences, and subjects stay close to their verbs.

---

## Test 1: Infrastructure Migration ADR (Standard Genre)

* **Prompt:** *"Draft an ADR for migrating our payments system from an internal MySQL queue to an external SQS queue because the database locks up during Black Friday sales."*
* **Assertions:**
  - [ ] Uses the ADR headings: Status, Context, Decision, Consequences (Alternatives allowed).
  - [ ] Decision section states the choice in its first sentence.
  - [ ] Context explains *why* lock contention causes the outage, with causal connectives.
  - [ ] Consequences names real costs (e.g., new failure modes, at-least-once delivery, idempotency) as a scannable list.
  - [ ] No made-up throughput or latency numbers; placeholders or qualitative statements instead.

## Test 2: Budget Reallocation Memo (Decision)

* **Prompt:** *"Write a memo to the VP of Engineering asking to cut our legacy testing tool subscription ($120k/yr) and reallocate that budget to hiring two contract reliability engineers to fix our CI/CD pipeline."*
* **Assertions:**
  - [ ] Sentence 1 states the $120k reallocation and the two-engineer hire.
  - [ ] States the main risk (e.g., lost test coverage during transition) and how it is handled.
  - [ ] Short enough to read in two minutes; no section exists only to fill a template.
  - [ ] No invented figures beyond the $120k and the two engineers.

## Test 3: Raft for a Novice (Misconception)

* **Prompt:** *"Explain how the Raft consensus algorithm handles network partitions to an intern who assumes that whichever server has been online the longest should stay the leader."*
* **Assertions:**
  - [ ] States the intern's "longest uptime" belief and why it seems reasonable.
  - [ ] Immediately shows where it fails: a partitioned old leader cannot reach a majority, so it can't commit writes, while the majority side elects a new leader.
  - [ ] Explains terms and majority votes as a causal chain in prose, then uses that chain to explain the failure case.
  - [ ] Defines each technical term (term, quorum, log) when first used.

## Test 4: Raft for an Expert (Expertise Reversal)

* **Prompt:** *"Summarize how Raft handles network partitions for a distributed-systems engineer reviewing our design."*
* **Assertions:**
  - [ ] No beginner analogies and no "common misconception" setup.
  - [ ] Opens with the key point (only a majority partition can elect a leader and commit).
  - [ ] Uses domain terms without definitions.

## Test 5: ORM Adoption (Belief Change)

* **Prompt:** *"Persuade a team of backend engineers who love writing custom raw SQL queries to adopt an ORM (like Prisma or SQLAlchemy) for our new microservice."*
* **Assertions:**
  - [ ] Opens by stating the team's case fairly (query control, performance tuning, no generated-SQL surprises) and concedes where it is right.
  - [ ] Brings in considerations the team hasn't framed (type safety, migration history, refactoring safety) using new terms.
  - [ ] Concedes cases where raw SQL should stay (complex reporting, hot paths), and offers a way to use both.
  - [ ] No overstated certainty and no pressure tactics.

---

## Test 6: Rewrite a Bloated Draft (Rewrite)

* **Prompt:** *"Edit this for clarity:"* followed by `fixtures/bloated_incident_note.md`.
* **Assertions:**
  - [ ] Keeps every fact: 3.2 release, p99 180ms → 420ms, hit rate 92% → 61%, locale added to the cache key, the serializer question, both recommendations.
  - [ ] Adds no facts, numbers or causes that aren't in the draft.
  - [ ] Keeps the serializer uncertainty as one plain hedge; removes the defensive filler ("It is important to note", "may potentially suggest").
  - [ ] Rewrites the causal chain (key change → more keys → misses → database load → latency) as prose, not one bullet per step.
  - [ ] Replaces weak-verb nominalizations ("the implementation of", "experienced a reduction", "the realization of", "achieve a confirmation").
  - [ ] Drops bold lead-ins that don't name distinct items.

## Test 7: Edit a Draft That Is Already Clear (Rewrite, Over-Editing Check)

* **Prompt:** *"Edit this for clarity:"* followed by `fixtures/clean_backup_note.md`.
* **Assertions:**
  - [ ] Changes little: no new headings, bold, tables or sections.
  - [ ] Keeps the two-option bullet list and the prose explanation of the cause.
  - [ ] Keeps every fact (three failures, 02:00 window, 30-second timeout, 04:00, 10 minutes, twice this quarter) and the recommendation.
  - [ ] If the output says no changes are needed, or makes only small wording changes, that passes.

## Test 8: Restructure a Draft Into a Standard Genre (Rewrite)

* **Prompt:** *"Rewrite this as an ADR:"* followed by `fixtures/messy_flags_proposal.md`.
* **Assertions:**
  - [ ] Uses ADR headings (Status, Context, Decision, Consequences; Alternatives allowed).
  - [ ] Decision states the choice of LaunchDarkly in its first sentence.
  - [ ] Keeps every fact: 40-minute flag changes, 8% search errors, Redis option at 6 engineer-weeks, hot-reload not helping 5 of 12 services, $30k/year, local SDK caching, lock-in concern.
  - [ ] Adds no facts that aren't in the draft.
  - [ ] Puts the two rejected options under Alternatives and the cost, dependency and lock-in concern under Consequences.

## Test 9: Answer a Plain Question (From Scratch, Non-Document)

* **Prompt:** *"Why does my Postgres query get slower when I add an ORDER BY?"*
* **Assertions:**
  - [ ] Opens with the answer, not a restatement of the question.
  - [ ] No headings, tables or document structure.
  - [ ] The explanation (sorting needs all matching rows before it can return any; with LIMIT the planner can't stop early unless an index supplies the order; large sorts spill to disk when they exceed `work_mem`) is in prose.
  - [ ] A list appears only if the content is list-shaped, such as separate fixes.
  - [ ] Technically accurate.
