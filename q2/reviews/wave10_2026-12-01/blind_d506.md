# Blind second-model solve: q2 d506

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Consider a controllable single-input single-output system $\dot x=Ax+Bu$, $y=Cx$. Claim: the state feedback $u=-Kx+r$ can move the closed-loop poles but leaves the zeros of the transfer function from $r$ to $y$ unchanged. Is the claim true or false? Answer true or false.
````

## Response

**True.**

State feedback can place the closed-loop poles anywhere (since the system is controllable), but it does not change the zeros of the transfer function from $r$ to $y$.

**Why:** For a SISO system in controllable canonical form, the numerator coefficients of $G(s)=C(sI-A)^{-1}B$ are set entirely by $C$. Feedback $u=-Kx+r$ only changes the last row of $A$, giving $A-BK$. That alters the denominator but leaves $C$ and $B$ untouched. So the closed-loop transfer function is

$$G_{cl}(s)=C(sI-A+BK)^{-1}B=\frac{N(s)}{\det(sI-A+BK)},$$

with the same numerator $N(s)$ as the open-loop $G(s)$.

**Caveat:** If $K$ places a closed-loop pole exactly on a zero, they cancel in the transfer function. That zero then no longer appears in $G_{cl}(s)$, and the pole becomes unobservable. The zero is still not moved, only hidden by the cancellation.
