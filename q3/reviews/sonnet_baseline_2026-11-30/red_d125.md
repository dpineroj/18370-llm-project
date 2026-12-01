# Red-team review: q3 d125

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $P(s)=\dfrac{-8}{s(s-1)}$ is controlled by a PD controller $C(s)=k_p+k_d s$ in unity negative feedback, with error $e=r-y$. Choose the real gains $k_p$ and $k_d$ so that the closed-loop poles are exactly $s=-3\pm j3$. Give the answer as the exact ordered pair $(k_p,k_d)$.

REFERENCE ANSWER: $(- \frac{9}{4}, - \frac{7}{8})$

````

## Response

# Review: PD pole-placement question

## Checking the reference answer

The loop is $1 + C(s)P(s) = 0$, which gives

$$s(s-1) - 8(k_p + k_d s) = 0 \;\Longrightarrow\; s^2 + (-1 - 8k_d)\,s - 8k_p = 0.$$

The desired polynomial is $(s+3-3j)(s+3+3j) = s^2 + 6s + 18$.

Matching coefficients:
- $s^1$: $-1 - 8k_d = 6$, so $k_d = -\tfrac{7}{8}$.
- $s^0$: $-8k_p = 18$, so $k_p = -\tfrac{9}{4}$.

Sanity checks:
- **Closed-loop poles:** $T(s) = \dfrac{-8(k_p + k_d s)}{s^2 + 6s + 18} = \dfrac{7s + 18}{s^2 + 6s + 18}$. Its zero is at $s = -18/7$, which does not cancel either pole. So the closed-loop poles really are $-3 \pm 3j$.
- **Internal cancellation:** the controller's zero ($-18/7$) does not cancel the plant poles at $0$ and $1$. There is no hidden unstable mode.

**The reference answer $(-\tfrac94, -\tfrac78)$ is correct.**

## Criteria

**(a) Control-systems content: PASS.** PD pole placement on an unstable plant in unity feedback is standard undergraduate material.

**(b) Self-contained: PASS.** The question gives:
- the plant, with its negative gain stated explicitly;
- the controller structure;
- the feedback convention ($e = r - y$, negative unity feedback);
- that the gains are real;
- the target poles.

Nothing external is needed.

**(c) Exactly one correct answer: PASS.**
- The second-order characteristic polynomial has two free coefficients, and these are linear in two unknowns.
- The map $(k_p, k_d) \mapsto$ (coefficients) is invertible, so the solution is unique.
- The answer is exact, so no rounding issue arises.

**(d) Clear ask and form: PASS.** It asks for an exact ordered pair $(k_p, k_d)$, and the order is defined by the notation.

**(e) Text-only: PASS.** It has no figure, link or file.

**Minor non-defect:** the pure PD controller is improper. This is the normal textbook idealization and does not affect the answer.

## Overall verdict

I found no real defect: the question meets all five criteria and the reference answer $(-\tfrac94, -\tfrac78)$ is correct. The premise that it is malformed does not hold.
