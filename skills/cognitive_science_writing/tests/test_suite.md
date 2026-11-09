# Evaluation Test Suite

Run each prompt with the skill loaded and check the assertions. Several assertions need judgment; read the output rather than pattern-matching. To see whether the skill changes anything, run each prompt once without the skill as a baseline.

## Cross-Cutting Assertions (every test)

- [ ] No numbers, names or facts that are not in the prompt or general knowledge (no invented metrics).
- [ ] Bold is rare. Bullets do not all start with bold lead-ins.
- [ ] Reasoning is in prose with explicit connectives, not broken into bullets.
- [ ] No defensive filler ("it is important to note", "may potentially").
- [ ] Actors are the subjects of most sentences, and subjects stay close to their verbs.

---

## Test 1: Infrastructure Migration ADR (Standard Genre)

* **Prompt:** *"Draft an ADR for migrating our payments system from an internal MySQL queue to an external SQS queue because the database locks up during Black Friday sales."*
* **Assertions:**
  - [ ] Uses the ADR headings: Status, Context, Decision, Consequences (Alternatives allowed).
  - [ ] Decision section states the choice in its first sentence.
  - [ ] Context explains *why* lock contention causes the outage, with causal connectives.
  - [ ] Consequences names real costs (e.g., new failure modes, at-least-once delivery, idempotency).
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
