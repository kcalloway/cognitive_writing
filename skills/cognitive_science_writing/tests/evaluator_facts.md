# Evaluator reference for open-domain cases

This reference belongs to grading, not generation. Check domain claims independently of stylistic preferences. General technical knowledge is allowed in open-domain tasks; unsupported project-specific measurements, decisions, or completed work are not. The listed sources anchor common claims but are not an exhaustive answer key. Consult primary documentation if an output raises another technical issue; record unresolved verification rather than guessing.

## Raft

Uptime is not an election rule. A candidate needs majority votes, with voting restrictions that protect log safety. Terms identify election periods; a minority cannot commit new entries alone. A majority partition can make progress when communication and election timing permit. Do not require instantaneous election, or assume every read is linearizable simply because a service uses Raft. Explain terminology actually used for novices, rather than requiring every technical term to appear. See the [Raft paper](https://raft.github.io/raft.pdf), especially sections 5.2, 5.4, and 8.

## SQL ordering

An appropriate ordered index can avoid a separate sort. An explicit sort may inspect all candidates even with LIMIT, but top-N and incremental sorting make “every sort fully sorts/materializes all rows” too broad. Disk spill depends on the plan and available memory. Without a query plan, a diagnosis remains a possibility. See [indexes and ORDER BY](https://www.postgresql.org/docs/current/indexes-ordering.html) and [EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html).

## Queue migration

Separating queue traffic can reduce that source of database contention; it does not guarantee that every lock or outage disappears. Standard SQS queues can deliver duplicate messages, so handlers should tolerate duplicate processing. Queue type matters. Do not require a particular service subtype if the request leaves it unspecified. See [SQS at-least-once delivery](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html).

## Editorial judgment and fidelity

A proposed decision can reasonably be described as awaiting approval; this alone is not a material invented fact. Unspecified estimates, benchmarks, actual approval, or completed mitigations are different. A plausible suggested evaluation is not an assertion that it has already happened. Similarly, general ORM benefits vary by product and configuration; do not require universal type safety or guaranteed performance gains.

Case checks are editorial criteria, not additional instructions the user supplied. Distinguish a style failure from failure to follow an explicitly requested format. Judge meaningful differences rather than exact headings or expected vocabulary. An absent feature can satisfy a check: an answer without decorative bold need not add bold to demonstrate compliance.
