### q2-d226

Two disks with inertias $J_1=1$ and $J_2=3$ are joined by a shaft of torsional stiffness $k=12$ and spin freely with no other torques: $J_1\ddot\theta_1=-k(\theta_1-\theta_2)$ and $J_2\ddot\theta_2=k(\theta_1-\theta_2)$, in normalized units. Besides the rigid-body motion there is one oscillatory mode. Give its natural frequency in rad/s exactly.

### q2-d242

A system $G(s)=\dfrac{s+3}{s+1}$ with zero initial state receives a unit step. Report the ordered pair $(y(0^+),\,y(\infty))$. Give exact values.

### q2-d246

A system $G(s)=\dfrac{1-s}{(s+1)^2}$ with zero initial conditions receives a unit step. Its output first dips below zero before rising to $1$. Give the exact minimum value of the output.

### q2-d250

A servo has closed-loop transfer function $T(s)=\dfrac{5}{s^2+2s+5}$ with time in seconds and zero initial conditions. For a unit step, give the exact time at which the output first reaches its final value.

### q2-d254

A sampled loop with period $T=0.1$ s has $L(z)=\dfrac{0.5}{z-1}$ in unity negative feedback. The reference is the sampled unit ramp $r[k]=kT$ (one unit per second). Give the steady-state error exactly.

### q2-d258

A zero-order hold with period $T=0.02$ s is approximated as a pure half-sample delay $e^{-sT/2}$. Give the phase lag it adds at $10$ rad/s, in degrees, to 4 significant figures.

### q2-d262

Write $G(s)=\dfrac{8}{2s+4}$ in the form $\dfrac{K}{\tau s+1}$. Report the ordered pair $(K,\tau)$ with $\tau$ in seconds. Give exact values.

### q2-d266

Call a stable rational transfer function minimum phase when all its poles and zeros lie in the open left half-plane. True or false: $G(s)=\dfrac{s-2}{(s+1)(s+3)}$ is minimum phase because both of its poles are in the open left half-plane. Answer true or false.

### q2-d270

Blocks $G_1=\dfrac{1}{s+1}$ and $G_2=\dfrac{2}{s+3}$ are connected in parallel (their outputs add), and the sum drives $G_3=\dfrac{1}{s}$ in series. Give the overall transfer function as a single reduced fraction in $s$.

### q2-d274

A stable system has $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(-1,0)$ and $(1,-2)$, $B=(1,0)^T$ and $C=(0,1)$. Give its DC gain exactly.

### q2-d278

An unstable process obeys $\ddot x+2\dot x-3x=u$, and position feedback $u=-kx$ is applied. Find the infimum of the gains $k$ for which the closed loop is asymptotically stable. Give the exact value.

### q2-d282

A DC motor has armature resistance $2\ \Omega$, armature inductance $0.5$ H and torque constant $0.1$ N m/A, and is driven by a constant $12$ V supply. Its armature equation is $L\,di/dt=V-Ri-K\omega$ and its torque is $\tau=Ki$. With the shaft held at stall ($\omega=0$), give the steady torque in N m exactly.

### q2-d286

An unforced nonlinear system obeys $\dot x=x-x^3$. How many equilibria does it have on the real line? Give one integer.

### q2-d290

A system matrix $A$ has rows $(1,2)$ and $(3,4)$. After a change of coordinates $z=T^{-1}x$ with an invertible $T$, the new system matrix is $T^{-1}AT$. Give $\det(T^{-1}AT)$ exactly.

### q2-d294

A compensator is $C(s)=\dfrac{10(s+1)}{s+10}$. Give its high-frequency gain, the limit of $|C(j\omega)|$ as $\omega\to\infty$, as an exact number.

### q2-d298

For the positive gain root locus of $1+K\,\dfrac{s^2+4s+8}{s(s+4)}=0$, define the arrival angle at the zero $z_0=-2+2j$ as the angle of $s-z_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ approaching $z_0$ as $K\to\infty$. Give the exact arrival angle.

### q2-d302

Consider the negative gain root locus of $1+K\,\dfrac{s+1}{s(s+3)}=0$ with $K<0$. True or false: the real point $s=-2$ lies on this negative gain locus. Answer true or false.

### q2-d306

A unity negative feedback loop has $L(s)=\dfrac{K(s+1)}{s(s+2)}$. True or false: the closed loop is asymptotically stable for every positive gain $K>0$. Answer true or false.

### q2-d310

A loop $P(s)=\dfrac{4}{s(s+2)}$ is augmented with the lag compensator $C(s)=\dfrac{s+0.1}{s+0.01}$, so $L=CP$. Give the velocity error constant $K_v=\lim_{s\to 0} sL(s)$ exactly.

### q3-d082

A plant is known to have the form $G(s)=\dfrac{K}{s(s+a)}$ with positive constants $K$ and $a$. Two points read exactly off its Bode magnitude plot are $|G(j1)|=2\sqrt{5}$ and $|G(j2)|=5\sqrt{2}/4$, with frequencies in rad/s. Report the ordered pair $(K,a)$. Give exact values.

### q3-d086

Consider the positive gain root locus of $1+K\,\dfrac{(s+1)^2}{s^3(s+10)}=0$, $K>0$. For small $K$ some closed-loop poles lie in the right half-plane, and the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered pair $(a,b)$ with $a=K^*$ and $b>0$ the frequency in rad/s at which branches cross the imaginary axis when $K=K^*$. Give exact values.