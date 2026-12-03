# Blind second-model solve: q2 d604

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant is $P(s)=1/s$ with output $y$. An inner loop applies $u=k_{1}(v-y)$ with $k_{1}>0$, and an outer PI loop sets $v=k_{2}(r-y)+k_{3}\int_{0}^{t}(r-y)\,d\tau$ with $k_{2},k_{3}>0$; the gains make the closed loop stable. Claim: because the plant contains an integrator, the steady-state error $r-y$ to a unit step reference is zero. Is the claim true or false?
````

## Response

**The conclusion is true, but the stated reason is wrong.** The steady-state error is zero because of the integrator in the outer PI controller, not because of the integrator in the plant. As a causal claim, it is false.

**Closed loop**

With $C(s)=k_2+k_3/s$:

$$sY = k_1\big(C(s)(R-Y) - Y\big)\;\Rightarrow\; \frac{E}{R}=\frac{s(s+k_1)}{s^2+k_1(1+k_2)s+k_1k_3}$$

For a unit step, $R=1/s$. By the final value theorem:

$$e_{ss}=\lim_{s\to0} sE(s)=\frac{0\cdot k_1}{k_1k_3}=0$$

So the error is zero.

**Why the plant integrator is not the reason**

Remove the outer integral term ($k_3=0$). At steady state, $\dot y = u = 0$, which gives $k_1(k_2(r-y)-y)=0$, so

$$y_{ss}=\frac{k_2}{1+k_2},\qquad e_{ss}=\frac{1}{1+k_2}\neq 0$$

The plant's integrator is still there, but the error is nonzero. The inner loop feeds back $y$ directly rather than the error $r-y$. That turns the plant's integrator into the stable inner loop $k_1/(s+k_1)$, so it no longer gives the error path a pole at the origin.

The pole at $s=0$ that drives the error to zero comes from the PI term $k_3/s$. Its integrator state can only stay constant at equilibrium if $r-y=0$.
