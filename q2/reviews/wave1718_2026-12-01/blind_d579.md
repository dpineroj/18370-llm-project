# Blind second-model solve: q2 d579

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: inserting a pure time delay $e^{-sT}$ ($T>0$) in the sensor path of a stable negative-feedback loop whose forward path contains one free integrator (and the reference is compared with the sensor output) changes the steady-state error $r-y$ for a unit step reference, provided the loop stays stable. Is the claim true or false? Answer true or false.
````

## Response

**False.**

With forward path $G(s)$ containing one free integrator and sensor path $H(s)=e^{-sT}$, the closed loop is

$$\frac{Y(s)}{R(s)} = \frac{G(s)}{1 + G(s)\,e^{-sT}}$$

For a unit step, the final value theorem gives the steady-state output (valid because the loop is assumed stable):

$$y_{ss} = \lim_{s\to 0} \frac{G(s)}{1+G(s)e^{-sT}}$$

Because of the integrator, $G(s)\to\infty$ as $s\to 0$. So the limit becomes

$$y_{ss} = \frac{1}{e^{0}} = 1$$

The steady-state error is therefore $r - y = 0$, which is the same as without the delay. The delay has unit DC gain ($e^{-0\cdot T}=1$), so it leaves the steady state unchanged. It affects only the transient behavior and the stability margins.
