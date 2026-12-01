# Red-team review: q2 d517

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Find the sequence $x[k]$, $k\geq0$, whose z-transform is $X(z)=\dfrac{z}{(z-1)(z-0.5)}$. Give $x[k]$ as a closed-form expression in $k$.

REFERENCE ANSWER: $2 - 2 \cdot 2^{- k}$

````

## Response

**No real defect found. The question passes all five criteria, and the reference answer is correct.**

**Verification of the answer**

Partial fractions on X(z)/z:

$$\frac{X(z)}{z}=\frac{1}{(z-1)(z-0.5)}=\frac{2}{z-1}-\frac{2}{z-0.5}$$

So $X(z)=\dfrac{2z}{z-1}-\dfrac{2z}{z-0.5}$, which inverts to:

$$x[k]=2-2(0.5)^k=2-2\cdot2^{-k},\quad k\ge0$$

Cross-checks:
- **Initial value theorem:** $x[0]=\lim_{z\to\infty}X(z)=0$, and the formula gives $2-2=0$. ✓
- **Long division:** $X(z)=z^{-1}/\big((1-z^{-1})(1-0.5z^{-1})\big)=z^{-1}+1.5z^{-2}+\dots$, so $x[1]=1$ and $x[2]=1.5$. The formula gives $2-1=1$ and $2-0.5=1.5$. ✓
- **Final value theorem:** $\lim_{z\to1}(z-1)X(z)=1/0.5=2$, and $x[k]\to2$. ✓

**Criteria**

- **(a) Course content: PASS.** Inverse z-transform by partial fractions is a core topic in discrete-time control.
- **(b) Self-contained: PASS.** X(z) is fully specified. Stating "k ≥ 0" fixes the causal (unilateral) sequence, which means the region of convergence is |z| > 1. No other parameters or conventions are needed.
- **(c) Unique correct answer: PASS.** Given causality, the inverse is unique. The answer is exact, so rounding is not an issue. Equivalent forms such as $2-2^{1-k}$ or $2(1-0.5^k)$ are the same answer, not competing ones.
- **(d) Clear ask and form: PASS.** It asks for a closed-form expression in k for k ≥ 0.
- **(e) Text-only: PASS.** No figure, link or file is required.

**Reference answer: correct.** $2-2\cdot2^{-k}$ matches the derivation and all checks.

**Overall verdict:** The question is well-formed and the reference answer is correct; I found no defect on any criterion.
