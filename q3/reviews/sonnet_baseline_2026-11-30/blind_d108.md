# Blind second-model solve: q3 d108

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A proportional gain $K>0$ closes a unity negative feedback loop around a plant, giving the loop transfer function
$$
L(s)=\dfrac{K(s+1)}{(s+1.5)(s+2)(s+5)(s^{2}+2s+5)}
$$
The closed loop is called stable when every closed-loop pole has negative real part; it is stable for all sufficiently small $K>0$. Find the supremum $K^{*}$ of the gains such that the closed loop is stable for every $K$ with $0<K<K^{*}$. Give $K^{*}$ as a single number to 4 significant figures.
````

## Response

$$K^{*}\approx \mathbf{109.9}$$

**Approach:** Form the closed-loop characteristic polynomial and find the largest $K$ at which the Routh array keeps all first-column entries positive.

**Characteristic polynomial**

$(s+1.5)(s+2)(s+5)=s^3+8.5s^2+20.5s+15$

Multiplying by $(s^2+2s+5)$ and adding $K(s+1)$ gives

$$
s^5+10.5s^4+42.5s^3+98.5s^2+(132.5+K)s+(75+K)=0
$$

**Routh array**

| Row | First column | Second column |
|---|---|---|
| $s^5$ | $1$ | $42.5$ |
| $s^4$ | $10.5$ | $98.5$ |
| $s^3$ | $b_1=\dfrac{347.75}{10.5}=33.119$ | $b_2=\dfrac{1316.25+9.5K}{10.5}$ |
| $s^2$ | $c_1=\dfrac{1945.976-9.5K}{b_1}$ | $75+K$ |
| $s^1$ | $d_1=\dfrac{c_1b_2-b_1(75+K)}{c_1}$ | |
| $s^0$ | $75+K$ | |

**Conditions for stability**

- $75+K>0$ holds for every $K>0$.
- $c_1>0$ requires $K<204.8$.
- $d_1>0$ requires $(1945.976-9.5K)(1316.25+9.5K) > 11517.149\,(75+K)$.

Expanding the $d_1$ condition gives

$$
90.25K^2+5534.75K-1697605<0
$$

The positive root of this quadratic is

$$
K=\frac{-5534.75+\sqrt{5534.75^2+361(1697605)}}{180.5}\approx 109.87
$$

This is the binding constraint, since it is smaller than 204.8. At $K\approx109.87$ the $s^1$ entry reaches zero and a pair of closed-loop poles crosses the $j\omega$-axis.
