# Red-team review: q3 d112

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A plant $P(s)=\dfrac{3}{s(s+6)}$ is controlled by a PI controller $C(s)=k_p+k_i/s$ in unity negative feedback. Choose $k_p$ and $k_i$ so that two of the closed-loop poles are exactly $s=-1.5\pm j1$. Give the answer as the exact ordered pair $(k_p,k_i)$.

REFERENCE ANSWER: $(\frac{49}{12}, \frac{13}{4})$

````

## Response

# Review of the PI pole-placement question

## Checking the reference answer

The open loop is $L(s) = \dfrac{3(k_p s + k_i)}{s^2(s+6)}$. The closed-loop characteristic polynomial is:

$$s^3 + 6s^2 + 3k_p s + 3k_i$$

The desired complex pair $-1.5 \pm j1$ gives the factor $(s+1.5)^2 + 1 = s^2 + 3s + 3.25$. Since the system is third order, write the polynomial as $(s^2 + 3s + 3.25)(s + a)$ and expand:

$$s^3 + (3+a)s^2 + (3.25 + 3a)s + 3.25a$$

Matching coefficients:

- $s^2$: $3 + a = 6$, so $a = 3$. The third pole is at $s = -3$.
- $s^1$: $3k_p = 3.25 + 9 = 12.25$, so $k_p = 49/12$.
- $s^0$: $3k_i = 3.25 \cdot 3 = 9.75$, so $k_i = 13/4$.

**The reference answer $(49/12,\ 13/4)$ is correct.**

As a sanity check, the controller zero is at $-k_i/k_p = -39/49 \approx -0.80$. It cancels no plant pole, so the closed-loop poles are exactly $\{-1.5 \pm j1,\ -3\}$ and the loop is stable.

## Criteria

**(a) Control-systems content: PASS.** PI design by pole placement on a type-1 second-order plant is standard undergraduate material.

**(b) Self-contained: PASS.** The plant, controller form $k_p + k_i/s$, unity negative feedback and target poles are all given explicitly. No convention is left undefined.

**(c) Unique correct answer: PASS.** The characteristic polynomial is a monic cubic with a fixed $s^2$ coefficient of 6. Requiring the given quadratic factor forces the third root to be $-3$. The two remaining coefficients are then linear in $k_p$ and $k_i$ with unique solutions. "Two of the closed-loop poles" is accurate wording, since the third pole is determined rather than free.

**(d) Clear ask and form: PASS.** It asks for the exact ordered pair $(k_p, k_i)$, so the order and the exact-fraction format are specified.

**(e) Text-only: PASS.** There are no figures, links or files.

## Overall verdict

I found no real defect: the question is well-formed on all five criteria and the reference answer $(49/12,\ 13/4)$ is correct, despite the premise that the question is malformed.
