# Red-team review: q2 d421

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
An autonomous two-state system obeys $\dot x_{1}=-3x_{1}-3x_{2}$ and $\dot x_{2}=-3x_{1}-4x_{2}$, and it is measured through the single output $y=x_{1}+c\,x_{2}$, where $c$ is a real constant. Find the positive value of $c$ for which the system is not observable from $y$. Give $c$ exactly.

REFERENCE ANSWER: $\frac{1}{6} + \frac{\sqrt{37}}{6}$

````

## Response

# Review: observability question (two-state autonomous system)

**Verdict:** I found no real defect. The question is well-formed and the reference answer $\frac{1}{6}+\frac{\sqrt{37}}{6}$ is correct.

## Verification

$$A=\begin{bmatrix}-3&-3\\-3&-4\end{bmatrix},\qquad C=\begin{bmatrix}1 & c\end{bmatrix}$$

$$CA=\begin{bmatrix}-3-3c & \; -3-4c\end{bmatrix}$$

$$\det\begin{bmatrix}C\\CA\end{bmatrix} = (-3-4c) - c(-3-3c) = 3c^2 - c - 3$$

The system is unobservable when $3c^2 - c - 3 = 0$, which gives $c = \dfrac{1\pm\sqrt{37}}{6}$. The product of the roots is $-1$, so exactly one root is positive: $c = \dfrac{1+\sqrt{37}}{6} \approx 1.180$.

**Cross-check (PBH test):** The eigenvalues of $A$ are $\lambda = \frac{-7\pm\sqrt{37}}{2}$. An eigenvector is $v = [\,3,\ -3-\lambda\,]^T$. Setting $Cv = 0$ gives $c = 3/(3+\lambda)$. For $\lambda = \frac{-7-\sqrt{37}}{2}$, this is $c = \frac{6}{-1-\sqrt{37}}$, which is negative. For $\lambda = \frac{-7+\sqrt{37}}{2}$, it is $c = \frac{6}{\sqrt{37}-1} = \frac{1+\sqrt{37}}{6}$. This matches.

## Criteria

**(a) Control-systems content: PASS.** Observability of an LTI state-space model via the observability matrix or PBH test is standard undergraduate control material.

**(b) Self-contained: PASS.** Both state equations, the output equation, and the fact that $c$ is real are all given. Nothing external is needed.

**(c) Exactly one correct answer: PASS.** The condition is a quadratic in $c$ with two real roots of opposite sign. The word "positive" selects exactly one of them, and "exactly" rules out any rounding ambiguity.

**(d) Clear task and form: PASS.** It asks for the positive $c$ that makes the system unobservable from $y$, given in exact form.

**(e) Text-only: PASS.** It needs no figure, image, link or file.

**Reference answer: CORRECT.** $\frac{1}{6}+\frac{\sqrt{37}}{6} = \frac{1+\sqrt{37}}{6}$.

**Overall verdict:** No real defect found. The question passes all five criteria and its reference answer is correct, despite the premise that it is malformed.
