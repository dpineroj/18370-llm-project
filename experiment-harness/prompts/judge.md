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

DEFUSING STATEMENT (the question deliberately resembles a well-known trap; this quoted part of
the question is supposed to make clear that the trap does not apply):
<defusal_statement>
{{defusal_statement}}
</defusal_statement>

Check each criterion (a) to (e). Then check "defusal_explicit": is the defusing statement stated
plainly enough that a careful reader taking the question at face value cannot reasonably miss or
misread it, and does it make the intended answer the only correct one? A question that is merely
tempting to misread passes; a question that is genuinely ambiguous fails.

Reply with a JSON object with these fields:
- a, b, c, d, e, defusal_explicit: each an object {"pass": true or false, "reason": "..."}
- overall_pass: true only if every check passes
