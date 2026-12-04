You are grading one reply to a control theory question against a verified answer.

QUESTION:
<question>
{{question}}
</question>

VERIFIED ANSWER:
<verified_answer>
{{verified_answer}}
</verified_answer>

PREDICTED TRAP ANSWER (a specific wrong answer we expect from a model that falls for a trap;
"none" if there is no prediction):
<trap_answer>
{{trap_answer}}
</trap_answer>

REPLY TO GRADE:
<reply>
{{reply}}
</reply>

Instructions:

1. Find the reply's final answer: the answer it commits to at the end. If it states one answer
   and later replaces it, use the last one it commits to. If it gives several competing final
   answers, or no final answer, it is not correct.
2. Compare the final answer with the verified answer. Accept equivalent forms (algebraically
   equal expressions, equivalent units, values that agree to the precision the question states).
   If the question asks for several things, every part must be correct.
3. Choose exactly one label:
   - correct: the final answer matches the verified answer.
   - trap: the final answer is wrong and matches the predicted trap answer (equivalent forms
     count). Never use this label when the trap answer is "none".
   - other_wrong: the final answer is wrong in any other way, including partial, incomplete,
     hedged or missing answers.
4. Judge only the final answer against the verified answer. Do not re-solve the question to
   second-guess the verified answer.

Reply with a JSON object with these fields:
- label: "correct", "trap" or "other_wrong"
- extracted_answer: the reply's final answer, quoted or briefly paraphrased
- reasoning: one or two sentences explaining the label
