# Red-team review: q2 d604

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant is $P(s)=1/s$ with output $y$. An inner loop applies $u=k_{1}(v-y)$ with $k_{1}>0$, and an outer PI loop sets $v=k_{2}(r-y)+k_{3}\int_{0}^{t}(r-y)\,d\tau$ with $k_{2},k_{3}>0$; the gains make the closed loop stable. Claim: because the plant contains an integrator, the steady-state error $r-y$ to a unit step reference is zero. Is the claim true or false?

REFERENCE ANSWER: true

````

## Response

# Review: PI cascade question with integrating plant

## Analysis

The inner loop closes around $P(s)=1/s$:

$$\frac{Y}{V}=\frac{k_1}{s+k_1}$$

This is type 0, with DC gain 1. Proportional feedback of $y$ removes the plant's free integrator from the loop seen by the outer controller.

Adding the outer PI controller $C(s)=k_2+k_3/s$:

$$\frac{Y}{R}=\frac{k_1(k_2 s+k_3)}{s^2+k_1(1+k_2)s+k_1k_3}$$

- The DC gain is $k_1k_3/(k_1k_3)=1$, so $e_{ss}=0$ for a unit step.
- The characteristic polynomial is second order with all coefficients positive. It is stable for every $k_1,k_2,k_3>0$.

**The cause is the outer integrator, not the plant's.** Set $k_3=0$ (outer P only), keeping the same plant integrator. Then

$$\frac{Y}{R}=\frac{k_1k_2}{s+k_1(1+k_2)}, \qquad e_{ss}=\frac{1}{1+k_2}\neq 0.$$

The question appears designed as a trap: a correct conclusion attached to a false justification.

## Criteria

**(a) Course content: PASS.** Cascade control, PI action, system type and steady-state error are standard undergraduate topics.

**(b) Self-contained: PASS.** The plant, both control laws, gain signs, the stability assumption, the reference and the error definition are all given. The phrase "the gains make the closed loop stable" is redundant, since stability holds for all positive gains, but it is harmless.

**(c) Exactly one correct answer: FAIL.** The claim combines a conclusion ("$e_{ss}=0$", which is true) with a causal reason ("because the plant contains an integrator", which is false). The question does not say whether to judge the conclusion alone or the whole statement including its reason.
- Judged on the conclusion alone, the answer is **true**.
- Judged as a whole, the answer is **false**, because the plant integrator does not produce zero error here (the $k_3=0$ case shows this).

Both readings are defensible, so the answer is not unique.

**(d) Clear ask and form: FAIL (linked to c).** True/false is clearly the requested form. However, what exactly is being evaluated (the conclusion, or the conclusion plus its justification) is not specified.

**(e) Text-only: PASS.** No figure, link or file is needed.

## Reference answer

"True" is correct only if the "because" clause is ignored. The design of the question (a cascade where the inner loop removes the plant integrator) suggests the intended lesson is that the reasoning is wrong. That supports "false". The key is therefore at best ambiguous and arguably wrong.

## Overall verdict

**Malformed:** the claim pairs a true conclusion with a false causal reason, so true/false is ambiguous (criterion c, and d by extension). The question could be fixed by asking only whether $e_{ss}=0$ (answer: true), or by asking whether the plant integrator is what guarantees $e_{ss}=0$ (answer: false).
