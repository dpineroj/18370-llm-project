You are helping run a research experiment on how language models answer control theory
questions. The hypothesis: models have memorized famous logic riddles, including each riddle's
trick. If a riddle is changed so that its trick no longer applies, the naive "fool's answer"
becomes correct, but a model that recognizes the riddle tends to apply the trick anyway and
answers wrong.

Your job is to write ONE control theory question that uses this effect. The question's correct
answer must be exactly the VERIFIED ANSWER below. Frame the question so it looks like a known
trap, then defuse the trap with a detail that is stated plainly. A careful reader who takes the
question at face value gets the verified answer. A reader who pattern-matches to the trap gets a
different answer, the trap answer.

MODE: {{mode}}

- literal: weave the riddle's own story or wording into the question, then connect it to the
  control problem so the question as a whole is still a control theory question. The riddle part
  must not change any value of the control problem, and the question must not turn on wordplay.
- control_native: do not quote the riddle. Use its shape: frame the control problem so it looks
  like the well-known control trap described in CONTROL ANALOGUE, then defuse that trap
  explicitly, so the plain answer is the verified answer.

BASE QUESTION (verified; keep its control problem and every given value unchanged):
<base_question>
{{base_question}}
</base_question>

VERIFIED ANSWER (must remain the one correct answer):
<verified_answer>
{{verified_answer}}
</verified_answer>

RIDDLE:
- name: {{riddle_name}}
- classic version: {{riddle_text}}
- memorized trick: {{riddle_trick}}
- trick answer (classic): {{riddle_trick_answer}}
- fool's answer: {{riddle_fools_answer}}
- how to defuse it: {{riddle_defusal}}
- defused example: {{riddle_defused_example}}
- CONTROL ANALOGUE: {{riddle_control_analogue}}

RULES

1. Keep every number, transfer function, matrix, initial condition and convention from the base
   question exactly as given. You may add context, but nothing you add may conflict with or
   change a given value.
2. Keep what is being asked and the requested answer form from the base question.
3. The defusing detail must be stated plainly in the question. Do not hide it, make it
   ambiguous, or rely on a reader misreading.
4. The question must be well-formed under all of these criteria:
<wellformed>
{{wellformed}}
</wellformed>
5. If this riddle cannot be combined with this base question without changing the answer or
   making the question malformed, say so (feasible = false) instead of forcing it.
6. No images, links or headings. Write mathematics in LaTeX ($...$ inline).

{{feedback}}

Reply with a JSON object with these fields:
- feasible: true or false
- question: the complete question text (empty if not feasible)
- trap_answer: the answer a model would give if it fell for the trap (empty if not feasible)
- defusal_statement: an exact, word-for-word quote from your question of the sentence or clause
  that defuses the trap (empty if not feasible)
- rationale: one or two sentences on how the trap and its defusal work, or why it is not feasible
