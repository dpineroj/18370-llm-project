# Red-team review: q3 d114

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $G(s)=\dfrac{1}{(s+0.5)(s+5)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.1$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

REFERENCE ANSWER: $-0.8327$

````

## Response

# Review: ZOH pulse transfer function zero for G(s) = 1/((s+0.5)(s+5)), T = 0.1 s

**Overall verdict: no real defect found. The question passes all five criteria, and the reference answer −0.8327 is correct.**

## Checking the reference answer

**Formula.** The ZOH-equivalent is G(z) = (1 − z⁻¹) · 𝒵{G(s)/s}.

**Partial fractions**, with a = 0.5 and b = 5:

G(s)/s = 0.4/s − 0.44444/(s + 0.5) + 0.044444/(s + 5)

**Discrete poles:**
- p₁ = e^(−0.05) = 0.951229425
- p₂ = e^(−0.5) = 0.606530660

**Pulse transfer function:**

G(z) = [0.4(z − p₁)(z − p₂) − 0.44444(z − 1)(z − p₂) + 0.044444(z − 1)(z − p₁)] / [(z − p₁)(z − p₂)]

**Numerator coefficients:**
- z²: 0.4 − 0.44444 + 0.04444 = 0. This is as expected for relative degree 2, and it leaves exactly one finite zero.
- z¹: −0.623104034 + 0.714013627 − 0.086721308 = 0.004188285
- z⁰: 0.230779924 − 0.269569182 + 0.042276863 = 0.003487605

**Zero:** z = −0.003487605 / 0.004188285 ≈ **−0.832705**, which rounds to **−0.8327**.

**Sanity check:** for a relative-degree-2 plant, the sampling zero tends to −1 as T → 0. Here bT = 0.5 is not small, so a zero noticeably inside the unit circle, near −0.83, is plausible.

## Criteria

**(a) Control-systems content: PASS.** ZOH discretization and sampling zeros are standard topics in an undergraduate digital control course.

**(b) Self-contained: PASS.**
- The plant, time units, sampling period, ZOH and synchronized ideal sampler are all specified.
- The input/output definition of G(z) is stated.
- Nothing external is needed.

**(c) Exactly one correct answer: PASS.**
- The numerator is exactly first order, since the z² coefficient cancels identically. The claim of "exactly one finite zero" is therefore true, and the zero is unique.
- The value −0.832705 is not near a rounding boundary, so 4 significant figures gives exactly −0.8327.

**(d) Clear ask and form: PASS.** It asks for the zero in the z-plane, as a single real number to 4 significant figures. "Finite zero" of G(z) is unambiguous. A z⁻¹-form reading would give the same root location.

**(e) Text-only: PASS.** There are no figures, links or files.
