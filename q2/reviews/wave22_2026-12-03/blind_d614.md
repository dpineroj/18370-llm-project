# Blind second-model solve: q2 d614

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
An actuator with a dead zone (zero output for inputs between $-0.5$ and $0.5$, and output equal to input minus $0.5$ in magnitude outside that band) drives the stable plant $P(s)=\dfrac{1}{s+1}$ in a unity negative-feedback loop with a PI controller. The reference is the constant $r=2$. Claim: if the closed loop settles to a constant equilibrium, the steady-state error at that equilibrium is nonzero, because the controller output must exceed the dead zone. Is the claim true or false?
````

## Response

**False.**

At any constant equilibrium, the integrator state can only be constant if its input, the error $e = r - y$, is zero. So any equilibrium must have zero steady-state error.

The dead zone doesn't prevent this. It only changes the value the integrator settles to:

- With $e = 0$, the output is $y = 2$.
- The plant has DC gain $P(0) = 1$, so the actuator output must be $u_a = 2$.
- The dead zone gives $u_a = v - 0.5$ for $v > 0.5$, so the controller output must be $v = 2.5$.
- Since $e = 0$, the proportional term is zero, and the integrator alone holds $v = 2.5$.

The claim's reasoning is wrong at exactly this step. The controller output does have to exceed the dead zone, but the integral term supplies that offset without any error. The dead zone can affect the transient, for example causing slower convergence, but it does not create a steady-state error.
