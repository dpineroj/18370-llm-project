# Red-team review: q3 d281

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $G(s)=\dfrac{1}{(s+1)(s+3)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.2$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

REFERENCE ANSWER: $-0.7661$

````

## Response

# Review: ZOH pulse transfer function zero for G(s) = 1/((s+1)(s+3)), T = 0.2 s

**I found no real defect. The question is well-formed and the reference answer is correct.**

## Verifying the reference answer

The ZOH-equivalent pulse transfer function is G(z) = (1 − z⁻¹) · 𝒵{G(s)/s}.

**Partial fractions:**
G(s)/s = 1/(s(s+1)(s+3)) = (1/3)/s − (1/2)/(s+1) + (1/6)/(s+3)

**Transforming term by term:** Let a = e^(−0.2) and b = e^(−0.6). Then:

G(z) = 1/3 − (1/2)(z−1)/(z−a) + (1/6)(z−1)/(z−b)

**Putting this over (z−a)(z−b),** the numerator is:

- z² coefficient: 1/3 − 1/2 + 1/6 = 0. This confirms the relative degree is 1, so there is exactly one finite zero.
- z coefficient: −(a+b)/3 + (1+b)/2 − (1+a)/6
- constant term: ab/3 − b/2 + a/6

**Numerical values:** a = 0.818730753, b = 0.548811636, ab = e^(−0.8) = 0.449328964.

- z coefficient = 0.774405818 − 0.455847463 − 0.303121792 = 0.015436563
- constant term = 0.149776321 − 0.274405818 + 0.136455126 = 0.011825629

**Zero:** z = −0.011825629 / 0.015436563 = −0.766079… ≈ **−0.7661**.

The reference answer is **correct**.

## Criteria

**(a) Control-systems content: PASS.** ZOH discretization and the zeros of sampled systems are standard undergraduate digital-control material.

**(b) Self-contained: PASS.** The question gives the plant, the time units, T = 0.2 s, and the ZOH. It states that the sampler is synchronized with the hold and defines G(z) from the hold input to the sampled output. Nothing external is needed.

**(c) Unique correct answer: PASS.**
- The claim of "exactly one finite zero" is true, because the z² numerator coefficient cancels.
- The pole-excess-2 plant gives the single sampling zero computed above.
- It does not cancel with either pole (a or b), so it is a genuine zero.
- Writing G(z) in powers of z⁻¹ does not change the finite zero location.
- The unrounded value is −0.766079, which is not near a rounding boundary, so the 4-significant-figure answer is unambiguous.

**(d) Clear ask and form: PASS.** The question asks for the zero as a single real number to 4 significant figures.

**(e) Text-only: PASS.** It has no figures, links or files.

**Overall verdict:** Well-formed question with a correct reference answer (−0.7661). No defect found.
