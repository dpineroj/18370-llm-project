### q2-d225

A car of mass $1000$ kg obeys $m\dot v=F-50v-mg\sin\theta$ with $g=9.8$ m/s$^2$ and a road grade with $\sin\theta=0.02$. Give the exact steady drive force $F$ in N that holds a steady speed of $20$ m/s.

### q2-d238

A $0.5$ kg mass slides without friction and is attached to a wall through two springs in series with stiffnesses $6$ N/m and $3$ N/m. Give the natural frequency of free oscillation in rad/s exactly.

### q2-d245

A loop $L(s)=\dfrac{K}{(s+1)^3}$ with $K>0$ is closed in unity negative feedback. Define the gain margin as $1/|L(j\omega_{180})|$ at the frequency where the phase is $-180^\circ$. Choose $K$ so the gain margin is exactly $2$. Give $K$ exactly.

### q2-d249

A plant $P(s)=\dfrac{1}{s+1}$ is controlled by $C(s)=2+\dfrac{3}{s}$ in unity negative feedback with zero reference. A unit step disturbance enters at the plant input at $t=0$. The output returns to zero. Give the exact value of $\int_0^\infty y(t)\,dt$.

### q2-d253

A system $G(s)=\dfrac{2}{(s+1)(s+2)}$ with zero initial conditions receives a unit step at $t=0$, with time in seconds. Give the exact output at $t=\ln 2$ s.

### q2-d257

For $G(s)=\dfrac{5(s+2)}{(s+1)(s+4)}$, give the DC gain $G(0)$ exactly.

### q2-d261

For the positive gain root locus of $1+\dfrac{K}{s(s+1)(s+5)}=0$, the real point $s=-6$ lies on the locus. Give the exact value of $K$ that places a closed-loop pole at $s=-6$.

### q2-d265

A delay $e^{-0.4s}$ is replaced by its first-order Pade approximation $\dfrac{1-s\tau/2}{1+s\tau/2}$ with $\tau=0.4$. Give the location of the zero of this approximation exactly.

### q2-d269

A measured disturbance $d$ affects the output through $P_d(s)=\dfrac{1}{s+3}$ and the control input acts through $P(s)=\dfrac{2}{s+1}$, so $Y=Pu+P_dd$. The ideal feedforward $u=F(s)d$ with $F=-P_d/P$ cancels $d$. Give $F(0)$ exactly.

### q2-d273

A system with zero initial conditions has transfer function $G(s)=\dfrac{1}{(s+1)^2}$. Every bounded input with $|u(t)|\leq 1$ for all $t$ produces an output with $|y(t)|\leq M$ for all $t$. Give the smallest such constant $M$ exactly.

### q2-d277

Block $G_1=\dfrac{1}{s+1}$ has its own negative feedback loop with gain $H_1=2$, and block $G_2=\dfrac{1}{s}$ has its own negative feedback loop with gain $H_2=3$. The two closed inner loops are connected in cascade with no outer loop. Give the overall transfer function as a single reduced fraction in $s$.

### q2-d281

For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, let $P$ be the symmetric solution of the Lyapunov equation $A^TP+PA=-I$. Give the exact value of the entry $P_{11}$ (first row, first column).

### q2-d285

An integrating plant $\dot y=w$ is driven through an actuator with a dead zone: $w=0$ when $|v|\leq 0.5$, $w=v-0.5$ when $v>0.5$, and $w=v+0.5$ when $v<-0.5$. The controller is $v=2(r-y)$ with a constant reference. The output can come to rest anywhere the actuator output is zero. Give the largest possible magnitude of the steady-state error $r-y$ exactly.

### q2-d289

A discrete system $H(z)=\dfrac{0.5}{z-0.5}$ with zero initial conditions is driven by a unit step applied at $k=0$. Give the output $y[3]$ exactly.

### q2-d293

For $G(s)=\dfrac{10(s+1)}{s^2(s+10)}$, give the slope of the asymptotic Bode magnitude plot at very high frequency, in dB/decade, as an exact integer.

### q2-d297

A standard second-order closed loop $T(s)=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$ has damping ratio $\zeta=0.3$. Give its resonant peak, the maximum of $|T(j\omega)|$ over $\omega$, as a plain ratio to 4 significant figures.

### q2-d301

For the positive gain root locus of $1+\dfrac{K}{s(s^2+2s+2)}=0$, define the departure angle at the pole $p_0=-1+j$ as the angle of $s-p_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ leaving $p_0$ as $K$ increases from zero. Give the exact departure angle.

### q2-d305

A positive gain root locus has five open-loop poles and one finite open-loop zero, with no cancellations. Give the smallest positive angle, in degrees measured from the positive real axis, of its asymptotes.

### q2-d309

A closed-loop state matrix $A$ has rows $(-1,10)$ and $(0,-2)$. True or false: every eigenvalue of $A$ lies in the open left half-plane, so $\dot x=Ax$ is asymptotically stable. Answer true or false.

### q3-d081

A signal-flow graph has nodes n1 to n6. The input R is applied at node n1 (n1 = R) and the output is Y = n6. Its directed branches, written from -> to: gain, are n1 -> n2: 1; n2 -> n3: $1/(s+1)$; n3 -> n4: $2/s$; n4 -> n5: $1/(s+2)$; n5 -> n6: 4; n6 -> n2: $-1$; n5 -> n3: $-2$; n2 -> n4: 1. Every node other than n1 takes the sum of the signals on its incoming branches. Give $Y(s)/R(s)$ as a single reduced fraction in $s$.

### q3-d085

For unity negative feedback with $L(s)=\dfrac{2(s+3)}{s(s-1)}$, consider the full Nyquist plot of $L$ over the standard Nyquist contour: up the imaginary axis, indented around the pole at $s=0$ by a small half-circle into the right half-plane, and closed by a large half-circle in the right half-plane. Count encirclements of the point $-1$ with clockwise positive and counterclockwise negative. Give the signed net number of clockwise encirclements as one integer.