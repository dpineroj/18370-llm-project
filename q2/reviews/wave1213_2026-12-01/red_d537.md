# Red-team review: q2 d537

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Classify, in the Lyapunov sense, the equilibrium $\theta=\pi$ (pendulum pointing up) with $\dot\theta=0$ of the pendulum $\ddot\theta+4\sin\theta=0$. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

REFERENCE ANSWER: unstable

````

## Response

# Review: pendulum equilibrium at θ = π

**Check of the reference answer.** Let φ = θ − π. Since sin(π + φ) = −sin φ, the equation becomes φ̈ − 4 sin φ = 0. Linearizing gives φ̈ − 4φ = 0, with eigenvalues λ = ±2. The equilibrium is hyperbolic, a saddle with a positive real eigenvalue. By Lyapunov's indirect method (Hartman–Grobman), the nonlinear equilibrium is unstable.

You can also see this directly. The energy E = ½θ̇² − 4cos θ is conserved. The level set through (π, 0) is the separatrix, and it contains trajectories that leave any small neighborhood of (π, 0). The reference answer **"unstable" is correct**.

## Criteria

**(a) Control-systems content: PASS.** Lyapunov stability classification of a nonlinear system's equilibrium, including linearization, is standard in undergraduate control courses.

**(b) Self-contained: PASS.**
- The dynamics are fully specified as θ̈ + 4 sin θ = 0, with no unspecified parameters.
- The equilibrium (θ = π, θ̇ = 0) is stated explicitly.
- The stability notion (Lyapunov sense) is stated.
- The "pointing up" description matches the equation, since θ = 0 is the stable hanging position for this sign convention.
- Whether the state space is ℝ² or the cylinder S¹ × ℝ does not change the conclusion.

**(c) Exactly one correct answer: PASS.** The linearization is hyperbolic with an eigenvalue of +2, so the result is unambiguous. This is not a borderline case such as a center, where linearization would be inconclusive. Only "unstable" is correct, and no rounding is involved.

**(d) Clear ask and form: PASS.** It asks for a classification and restricts the answer to one of three mutually exclusive, exhaustive labels.

**(e) Text-only: PASS.** No figure, link or file is needed or referenced.

## Overall verdict

After strict checking, I found no real defect. The question is well-formed and the reference answer "unstable" is correct.
