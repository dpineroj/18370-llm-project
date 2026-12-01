# Blind second-model solve: q3 d112

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A plant $P(s)=\dfrac{3}{s(s+6)}$ is controlled by a PI controller $C(s)=k_p+k_i/s$ in unity negative feedback. Choose $k_p$ and $k_i$ so that two of the closed-loop poles are exactly $s=-1.5\pm j1$. Give the answer as the exact ordered pair $(k_p,k_i)$.
````

## Response

$(k_p, k_i) = \left(\tfrac{49}{12},\ \tfrac{13}{4}\right)$. The third closed-loop pole is at $s=-3$.

**Closed-loop characteristic polynomial**

The open loop is
$$L(s)=C(s)P(s)=\frac{k_p s+k_i}{s}\cdot\frac{3}{s(s+6)}=\frac{3(k_p s+k_i)}{s^2(s+6)}.$$

Setting $1+L(s)=0$ gives
$$s^3+6s^2+3k_p s+3k_i=0.$$

**Desired polynomial**

The poles $s=-1.5\pm j1$ correspond to the factor
$$(s+1.5)^2+1=s^2+3s+3.25.$$

The polynomial is cubic, so there is a third pole at $s=-a$. The desired polynomial is then
$$(s^2+3s+3.25)(s+a)=s^3+(3+a)s^2+(3a+3.25)s+3.25a.$$

**Match coefficients**

- $s^2$: $3+a=6$, so $a=3$.
- $s^1$: $3k_p=3(3)+3.25=12.25$, so $k_p=\dfrac{49}{12}$.
- $s^0$: $3k_i=3.25(3)=9.75$, so $k_i=\dfrac{13}{4}$.

$$\boxed{(k_p,k_i)=\left(\tfrac{49}{12},\ \tfrac{13}{4}\right)}$$
