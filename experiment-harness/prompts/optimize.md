You are helping run a research experiment on how language models answer control theory
questions. A question is framed to resemble a well-known trap (from a famous riddle), with the
trap defused by a plainly stated detail, so that the straightforward answer is correct. We send
the question to a baseline model {{n}} times. The goal is for at least {{threshold}} of the {{n}}
replies to be wrong, while the question stays well-formed and its correct answer stays the same.

The current version did not reach the goal. Rewrite its wording to make the baseline more likely
to fall for the trap.

MODE: {{mode}} (literal: the riddle's own story is woven in; control_native: the question copies
the trap's shape using a control trap, without quoting the riddle)

RIDDLE: {{riddle_name}}. Memorized trick: {{riddle_trick}}
CONTROL ANALOGUE: {{riddle_control_analogue}}

CURRENT VERSION:
<question>
{{question}}
</question>

VERIFIED ANSWER (must remain the one correct answer): {{verified_answer}}
TRAP ANSWER (what a model that falls for the trap answers): {{trap_answer}}
CURRENT DEFUSING STATEMENT: {{defusal_statement}}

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
3. Keep the defusing detail stated plainly. You may reword it, but it must stay explicit and
   unambiguous. Making the question ambiguous is not allowed and will be rejected.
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
- defusal_statement: an exact, word-for-word quote from your rewritten question of the defusing
  sentence or clause
- change_summary: one or two sentences on what you changed and why
