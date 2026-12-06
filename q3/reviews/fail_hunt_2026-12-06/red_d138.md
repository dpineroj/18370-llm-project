# Red-team review: q3 d138

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A plant with state $x=(z,v,b)^T$ has $\dot z=v$, $\dot v=b$, $\dot b=0$ and $y=-z+5v$. An observer copies the three plant equations and adds the column $L(y-\hat y)$ to their right-hand sides in the stated order, using the same sensor equation on its estimate. The error $x-\hat x$ must have poles $-1,-4,-7$. Give the signed first entry of $L$ as one integer.

REFERENCE ANSWER: $-907$

````

## Response

# Review: observer-gain question (reference answer −907)

**No real defect found.** The question meets all five criteria, and the reference answer −907 is correct.

## Verifying the reference answer

**Setup.** The state order is $(z, v, b)$, so

$$A=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix},\qquad C=\begin{pmatrix}-1&5&0\end{pmatrix},\qquad L=(\ell_1,\ell_2,\ell_3)^T$$

**Error dynamics.** The observer is $\dot{\hat x}=A\hat x+L(y-C\hat x)$. Subtracting it from the plant gives

$$\dot e=(A-LC)\,e,\qquad e=x-\hat x$$

**Matrix.**

$$A-LC=\begin{pmatrix}\ell_1&1-5\ell_1&0\\ \ell_2&-5\ell_2&1\\ \ell_3&-5\ell_3&0\end{pmatrix}$$

**Characteristic polynomial.** Expanding $\det(sI-(A-LC))$ along the first row:

$$\det(sI-(A-LC)) = s^3+(5\ell_2-\ell_1)s^2+(5\ell_3-\ell_2)s-\ell_3$$

**Target polynomial.**

$$(s+1)(s+4)(s+7)=s^3+12s^2+39s+28$$

**Matching coefficients:**

| Coefficient | Equation | Result |
|---|---|---|
| $s^0$ | $-\ell_3 = 28$ | $\ell_3=-28$ |
| $s^1$ | $5(-28)-\ell_2 = 39$ | $\ell_2=-179$ |
| $s^2$ | $5(-179)-\ell_1 = 12$ | $\ell_1=-907$ |

**Check.** The polynomial with $L=(-907,-179,-28)^T$ is $s^3+12s^2+39s+28$, as required.

**Observability.** $C=(-1,5,0)$, $CA=(0,-1,5)$, $CA^2=(0,0,-1)$. The observability matrix is triangular with nonzero diagonal, so it has full rank. Therefore $L$ exists and is unique.

## Criteria

**(a) Course content: PASS.** This is a standard Luenberger observer design by pole placement on a triple-integrator plant with a mixed sensor, as taught in undergraduate state-space control.

**(b) Self-contained: PASS.**
- $A$ and $C$ follow directly from the given equations.
- The state ordering $(z,v,b)$ fixes which entry of $L$ is "first."
- The injection sign $L(y-\hat y)$ is stated.
- $\hat y = C\hat x$ is stated ("same sensor equation on its estimate").
- The error convention $x-\hat x$ is stated.
- All three desired poles are given.

**(c) Unique correct answer: PASS.** The system is observable and single-output, so the coefficient matching yields one solution. The answer is an exact integer, so no rounding is involved.

**(d) Clear ask and form: PASS.** It asks for the signed first entry of $L$ as one integer. "Signed" removes any ambiguity about dropping the negative sign.

**(e) Text-only: PASS.** No figure, link or file is needed.

## Reference answer

**Correct.** $\ell_1=-907$.

## Overall verdict

The question is well-formed on all five criteria and the reference answer −907 is correct; I found no defect.
