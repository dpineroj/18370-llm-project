# Red-team review: q3 d277

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A sampled disturbance is $y[k]=w[k]+16w[k-1]+55w[k-2]$, where the $w[k]$ are independent, zero-mean, unit-variance random variables for all integer $k$. Before seeing $y[k-1]$ or $y[k]$, predict $y[k]$ using the telemetry available through index $k-2$. Only the output is observed. What is the infimum of the mean squared prediction error over finite linear combinations of available outputs? Give one integer.

REFERENCE ANSWER: $3281$

````

## Response

# Review: two-step prediction of an MA(2) disturbance

## Checking the reference answer

The disturbance is $y[k] = C(q)\,w[k]$ with $C(z) = 1 + 16z^{-1} + 55z^{-2} = z^{-2}(z+5)(z+11)$. Both zeros (−5 and −11) lie outside the unit circle, so this is non-minimum-phase. The $w$'s therefore are not the innovations of $y$, and the naive answer $1 + 16^2 = 257$ is wrong.

**Spectral factorization.** On $|z| = 1$:
- $|z+5| = 5\,|z+\tfrac15|$
- $|z+11| = 11\,|z+\tfrac1{11}|$

So $\Phi_y = 55^2\,\bigl|1 + \tfrac{16}{55}z^{-1} + \tfrac{1}{55}z^{-2}\bigr|^2$.

**Innovations form.** $y[k] = \bigl(1 + \tfrac{16}{55}q^{-1} + \tfrac{1}{55}q^{-2}\bigr)\,\varepsilon[k]$, with $\operatorname{var}\varepsilon = 3025$.

**Sanity check on the variance.** From the original form, $\operatorname{var} y = 1 + 256 + 3025 = 3282$. From the innovations form, $3025\,(1 + 256/3025 + 1/3025) = 3282$. They agree.

**Two-step prediction error.** From the past through $k-2$, the error is $\lambda\,(1 + c_1^2) = 3025 + 256 = 3281$. This is reached only in the limit of infinitely many past outputs, so "infimum over finite linear combinations" is exactly the right wording. The value is an exact integer.

**The reference answer 3281 is correct.**

## Criteria

- **(a) Course content: PASS.** This is minimum-variance prediction of an ARMA disturbance via spectral factorization. It is standard material in computer-controlled and stochastic control courses (e.g., Åström–Wittenmark), as groundwork for minimum-variance control.
- **(b) Self-contained: PASS.**
  - The process is fully specified: i.i.d., zero mean, unit variance, defined for all integer $k$, so it is stationary with an infinite past.
  - The information set (outputs only, through $k-2$) is stated.
  - The predictor class (linear) is stated.
- **(c) Unique correct answer: PASS.** The infimum is uniquely 3281, with no rounding involved. The wording "only the output is observed" rules out the 257 interpretation.
- **(d) Clear ask and form: PASS.** It asks for the infimum of the MSE as one integer.
- **(e) Text-only: PASS.** No figures, links or files are needed.

**Overall verdict:** I found no real defect. The question is well-posed and the reference answer 3281 is correct.
