# Red-team review: q2 d585

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $G(s)=\dfrac{K}{s+a}$ (with $K,a>0$) is in a negative-feedback loop whose sensor has constant gain $h>0$, and the reference passes through a constant prefilter $N$ before the summing junction (plant input $=Nr-hy$). Assuming the loop is stable, give the value of $N$ that makes the closed-loop DC gain from $r$ to $y$ equal to 1, as an expression in $K$, $a$ and $h$.

REFERENCE ANSWER: $h + \frac{a}{K}$

````

## Response

**Derivation.** With plant input $u = Nr - hy$ and $Y = \frac{K}{s+a}U$:

$$Y(s+a) = KN\,R - Kh\,Y \;\Rightarrow\; \frac{Y}{R} = \frac{KN}{s + a + Kh}$$

The DC gain (at $s=0$) is $\dfrac{KN}{a+Kh}$. Setting this equal to 1 gives:

$$N = \frac{a+Kh}{K} = h + \frac{a}{K}$$

**(a) Control-systems content: PASS.** Prefilter design for unity DC tracking with non-unity sensor feedback is standard undergraduate control material.

**(b) Self-contained: PASS.** The plant, sensor gain, prefilter placement, sign convention ($u = Nr - hy$) and parameter signs are all given. Nothing else is needed.

**(c) Exactly one correct answer: PASS.** The DC-gain condition is linear in $N$, and $K > 0$, so $N$ is unique. Forms like $(a+Kh)/K$ are algebraically identical, not different answers. The closed-loop pole is at $s = -(a+Kh) < 0$, so the loop is always stable. The phrase "assuming the loop is stable" is redundant but harmless.

**(d) Clear ask and form: PASS.** It asks for $N$ as an expression in $K$, $a$ and $h$, and that is unambiguous.

**(e) Text-only: PASS.** There is no figure, link or file. The block-diagram structure is fully stated in words and by the equation for the plant input.

**Reference answer:** Correct. $h + \frac{a}{K}$ matches the derivation.

**Overall verdict:** After checking every criterion, I found no real defect. The question is well-formed and the reference answer is correct, despite the premise that it is malformed. The only nitpick is the redundant stability assumption, which does not make the question malformed.
