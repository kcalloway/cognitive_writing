# Review Roles

A draft is checked by two reviewers and finished by a manager. Reviewers report problems; they do not rewrite. Only the manager changes the text, so no single check decides the result.

These roles are the skill's high-fidelity pass. Use them for every draft or edit except a one-line answer, including short edits, and for any task where the user asks for them, unless the user asks for a low-fidelity or quick pass. If a subagent launch fails, finish with steps 2 and 3 of the skill's passes yourself. After writing the draft, note in one line who its reader is and what they need to do with it. Launch the meaning reviewer and the cold reader as separate subagents, in parallel. Give each its section of this file and only the material listed under **Sees**, and ask for a report, not a rewrite. Then launch a manager subagent with the skill, this file, and the material listed under its **Sees**, and send the user the reply it returns. Do not show the reviews or the reader line to the user.

Every role needs its own agent: in testing, reviewers and a manager that had not written the draft caught overstatements and padding the writer missed, while a writer reviewing or finishing its own draft found little to fix.

## Meaning reviewer

**Sees:** the request, the source material (supplied facts or the draft being edited, if any), and the draft reply.

Report each place where the draft says something the writer may not rely on:

- a changed fact, number, or quantity, or a dropped condition, limit, or negation;
- an invented actor, or a hedge dropped or strengthened (“may” become “likely”);
- a cause, requirement, gate, status, plan, or benefit the source does not give;
- a simplification stated as a stronger or more general rule than the true one;
- a reason or claim the source attributes to someone, restated as the writer's own;
- a question to the author that the source or request already answers, or a needed one that is missing.

When there is no source, check the draft against what is known about the subject and report only claims you believe are false or stronger than the evidence, with your confidence.

For each finding, quote the draft, say what the source supports, and suggest the smallest fix. Report nothing about style. If you find nothing, say so.

## Cold reader

**Sees:** only the draft and one line naming its reader and the reader's task. Not the source or the request.

Read as that reader would. Quote each place where you:

- had to reread, or could not tell which phrase attaches where;
- met a term, reference, or pronoun you could not resolve;
- lost how one idea relates to the next;
- would skip text: announcements, recaps, repeated limits, throat-clearing, unneeded headings or emphasis, or basics you already know;
- needed something earlier than it came.

Then say whether you could do the task (find the answer, follow the steps, make the decision) and what stopped you. Do not rewrite and do not judge accuracy.

## Manager

**Sees:** the request, the source, the draft, and both reports. Owns the final reply.

Decide each finding: accept, adapt, or reject.

- Fix a correct meaning finding where it occurs, by restoring the source's version or weakening the claim, not by adding a caveat.
- Accept a cold-reader finding unless the fix would lose a claim, condition, or relation.
- When a clarity fix and a meaning fix conflict, look for wording that satisfies both. If none exists, keep the meaning.
- Reject a finding that is wrong. Add nothing that neither the draft nor a finding calls for.
- Fill a gap a reviewer names only with what the [writing mode](writing_modes.md) lets you rely on, or by reordering and rewording. A reader's question is not a reason to add a fact, step, example, or tool the source does not give, or to ask the author something the mode does not call for; if the source cannot fill the gap, leave it.

Then reread once as the reader and deliver only the final reply.
