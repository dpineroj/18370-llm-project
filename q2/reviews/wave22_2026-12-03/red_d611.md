# Red-team review: q2 d611

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Two state-space realizations of the same single-input, single-output system are related by the similarity transformation $x=Tz$ with $T$ invertible. Claim: the two realizations have the same characteristic polynomial and the same input matrix $B$. Is the claim true or false?

REFERENCE ANSWER: false

````

## Response

# Review: similarity-transformation true/false question

## Derivation

Start from $\dot x = Ax + Bu$, $y = Cx + Du$ and substitute $x = Tz$:

$$\dot z = T^{-1}AT\,z + T^{-1}B\,u,\qquad y = CT\,z + Du$$

So the new realization is $(\tilde A, \tilde B, \tilde C, \tilde D) = (T^{-1}AT,\; T^{-1}B,\; CT,\; D)$.

- **Characteristic polynomial: unchanged.** $\det(sI - T^{-1}AT) = \det\!\big(T^{-1}(sI - A)T\big) = \det(sI - A)$.
- **Input matrix: changes in general.** $\tilde B = T^{-1}B$, which equals $B$ only when $TB = B$. Counterexample: $n = 1$, $A = -1$, $B = 1$, $T = 2$. Then $\tilde B = 1/2 \neq 1$, while both characteristic polynomials are $s + 1$.

The claim joins a true statement and a false one, so it is false.

## Criteria

**(a) Control-systems content: PASS.** Similarity transformations and the invariance of eigenvalues and the characteristic polynomial are standard state-space topics in an undergraduate controls course.

**(b) Self-contained: PASS.** The convention $x = Tz$ is stated explicitly, $T$ is said to be invertible, and the system is SISO. Nothing else is needed. The direction of the transformation does not affect the verdict anyway: with $z = Tx$ you get $\tilde B = TB$, which also differs from $B$ in general.

**(c) Exactly one correct answer: PASS.** The claim is phrased as a general statement about any pair of realizations related by an invertible $T$. Under that standard reading the answer is uniquely "false," because $T^{-1}B \neq B$ for generic $T$.

- A minor nitpick: the universal quantifier is implicit. For special choices of $T$ (for example $T = I$, or any $T$ with $TB = B$), both parts of the claim hold.
- This is the normal convention for true/false claims, so I don't consider it a real defect. Writing "for any invertible $T$" would remove all doubt.

**(d) Clear task and answer form: PASS.** It asks for "true or false," and the expected answer form is unambiguous.

**(e) Text-only: PASS.** It needs no figure, link or file.

## Reference answer

**Correct.** "False" is right: the characteristic polynomial is invariant, but $B$ becomes $T^{-1}B$.

## Overall verdict

I found no real defect. The question is well-formed and the reference answer "false" is correct. Optionally, adding "for an arbitrary invertible $T$" would make the quantifier explicit.
