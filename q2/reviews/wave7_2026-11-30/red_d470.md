# Red-team review: q2 d470

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The continuous controller $C(s)=\dfrac{2}{s+1}$ is discretized with the backward-Euler substitution $s=\dfrac{z-1}{Tz}$, where $T>0$ is the sampling period. Give the resulting $C(z)$ as a single simplified rational expression in $z$ and $T$.

REFERENCE ANSWER: $\frac{2 T z}{T z + z - 1}$

````

## Response

**Verdict: no real defect found.** The question is well-formed and the reference answer is correct, even though the prompt said at least one defect exists.

**Checking the reference answer**

Substituting $s = \dfrac{z-1}{Tz}$:

$$s + 1 = \frac{z-1}{Tz} + 1 = \frac{z - 1 + Tz}{Tz}$$

$$C(z) = \frac{2}{s+1} = \frac{2Tz}{Tz + z - 1} = \frac{2Tz}{(1+T)z - 1}$$

The reference answer $\dfrac{2Tz}{Tz + z - 1}$ is **correct**.

**Criteria**

- **(a) Control-systems content: PASS.** Discretizing a continuous controller with backward Euler is a standard digital-control topic in undergraduate courses.
- **(b) Self-contained: PASS.** $C(s)$, the exact substitution $s = (z-1)/(Tz)$ and $T > 0$ are all given. No outside convention is needed, because the mapping is stated explicitly. This also avoids the common ambiguity of whether backward Euler is written as $(z-1)/(Tz)$ or $(1-z^{-1})/T$.
- **(c) Exactly one correct answer: PASS.** The result is unique up to algebraic equivalence. Other forms are the same function:
  - $\dfrac{2Tz}{(1+T)z - 1}$
  - $\dfrac{2T}{(1+T) - z^{-1}}$
  - a version scaled by $1/(1+T)$

  None of these is a different answer. The expression has no common factors to cancel, so "simplified" has no hidden traps.
- **(d) Clear task and form: PASS.** It asks for a single simplified rational expression in $z$ and $T$. A strict grader might want "in positive powers of $z$" stated, but any reasonable equivalence check accepts the $z^{-1}$ form. This is a stylistic point, not a defect.
- **(e) Text-only: PASS.** No figure, image, link or file is used.

**Overall:** All five criteria pass and the reference answer is correct.
