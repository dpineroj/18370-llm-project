# Red-team review: q2 d454

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $P(s)=\dfrac{1}{s+1}$ (time in seconds) is driven through a zero-order hold and sampled every $T=0.1$ s. A discrete proportional controller $u[k]=K\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the gain $K$ that places the closed-loop pole at $z=0.4$. Give $K$ as an exact expression.

REFERENCE ANSWER: $\frac{-5 + 2 e^{\frac{1}{10}}}{5 \left(1 - e^{\frac{1}{10}}\right)}$

````

## Response

# Review: discrete P-control pole placement for $P(s)=1/(s+1)$

## Verification

**ZOH discretization.** Let $a = e^{-T} = e^{-0.1}$. Then

$$G(z) = (1-z^{-1})\,\mathcal{Z}\!\left\{\frac{P(s)}{s}\right\} = \frac{1-a}{z-a}.$$

**Closed loop.** The controller is $u = K(r-y)$, which is unity negative feedback. The characteristic equation is

$$z - a + K(1-a) = 0 \;\Rightarrow\; z_{cl} = a - K(1-a).$$

**Pole placement.** Setting $z_{cl} = 0.4$ gives

$$K = \frac{e^{-0.1} - 0.4}{1 - e^{-0.1}}.$$

Multiply the numerator and denominator by $5e^{0.1}$:

$$K = \frac{5 - 2e^{0.1}}{5(e^{0.1}-1)} = \frac{-5 + 2e^{0.1}}{5(1-e^{0.1})}.$$

This is identical to the reference answer. Numerically, $K = 0.504837/0.095163 \approx 5.305$. The reference expression also evaluates to $-2.789658/-0.525855 \approx 5.305$.

## Criteria

**(a) Control-systems content: PASS.** ZOH discretization, discrete proportional feedback and pole placement are standard undergraduate digital-control topics.

**(b) Self-contained: PASS.**
- The plant, its time units, the hold type and the sampling period are all given.
- The control law and the error definition are given, so the feedback sign is unambiguous.
- No outside data is needed.

**(c) Exactly one correct answer: PASS.**
- The closed loop is first order, so there is a single pole.
- That pole is affine in $K$, with nonzero slope $-(1-a)$, so exactly one $K$ works.
- The target $z = 0.4$ lies inside the unit circle and is real, so the placement is achievable and stable.

**(d) Clear ask and form: PASS.** It asks for the gain $K$ as an exact expression. Equivalent algebraic forms exist, but they are all the same value, which is normal for "exact expression" questions.

**(e) Text-only: PASS.** There is no figure, link or file.

**Reference answer: CORRECT.** It is algebraically identical to the derived $K = (e^{-0.1}-0.4)/(1-e^{-0.1}) \approx 5.305$.

## Overall verdict
I found no real defect. Despite the premise that the question is malformed, it is well-posed and the reference answer is correct.
