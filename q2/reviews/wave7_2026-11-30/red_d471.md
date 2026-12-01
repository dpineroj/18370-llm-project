# Red-team review: q2 d471

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: discretizing any stable continuous-time rational transfer function (all poles with negative real part) with the forward-Euler substitution $s=\dfrac{z-1}{T}$ gives a stable discrete-time transfer function (all poles strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: false

````

## Response

# Review: Forward-Euler Stability Question

## Criterion (a): Control-systems content — PASS
Discretization methods and how they map stability regions are standard topics in an undergraduate digital control course. Forward Euler, Tustin and backward Euler are usually taught side by side.

## Criterion (b): Self-contained — PASS
Everything needed is stated:
- the substitution $s = (z-1)/T$,
- the continuous-time stability convention (all poles have $\operatorname{Re} < 0$),
- the discrete-time stability convention (all poles strictly inside the unit circle),
- the quantifiers ("any" transfer function, "every" $T > 0$).

No outside convention is needed.

## Criterion (c): Exactly one correct answer — PASS
Inverting the substitution gives $z = 1 + sT$. So a continuous pole at $s$ becomes a discrete pole at $1 + sT$.

**Counterexample:** take $G(s) = 1/(s+1)$, which has a pole at $s = -1$. With $T = 3$, the discrete pole is $z = 1 - 3 = -2$. Since $|z| = 2 > 1$, the discretized system is unstable.

**General case:** a real pole at $-a$ (with $a > 0$) stays stable only if $T < 2/a$.

**Complex poles:** take $s = -1 \pm 10j$. Then $|z|^2 = 1 - 2T + 101T^2$, which is below 1 only for $T < 2/101$.

Forward Euler maps the left half-plane onto the half-plane $\operatorname{Re}(z) < 1$. That region is not contained in the unit disk. The claim is a universal statement, and one counterexample disproves it, so "false" is the only correct answer. No rounding is involved.

## Criterion (d): Clear ask and form — PASS
The question asks for a single word, "true" or "false", and the claim being judged is stated precisely.

## Criterion (e): Text-only — PASS
There are no figures, links or files.

## Reference answer — CORRECT
"False" is right, as the counterexample under (c) shows.

## Possible nitpicks considered and rejected
- **Improper or constant transfer functions:** The phrase "Any stable rational transfer function" could include these. This does not create ambiguity, because a single counterexample still disproves the universal claim.
- **Pole-zero cancellation after substitution:** This cannot rescue the claim, since the first-order counterexample has no zeros.
- **True/false format is easy to guess:** This is a weakness in how well the question assesses understanding, not a violation of any of the five criteria.

## Overall verdict
After checking each criterion strictly, I found no real defect. The question is well-formed and the reference answer "false" is correct, despite the premise that it is malformed.
