### q2-d237

A series RLC circuit with $R=2\ \Omega$, $L=1$ H and $C=0.25$ F is driven by a source voltage $v_s$, and the output is the capacitor voltage $v_C$. Writing $V_C/V_s=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$, report the ordered pair $(\omega_n,\zeta)$ with $\omega_n$ in rad/s. Give exact values.

### q2-d244

A system $G(s)=\dfrac{1}{s+2}$ has impulse response $h(t)$. Give the exact value of $\int_0^\infty h(t)^2\,dt$.

### q2-d248

A PI controller is written $C(s)=K_p\left(1+\dfrac{1}{T_i s}\right)$ with gain $K_p=2$ and reset time $T_i=0.5$ s. Give the location of its zero in the $s$-plane exactly.

### q2-d252

A continuous closed-loop pole at $s=-2$ is sampled with period $T$, so it maps to $z=e^{sT}$. Choose the sampling period so the discrete pole is $e^{-0.2}$. Give $T$ in seconds exactly.

### q2-d256

A cart obeys $\ddot x=u$ with state $(x,\dot x)$. It is discretized with a zero-order hold and period $T=0.2$ s, giving $x[k+1]=A_dx[k]+B_du[k]$. Give the first entry of $B_d$ exactly.

### q2-d260

A stable discrete system has $H(z)=\dfrac{z+1}{z^2-0.5z}$. Give the exact sum $\sum_{k=0}^{\infty}h[k]$ of its impulse response.

### q2-d264

A plant $P(s)=\dfrac{1}{s+2}$ is controlled by $C(s)=\dfrac{4}{s}$ in unity negative feedback, and a disturbance $d$ adds at the plant input. With the reference at zero, give $Y(s)/D(s)$ as a single reduced fraction in $s$.

### q2-d268

A system with zero initial conditions obeys $\ddot y+3\dot y+2y=\dot u+4u$. Its transfer function $Y(s)/U(s)$ has one finite zero. Give it exactly.

### q2-d272

A forward path $G(s)=\dfrac{10}{s(s+2)}$ is closed by negative feedback through a sensor $H(s)=\dfrac{1}{s+5}$. Give the closed-loop characteristic polynomial as a monic polynomial in $s$.

### q2-d276

A scalar sampled system obeys $x[k+1]=\frac{1}{2}x[k]$. Its quadratic Lyapunov function $V=Px^2$ satisfies the discrete Lyapunov equation $aPa-P=-1$ with $a=\frac{1}{2}$. Give the exact value of $P$.

### q2-d280

A pure integrator has transfer function $G(s)=1/s$ and impulse response $h(t)=1$ for $t\geq 0$. True or false: the integrator is BIBO stable because its impulse response is bounded. Answer true or false.

### q2-d284

A stable minimum phase first-order system with positive DC gain has an asymptotic Bode magnitude plot that is flat at $20$ dB below $2$ rad/s and falls at $-20$ dB/decade above $2$ rad/s. Give its transfer function $G(s)$ exactly.

### q2-d288

A digital controller computes $y[k]=0.6\,y[k-1]+0.2\,u[k]+0.4\,u[k-1]$ with zero initial conditions. Give its transfer function $Y(z)/U(z)$ as a single ratio of polynomials in $z$.

### q2-d292

A pure time delay of $0.1$ s has transfer function $e^{-0.1s}$. Give its phase at $10$ rad/s in degrees, taking the value in $(-180,180]$, to 4 significant figures.

### q2-d296

A unity negative feedback loop has $L(s)=\dfrac{100}{(s+1)(s+2)(s+3)}$, which has no open-loop right half-plane poles. Give the net number of clockwise encirclements of the point $-1$ by the Nyquist plot of $L$ over the full Nyquist contour.

### q2-d300

A negative gain root locus ($K<0$) has three open-loop poles and no finite zeros. Give the smallest positive angle, in degrees measured from the positive real axis, of its asymptotes.

### q2-d304

A unity negative feedback loop has $L(s)=\dfrac{K}{s(s+2)(s+5)}$. With $K=10$, give the exact sum of the three closed-loop poles.

### q2-d308

A closed loop has characteristic polynomial $s^2+(k-1)s+(2-k)$ with real gain $k$. The loop is asymptotically stable exactly for $k$ in an open interval $(a,b)$. Report the ordered pair $(a,b)$ exactly.

### q2-d312

An integrator controller $K/s$ with $K>0$ must have magnitude $0$ dB at $10$ rad/s. Give the exact gain $K$.

### q3-d084

A plotted unit-step response of a stable underdamped second-order system with no zeros and unit DC gain starts at zero, rises, and reaches its first and largest maximum $y=1.25$ at $t=0.5$ s before settling to $1$. Find the undamped natural frequency $\omega_n$ in rad/s. Give it to 4 significant figures.