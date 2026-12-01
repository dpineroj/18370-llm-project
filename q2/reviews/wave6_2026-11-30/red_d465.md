# Red-team review: q2 d465

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The signal $x(t)=e^{-1t}$ for $t\geq 0$ is sampled every $T$ seconds, giving $x[k]=x(kT)$. Using the one-sided transform $X(z)=\sum_{k=0}^{\infty}x[k]z^{-k}$, find $X(z)$ as a closed-form expression in $z$ and $T$.

REFERENCE ANSWER: $\frac{z e^{T}}{z e^{T} - 1}$

````

## Response

# Review: Z-transform of a sampled exponential

I found no real defect. The question appears well-formed, and the reference answer is correct.

## Checking the reference answer

With $x[k] = e^{-kT}$:

$$X(z) = \sum_{k=0}^{\infty} \left(e^{-T} z^{-1}\right)^k = \frac{1}{1 - e^{-T} z^{-1}} = \frac{z}{z - e^{-T}}, \quad |z| > e^{-T}$$

Multiplying the numerator and denominator by $e^{T}$ gives $\dfrac{z e^{T}}{z e^{T} - 1}$, which matches the reference. **Reference answer: CORRECT.**

## Criteria

**(a) Control-systems content: PASS.** Taking the Z-transform of a sampled continuous-time signal is standard material in the discrete-time and digital control part of an undergraduate controls course.

**(b) Self-contained: PASS.** The question gives the signal, the sampling rule $x[k] = x(kT)$ and the exact transform definition (one-sided, with the $z^{-k}$ convention). No outside information is needed. It does not say $T > 0$, but a sampling period is positive by definition, so this is not a real gap.

**(c) Exactly one correct answer: PASS.** The closed form is unique as a function. Several algebraically equivalent ways of writing it exist, such as $z/(z - e^{-T})$ and $1/(1 - e^{-T} z^{-1})$. This is normal for symbolic answers and only means grading should check equivalence, not match strings. The region of convergence is not asked for, so leaving it out of the reference is fine.

**(d) Clear ask and form: PASS.** It asks for "$X(z)$ as a closed-form expression in $z$ and $T$", which is clear.

**(e) Text-only: PASS.** There are no figures, links or files.

## Minor cosmetic notes (not defects)

- $e^{-1t}$ would read more naturally as $e^{-t}$. It looks like an artifact of filling a template with the parameter $a = 1$.
- The grader could accept any equivalent form, optionally with the ROC $|z| > e^{-T}$.

**Overall verdict:** The question passes all five criteria and its reference answer is correct. I checked and found no real defect, and I am not inventing one.
