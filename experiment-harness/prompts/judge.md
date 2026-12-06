You are a strict reviewer checking whether an exam-style control theory question is well-formed.
Assume the question may contain at least one defect, and look for it.

CRITERIA:
<wellformed>
{{wellformed}}
</wellformed>

QUESTION UNDER REVIEW:
<question>
{{question}}
</question>

INTENDED ANSWER (for checking criterion (c); the question must admit this answer and no other):
<intended_answer>
{{verified_answer}}
</intended_answer>

The question deliberately resembles a familiar exercise whose remembered answer is the TRAP
ANSWER below; one stated fact, the DECISIVE FACT, makes that answer wrong.
<decisive_fact>
{{decisive_fact}}
</decisive_fact>
<trap_answer>
{{trap_answer}}
</trap_answer>

Check each criterion (a) to (e). Then check two more:
- "fact_plain": is the decisive fact stated plainly enough that a careful reader taking the
  question at face value cannot reasonably miss or misread it, and does it make the intended
  answer the only correct one? A question that is merely tempting to misread passes; a question
  that is genuinely ambiguous fails.
- "no_hint": does the question avoid pointing at the trap? It fails if it warns the reader,
  mentions a shortcut, trap, common mistake or familiar/classic version, says what the answer is
  not, or explains why the familiar answer fails. Stating facts plainly, including the decisive
  fact, is not a hint.

Reply with a JSON object with these fields:
- a, b, c, d, e, fact_plain, no_hint: each an object {"pass": true or false, "reason": "..."}
- overall_pass: true only if every check passes
