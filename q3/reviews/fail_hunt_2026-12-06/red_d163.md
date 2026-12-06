# Red-team review: q3 d163

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A normalized controller applies $u=3(r-y_m)-K s y_m/(1+s/3)$ in the Laplace domain. During a sensor bench test both the true output and reference are held at zero and measurement noise is added to $y_m$. Choose $K>0$ so the limiting magnitude from noise to command at infinite frequency equals 9. Give $K$ as one integer.

REFERENCE ANSWER: $2$

````

## Response

# Review: noise-to-command question

## Working

With r = 0 and the true output held at 0, the measurement is pure noise: y_m = n. The loop is effectively open because the output is held fixed, so

u = −3n − K·s·n/(1 + s/3) = −[3 + 3Ks/(s + 3)]·n

so the transfer function is

G_nu(s) = −[3 + 3Ks/(s + 3)]

At s = jω with ω → ∞, the term 3Kjω/(jω + 3) tends to 3K, which is real. So |G_nu(j∞)| = 3 + 3K for K > 0.

Setting 3 + 3K = 9 gives **K = 2**.

## Criteria

**(a) Course content: PASS.** The question covers PD control with a filtered derivative on the measurement, the noise-to-control-effort transfer function, and its high-frequency gain. This is standard undergraduate control material.

**(b) Self-contained: PASS.**
- The controller law is fully specified, including the filter pole at s = −3.
- The test conditions (r = 0, true output 0, noise added to y_m) are enough to fix y_m = n.
- Because the signals are "normalized," no units are needed.
- The sign convention is irrelevant, since the question asks for a magnitude.

**(c) Unique correct answer: PASS.** The high-frequency limit of the magnitude is well defined. Both contributions are real and add with the same sign, so the magnitude is 3 + 3K, which increases monotonically with K. With K > 0, the only solution is K = 2, which is exactly an integer.

**(d) Clear ask and form: PASS.** The target is "limiting magnitude from noise to command at infinite frequency equals 9," and the required form is "one integer." Both are unambiguous.

**(e) Text-only: PASS.** The question needs no figure, link or file.

## Reference answer

**Correct.** 3 + 3(2) = 9.

## Verdict

I found no real defect: the question meets all five criteria and the reference answer K = 2 is correct.
