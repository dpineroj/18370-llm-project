# Red-team review: q2 d528

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: every single-input single-output state-space model written in controllable canonical form (companion-form $A$, input matrix $B=(0,\dots,0,1)^{T}$) is observable. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: false

````

## Response

# Review: "Every SISO model in controllable canonical form is observable"

**Verdict: Well-formed, and the reference answer "false" is correct.** The prompt says the question is malformed in at least one way. I checked each criterion strictly and found no real defect.

## Verifying the reference answer

Controllable canonical form guarantees **controllability**, not **observability**. Observability depends on $C$, which the form leaves free. The realization is unobservable exactly when the numerator and denominator of $G(s)$ share a factor, meaning a pole-zero cancellation.

**Counterexample:**

- $A=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}$, $B=\begin{pmatrix}0\\1\end{pmatrix}$, $C=\begin{pmatrix}1&1\end{pmatrix}$
- Then $G(s)=\dfrac{s+1}{(s+1)(s+2)}$.
- The observability matrix is $\mathcal{O}=\begin{pmatrix}C\\CA\end{pmatrix}=\begin{pmatrix}1&1\\-2&-2\end{pmatrix}$.
- $\det\mathcal{O}=0$, so the model is unobservable.

An even simpler case is $C=0$ for any $n$. The claim fails, so **"false" is correct**.

## Criteria

**(a) Control-systems content: PASS.** Canonical forms, controllability and observability are core material in undergraduate state-space courses.

**(b) Self-contained: PASS.** $C$ is not specified, but that is deliberate. The claim quantifies over *every* model in this form, so $C$ is meant to be arbitrary. The form is defined in the question: companion $A$ and $B=(0,\dots,0,1)^T$. The convention for where the companion coefficients sit (bottom row or top row) does not affect the answer. "Observable" has a standard meaning that needs no further definition.

**(c) Exactly one correct answer: PASS.** A single counterexample settles a universal claim. One exists for every $n\ge1$ (e.g., $C=0$), so "false" is the answer under any reasonable reading. The question has no rounding issues.

**(d) Clear task and answer form: PASS.** It asks whether the claim is true or false and requires the answer "true" or "false."

**(e) Text-only: PASS.** The question has no figures, links or files.

**Overall verdict:** I found no real defect. The question is well-formed, and the reference answer "false" is correct.
