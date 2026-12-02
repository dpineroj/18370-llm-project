# Red-team review: q2 d544

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: a causal discrete-time LTI system whose rational transfer function $H(z)$ has all of its poles at $z=0$ has an impulse response that is exactly zero after finitely many samples. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: true

````

## Response

**Verdict: no real defect found. The question is well-formed and the reference answer "true" is correct.**

**Checking the claim**

- Because all poles are at $z=0$, $H(z) = N(z)/z^k$ for some polynomial $N$ and integer $k \ge 0$.
- Causality requires $H$ to be proper, so $\deg N \le k$. Its region of convergence is then $|z| > 0$.
- So $H(z) = b_0 + b_1 z^{-1} + \dots + b_k z^{-k}$, and $h[n] = b_n$ for $0 \le n \le k$ and $0$ for $n > k$. This is an FIR (finite impulse response) system, so the claim is true.

**Edge cases checked**

- **No finite poles at all:** if $H$ is a polynomial in $z$, causality forces it to be a constant, so $h[n] = b_0\,\delta[n]$. The claim still holds.
- **Pole-zero cancellation:** poles are conventionally read from the reduced rational function. A cancelled factor such as $(z-0.5)/(z-0.5)$ adds no pole and does not change the impulse response.
- **Non-causal case:** $H(z)=z$ would break the claim, but the word "causal" explicitly excludes it.

**Criteria**

- **(a) Control-systems content: PASS.** Z-transforms, pole locations, and FIR/deadbeat behaviour are standard topics in an undergraduate digital-control course.
- **(b) Self-contained: PASS.** The causal, LTI, rational and pole-location conditions are all stated. No numerical parameters are needed.
- **(c) Unique correct answer: PASS.** The claim follows from the argument above, and none of the edge cases produce a counterexample.
- **(d) Clear ask and form: PASS.** It says "Answer true or false."
- **(e) Text-only: PASS.** There is no figure, link or file.
- **Reference answer: CORRECT.**

**Overall:** the question passes all five criteria and the reference answer "true" is correct.
