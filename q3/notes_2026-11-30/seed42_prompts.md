## frequency.delay_two_lag_gain  (family delay-two-lag-supremum-gain; reference $3.463$)

A process with a pure transport delay is controlled by a proportional gain $K>0$ in unity negative feedback, so the loop transfer function is
$$
L(s)=\dfrac{K e^{-1.85 s}}{(s+0.8)(s+2.5)}
$$
with time in seconds. The closed loop is called stable when every root of $1+L(s)=0$ has negative real part. Find the supremum $K_{\max}$ of the gains such that the closed loop is stable for every $K$ with $0<K<K_{\max}$. Give $K_{\max}$ as a single number to 4 significant figures.

## frequency.delay_margin_zero_loop  (family delay-margin-with-loop-zero; reference $0.4332$)

A loop transfer function used in unity negative feedback is
$$
L(s)=\dfrac{30(s+1.5)e^{-\tau s}}{(s+0.5)(s+1)(s+10)}
$$
where time is in seconds and $\tau\geq 0$ is a transport delay in seconds. The closed loop is called stable when every root of $1+L(s)=0$ has negative real part; it is stable for $\tau=0$. Find the supremum $\tau_{\max}$ of the delays such that the closed loop is stable for every $\tau$ with $0\leq\tau<\tau_{\max}$. Give $\tau_{\max}$ in seconds as a single number to 4 significant figures.

## frequency.nyquist_table_one_rhp_pole  (family nyquist-table-one-rhp-pole; reference $2$)

