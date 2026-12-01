# Blind second-model solve: q3 d107

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A two-degree-of-freedom control loop has plant, feedback controller and reference prefilter
$$
P(s)=\dfrac{1}{(s-0.2)(s+3)},\quad C(s)=\dfrac{2(s-0.2)}{s(s+3)},\quad F(s)=\dfrac{2}{s+2}
$$
The prefiltered reference is $R_f(s)=F(s)R(s)$, the error is $e=r_f-y$, the controller output is $U(s)=C(s)E(s)$, and an input disturbance $d$ adds to the controller output, so the plant input is $u+d$ and $Y(s)=P(s)(U(s)+D(s))$. Time is in seconds. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the plant output $y(t)$ at $t=6$ s. Give $y(6)$ as a single number to 4 significant figures.
````

## Response

$$y(6)\approx \mathbf{2.430}$$

$y(t)$ keeps growing like $e^{0.2t}$. The controller cancels the plant's unstable pole at $s=0.2$, and an input disturbance still excites that mode.

**1. Transfer function from $d$ to $y$**

With $r=0$, $e=-y$. The plant output is $Y = P(D - CY)$, so $Y/D = P/(1+PC)$.

Write $P=N_p/D_p$ and $C=N_c/D_c$ and keep every factor, including the cancelled one:

$$\frac{Y}{D}=\frac{N_pD_c}{D_pD_c+N_pN_c}=\frac{s(s+3)}{(s-0.2)(s+3)\,s(s+3)+2(s-0.2)}=\frac{s(s+3)}{(s-0.2)\left[s(s+3)^2+2\right]}$$

**2. Factor the characteristic polynomial**

$$s(s+3)^2+2=s^3+6s^2+9s+2=(s+2)(s^2+4s+1)$$

The roots are $s=-2$ and $s=-2\pm\sqrt3$, that is $-0.26795$ and $-3.73205$.

**3. Step response**

With $D(s)=1/s$, the factor $s$ cancels:

$$Y(s)=\frac{s+3}{(s-0.2)(s+2)(s+0.26795)(s+3.73205)}$$

The partial-fraction residues are:

| Pole | Residue |
|---|---|
| $s=0.2$ | $3.2/4.048 = 0.790514$ |
| $s=-2$ | $1/6.6 = 0.151515$ |
| $s=-0.26795$ | $-0.973058$ |
| $s=-3.73205$ | $0.031029$ |

The residues sum to approximately 0, which is consistent with $y(0)=0$.

**4. Evaluate at $t=6$ s**

$$y(6)=0.790514\,e^{1.2}+0.151515\,e^{-12}-0.973058\,e^{-1.6077}+0.031029\,e^{-22.39}$$

The individual terms are:
- $0.790514\,e^{1.2} \approx 2.624598$
- $0.151515\,e^{-12} \approx 0.000001$
- $-0.973058\,e^{-1.6077} \approx -0.194951$
- $0.031029\,e^{-22.39} \approx 0$

Their sum gives $y(6)\approx 2.42965$, which rounds to **2.430**.
