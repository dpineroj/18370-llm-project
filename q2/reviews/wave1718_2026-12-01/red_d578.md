# Red-team review: q2 d578

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $P(s)=\dfrac{3}{(s+4)(s+1)}$ has no zeros. What is the smallest number of integrators (poles at $s=0$) that a controller $C(s)$ must contain so that the unity-feedback loop, if stable, tracks a unit step with zero steady-state error? Answer with exactly one of: 0, 1, 2, 3.

REFERENCE ANSWER: 1

````

## Response

# Review: integrators needed for zero step error

**Overall verdict: I found no real defect. The question is well-formed and the reference answer of 1 is correct.** The only weak point is that the feedback sign is implied rather than stated, which is too minor to count as a failure.

## Criterion checks

**(a) Control-systems content: PASS.** The question covers system type and steady-state error under unity feedback. This is core material in an undergraduate controls course.

**(b) Self-contained: PASS.** The plant is fully given. "Unity-feedback loop" means negative unity feedback by standard convention. The reference input (unit step) and the requirement (zero steady-state error) are both stated. "If stable" correctly removes the need to specify gains.

- The question does not say "negative feedback" explicitly. That would be marginally tidier, but the convention is universal in such courses and does not create real ambiguity.

**(c) Exactly one correct answer: PASS.**

- $P(0) = 3/4$ is finite, so the plant is type 0.
- With no integrator in $C$, the error is $e_{ss} = 1/(1 + C(0)\,P(0))$. A rational $C$ without a pole at 0 has finite $C(0)$, so this error is nonzero.
- One integrator gives infinite loop DC gain. Then $e_{ss} = 0$, provided the loop is stable, which the question assumes.
- So the minimum is uniquely 1.

**(d) Clear ask and form: PASS.** It asks for the minimum number of integrators. The answer must be one of a fixed set of options (0, 1, 2, 3).

**(e) Text-only: PASS.** It needs no figure, link or file.

## Reference answer

**Correct (1).** The plant is type 0, so exactly one integrator in $C(s)$ is needed and sufficient for zero step error in a stable unity-feedback loop.

The "has no zeros" remark is true, since the plant has no finite zeros. It is irrelevant but harmless: it cannot cancel an integrator or change the answer.
