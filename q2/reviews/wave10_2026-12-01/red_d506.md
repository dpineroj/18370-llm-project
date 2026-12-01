# Red-team review: q2 d506

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Consider a controllable single-input single-output system $\dot x=Ax+Bu$, $y=Cx$. Claim: the state feedback $u=-Kx+r$ can move the closed-loop poles but leaves the zeros of the transfer function from $r$ to $y$ unchanged. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: true

````

## Response

# Review: state feedback and transfer-function zeros

**Overall verdict:** I found no real defect. The question passes all five criteria, and the reference answer "true" is correct. One minor, optional clarification is noted under (c).

## (a) Control-systems content: PASS
The question is about state-feedback pole placement and how it affects transmission zeros. Both are core topics in an undergraduate state-space control course.

## (b) Self-contained: PASS
- The system is fully specified: SISO, controllable, $\dot x = Ax+Bu$, $y=Cx$.
- The direct feedthrough is implicitly $D=0$, which is unambiguous from $y=Cx$.
- The control law $u=-Kx+r$ is given explicitly.
- The transfer function in question (from $r$ to $y$) is named.
- No specific numbers are needed, because the claim is structural.

## (c) Exactly one correct answer: PASS (with a minor caveat)
**Pole movement.** Because $(A,B)$ is controllable, the eigenvalues of $A-BK$ can be placed arbitrarily. So the first half of the claim holds.

**Zero invariance.** The closed-loop transfer function is $C(sI-A+BK)^{-1}B$. Its zeros are the values of $s$ where the system (Rosenbrock) matrix loses rank:

$$
\begin{bmatrix} sI-A+BK & -B \\ C & 0\end{bmatrix}
=
\begin{bmatrix} sI-A & -B \\ C & 0\end{bmatrix}
\begin{bmatrix} I & 0 \\ -K & 1\end{bmatrix}
$$

The right-hand factor has determinant 1. So the closed-loop matrix has the same determinant as the open-loop one, and the zero polynomial is unchanged. Equivalently, for SISO systems the numerator satisfies $C\,\mathrm{adj}(sI-A+BK)B = C\,\mathrm{adj}(sI-A)B$. The claim is therefore true.

**Caveat.** If $K$ places a closed-loop pole exactly on a zero, the two cancel. That mode becomes unobservable, and the *reduced* transfer function no longer shows the zero. This is the standard textbook caveat. It does not make the claim false: the numerator polynomial and the invariant zeros are unchanged, and feedback never creates or moves a zero. The expected course answer is unambiguous. A pedantic setter could add "counting zeros before any pole-zero cancellation," but this is optional polish rather than a defect.

## (d) Clear ask and answer form: PASS
The question asks whether the claim is true or false and specifies the answer format: "Answer true or false."

## (e) Text-only: PASS
There are no figures, images, links or files, and none are needed.

## Reference answer: CORRECT
"True" is correct, as shown by the determinant argument under (c).
