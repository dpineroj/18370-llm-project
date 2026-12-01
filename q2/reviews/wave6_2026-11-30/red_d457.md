# Red-team review: q2 d457

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A mass of 0.2 kg rests on a frictionless surface and is attached to a wall by a linear spring. Choose the spring stiffness $k$ (in N/m) so that the free, undamped oscillation has frequency 0.5 hertz (cycles per second). Give $k$ exactly, in terms of $\pi$ if needed.

REFERENCE ANSWER: $\frac{\pi^{2}}{5}$

````

## Response

# Review: spring-mass stiffness question

**Reference answer check:** The reference answer is correct.
- The undamped natural frequency is ω_n = √(k/m).
- The target frequency is f = 0.5 Hz, so ω_n = 2π(0.5) = π rad/s.
- So k = m·ω_n² = 0.2·π² = **π²/5 N/m** (about 1.974 N/m).

## Criteria

**(a) Control-systems content: PASS (weakest criterion).** This is a mechanical-system modelling question about the natural frequency of a mass-spring system. That is standard early material in undergraduate control courses, for example the modelling chapters of Nise or Ogata, and the basis of second-order system analysis. It involves no feedback, transfer function or controller design, so it reads more like dynamics or vibrations. Still, it falls within the usual scope of such a course, so it is not a real defect.

**(b) Self-contained: PASS.** All needed information is given:
- the mass (0.2 kg)
- a frictionless surface, so there is no damping and gravity plays no role
- a linear spring
- the target frequency (0.5 Hz)

No other conventions are needed.

**(c) Exactly one correct answer: PASS.** The relation k = m(2πf)² gives a single positive value, π²/5. The usual trap is mixing up hertz and rad/s. The question avoids this by saying explicitly "hertz (cycles per second)".

**(d) Clear ask and form: PASS.** It asks for k in N/m, as an exact expression, with π allowed.

**(e) Text-only: PASS.** It uses no figures, links or files.

**Overall verdict:** After checking every criterion, I found no real defect. The question is well-formed and the reference answer π²/5 N/m is correct. The only soft point is that it is closer to basic dynamics than to feedback control, but it is still within course scope.
