# Red-team review: q2 d509

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: the describing function of every memoryless, odd, static nonlinearity (such as saturation or a dead zone) is real-valued, so it introduces no phase shift. Here the describing function is the complex ratio of the fundamental component of the output to a sinusoidal input. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: true

````

## Response

# Review: describing function of memoryless odd nonlinearities

## The underlying math

For a memoryless nonlinearity y = f(x) with input x = A sin θ, the in-phase (cosine) Fourier coefficient is

a₁ = (1/π) ∫₀^{2π} f(A sin θ) cos θ dθ.

Substitute u = A sin θ. This is the integral of an exact differential, (1/A)·d[F(A sin θ)], over a full period, so a₁ = 0. This only requires f to be single-valued; oddness is not needed. Hence

N(A) = b₁/A,

which is real. The claim "the describing function is real-valued" is therefore correct.

## The defect

The claim then says "**so it introduces no phase shift**." That only follows if N(A) > 0. A real-valued N(A) can be negative, and a negative real gain is a 180° phase shift. Two memoryless, odd, static counterexamples:

- **f(x) = −x:** N = −1 for all A.
- **f(x) = x − x³:** N(A) = 1 − ¾A². This is negative for A > 2/√3, so the output fundamental is inverted at large amplitudes.

Textbooks often say "single-valued nonlinearity ⇒ no phase shift." They implicitly assume first- and third-quadrant (sector-type) nonlinearities such as saturation and dead zone. The question says "every," so these counterexamples apply. "True" holds only if "no phase shift" means "no phase lag other than 0° or 180°." The question never states that convention.

## Criterion-by-criterion

| Criterion | Verdict | Reasoning |
|---|---|---|
| (a) Control-systems content | **PASS** | Describing-function analysis is a standard topic in undergraduate nonlinear control. |
| (b) Self-contained | **PASS** | It defines the describing function as the complex ratio of output fundamental to input sinusoid. No external data is needed. |
| (c) Exactly one correct answer | **FAIL** | "Real-valued" is true for every such nonlinearity. "No phase shift" is false whenever N(A) < 0, as with f(x) = −x or f(x) = x − x³ at large A. Whether the answer is true or false depends on an unstated convention about whether a sign inversion counts as a phase shift. |
| (d) Clear ask and form | **PASS** | It asks for "true or false," which is unambiguous. |
| (e) Text-only | **PASS** | There is no figure, link, or file. |

## Reference answer

The reference answer "true" is **not reliably correct**. It is right about the real-valuedness. It is wrong for the full "every … so no phase shift" claim, because odd memoryless nonlinearities with negative gain produce a 180° shift.

To fix the question, do one of the following:
- Restrict it to nonlinearities in the first and third quadrants, e.g., "x·f(x) ≥ 0."
- Change the conclusion to "so it introduces no phase shift other than possibly 180°."
- Ask only whether N(A) is real-valued.

**Overall verdict:** Malformed under (c). The "no phase shift" conclusion fails for odd memoryless nonlinearities with negative gain, so the reference answer "true" is not uniquely correct.
