# Red-team review: q2 d600

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A discrete-time unity negative-feedback loop has open-loop transfer function $L(z)=\dfrac{K(z+1)}{(z-1)(z-0.5)}$ with sample period $T=0.1$ s, and $K>0$ is small enough that the loop is stable. Give the steady-state error $e[k]=r[k]-y[k]$ to the unit ramp $r[k]=kT$ as an expression in $K$.

REFERENCE ANSWER: $\frac{1}{40 K}$

````

## Response

# Review: steady-state ramp error for a discrete-time unity-feedback loop

## Check of the reference answer

**Stability range.** The closed-loop characteristic polynomial is:

$P(z)=(z-1)(z-0.5)+K(z+1)=z^2+(K-1.5)z+(0.5+K)$

The Jury conditions for a second-order polynomial give:
- $P(1)=2K>0$, which holds for $K>0$.
- $P(-1)=3>0$, which always holds.
- $|0.5+K|<1$, which requires $K<0.5$.

So the loop is stable exactly for $0<K<0.5$.

**Steady-state error.** The ramp transform is $R(z)=\dfrac{Tz}{(z-1)^2}$, and $E(z)=\dfrac{R(z)}{1+L(z)}$. By the final value theorem:

$e_{ss}=\lim_{z\to1}(z-1)E(z)=\lim_{z\to1}\dfrac{Tz}{(z-1)\,[1+L(z)]}=\dfrac{T}{\lim_{z\to1}(z-1)L(z)}=\dfrac{T}{K\cdot 2/0.5}=\dfrac{0.1}{4K}=\dfrac{1}{40K}$

Equivalently, $K_v=4K/T=40K$, so $e_{ss}=1/K_v$. **The reference answer $\frac{1}{40K}$ is correct.**

## Criteria

**(a) Control-systems content: PASS.** The question covers discrete-time unity feedback, system type, the velocity error constant and the final value theorem. These are standard undergraduate digital-control topics.

**(b) Self-contained: PASS.** It gives $L(z)$, $T$, the feedback sign, the error definition $e=r-y$, and the input $r[k]=kT$. Because $L(z)$ is given directly in $z$, no ZOH or discretization convention is needed. "$K$ small enough that the loop is stable" is informal; it could say "$0<K<0.5$". However, the result holds for every stable $K$, so the phrasing leaves nothing undetermined.

**(c) Unique correct answer: PASS.** The system is type 1, so the ramp error is a finite constant, $1/(40K)$, for every $K$ in the stable range. The sign is fixed by $e=r-y$, and the error is positive. No rounding is involved.

**(d) Clear ask and form: PASS.** It asks for the steady-state error to a unit ramp, expressed in terms of $K$.

**(e) Text-only: PASS.** It needs no figure, link or file.

## Overall verdict

I found no real defect: the question is well-formed and the reference answer $\frac{1}{40K}$ is correct. As an optional polish, it could replace "small enough" with the explicit range $0<K<0.5$.
