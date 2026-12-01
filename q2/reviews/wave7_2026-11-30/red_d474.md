# Red-team review: q2 d474

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $P(s)=\dfrac{2}{(s+1)(s+3)}$ is controlled by a proportional gain $K$ in unity negative feedback. Find the gain $K>0$ for which the steady-state error $r-y$ to a unit step reference is exactly 0.04. Give $K$ exactly.

REFERENCE ANSWER: $36$

````

## Response

# Review: the question passes all five criteria and the reference answer (36) is correct

The brief says the question is malformed in at least one way, but I checked each criterion strictly and found no real defect.

## Derivation

- The loop transfer function is $L(s) = K\,P(s) = \dfrac{2K}{(s+1)(s+3)}$.
- The closed-loop characteristic polynomial is $(s+1)(s+3) + 2K = s^2 + 4s + 3 + 2K$.
- By Routh–Hurwitz for a second-order polynomial, the loop is stable for all $K > -1.5$. So every $K > 0$ is stable, and the final value theorem is valid.
- The position error constant is $K_p = L(0) = \dfrac{2K}{3}$.
- The step error is $e_{ss} = \dfrac{1}{1 + K_p} = \dfrac{1}{1 + 2K/3}$.
- Setting $e_{ss} = 0.04$ gives $1 + 2K/3 = 25$, so $K = 36$.
- Check: $K_p = 24$, so $e_{ss} = 1/25 = 0.04$ ✓.

## Criteria

**(a) Control-systems content: PASS.** Steady-state error, the position error constant, unity feedback and proportional control are core undergraduate material.

**(b) Self-contained: PASS.** The question gives:
- the plant transfer function;
- the controller structure (proportional gain $K$);
- the feedback convention (unity negative feedback);
- the reference (unit step);
- the error definition ($r - y$);
- the sign constraint ($K > 0$).

No external convention is needed.

**(c) Exactly one correct answer: PASS.** $e_{ss}(K)$ is strictly monotonic for $K > 0$, so the equation has exactly one solution, $K = 36$. That gain gives a stable closed loop, so the steady-state error actually exists. No rounding issue arises because the answer is an exact integer. The question doesn't mention stability, but this isn't a defect: the stability check passes, so no spurious or invalid solution appears.

**(d) Clear ask and form: PASS.** It asks for the scalar $K$, given exactly. The phrase "exactly 0.04" pins the target unambiguously.

**(e) Text-only: PASS.** It uses no figure, image, link or file.

**Reference answer: CORRECT.** $K = 36$.

## Overall verdict

The question is well-formed and the reference answer of 36 is correct, so I couldn't find the defect the brief says exists.
