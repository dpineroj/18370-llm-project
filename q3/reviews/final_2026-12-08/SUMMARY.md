# Final Q3 checks, 2026-12-08 (gpt-5.4, reasoning high; same setup as the final Q2 run)

1. Official diversity prompt on the 101-question set (earlier run, q3/reviews/diversity_2026-12-08):
   FAIL, R6: Nyquist Z-count cluster of 5 (limit 3). Withdrew d105 and d180, the two weakest
   against the thinking-off stand-in (wrong 1/3 and 2/3 tries; the other three were wrong 3/3).
2. Well-formedness audit of the 99 (run_checks.py wellformed, adversarial framing, chunks of 10):
   82 NONE, 17 flagged (wellformed.md).
3. Neutral re-judgment of the 17 flags (adjudicate.py; adjudication.md): 12 well-formed;
   withdrawn: d128 (answer key wrong: a negative real describing function is a 180-degree shift),
   bank Q3-105, Q3-262, Q3-552, Q3-600 (ambiguous or non-unique answers).
4. Official diversity prompt on the final 94-question set: PASS (diversity.md). Thin margin:
   C3 = 56/94 = 59.6% against the 60% cap. Earlier 99-question run: diversity_n99.md.

Final Q3 set: build/q3_section.md, 94 questions. Every one has an audit NONE or a neutral
WELL-FORMED verdict.
