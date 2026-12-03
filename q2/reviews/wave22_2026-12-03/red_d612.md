# Red-team review: q2 d612

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
For the unity negative-feedback loop with $L(s)=\dfrac{4}{s(s+2)}$ and a unit step reference, give the integral of the squared error $\int_{0}^{\infty}e(t)^{2}\,dt$, where $e=r-y$. Give the exact value.

REFERENCE ANSWER: $\frac{1}{2}$

````

## Response

**No real defect found.** The question is well-posed and the reference answer of 1/2 is correct.

**Derivation**

- The error transfer function is E(s) = R(s)/(1+L(s)), with R(s) = 1/s.
- This gives E(s) = (1/s) · s(s+2)/(s² + 2s + 4) = (s+2)/(s² + 2s + 4).
- The closed-loop poles are s = −1 ± j√3. These are stable, so e(t) decays and the integral is finite. The steady-state error is 0 because the loop is type 1.
- For H(s) = (b₁s + b₀)/(s² + a₁s + a₀), the standard second-order result is ∫₀^∞ h² dt = (b₁²a₀ + b₀²)/(2a₀a₁).
- With b₁ = 1, b₀ = 2, a₁ = 2, a₀ = 4, this gives (4 + 4)/(2·4·2) = 8/16 = **1/2**.
- The formula itself checks out. For 1/(s² + 2ζωs + ω²) it reduces to the known 1/(4ζω³).
- In the time domain, e(t) = e^{−t}(cos√3t + (1/√3)sin√3t), with e(0) = 1, which is consistent.

**Criteria**

- **(a) Course content: PASS.** The integral of squared error (ISE) for a unity-feedback loop with a step input is standard undergraduate control material.
- **(b) Self-contained: PASS.** The question gives L(s), states unity negative feedback, specifies a unit step, and defines e = r − y explicitly. No parameter or convention is missing.
- **(c) Exactly one correct answer: PASS.** The closed loop is stable, so the ISE is finite and unique. It equals 1/2.
- **(d) Clear ask and form: PASS.** It asks for ∫₀^∞ e² dt as an exact value.
- **(e) Text-only: PASS.** No figure, link or file is needed.

**Reference answer:** 1/2 is correct.

**Overall verdict:** Valid question with a correct reference answer; despite the premise, no malformation is present.
