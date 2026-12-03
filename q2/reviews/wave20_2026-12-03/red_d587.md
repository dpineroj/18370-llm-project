# Red-team review: q2 d587

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A stable plant $P(s)=\dfrac{3}{s+2}$ is in unity negative feedback with the PI controller $C(s)=k_{p}+\dfrac{k_{i}}{s}$, and the gains $k_{p},k_{i}>0$ make the loop stable. With the reference held at zero, a unit step load disturbance is added at the plant input. Give $\int_{0}^{\infty}e(t)\,dt$, where $e=r-y$, as an expression in $k_{p}$ and $k_{i}$.

REFERENCE ANSWER: $- \frac{1}{k_{i}}$

````

## Response

# Review of the PI load-disturbance question

**No real defect found.** The question passes all five criteria and the reference answer $-1/k_i$ is correct.

## Verifying the reference answer

**Setup.** With $r=0$ and $d$ added at the plant input:

- $y = P(u+d)$
- $u = Ce$
- $e = -y$

Solving gives
$$E(s) = -\frac{P(s)}{1+P(s)C(s)}\,D(s), \qquad D(s)=\frac{1}{s}.$$

**Closed-loop stability.**
$$1+PC = \frac{s^2+(2+3k_p)s+3k_i}{s(s+2)}$$
The characteristic polynomial is $s^2+(2+3k_p)s+3k_i$. Both coefficients are positive whenever $k_p,k_i>0$, so the loop is stable for any such gains.

**Simplifying $E(s)$.**
$$E(s) = -\frac{3}{s^2+(2+3k_p)s+3k_i}$$
This is a strictly proper, stable transfer function. So $e(t)$ decays exponentially to 0 (the integral action rejects the load), and its integral converges.

**Evaluating the integral.**
$$\int_0^\infty e(t)\,dt = E(0) = -\frac{3}{3k_i} = -\frac{1}{k_i}$$

The result is independent of $k_p$. This is the classic "integrated error equals $-1/k_i$" result for a unit load step with PI control. **The reference answer is correct.**

## Criteria

**(a) Control-systems content: PASS.** PI control, load-disturbance rejection and integrated error are standard topics in an undergraduate control course.

**(b) Self-contained: PASS.** The question gives the plant, the controller, unity negative feedback, $r=0$, the disturbance's injection point (plant input, "added", so $u+d$), its form (unit step), the error definition $e=r-y$, and the sign assumption $k_p,k_i>0$. Nothing needed is missing.

**(c) Unique correct answer: PASS.** The integral converges because the loop is stable and $e\to0$. Its value is uniquely $-1/k_i$. The answer's independence from $k_p$ is a legitimate, well-known result, not an ambiguity. The stability clause is redundant, since stability holds for all positive gains, but it is harmless.

**(d) Clear ask and form: PASS.** It asks for a specific integral as an expression in $k_p,k_i$. An answer that turns out not to depend on $k_p$ still fits that form.

**(e) Text-only: PASS.** There is no figure, link or file. The block diagram is fully described in words.

**Overall verdict:** The question is well-formed on all five criteria and the reference answer $-1/k_i$ is correct.
