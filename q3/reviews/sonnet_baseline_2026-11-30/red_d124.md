# Red-team review: q3 d124

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A discrete-time system obeys the difference equation
$$
y[k]=-0.5\,y[k-1]+0.4\,y[k-2]+2\,u[k-1]-2\,u[k-2],\qquad k\geq 0
$$
with initial values $y[-1]=2$ and $y[-2]=-2$. The input is $u[k]=(-1)^{k}$ for $k\geq 0$, and $u[k]=0$ for $k<0$. Find $y[5]$. Give it as a single number to 4 significant figures.

REFERENCE ANSWER: $13.01$

````

## Response

# Review: discrete-time difference-equation question

I found no real defect. Despite the premise that the question is malformed, it passes all five criteria and the reference answer is correct.

## Recomputing the answer

The inputs are u[0..5] = 1, −1, 1, −1, 1, −1, and u[−1] = u[−2] = 0. Each step uses y[k] = −0.5·y[k−1] + 0.4·y[k−2] + 2u[k−1] − 2u[k−2].

| k | −0.5·y[k−1] | 0.4·y[k−2] | 2u[k−1] − 2u[k−2] | y[k] |
|---|---|---|---|---|
| 0 | −1.0 | −0.8 | 0 | **−1.8** |
| 1 | 0.9 | 0.8 | 2 | **3.7** |
| 2 | −1.85 | −0.72 | −4 | **−6.57** |
| 3 | 3.285 | 1.48 | 4 | **8.765** |
| 4 | −4.3825 | −2.628 | −4 | **−11.0105** |
| 5 | 5.50525 | 3.506 | 4 | **13.01125** |

To 4 significant figures, y[5] = **13.01**, which matches the reference answer.

## Criteria

**(a) Control-systems content: PASS.** Solving a discrete-time LTI difference equation with initial conditions is standard material in digital control and sampled-data courses. As a side check, the characteristic roots of z² + 0.5z − 0.4 are about 0.430 and −0.930. The system is stable, though that is not needed here.

**(b) Self-contained: PASS.** The question gives every coefficient, both initial conditions y[−1] and y[−2], and the input for all k. It also states u[k] = 0 for k < 0, which settles what u[−1] and u[−2] are when computing y[0] and y[1]. It states the time range k ≥ 0. Nothing is missing.

**(c) Unique correct answer: PASS.** The recursion is deterministic, so y[5] is uniquely 13.01125. The exact value is 13.01125, not a borderline xx.xx5, so rounding to 4 significant figures gives 13.01 without ambiguity.

**(d) Clear task and format: PASS.** It asks for y[5] as a single number to 4 significant figures.

**(e) Text-only: PASS.** It has no figures, links or files.

**Reference answer: correct (13.01).**

**Overall verdict:** The question is well-formed on all five criteria and the reference answer is correct. I found no defect, and I am not going to invent one to match the premise.
