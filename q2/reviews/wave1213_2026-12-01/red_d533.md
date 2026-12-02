# Red-team review: q2 d533

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: adding a left-half-plane zero at $s=-z$ ($z>0$) to the underdamped system $G(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ ($0<\zeta<1$), and rescaling so the DC gain stays 1, always reduces the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: false

````

## Response

# Review: LHP zero and percent overshoot (true/false)

## Is the reference answer correct?

Yes. "False" is correct.

With the DC gain held at 1, the system with the added zero is:

$$G_z(s) = \left(\frac{s}{z}+1\right)G(s)$$

Its unit step response is therefore:

$$y_z(t) = y(t) + \frac{1}{z}\,\dot y(t)$$

Here $y$ is the step response of the original system.

Let $t_p$ be the peak time of $y$. At that instant:

- **Value:** $\dot y(t_p)=0$, so $y_z(t_p)=y(t_p)=1+\text{OS}$.
- **Slope:** $\dot y_z(t_p)=\ddot y(t_p)/z<0$, because $y$ has a strict local maximum there (for $0<\zeta<1$, $\ddot y(t_p) = -\omega_n^2 e^{-\zeta\omega_n t_p} < 0$).

So $y_z$ is already falling at $t_p$. It must therefore reach a value strictly greater than $y(t_p)$ at some earlier time. This means the overshoot strictly increases for every $z>0$ and every $0<\zeta<1$.

The claim is not merely "not always true." It is never true. The answer "false" is unambiguous.

## Criteria

**(a) Control-systems content: PASS.** The effect of an added zero on a standard second-order system's step response is core undergraduate material.

**(b) Self-contained: PASS.**
- The plant is given symbolically, with the ranges $0<\zeta<1$ and $z>0$ stated.
- The zero location is given.
- The DC-gain normalization is specified.
- "Percent overshoot of the unit step response" is a standard, well-defined quantity.
- No numerical data is needed.

**(c) Exactly one correct answer: PASS.** As shown above, the overshoot strictly increases in every admissible case. There is no corner case where the claim holds, so the answer cannot depend on interpretation. Rounding is irrelevant.

**(d) Clear ask and form: PASS.** It asks whether the claim is true or false and says to answer "true or false."

**(e) Text-only: PASS.** No figure, link or file is needed.

## Overall verdict

After checking every criterion, I found no real defect: the question is well-formed and the reference answer "false" is correct.

The only weakness is pedagogical, not a malformation: a binary answer can be guessed with 50% probability. Asking for a justification would make it a stronger assessment item.
