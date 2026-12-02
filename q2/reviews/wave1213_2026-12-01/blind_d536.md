# Blind second-model solve: q2 d536

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: in a unity-feedback loop around the type-0 plant $P(s)=\dfrac{5}{(s+1)(s+4)}$, a sufficiently large finite proportional gain $k_{p}$ (keeping the loop stable) makes the steady-state error to a unit step exactly zero. Is the claim true or false? Answer true or false.
````

## Response

**False.**

For a type-0 loop, the position error constant is

$$K_p = \lim_{s\to 0} k_p P(s) = k_p\cdot\frac{5}{4},$$

so the steady-state error to a unit step is

$$e_{ss} = \frac{1}{1+K_p} = \frac{1}{1+\tfrac{5k_p}{4}} = \frac{4}{4+5k_p}.$$

This error is nonzero for any finite $k_p$. It only approaches zero as $k_p \to \infty$. Stability is not the limiting factor here: the characteristic equation $s^2+5s+4+5k_p=0$ is stable for all $k_p>0$.

Exactly zero step error requires an integrator in the loop, for example PI control, which makes the loop type 1.
