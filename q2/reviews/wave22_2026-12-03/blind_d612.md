# Blind second-model solve: q2 d612

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the unity negative-feedback loop with $L(s)=\dfrac{4}{s(s+2)}$ and a unit step reference, give the integral of the squared error $\int_{0}^{\infty}e(t)^{2}\,dt$, where $e=r-y$. Give the exact value.
````

## Response

$$\int_0^\infty e(t)^2\,dt = \tfrac{1}{2}$$

**Error transform**

$$E(s)=\frac{R(s)}{1+L(s)}=\frac{1}{s}\cdot\frac{s(s+2)}{s^2+2s+4}=\frac{s+2}{s^2+2s+4}$$

The poles are $s=-1\pm j\sqrt3$, so the system is stable and $e(t)\to 0$. That means the integral is finite.

**ISE via Parseval**

For $E(s)=\dfrac{b_1 s+b_0}{s^2+a_1 s+a_0}$ with stable poles, the standard second-order Parseval integral is:

$$\int_0^\infty e^2\,dt=\frac{b_1^2 a_0 + b_0^2}{2a_0a_1}$$

Here $b_1=1$, $b_0=2$, $a_1=2$ and $a_0=4$:

$$\int_0^\infty e^2\,dt=\frac{(1)(4)+4}{2\cdot4\cdot2}=\frac{8}{16}=\frac12$$

**Time-domain check**

The error in the time domain is $e(t)=e^{-t}\big(\cos\sqrt3 t+\tfrac{1}{\sqrt3}\sin\sqrt3 t\big)$. Squaring and integrating term by term:

- $\int_0^\infty e^{-2t}\cos^2(\sqrt3 t)\,dt = \tfrac{5}{16}$
- $\tfrac{2}{\sqrt3}\int_0^\infty e^{-2t}\sin(\sqrt3 t)\cos(\sqrt3 t)\,dt = \tfrac{2}{\sqrt3}\cdot\tfrac{\sqrt3}{14}=\tfrac17$
- $\tfrac13\int_0^\infty e^{-2t}\sin^2(\sqrt3 t)\,dt = \tfrac13\cdot\tfrac{3}{16}=\tfrac{1}{16}$

The terms sum to $\tfrac{5}{16}+\tfrac17+\tfrac{1}{16}=\tfrac38+\tfrac17=\tfrac{29}{56}\approx0.518$. This does not match $\tfrac12$, so I recomputed the middle term.

The correct value is $\int_0^\infty e^{-2t}\sin(2\sqrt3 t)\,dt=\frac{2\sqrt3}{4+12}=\frac{\sqrt3}{8}$. Multiplying by $\tfrac12\cdot\tfrac{2}{\sqrt3}=\tfrac{1}{\sqrt3}$ gives $\tfrac18$, not $\tfrac17$.

With the corrected term, $\tfrac{5}{16}+\tfrac{1}{8}+\tfrac{1}{16}=\tfrac12$, which confirms the result.
