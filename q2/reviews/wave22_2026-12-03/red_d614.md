# Red-team review: q2 d614

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
An actuator with a dead zone (zero output for inputs between $-0.5$ and $0.5$, and output equal to input minus $0.5$ in magnitude outside that band) drives the stable plant $P(s)=\dfrac{1}{s+1}$ in a unity negative-feedback loop with a PI controller. The reference is the constant $r=2$. Claim: if the closed loop settles to a constant equilibrium, the steady-state error at that equilibrium is nonzero, because the controller output must exceed the dead zone. Is the claim true or false?

REFERENCE ANSWER: false

````

## Response

# Review: dead-zone actuator with PI control

**Overall verdict:** No real defect. The question is well-formed and the reference answer "false" is correct.

## Solving the question

Take the error as e = r − y, with r = 2. The PI controller output is u = K_p·e + x_I, where the integrator state x_I satisfies ẋ_I = K_i·e and K_i ≠ 0.

At any constant equilibrium:

1. **Integrator:** ẋ_I = 0 means K_i·e = 0, so e = 0. This is forced by the integrator, whatever the other details.
2. **Output:** e = 0 gives y = 2.
3. **Plant:** P(0) = 1, so the actuator output must be v = 2.
4. **Dead zone:** v = u − 0.5 when u > 0.5, so u = 2.5.
5. **Controller:** with e = 0, u = x_I, so x_I = 2.5. This is consistent.

The integrator state alone supplies the offset needed to get past the dead zone, so no error is needed. The claim's reasoning confuses "controller output must exceed the dead zone" with "error must be nonzero." That would only hold for a pure P controller. The claim is **false**, and the reference answer is correct.

## Criteria

**(a) Control-systems content: PASS.** It covers steady-state error, integral action, and an actuator nonlinearity, which is standard undergraduate material.

**(b) Self-contained: PASS.** The dead zone is fully defined: zero inside ±0.5, and input minus 0.5 in magnitude outside. The plant, reference, unity negative feedback and controller type are all given. The PI gains are not numbered, but the answer does not depend on them. Any PI with nonzero K_i forces e = 0 at an equilibrium. The phrase "if the closed loop settles to a constant equilibrium" removes the need for stability conditions on the gains.

**(c) Unique correct answer: PASS.** Every constant equilibrium has e = 0, so the answer is unambiguously "false." The "because…" clause does not create ambiguity: the stated conclusion (nonzero error) is itself false.

**(d) Clear ask and form: PASS.** It asks "true or false," which is explicit.

**(e) Text-only: PASS.** There are no figures, links or files, and everything is defined in prose and formulas.

**Reference answer:** Correct ("false").

**Optional polish, not a defect:** the question could say "PI controller with nonzero integral gain" to rule out the degenerate K_i = 0 reading. Calling it a "PI controller" already implies this.
