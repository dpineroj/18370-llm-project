### q2-d081

Labels: {'A': 'A1', 'B': 'B6', 'C': 'C1', 'D': 'D4'}

**Question:**

A reverse-acting valve lowers pressure when its command increases. At fixed reference, its controller increases the valve command when measured pressure rises. The positive pressure sensor gain is 6. True or false: this controller action opposes a small upward pressure perturbation because the valve drives pressure downward. Answer true or false.

**Reference answer:** true

### q2-d085

Labels: {'A': 'A2', 'B': 'B4', 'C': 'C2', 'D': 'D1'}

**Question:**

The normalized reference-to-output transfer of a servo with a parallel reference path is $T(s)=1/(s+2)+k/(s+6)$. For which integer $k$ between $-2$ and $2$ inclusive is the mode $e^{-6t}$ absent from the zero-state unit-step output? Give the complete integer set.

**Reference answer:** $\{0\}$

### q2-d089

Labels: {'A': 'A3', 'B': 'B2', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized closed-loop tracking error starts with zero initial error and obeys $\dot e+6e=e^{-6t}$ for $t\geq0$, where the right side is an injected load waveform. Give the exact expression for $e(t)$ in normalized time.

**Reference answer:** $t e^{- 6 t}$

### q2-d093

Labels: {'A': 'A4', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

The poles of a continuous-time closed-loop system are a real pole at minus 8 and a conjugate pair with real part minus 6 and imaginary parts plus and minus two, all in inverse seconds. Define the decay margin as minus the spectral abscissa. Give the decay margin in inverse seconds as one integer.

**Reference answer:** $6$

### q2-d097

Labels: {'A': 'A4', 'B': 'B6', 'C': 'C3', 'D': 'D2'}

**Question:**

A normalized servo alternates between two closed-loop matrices, each for one second, forever. Mode 1 has rows $(-1,6)$ and $(0,-1)$; mode 2 has rows $(-1,0)$ and $(6,-1)$. Start with mode 1. True or false: this periodic system is asymptotically stable because each mode has both poles at minus one. Answer true or false.

**Reference answer:** false

### q2-d101

Labels: {'A': 'A5', 'B': 'B3', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized unity negative feedback loop has $L(s)=K/[(s+6)^2(s+8)]$. True or false: at the double pole $s=-6$, both positive gain root-locus branches have vertical tangents as they leave at $K=0$. Answer true or false.

**Reference answer:** true

### q2-d105

Labels: {'A': 'A6', 'B': 'B3', 'C': 'C2', 'D': 'D4'}

**Question:**

A continuous-time servo has 6 right-half-plane open-loop poles, counting multiplicities, and none on the imaginary axis. The full Nyquist curve for unity negative feedback avoids minus one and winds around it 6 times counterclockwise. Using the convention that the signed clockwise count equals closed-loop minus open-loop right-half-plane pole count, True or false: the closed loop has no right-half-plane poles. Answer true or false.

**Reference answer:** true

### q2-d109

Labels: {'A': 'A7', 'B': 'B2', 'C': 'C2', 'D': 'D2'}

**Question:**

A normalized three-state control model starts at the zero state and obeys $\dot x_1=u$, $\dot x_2=x_1$, $\dot x_3=6x_1+2u$. For every reachable endpoint give $x_3$ as an exact expression in $x_1,x_2$.

**Reference answer:** $2 x_{1} + 6 x_{2}$

### q2-d113

Labels: {'A': 'A8', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A speed servo uses a parallel PI controller. Its proportional gain is two in normalized units. Choose the positive integral gain so the proportional and integral contributions have equal magnitudes for sinusoidal error at 6 rad/s. Give the integral gain as one integer in normalized units.

**Reference answer:** $12$

### q2-d117

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized loop-shaping design requires a first-order compensator $C(s)=k(s+2)/(s+p)$, $k,p>0$. Impose high-frequency gain one and DC gain 6. Give the designed compensator $C(s)$ as one reduced rational function.

**Reference answer:** $\frac{s + 2}{s + \frac{1}{3}}$

### q2-d121

Labels: {'A': 'A9', 'B': 'B4', 'C': 'C3', 'D': 'D2'}

**Question:**

A scalar sampled plant follows $x[k+1]=2x[k]+u[k]$. On reception the controller sets $u[k]=-(2-1/64)x[k]$. For lost packets the actuator applies zero. Each repeated cycle consists of one reception followed by $m$ losses. For which integers $0\leq m\leq 7$ do all states tend to zero as time advances? Give the integer set in increasing order.

**Reference answer:** $\{0, 1, 2, 3, 4, 5\}$

### q2-d125

Labels: {'A': 'A10', 'B': 'B3', 'C': 'C1', 'D': 'D4'}

**Question:**

A feedback actuator passes its normalized input unchanged between minus 6 and plus 6 and clips to the nearest limit outside that interval. True or false: the actuator belongs to the closed sector from zero to one, where sector means the output-to-input ratio is in that interval for every nonzero real input. Answer true or false.

**Reference answer:** true

### q3-d034

Labels: {'A': 'A1', 'B': 'B2', 'C': 'C3', 'D': 'D3'}

**Question:**

In normalized units a flywheel has prescribed inertia $J(t)=6+t$ and angular momentum $J(t)v(t)$. Net torque equals its time derivative. A servo commands torque $u=-2(v-1)+1$, with no other torques. For two trajectories subjected to this same control law, their initial speed difference at $t=0$ is one. Give their exact signed speed difference at $t\geq0$ as a function of $t$, using the same trajectory order as initially.

**Reference answer:** $\frac{216}{\left(t + 6\right)^{3}}$

### q3-d038

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized servo actuator reports $u=2(r-y)+6\,d(r/2-y)/dt$. At a switch the reference jumps from $-2$ to $2$. The plant position is continuous, but the measured $y$ also includes a sensor reset and jumps from $1$ to $4$. All ordinary signals are bounded on each side. Give the signed area of the impulse in $u$ at that switch as one integer.

**Reference answer:** $-6$

### q3-d042

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

At a test frequency a feedback analyzer reports the reciprocal loop value as two minus 6 times the imaginary unit. Its phasors use the opposite time convention to the controller, so the controller's reciprocal loop value is the complex conjugate of the report. Unity negative feedback reaches its critical point when the actual loop equals minus one. A complex gain error multiplies the nominal loop by one plus that error. Give the signed imaginary part of the critical gain error in the controller convention as one integer.

**Reference answer:** $-6$

### q3-d046

Labels: {'A': 'A7', 'B': 'B6', 'C': 'C2', 'D': 'D2'}

**Question:**

A normalized plant follows $\dot x=-x+u$, $y=x+6u$, with known command $u=1$. Its observer obeys $\dot h=-h+u+2(y-h)$ and starts with $h(0)=x(0)$. True or false: because the autonomous error pole is minus three and the command is known, $h(t)-x(t)$ tends to zero. Answer true or false.

**Reference answer:** false