# Red-team review: q2 d455

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A point mass $m=0.2$ kg on a massless rod of length $\ell=0.3$ m pivots about a fixed point and is balanced upright by a motor torque $\tau=-k_{p}\theta-k_{d}\dot\theta$ with $k_{d}=3$ N m s/rad, where $\theta$ is the angle from upright. Use small angles and $g=9.8\,\mathrm{m/s^{2}}$. The linearized closed loop is asymptotically stable exactly when $k_{p}$ exceeds a threshold. Find that threshold in N m/rad as an exact number.

REFERENCE ANSWER: $\frac{147}{250}$

````

## Response

# Review: inverted-pendulum PD threshold question

## Verifying the reference answer

Take θ = 0 as upright, with positive τ acting in the direction of increasing θ. Taking moments about the pivot gives

$$m\ell^2\ddot\theta = mg\ell\sin\theta + \tau \;\approx\; mg\ell\,\theta - k_p\theta - k_d\dot\theta.$$

So the linearized closed loop is

$$m\ell^2\ddot\theta + k_d\dot\theta + (k_p - mg\ell)\,\theta = 0.$$

The characteristic polynomial is $m\ell^2 s^2 + k_d s + (k_p - mg\ell)$. A second-order polynomial is Hurwitz exactly when all its coefficients are positive.

- $m\ell^2 = 0.018 > 0$.
- $k_d = 3 > 0$.
- So the system is stable exactly when $k_p > mg\ell = 0.2 \cdot 9.8 \cdot 0.3 = 0.588 = \tfrac{147}{250}$ N·m/rad.

At $k_p = 0.588$ there is a pole at $s = 0$. That case is only marginally stable, not asymptotically stable, so the strict wording "exceeds" is correct.

**The reference answer $\tfrac{147}{250}$ is correct.**

## Criteria

**(a) Control-systems content: PASS.** The question covers linearization of an inverted pendulum, PD stabilization and a Routh–Hurwitz stability condition. This is standard undergraduate controls material.

**(b) Self-contained: PASS.** All needed quantities are given: m, ℓ, g, k_d, the control law and the angle reference (from upright). Two conventions are left implicit but are standard and recoverable:
- τ is positive in the +θ direction, which the negative-feedback form of the control law implies.
- The pivot is frictionless, which is the conventional reading of an ideal pivot.

Neither changes the answer under any reasonable reading. A stricter version could state both, but this is polish, not a defect.

**(c) Unique correct answer: PASS.** The stability boundary $k_p = mg\ell$ is unique. It does not depend on $k_d$ as long as $k_d > 0$, which it is. The exact value is $147/250$, equivalently $0.588$.

**(d) Clear ask and form: PASS.** The question asks for the threshold, in N·m/rad, as an exact number. Both $147/250$ and $0.588$ are exact, so the requested form is unambiguous.

**(e) Text-only: PASS.** The question uses no figure, link or file.

## Overall verdict

I found no real defect. The question is well-posed and the reference answer $147/250$ N·m/rad is correct. This contradicts the premise that the question is malformed. At most, it could explicitly state the torque sign convention and the frictionless pivot.
