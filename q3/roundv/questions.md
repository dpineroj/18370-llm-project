## Question 3

### V-d154

**Question:**
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{5(s+3)(s+6)(s+8)}{(s-3)(s^{2}+0.3s+9)(s+0.5)}
$$
The table lists $L(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0000 | -53.3333 | 0.0000 |
| 0.6700 | -32.1804 | 10.6276 |
| 0.9000 | -28.0266 | 7.2406 |
| 1.4217 | -23.7741 | 0.0000 |
| 1.5000 | -23.5103 | -0.9882 |
| 2.1000 | -24.7686 | -8.8000 |
| 2.8000 | -66.6669 | -17.3307 |
| 2.8901 | -89.2543 | 0.0000 |
| 4.0000 | -0.6617 | 11.2448 |
| 5.6000 | -1.6399 | 2.7230 |
| 7.6000 | -1.2265 | 0.7487 |
| 10.0000 | -0.8106 | 0.1178 |
| 11.1255 | -0.6773 | 0.0000 |
| 17.0000 | -0.3137 | -0.1673 |
| 25.0000 | -0.1496 | -0.1600 |
| 33.0000 | -0.0868 | -0.1341 |

Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by $L(j\omega)$ as $\omega$ increases from $-\infty$ to $+\infty$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

**Correct Answer:**
$2$

**Topic:**
thinking-off re-screen of Q3-001

### V-d155

**Question:**
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{100(s+1)}{(s^{2}+4)(s-1)(s^{2}+0.3s+2.25)(s^{2}+0.6s+9)(s+0.5)}
$$
The table lists $L(j\omega)$ at selected frequencies $\omega>0$, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0980 | -2.4412 | 0.0435 |
| 0.1500 | -2.4071 | 0.0575 |
| 0.2200 | -2.3485 | 0.0614 |
| 0.3100 | -2.2674 | 0.0404 |
| 0.3933 | -2.2014 | 0.0000 |
| 0.4500 | -2.1672 | -0.0355 |
| 0.6400 | -2.1480 | -0.1774 |
| 0.9000 | -2.5033 | -0.3802 |
| 1.2513 | -5.2283 | 0.0000 |
| 1.4000 | -8.3501 | 3.6483 |
| 2.1000 | -6.2937 | -8.4671 |
| 2.8913 | -0.6851 | 0.0000 |
| 3.1000 | -0.3099 | 0.2382 |
| 4.4000 | 0.0001 | 0.0080 |
| 6.2000 | 0.0000 | 0.0004 |
| 8.7000 | 0.0000 | 0.0000 |

Use the Nyquist criterion $Z=N+P$ on the standard Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented by small semicircles of vanishing radius that pass to the right of each pole on the imaginary axis. Here $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by the image of that contour under $L$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

**Correct Answer:**
$2$

**Topic:**
thinking-off re-screen of Q3-002

### V-d277

**Question:**
A sampled disturbance is $y[k]=w[k]+16w[k-1]+55w[k-2]$, where the $w[k]$ are independent, zero-mean, unit-variance random variables for all integer $k$. Before seeing $y[k-1]$ or $y[k]$, predict $y[k]$ using the telemetry available through index $k-2$. Only the output is observed. What is the infimum of the mean squared prediction error over finite linear combinations of available outputs? Give one integer.

**Correct Answer:**
$3281$

**Topic:**
thinking-off re-screen of Q3-004
