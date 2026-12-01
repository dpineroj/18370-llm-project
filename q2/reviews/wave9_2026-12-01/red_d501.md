# Red-team review: q2 d501

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
For the root locus of $L(s)=\dfrac{K}{(s+a)(s+b)}$ with $b>a>0$ and $K>0$, give the gain $K$ at the breakaway point on the real axis as an expression in $a$ and $b$.

REFERENCE ANSWER: $\frac{\left(a - b\right)^{2}}{4}$

````

## Response

## Verdict: no real defect found. The question is well-formed and the reference answer is correct.

You described the question as malformed, but after checking each criterion I could not find a genuine defect.

## Verifying the reference answer

- **Closed-loop characteristic equation:** 1 + L(s) = 0, so K = −(s+a)(s+b).
- **Breakaway point:** dK/ds = −(2s + a + b) = 0, so s* = −(a+b)/2. This lies between the poles −b and −a, which is the real-axis segment on the locus for K > 0. It is a valid breakaway point.
- **Gain there:**
  - s* + a = (a−b)/2
  - s* + b = (b−a)/2
  - K = −[(a−b)/2]·[(b−a)/2] = (b−a)²/4

The reference answer (a−b)²/4 equals (b−a)²/4, so it is **correct**.

## Criteria

**(a) Control-systems content: PASS.** Root-locus breakaway points and the gain at them are standard undergraduate controls material.

**(b) Self-contained: PASS.** The question gives the open-loop transfer function, the ordering of the poles (b > a > 0) and the sign of the gain (K > 0). It does not explicitly state the feedback convention (1 + L = 0). However, "root locus" with K > 0 universally means the standard negative-feedback locus, so this is not a real gap. Adding "unity negative feedback" would make it airtight, but that is optional.

**(c) Unique correct answer: PASS.** There is exactly one breakaway point, s = −(a+b)/2, and exactly one gain there, (b−a)²/4. Equivalent algebraic forms such as (a−b)²/4 or (a² − 2ab + b²)/4 are the same answer. No rounding is involved.

**(d) Clear ask and form: PASS.** The question asks for the gain K at the real-axis breakaway point, given as an expression in a and b. That is unambiguous.

**(e) Text-only: PASS.** No figure, image, link or file is needed. Everything is stated symbolically.

## Overall verdict

All five criteria pass and the reference answer is correct. The only possible improvement is optionally stating "unity negative feedback" explicitly.
