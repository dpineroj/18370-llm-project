# Red-team review: q2 d602

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A stable unity negative-feedback loop has peak sensitivity $M_{s}=\max_{\omega}|1/(1+L(i\omega))|=2$. Using only this value, give the guaranteed lower bounds on the gain margin (as a ratio, not in dB) and on the phase margin (in degrees) as an ordered pair (gain margin bound, phase margin bound). Give exact values.

REFERENCE ANSWER: $(2, \frac{360 \operatorname{asin}{\left(\frac{1}{4} \right)}}{\pi})$

````

## Response

# Review: peak-sensitivity bounds on gain and phase margin

## Criteria

**(a) Control-systems content: PASS.** Bounding gain and phase margins from the peak sensitivity $M_s$ is standard undergraduate material, as in Åström & Murray's treatment of robustness.

**(b) Self-contained: PASS.** The question defines $M_s$ explicitly, along with unity negative feedback and closed-loop stability. It states the units: gain margin as a ratio and phase margin in degrees. No other data is needed, because the bounds depend only on $M_s$.

**(c) Unique correct answer: PASS.** Strictly, any smaller number is also a lower bound. However, "the guaranteed lower bounds … using only this value" clearly means the best (tight) bounds, and those are unique. The derivation:

- **Geometry.** $|1+L| \ge 1/M_s = 0.5$ means the Nyquist curve stays outside the disk centred at $-1$ with radius $0.5$.
- **Gain margin.** Any negative-real-axis crossing $-a$ relevant to upward gain margin has $a<1$, so it must satisfy $a \le 1 - 1/M_s = 0.5$. Hence $GM \ge \frac{M_s}{M_s-1} = 2$.
  - Crossings with $a \ge 1.5$ (conditional stability) only affect downward gain margin. That is not the conventional meaning, so they do not create ambiguity.
- **Phase margin.** At gain crossover, $|L|=1$. The distance from $-1$ to that point is the chord $2\sin(PM/2)$, which must be at least $0.5$. Hence $PM \ge 2\arcsin\!\left(\frac{1}{2M_s}\right) = 2\arcsin(1/4)$.
  - If there is no gain crossover, PM is infinite and the bound still holds.
- **Tightness.** Both bounds are attainable, so they are the best guaranteed values.

**(d) Clear task and form: PASS.** The question specifies an ordered pair (gain margin bound, phase margin bound), with gain margin as a ratio, phase margin in degrees, and exact values.

**(e) Text-only: PASS.** It needs no figure, link or file.

## Reference answer

**Correct.** $\left(2,\ \frac{360\,\arcsin(1/4)}{\pi}\right)$ is the ratio $2$ and $2\arcsin(1/4)$ radians converted to degrees, which is about $28.96^\circ$.

## Overall verdict

No real defect found: the question is well-posed and the reference answer is correct.
