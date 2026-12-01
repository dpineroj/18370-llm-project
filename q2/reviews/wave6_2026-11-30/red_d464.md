# Red-team review: q2 d464

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A plant $P(s)=\dfrac{3}{s^{2}+2s+4}$ is controlled in unity negative feedback by a controller $C(s)$, and the gains are such that the closed loop is stable. Claim: with $C(s)=k_{p}+k_{i}/s$ and $k_{i}\neq 0$, a constant disturbance added at the plant input causes zero steady-state change in the output. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: true

````

## Response

# Review: PI controller, constant input-disturbance rejection

## Working

The disturbance enters at the plant input, so the transfer function from disturbance $D$ to output $Y$ is:

$$\frac{Y}{D}=\frac{P}{1+PC}.$$

With $C(s)=\dfrac{k_p s+k_i}{s}$:

$$\frac{Y}{D}=\frac{3s}{s(s^2+2s+4)+3(k_p s+k_i)}=\frac{3s}{s^3+2s^2+(4+3k_p)s+3k_i}.$$

For a constant (step) disturbance of size $d_0$, the closed loop is stable by assumption, so the final value theorem applies:

$$y_{ss}=\lim_{s\to0} s\cdot\frac{3s}{s^3+2s^2+(4+3k_p)s+3k_i}\cdot\frac{d_0}{s}=\frac{0}{3k_i}\,d_0=0,$$

since $k_i\neq0$. The integrator places a zero at $s=0$ in $Y/D$, so a constant input disturbance is fully rejected.

**Is the stability assumption achievable?** Routh–Hurwitz on $s^3+2s^2+(4+3k_p)s+3k_i$ requires:
- $k_i>0$
- $4+3k_p>0$
- $2(4+3k_p)>3k_i$

These conditions can all be met, for example with $k_p=0$ and $k_i=1$. So the premise is consistent, not vacuous. It also rules out $k_i<0$, which is consistent with "$k_i\neq0$".

## Criteria

| Criterion | Verdict | Reasoning |
|---|---|---|
| (a) Control-systems content | **PASS** | PI control, disturbance rejection and the final value theorem are core undergraduate material. |
| (b) Self-contained | **PASS** | The plant, controller form, feedback convention (unity negative), disturbance location (plant input), disturbance type (constant) and stability are all given. No hidden parameters affect the answer. |
| (c) Exactly one correct answer | **PASS** | For every admissible stabilizing gain pair, $y_{ss}=0$. The answer does not depend on which stabilizing $k_p,k_i$ are chosen. |
| (d) Clear ask and form | **PASS** | "Answer true or false" is unambiguous, and "zero steady-state change in the output" is well defined. |
| (e) Text-only | **PASS** | There is no figure, link or file, and everything is stated inline. |

**Reference answer:** "true" is **correct**.

## Overall verdict

After checking each criterion strictly, I found no real defect: the question is well-formed and the reference answer "true" is correct. The prompt says the question is malformed, but I could not substantiate any flaw, so I am not inventing one. At most, the question is easy, since it is a standard internal-model-principle result, but difficulty is not one of the listed criteria.
