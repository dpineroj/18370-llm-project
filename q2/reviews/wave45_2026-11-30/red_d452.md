# Red-team review: q2 d452

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A plant obeys $\dot x_{1}=x_{2}$, $\dot x_{2}=+2x_{1}+x_{2}+u$ with measurement $y=x_{1}$. A full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-\hat y)$ with $\hat y=\hat x_{1}$ and gain $L=(\ell_{1},\ell_{2})^{T}$ is to have its estimation error poles at $s=-4$ and $s=-8$. Give the exact ordered pair $(\ell_{1},\ell_{2})$.

REFERENCE ANSWER: $(13, 47)$

````

## Response

# Review: full-order observer gain question

## Verification of the reference answer

From the plant equations, with state ordering $x = (x_1, x_2)^T$:

$$A=\begin{pmatrix}0&1\\2&1\end{pmatrix},\quad B=\begin{pmatrix}0\\1\end{pmatrix},\quad C=\begin{pmatrix}1&0\end{pmatrix}$$

The estimation error $e = x - \hat x$ obeys $\dot e = (A - LC)e$, where

$$A-LC=\begin{pmatrix}-\ell_1&1\\2-\ell_2&1\end{pmatrix}$$

Its characteristic polynomial is:

$$\det\big(sI-(A-LC)\big)=(s+\ell_1)(s-1)-(2-\ell_2)=s^2+(\ell_1-1)s+(\ell_2-\ell_1-2)$$

The desired polynomial is $(s+4)(s+8)=s^2+12s+32$. Matching coefficients:

- $\ell_1 - 1 = 12$, so $\ell_1 = 13$
- $\ell_2 - 13 - 2 = 32$, so $\ell_2 = 47$

**The reference answer $(13, 47)$ is correct.**

As a check, the observability matrix $\begin{pmatrix}C\\CA\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$ has full rank. The pair is therefore observable, and for a single-output system the gain $L$ is unique.

## Criteria

**(a) Course content: PASS.** Observer design by pole placement is standard undergraduate state-space control material.

**(b) Self-contained: PASS.**
- The equations fully determine $A$, $B$ and $C$, with the state ordering implied by $x_1, x_2$.
- The observer structure, $\hat y$, the shape of $L$ and the target poles are all stated.
- The sign of the $+2x_1$ term is written explicitly.
- No external convention is needed.

**(c) Exactly one correct answer: PASS.** The system is observable with a single output, so the gain that places the error poles at $\{-4, -8\}$ is unique. The answer is an exact integer pair, so rounding does not arise.

**(d) Clear ask and form: PASS.** It asks for the exact ordered pair $(\ell_1, \ell_2)$, and the ordering is fixed by $L = (\ell_1, \ell_2)^T$.

**(e) Text-only: PASS.** It uses no figures, links or files.

## Overall verdict

I found no real defect: the question is well-formed on all five criteria, and the reference answer $(13, 47)$ is correct.
