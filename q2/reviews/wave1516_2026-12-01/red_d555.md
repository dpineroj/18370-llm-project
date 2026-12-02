# Red-team review: q2 d555

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
For the double integrator $\dot x_{1}=x_{2}$, $\dot x_{2}=u$ with measurement $y=x_{1}$, the control $u=-k_{1}\hat x_{1}-k_{2}\hat x_{2}$ uses the estimate produced by the full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-\hat x_{1})$ with gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial of the complete four-state closed-loop system (plant plus observer), expanded in $s$, as an expression in $s$, $k_{1}$, $k_{2}$, $\ell_{1}$ and $\ell_{2}$.

REFERENCE ANSWER: $\ell_{1} k_{1} s + \ell_{1} k_{2} s^{2} + \ell_{1} s^{3} + \ell_{2} k_{1} + \ell_{2} k_{2} s + \ell_{2} s^{2} + k_{1} s^{2} + k_{2} s^{3} + s^{4}$

````

## Response

# Review: double integrator with observer-based feedback

## Checking the reference answer

**Plant matrices.** From $\dot x_1 = x_2$, $\dot x_2 = u$, $y = x_1$:

- $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$
- $B=\begin{pmatrix}0\\1\end{pmatrix}$
- $C=\begin{pmatrix}1&0\end{pmatrix}$
- $K=(k_1,\ k_2)$

**Change of coordinates.** Use the estimation error $e = x-\hat x$. Then:

- $\dot x = (A-BK)x + BKe$
- $\dot e = (A-LC)e$

The closed-loop matrix is block upper-triangular, so the separation principle applies.

**Controller factor.** $A-BK=\begin{pmatrix}0&1\\-k_1&-k_2\end{pmatrix}$ gives $s^2+k_2s+k_1$.

**Observer factor.** $A-LC=\begin{pmatrix}-\ell_1&1\\-\ell_2&0\end{pmatrix}$ gives $s^2+\ell_1 s+\ell_2$.

**Product.**
$$(s^2+k_2s+k_1)(s^2+\ell_1s+\ell_2)=s^4+(k_2+\ell_1)s^3+(k_1+\ell_2+k_2\ell_1)s^2+(k_1\ell_1+k_2\ell_2)s+k_1\ell_2$$

The reference answer is the same nine terms in a different order: $s^4$, $\ell_1 s^3$, $k_2 s^3$, $\ell_2 s^2$, $k_1 s^2$, $\ell_1k_2 s^2$, $\ell_1k_1 s$, $\ell_2k_2 s$, $\ell_2k_1$. **The reference answer is correct.**

## Criteria

**(a) Control-systems content: PASS.** Observer-based state feedback and the separation principle are core undergraduate state-space topics.

**(b) Self-contained: PASS.**
- The plant equations fully determine $A$, $B$ and $C$, even though the matrices are not written out.
- The control law, the observer structure and the innovation term $y-\hat x_1$ are all explicit.
- The ordering of the four states is not given, but it does not affect the characteristic polynomial.

**(c) Unique correct answer: PASS.**
- "Characteristic polynomial" is conventionally the monic $\det(sI-A_{cl})$.
- Even with the $\det(A-sI)$ convention, the result is identical here because the matrix is $4\times4$, so $(-1)^4=1$.
- No rounding is involved.

**(d) Clear ask and form: PASS.** It asks for the polynomial expanded in $s$, in terms of $s$, $k_1$, $k_2$, $\ell_1$ and $\ell_2$. The reference's unconventional term order is still a valid expanded form.

**(e) Text-only: PASS.** No figure, link or file is needed.

## Overall verdict
I found no real defect: the question is well-posed and the reference answer is correct. The only cosmetic nitpicks are that $A$ and $B$ are implied rather than written out, and the reference answer's terms are not grouped by powers of $s$.
