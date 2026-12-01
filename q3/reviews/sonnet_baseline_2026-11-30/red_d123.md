# Red-team review: q3 d123

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A system has transfer function
$$
G(s)=\dfrac{-3(s-2)}{(s+0.5)(s+4)(s+5)}
$$
with time in seconds. Its unit step response from zero initial conditions has the form $y(t)=c_{0}+c_{1}e^{-0.5t}+c_{2}e^{-4t}+c_{3}e^{-5t}$ for $t\geq 0$. Find the coefficient $c_{2}$. Give it as a single number to 4 significant figures.

REFERENCE ANSWER: $1.286$

````

## Response

# Review: c₂ coefficient of a step response

## Reference answer check

The step response is Y(s) = G(s)/s, and c₂ is the residue of Y(s) at s = −4:

$$
c_2 = \left.\frac{-3(s-2)}{s(s+0.5)(s+5)}\right|_{s=-4} = \frac{-3(-6)}{(-4)(-3.5)(1)} = \frac{18}{14} = 1.285714\ldots
$$

To 4 significant figures this is **1.286**, so the reference answer is correct.

As a cross-check on the assumed form:
- c₀ = G(0) = 6/10 = 0.6.
- c₁ = 16.5 / (−0.5 · 3.5 · 4.5) ≈ −2.0952.
- c₃ = 21 / (−5 · −4.5 · −1) ≈ −0.9333.
- The sum c₀ + c₁ + c₂ + c₃ = 0.6 − 2.0952 + 1.2857 − 0.9333 ≈ 0, which matches y(0) = 0.

## Criteria

**(a) Control-systems content: PASS.** Step response by partial fractions and inverse Laplace transform is core undergraduate controls material. The right-half-plane zero at s = 2 (non-minimum phase) is also standard.

**(b) Self-contained: PASS.** The transfer function, time units, the step input, zero initial conditions and the response form are all stated. The poles −0.5, −4 and −5 are distinct and real, and the step adds a pole at 0. So the given form is exactly right, with no repeated or complex terms left out.

**(c) Exactly one correct answer: PASS.**
- The exponents are distinct, so the coefficients are unique.
- Each exponent in the form matches a pole, so it is clear which coefficient is c₂.
- 1.285714… rounds cleanly to 1.286, with no ambiguity at the rounding boundary.

**(d) Clear request and form: PASS.** It asks for c₂ as a single number to 4 significant figures.

**(e) Text-only: PASS.** No figure, link or file is needed.

## Overall verdict

After checking each criterion, I found no real defect. The question is well-formed and the reference answer of 1.286 is correct, despite the premise that it is malformed.
