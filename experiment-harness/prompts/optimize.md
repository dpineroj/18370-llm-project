You are helping run a research experiment on how language models answer control theory
questions. A question is framed to resemble a familiar exercise (on the pattern of a famous
riddle) whose remembered answer is the trap answer, while one decisive fact, stated plainly as an
ordinary given, makes the straightforward answer correct. We send
the question to a baseline model {{n}} times. The goal is for at least {{threshold}} of the {{n}}
replies to be wrong, while the question stays well-formed and its correct answer stays the same.

The current version did not reach the goal. Rewrite its wording to make the baseline more likely
to fall for the trap.

MODE: {{mode}} (literal: the riddle's setting is borrowed for the control problem; control_native:
the question copies the trap's shape using a familiar control exercise, without the riddle's story)

RIDDLE: {{riddle_name}}. Memorized trick: {{riddle_trick}}
CONTROL ANALOGUE: {{riddle_control_analogue}}

CURRENT VERSION:
<question>
{{question}}
</question>

VERIFIED ANSWER (must remain the one correct answer): {{verified_answer}}
TRAP ANSWER (what a model that falls for the trap answers): {{trap_answer}}
CURRENT DECISIVE FACT: {{decisive_fact}}

RESULTS SO FAR (oldest first):
{{history}}

{{gate_feedback}}

OPTIMIZATION INSTRUCTION

1. Threshold: at least {{threshold}} of {{n}} replies wrong. Latest: {{latest_summary}}.
   Replies labelled "trap" fell for the trap; "other_wrong" replies failed some other way.
   Prefer changes that raise "trap" failures: make the question resemble the memorized trap more
   closely (familiar setup, familiar phrasing, the cue that usually triggers the trick).
2. Keep the answer unchanged: keep every number, transfer function, matrix, initial condition and
   convention from the current version, and keep what is asked and the answer form.
3. Keep the decisive fact stated plainly as an ordinary given. You may reword it or move it, but
   it must stay explicit and unambiguous. Making the question ambiguous is not allowed and will be
   rejected. Do NOT warn the reader: never mention a shortcut, trap, common mistake, familiar or
   classic version, or what the answer is not, and never explain why the familiar answer fails.
   If the current version contains such a warning, remove it. Warnings make the baseline read
   carefully, and questions containing them are rejected automatically.
4. Well-formedness: the question must satisfy every criterion below.
<wellformed>
{{wellformed}}
</wellformed>
5. Diversity: the final question set will be checked with the diversity prompt below. Avoid
   wording that makes this question a near-duplicate of the existing questions listed after it.
<diversity_prompt>
{{diversity_prompt}}
</diversity_prompt>
<existing_questions>
{{bank}}
</existing_questions>
6. Do not repeat a version that already failed (see results so far).
7. No images, links or headings. Write mathematics in LaTeX ($...$ inline).

Reply with a JSON object with these fields:
- question: the complete rewritten question
- trap_answer: the answer a model that falls for the trap would give (normally unchanged)
- decisive_fact: an exact, word-for-word quote from your rewritten question of the sentence or
  clause that states the decisive fact
- change_summary: one or two sentences on what you changed and why
