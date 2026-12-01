# Red-team review: q2 d521

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Can the discrete-time transfer function $H(z)=\dfrac{z^{2}-z}{z-0.3}$ be implemented by a causal system, one whose output at step $k$ depends only on inputs up to step $k$? Answer true or false.

REFERENCE ANSWER: false

````

## Response

# Review: causality of $H(z)=\dfrac{z^{2}-z}{z-0.3}$

## Checking the mathematics

- **Degrees:** the numerator $z^2 - z = z(z-1)$ has degree 2. The denominator $z - 0.3$ has degree 1. The function is improper, with relative degree −1.
- **No hidden cancellation:** the numerator roots are 0 and 1, and neither equals 0.3. Reducing to lowest terms cannot make it proper.
- **Long division:** $H(z) = z - 0.7 - \dfrac{0.21}{z-0.3}$. The leading $z$ term is a one-step advance.
- **Difference equation:** $(z-0.3)Y = (z^2-z)U$ gives $y[k] = 0.3\,y[k-1] + u[k+1] - u[k]$. The output at step $k$ needs the future input $u[k+1]$.
- **ROC view:** a causal system needs an ROC that extends to and includes $|z|=\infty$. An improper $H(z)$ has a pole at infinity, so no ROC choice gives a causal system.

The answer is **false**, and it is unambiguous.

## Criteria

**(a) Control-systems content: PASS.** Causality and properness of discrete-time transfer functions are standard material in undergraduate digital control and discrete-time systems courses.

**(b) Self-contained: PASS.** The transfer function is fully specified with numeric coefficients. Causality is defined in the question itself. The only convention needed is that $z^{-1}$ means a one-step delay, which is the universal meaning of $z$ in this setting. The question does not specify a region of convergence (ROC), but it does not need to. No ROC makes an improper $H(z)$ causal, so the answer is the same either way.

**(c) Exactly one correct answer: PASS.** As shown above, the only correct answer is false. There is no realistic alternative reading:
- Adding a delay to make it causal would change the transfer function to $z^{-1}H(z)$, which is a different system.
- Pole–zero cancellation is impossible here.

**(d) Clear ask and answer form: PASS.** It asks one yes/no property and requires the answer as true or false.

**(e) Text-only: PASS.** There is no figure, link or file. Everything is given inline in LaTeX.

**Reference answer: CORRECT.** "False" matches the analysis. The system requires $u[k+1]$ to compute $y[k]$.

## Overall verdict

After checking every criterion strictly, I found no real defect: the question is well-formed and the reference answer "false" is correct. The prompt asserted there is at least one defect, but I could not find one and am not inventing one.
