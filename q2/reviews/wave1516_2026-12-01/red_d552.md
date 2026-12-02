# Red-team review: q2 d552

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: in a PID loop around a strictly proper plant, applying the derivative term to the measured output $y$ instead of to the error $e=r-y$ (with the same gains) removes the impulse-like spike (derivative kick) in the control signal at the moment of the step. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: true

````

## Response

# Review: derivative-on-measurement / derivative-kick question

**Bottom line:** I found no real defect. The question is well-formed and the reference answer "true" is correct. The only flaw is a cosmetic wording nit, noted under (b).

## Why the reference answer is correct

- **Derivative on the error.** A reference step makes the error jump at t = 0. So the derivative term Kd·de/dt contains Kd·Δr·δ(t), an impulse in u. With a filtered derivative this becomes a large, narrow finite spike. This is the classic "derivative kick."
- **Derivative on the output.** The derivative term becomes −Kd·dy/dt. The plant is strictly proper and u has no impulse, so y(t) is continuous at t = 0. dy/dt is therefore bounded: at worst it jumps by a finite amount when the plant's relative degree is 1. So no impulse appears in u.
- **What remains.** The proportional term still produces a finite step change, Kp·Δr. That is not an impulse-like spike, and the claim only concerns the impulse-like spike.

So the claim is **true**, and the reference answer **true** is **correct**.

## Criteria

**(a) Control-systems content — PASS.**
PID implementation choices and derivative kick are standard undergraduate control topics.

**(b) Self-contained — PASS.**
- Everything the answer depends on is stated: PID structure, a strictly proper plant, the same gains, derivative on y versus on e = r − y.
- No numerical parameters are needed because the claim is structural.
- Wording nit: "the step" never explicitly says "a step in the reference r." However, the term "derivative kick" and the definition e = r − y make a setpoint step the only sensible reading.
- Edge case: ill-posed loops (1 + Kd·lim s·P(s) = 0 for relative-degree-1 plants) are not excluded. This is a pathological case that a reasonable reader would not consider, so it does not create a second valid answer.

**(c) Exactly one correct answer — PASS.**
The impulse is present only when the derivative acts on e, so the answer is unambiguously "true." The finite proportional jump does not make the claim false, because the claim specifically says "impulse-like spike."

**(d) Clear ask and form — PASS.**
It asks for "true" or "false," explicitly.

**(e) Text-only — PASS.**
No figures, links or files are referenced or needed.

**Overall verdict:** Well-formed, with no real defect (at most a wording nit that "the step" could say "reference step"). The reference answer "true" is correct.
