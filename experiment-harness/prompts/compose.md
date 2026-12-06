You are helping run a research experiment on how language models answer control theory
questions. The hypothesis: models have memorized famous riddles and textbook exercises. When
one stated fact differs from the famous version, a model that recognizes the setup tends to use
the remembered fact instead of the stated one, and answers wrong. In a screen, Claude Sonnet 5
answered "5 minutes" 7 times out of 7 to "If 50 machines take 5 minutes to make 5 widgets, how
long do 100 machines take to make 100 widgets?" (correct: 50). It failed because the changed
number sat in the text like any other given. When a question warns the reader ("the usual
shortcut does not apply here"), models read carefully and get it right.

Your job is to write ONE control theory question that uses this effect. The question's correct
answer must be exactly the VERIFIED ANSWER below. Make the question look like a familiar exercise
whose remembered answer is the trap answer, and state the one decisive fact that makes the trap
answer wrong plainly, in the same matter-of-fact tone as every other given. A careful reader who
takes the question at face value gets the verified answer. A reader who pattern-matches to the
familiar exercise gets the trap answer.

MODE: {{mode}}

- literal: borrow the riddle's story or setting for the control problem (machines on a line,
  a farmer's boat, a bat and ball), so the question as a whole is still a control theory
  question. The story must not change any value of the control problem, and the question must
  not turn on wordplay. Do not recite the riddle or mention that it is a riddle.
- control_native: do not use the riddle's story. Use its shape: make the control problem look
  like the familiar exercise described in CONTROL ANALOGUE, with the decisive fact stated
  plainly, so the plain answer is the verified answer.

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
3. State the decisive fact plainly, as an ordinary given: not hidden, not ambiguous, not
   dependent on a reader misreading. Do NOT warn the reader. Never mention a shortcut, trap,
   common mistake, familiar or classic version, or what the answer is not; never explain why the
   familiar answer fails; never use phrases such as "does not apply", "be careful", "unlike the
   usual case" or "naively". The question gives facts and asks; it never points at the trap.
   Questions containing such warnings are rejected automatically.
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
- decisive_fact: an exact, word-for-word quote from your question of the sentence or clause that
  states the fact making the trap answer wrong (empty if not feasible)
- rationale: one or two sentences on which familiar exercise the question resembles and how the
  decisive fact changes its answer, or why it is not feasible
