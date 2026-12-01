# Red-team review: q2 d520

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A PI controller is written in parallel form $C(s)=k_{p}+\dfrac{k_{i}}{s}$ and, equivalently, in ideal form $C(s)=K\left(1+\dfrac{1}{T_{i}s}\right)$, with all gains positive. Give $T_{i}$ as an expression in $k_{p}$ and $k_{i}$.

REFERENCE ANSWER: $\frac{k_{p}}{k_{i}}$

````

## Response

# Review of the PI parallel-to-ideal conversion question

**(a) Control-systems content: PASS.** Converting a PI controller between parallel form and ideal (standard) form is standard material in undergraduate control courses. It comes up in PID tuning, Ziegler–Nichols tables, and the integral time constant $T_i$.

**(b) Self-contained: PASS.** Both forms are written out explicitly: $k_p + k_i/s$ and $K(1 + 1/(T_i s))$. The word "equivalently" sets the two equal as transfer functions. "All gains positive" rules out $k_i = 0$, so dividing by $k_i$ is safe. No other parameter or convention is needed.

**(c) Exactly one correct answer: PASS.**
- Expanding the ideal form gives $K + \dfrac{K}{T_i}\cdot\dfrac{1}{s}$.
- Matching coefficients of $s^0$ and $s^{-1}$ with the parallel form gives $K = k_p$ and $K/T_i = k_i$.
- Therefore $T_i = k_p/k_i$, and this is unique.

Algebraically equivalent ways of writing it, such as $1/(k_i/k_p)$, are the same expression, not different answers. No rounding is involved.

**(d) Clear ask and form: PASS.** It asks for $T_i$ "as an expression in $k_p$ and $k_i$." The quantity and the required form are both unambiguous.

**(e) Text-only: PASS.** There is no figure, image, link, file or block diagram. Everything is given inline in LaTeX.

**Reference answer: CORRECT.** $T_i = \dfrac{k_p}{k_i}$ matches the derivation above.

**Overall verdict:** I found no real defect. The question passes all five criteria and the reference answer is correct, despite the premise that it is malformed. At most it is very easy, a one-step coefficient match, but difficulty is not one of the stated criteria.
