# Full-set well-formedness audit, accepted Q2 set (545), 2026-12-04

Method: `run_audit.py`. 14 batches of 40 questions, each with its graded answer, were sent to fresh, tool-free Claude Opus sessions. The prompt said every question is malformed in at least one way under criteria (a)-(e).
Prompts and replies are saved as `batch_NN_{prompt,reply}.md`.
Result: 545 lines returned, 542 NONE, 3 flagged. Claude Opus 5.5 (Claude Code) checked each flag by hand against the question text:

- Q2-263 (d300), flag (b)/(c), convention not stated. Verdict: NOT MALFORMED, low risk.
  "Negative gain root locus ($K<0$)" names $K$ as the gain in the standard $1+KG=0$ form.
  The angle condition is then $\angle G = 0^\circ \pmod{360^\circ}$, so the asymptotes lie at $0^\circ$, $120^\circ$ and $240^\circ$.
  "Smallest positive" excludes $0^\circ$, so the answer is 120.
  The $1-KG=0$ reading with $K<0$ would make it an ordinary positive-gain locus, which contradicts the question's own name for it.
- Q2-443 (d506), flag (c), cancellation edge case. Verdict: NOT MALFORMED, low risk.
  For SISO state feedback, the numerator of $C(sI-A+BK)^{-1}B$ equals the open-loop numerator for every $K$.
  The zeros are therefore never moved, and no new zeros are created.
  If a pole is placed on a zero, the two cancel, so the zero stops showing in the reduced transfer function.
  It is still not moved, so the claim, the standard result, is true.
- Q2-474 (d539), flag (c), "for some $k>0$" scope. Verdict: BORDERLINE, kept with moderate risk.
  The intended reading is the universal conditional: whatever $k$ makes the continuous loop stable, the same $k$ stays stable for every $T$.
  The continuous loop is stable for all $k>0$.
  With a ZOH, the discrete pole is $e^{-T}-k(1-e^{-T})$, which is stable iff $k<\coth(T/2)$.
  So $k=2$ with large $T$ is unstable, and the answer is false.
  Under an existential reading, $k=0.5$ stays stable for all $T$, which makes the claim true.
  The anaphor "the same gain" supports the universal reading, but the wording admits both.