A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{80(s+5)(s+6)(s+8)}{(s-1)(s^{2}+0.8s+16)(s+0.5)(s+20)}
$$
The table lists $L(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0000 | -120.0000 | 0.0000 |
| 0.8648 | -49.0539 | 0.0000 |
| 2.4000 | -14.5152 | -10.4793 |
| 3.4000 | -17.8539 | -13.7573 |
| 3.9253 | -31.1237 | 0.0000 |
| 4.7000 | -6.5447 | 9.6073 |
| 6.7000 | -1.4045 | 1.7260 |
| 9.0000 | -0.7465 | 0.5314 |
| 15.0000 | -0.2857 | 0.0702 |
| 21.0000 | -0.1548 | 0.0154 |
| 30.0000 | -0.0805 | 0.0020 |
| 39.4880 | -0.0481 | 0.0000 |
| 42.0000 | -0.0428 | -0.0001 |
| 59.0000 | -0.0223 | -0.0003 |
| 80.0000 | -0.0123 | -0.0001 |
| 120.0000 | -0.0055 | -0.0001 |

Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by $L(j\omega)$ as $\omega$ increases from $-\infty$ to $+\infty$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

## frequency.nyquist_table_two_rhp_poles  (family nyquist-table-two-rhp-poles; reference $4$)

A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{30(s+0.5)(s+4)(s+5)(s+6)}{(s-0.5)(s-5)(s^{2}+0.08s+4)(s^{2}+0.4s+100)}
$$
The table lists $L(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0000 | 1.8000 | 0.0000 |
| 0.6000 | -1.2258 | 1.6020 |
| 0.8400 | -2.0745 | 0.9230 |
| 1.1046 | -2.7645 | 0.0000 |
| 1.4000 | -3.6525 | -1.3970 |
| 1.9759 | -47.5924 | 0.0000 |
| 2.1000 | 0.8704 | 20.3223 |
| 2.9000 | -0.6191 | 2.3621 |
| 4.1000 | -0.9616 | 0.6686 |
| 5.4676 | -0.9082 | 0.0000 |
| 6.1000 | -0.8749 | -0.1985 |
| 8.6000 | -1.1240 | -1.1717 |
| 9.9199 | -9.2129 | 0.0000 |
| 14.0000 | -0.0696 | 0.3536 |
| 21.0000 | -0.0544 | 0.0766 |
| 30.0000 | -0.0302 | 0.0242 |

Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by $L(j\omega)$ as $\omega$ increases from $-\infty$ to $+\infty$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

## transfer.cascade_hidden_actuator_mode  (family cascade-hidden-actuator-mode; reference $5.475$)

A plant is a cascade of two blocks. The actuator block maps the plant input $u_p$ to an internal signal $v$ by
$$
V(s)=\dfrac{1}{s-0.25}U_p(s)
$$
and the output block maps $v$ to the measured output $y$ by
$$
Y(s)=\dfrac{2(s-0.25)}{(s+1)(s+5)}V(s)
$$
A proportional controller closes a unity negative feedback loop: $u=3(r-y)$, and an input disturbance $d$ enters at the plant input, so $u_p=u+d$. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the value of the internal signal $v(t)$ at $t=5$ s. Give $v(5)$ as a single number to 4 significant figures.

## feedback.twodof_cancelled_unstable_pole  (family two-dof-cancelled-unstable-pole; reference $2.430$)

A two-degree-of-freedom control loop has plant, feedback controller and reference prefilter
$$
P(s)=\dfrac{1}{(s-0.2)(s+3)},\quad C(s)=\dfrac{2(s-0.2)}{s(s+3)},\quad F(s)=\dfrac{2}{s+2}
$$
The prefiltered reference is $R_f(s)=F(s)R(s)$, the error is $e=r_f-y$, the controller output is $U(s)=C(s)E(s)$, and an input disturbance $d$ adds to the controller output, so the plant input is $u+d$ and $Y(s)=P(s)(U(s)+D(s))$. Time is in seconds. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the plant output $y(t)$ at $t=6$ s. Give $y(6)$ as a single number to 4 significant figures.

## stability.routh_zero_row_quintic_gain  (family routh-zero-row-quintic-gain; reference $109.9$)

A proportional gain $K>0$ closes a unity negative feedback loop around a plant, giving the loop transfer function
$$
L(s)=\dfrac{K(s+1)}{(s+1.5)(s+2)(s+5)(s^{2}+2s+5)}
$$
The closed loop is called stable when every closed-loop pole has negative real part; it is stable for all sufficiently small $K>0$. Find the supremum $K^{*}$ of the gains such that the closed loop is stable for every $K$ with $0<K<K^{*}$. Give $K^{*}$ as a single number to 4 significant figures.

## stability.routh_auxiliary_sextic_frequency  (family routh-auxiliary-sextic-frequency; reference $1.890$)

A proportional gain $K>0$ closes a unity negative feedback loop around a plant, giving the loop transfer function
$$
L(s)=\dfrac{K(s+1)}{(s+0.5)(s+1.5)(s+4)(s+5)(s^{2}+0.6s+4)}
$$
The closed loop is called stable when every closed-loop pole has negative real part; it is stable for all sufficiently small $K>0$. Let $K^{*}$ be the supremum of the gains such that the closed loop is stable for every $K$ with $0<K<K^{*}$. At $K=K^{*}$ the closed loop has a sustained sinusoidal mode. Find its angular frequency $\omega^{*}>0$ in rad/s. Give $\omega^{*}$ as a single number to 4 significant figures.

## transfer.signal_flow_edges_dc_gain  (family signal-flow-edge-list-dc-gain; reference $1.394$)

A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$, $X_{4}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{1}\rightarrow X_{4})$ with gain $0.5$
- $(X_{3}\rightarrow X_{4})$ with gain $\dfrac{2}{s+2}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(Y\rightarrow X_{4})$ with gain $-0.5$
- $(X_{4}\rightarrow Y)$ with gain $1$
- $(X_{2}\rightarrow X_{1})$ with gain $-0.5$
- $(X_{3}\rightarrow X_{2})$ with gain $0.2$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+1}$
- $(R\rightarrow X_{1})$ with gain $1$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Let $T(s)=Y(s)/R(s)$; the closed loop is stable. Find the DC gain $T(0)$. Give $T(0)$ as a single number to 4 significant figures.

## transfer.signal_flow_edges_zero  (family signal-flow-edge-list-zero; reference $-4.357$)

A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{3}\rightarrow Y)$ with gain $\dfrac{1}{s}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(R\rightarrow X_{3})$ with gain $0.7$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+0.5}$
- $(X_{2}\rightarrow X_{1})$ with gain $-1$
- $(Y\rightarrow X_{3})$ with gain $-0.5$
- $(R\rightarrow X_{1})$ with gain $1$
- $(X_{3}\rightarrow X_{2})$ with gain $-0.2$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Written in lowest terms, $T(s)=Y(s)/R(s)$ has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.
