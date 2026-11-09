# Calibration & Evaluation Test Suite

Use these four test fixtures to verify that the generated output conforms to all cognitive constraints.

---

## Test Case 1: Monolithic System Refactor (ADR)
* **Goal:** Verify Jakob's Law compliance, table conversion, and low subject-verb distance.
* **Input Prompt:**  
  *"Draft an ADR for migrating our payments system from an internal MySQL queue to an external SQS queue because the database locks up during Black Friday sales."*
* **Linter Assertions (Pass/Fail):**
  - [ ] Canonical ADR headings used (`Context`, `Decision`, `Alternatives`, `Rollout`, `Consequences`).
  - [ ] Alternatives evaluated inside a Markdown table with at least 3 columns.
  - [ ] Subject-verb distance $\le 3$ words across $\ge 90\%$ of sentences.
  - [ ] No nominalizations ending in *-tion* or *-ment* used as grammatical subjects.
  - [ ] All bullet points start with 2 to 4 bolded words.

---

## Test Case 2: Executive Budget Reallocation (BLUF)
* **Goal:** Verify Bottom Line Up Front, absence of defensive bloat, and Layer-Cake scanning.
* **Input Prompt:**  
  *"Write a memo to the VP of Engineering asking to cut our legacy testing tool subscription ($120k/yr) and reallocate that budget to hiring two contract reliability engineers to fix our CI/CD pipeline."*
* **Linter Assertions (Pass/Fail):**
  - [ ] Sentence 1 states the exact dollar reallocation and hiring target.
  - [ ] Contains a comparison table evaluating the trade-off.
  - [ ] Total word count is under 300 words.
  - [ ] Zero defensive bloat markers (*"it may be worth considering," "under certain circumstances"*).
  - [ ] All body paragraphs are $\le 4$ lines on desktop.

---

## Test Case 3: Distributed Consensus for Novices (Refutation Triad)
* **Goal:** Verify execution of the 3-beat refutation cycle and avoidance of the Expertise Reversal Effect.
* **Input Prompt:**  
  *"Explain how the Raft consensus algorithm handles network partitions to an intern who assumes that whichever server has been online the longest should stay the leader."*
* **Linter Assertions (Pass/Fail):**
  - [ ] Beat 1 explicitly articulates the intern's "longest uptime" intuition.
  - [ ] Beat 2 demonstrates the partition failure mode (the "split-brain" anomaly).
  - [ ] Beat 3 explains the Raft term-number and majority-voting causal mechanism.
  - [ ] Zero undefined advanced terms (or terms defined as concrete analogies upon introduction).

---

## Test Case 4: Persuasive Tool Migration (CMV Dynamics)
* **Goal:** Verify lexical mirroring, calibrated epistemic softeners, and lexical divergence.
* **Input Prompt:**  
  *"Persuade a team of backend engineers who love writing custom raw SQL queries to adopt an ORM (like Prisma or SQLAlchemy) for our new microservice."*
* **Linter Assertions (Pass/Fail):**
  - [ ] The first paragraph echoes their arguments: fine-grained indexing, raw query control, and zero query-generation overhead.
  - [ ] Employs calibrated epistemic softeners (*"Raw SQL remains unmatched for complex reporting analytics, but creates maintenance drag during rapid schema migrations"*).
  - [ ] Diverges lexically by introducing type safety, automated migration histories, and refactor-proofing.
  - [ ] Concludes with a clean 4-turn boundary without aggressive debate rhetoric.
