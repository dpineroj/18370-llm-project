# Red-team review: q2 d488

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A state-space model $\dot x=Ax+Bu$, $y=Cx+Du$ is rewritten in new coordinates $z=Tx$ with an invertible matrix $T$. Claim: under this change of coordinates, the eigenvalues of the state matrix change. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: false

````

## Response

**Overall verdict: No real defect found.** The question is well-posed and the reference answer "false" is correct. The prompt says the question is malformed, but strict checking against all five criteria does not turn up a genuine flaw, and I won't invent one.

**Why the reference answer is correct**

With $z = Tx$, we have $x = T^{-1}z$, so:

$$\dot z = T\dot x = TAT^{-1}z + TBu, \qquad y = CT^{-1}z + Du.$$

The new state matrix is $\tilde A = TAT^{-1}$, which is similar to $A$. Similar matrices have the same characteristic polynomial:

$$\det(sI - TAT^{-1}) = \det\big(T(sI - A)T^{-1}\big) = \det(sI - A).$$

So the eigenvalues do not change for any invertible $T$. The claim is false, and the reference answer **false** is correct.

**Criterion-by-criterion review**

- **(a) Control-systems content – PASS.** Similarity transformations and the invariance of eigenvalues (and hence poles) under coordinate changes are standard undergraduate state-space material.
- **(b) Self-contained – PASS.** The model, the transformation $z = Tx$ and invertibility of $T$ are all given. The claim is about all such $T$, so no numerical values are needed. $T$ is implicitly square, since an invertible matrix must be.
- **(c) Exactly one correct answer – PASS.** The claim says the eigenvalues "change." That is false for every invertible $T$, with no edge cases, so there is a single correct answer.
- **(d) Clearly states what is asked and the form – PASS.** It asks whether the claim is true or false and says to "Answer true or false."
- **(e) Answerable purely in text – PASS.** There is no figure, image, link or file.

**Optional minor polish (not a defect):** The question could say "$T \in \mathbb{R}^{n\times n}$" to make squareness explicit. It could also state that "state matrix" means the matrix multiplying the state in the new coordinates, i.e. $TAT^{-1}$. Both points are already clear from context.
