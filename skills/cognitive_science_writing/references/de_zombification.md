# Nominalizations and Agent-Action Rewrites

A nominalization is a noun made from a verb or adjective (*implement → implementation*). It is a problem when it hides **who did what** and needs a **weak verb** to carry it. In that case, rewrite it with a real actor as subject and a real verb.

## When to Rewrite

Rewrite when **both** are true:

1. The noun names an action, and the actor is missing or buried in a prepositional phrase.
2. A weak verb carries the sentence: *conduct, perform, make, carry out, provide, give, achieve, effectuate, facilitate, result in, lead to, serve as, occur*.

*Before:* `An evaluation of the vendors was conducted by procurement.`
*After:* `Procurement evaluated the vendors.`

## When to Keep

* **Technical terms:** *encryption, replication, regression, inflation, photosynthesis, analysis* (as a named activity). For a reader who knows them, they are single, compact concepts.
* **Ordinary nouns:** *information, government, nation, mechanism, attention, ability, environment, requirement*. These are not hidden actions.
* **References back to the previous sentence:** "Latency rose 40%. **This increase** triggered the alert." The nominalization gives the next sentence a familiar starting point.
* **Unknown or unimportant actors:** "The migration finished overnight" is fine if who ran it doesn't matter.

## Conversion Dictionary

| Weak-verb construction | Rewrite |
| :--- | :--- |
| `conduct an investigation into` | `investigate` |
| `facilitate the implementation of` | `implement` |
| `perform an evaluation of` | `evaluate` / `assess` |
| `reach an agreement on` | `agree` |
| `make an assumption that` | `assume` |
| `effectuate an optimization of` | `optimize` |
| `provide a description of` | `describe` |
| `is indicative of` | `indicates` / `shows` |
| `serve as an explanation for` | `explains` |
| `result in a reduction of` | `reduces` |
| `carry out the verification of` | `verify` |
| `give consideration to` | `consider` |
| `undertake a migration of` | `migrate` |
| `achieve the stabilization of` | `stabilize` |
| `cause a disruption to` | `disrupt` |
| `perform an analysis of` | `analyze` |
| `execute the configuration of` | `configure` |

## System Components as Actors

Software services, daemons, caches and pipelines are valid subjects.

* `Transactions are processed by the worker thread.` → `The worker thread processes transactions.`

Keep the passive when the thing acted on is the topic and the actor is irrelevant or already known: "The request is retried three times, then dropped."
