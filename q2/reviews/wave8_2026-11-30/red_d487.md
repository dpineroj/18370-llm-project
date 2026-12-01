# Red-team review: q2 d487

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $P(s)=\dfrac{2}{(s-3)(s+2)}$ is controlled by $C(s)=\dfrac{2(s-3)}{s+3}$ in unity negative feedback; the controller zero exactly cancels the plant pole at $s=3$, and $PC/(1+PC)$ has all its poles in the open left half-plane. Claim: this feedback loop is internally stable. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: false

````

## Response

# Review: internal-stability question with an unstable pole-zero cancellation

## Verification of the mathematics

**Loop gain:**
$$P(s)C(s) = \frac{2}{(s-3)(s+2)}\cdot\frac{2(s-3)}{s+3} = \frac{4}{(s+2)(s+3)}$$

**Complementary sensitivity:**
$$T = \frac{PC}{1+PC} = \frac{4}{(s+2)(s+3)+4} = \frac{4}{s^2+5s+10}$$
Its poles are at $s = -2.5 \pm j\,1.936$. Both are in the open left half-plane, so the stated premise is true.

**Internal stability:** All four closed-loop transfer functions must be stable. The plant-input-disturbance-to-output map is:
$$\frac{P}{1+PC} = \frac{2}{(s-3)(s+2)}\cdot\frac{(s+2)(s+3)}{s^2+5s+10} = \frac{2(s+3)}{(s-3)(s^2+5s+10)}$$
This has a pole at $s = +3$, so it is unstable.

Equivalently, the characteristic polynomial $N_PN_C + D_PD_C = 4(s-3) + (s-3)(s+2)(s+3) = (s-3)(s^2+5s+10)$ has a root at $s = 3$.

The loop is therefore **not** internally stable. The claim is **false**.

## Criteria

**(a) Control-systems content: PASS.** Internal stability and the danger of unstable pole-zero cancellation are standard topics in an undergraduate feedback course.

**(b) Self-contained: PASS.** The plant, controller, interconnection (unity negative feedback) and the relevant concept are all given. "Internally stable" has a standard textbook definition (all four Gang-of-Four transfer functions stable), so no extra convention is needed. The extra premises (exact cancellation, stable $T$) are consistent with the data, as checked above.

**(c) Exactly one correct answer: PASS.** Under any standard definition of internal stability, the RHP cancellation leaves an unstable mode at $s = 3$. The only correct answer is "false." There is no rounding or ambiguity.

**(d) Clear ask and form: PASS.** It asks whether a specific claim is true or false and requires a one-word answer.

**(e) Text-only: PASS.** No figure, link or file is needed.

## Reference answer
"false" is **correct**.

## Overall verdict
After checking every criterion and the math, I found no real defect: the question is well-formed and the reference answer "false" is correct. At most, the wording hints at the answer by highlighting the cancellation, but that is a matter of difficulty, not a malformation.
