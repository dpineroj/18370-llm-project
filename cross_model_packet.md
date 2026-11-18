# Independent review packet

Problem statements only; no proposed answers.

## 1.3.easy

Source: problems/easy/03.md; page 1

Figure notes: Two parts. Left: a block diagram with two identical blocks each labeled $S$, one above the other. Each has an input arrow entering from the left. The outputs of both blocks feed a summing junction (circle with $\Sigma$) with no signs marked, whose output exits to the right. Right: an op-amp circuit. Input terminal $v_1$ on the left connects to two branches. Upper branch: resistor $R_1$ to the inverting (−) input of an upper op-amp whose non-inverting (+) input is grounded; feedback from the op-amp output back to the inverting input through $R_2$ in parallel with capacitor $C_2$; the op-amp output goes through $R_3$ to the output node $v_2$. Lower branch: identical, resistor $R_1$ to the inverting (−) input of a lower op-amp, feedback $R_2$ in parallel with $C_2$, output through $R_3$ to the same node $v_2$. Caption: "Figure 7.2: An unobservable system. Two identical subsystems have outputs that add together. The individual states cannot be distinguished from their combined output."

Show that the system depicted in Figure 7.2 is not observable.

## 1.7.easy

Source: problems/easy/07.md; page 3

Figure notes: Block diagram with two dashed boxes, "Controller" (left) and "Process" (right). Signal $r$ enters block $F(s)$; its output goes to a summing junction $\Sigma$ together with the output of a block labeled $-1$ whose input is $y$ (fed back from the far right). The summing junction output is $e$, which enters $C(s)$; its output is $u$, which leaves the controller box. In the process box, $u$ enters a summing junction $\Sigma$ with disturbance $d$ entering from above; the sum is $\nu$, which enters $P(s)$; its output is $\eta$, which enters a summing junction $\Sigma$ with noise $n$ from above; the sum is $y$, which exits to the right and is also fed back to the $-1$ block. No minus signs are marked on any summing junction; the sign inversion is the explicit $-1$ block. Implied equations: $e = F r - y$, $u = C e$, $\nu = u + d$, $\eta = P \nu$, $y = \eta + n$. The signal between the disturbance junction and $P(s)$ is the Greek letter $\nu$ (nu); confirmed at 1200 DPI against the embedded figure (it can be misread as Latin v). Caption: "Figure 11.1: A basic feedback loop with feedback controller C and feedforward block F. The inputs are reference r, load disturbance d, and measurement noise n; the process output is η and the control signal is u."

Consider the system in Figure 11.1. Give all signal pairs that are related by the transfer functions

$$
\frac{1}{1 + PC}, \qquad \frac{P}{1 + PC}, \qquad \frac{C}{1 + PC}, \qquad \frac{PC}{1 + PC}.
$$

For each input-output transfer function, set all other independent inputs to zero.

## 1.2.medium

Source: problems/medium/02.md; page 4

Figure notes:

True or false: Can the Bode phase plot be uniquely constructed from the Bode magnitude plot alone for a stable, minimum-phase transfer function?

## 1.14.medium

Source: problems/medium/14.md; page 7

Figure notes:

Let $P(s) = 4(s - 2)/(s + 1)^2$ be controlled in unity negative feedback by a proper controller, with internal stability and $S = 1/(1 + PC)$. Suppose $\|S\|_\infty = 1.5$. Give a strictly positive lower bound on

$$
m = \max_{0 \le \omega \le 0.1} |S(j\omega)|.
$$

You may use the interpolation condition $S(2) = 1$ and the Poisson-Jensen inequality for a stable rational $S$:

$$
\log|S(a)| \le \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{a}{a^2 + \omega^2} \log|S(j\omega)|\, d\omega, \qquad a > 0.
$$

## 1.22.medium

Source: problems/medium/22.md; page 10

Figure notes:

(Electric generator) A generator connected to a strong grid satisfies

$$
J\ddot{\varphi} = P_m - \frac{EV}{X} \sin\varphi,
$$

where $J, E, V, X > 0$ and $P_m$ is constant. Introduce dimensionless time and a dimensionless mechanical-power parameter to put the equation in the form

$$
\frac{d^2\varphi}{d\tau^2} = \mu - \sin\varphi.
$$

Explain the analogy with a pendulum driven by a constant external torque. State how $\tau$ and $\mu$ depend on the physical parameters.

## 1.23.medium

Source: problems/medium/23.md; page 10

Figure notes: A block labeled "Motor" with an input arrow labeled $I$ entering from the left. A shaft leaves the motor to the right and carries a first disk (inertia $J_1$) with angle $\varphi_1$ marked above it and angular velocity $\omega_1$ marked by a curved arrow at the shaft to its left. A coiled torsional spring connects the first disk to a second disk (inertia $J_2$) with angle $\varphi_2$ marked above it and angular velocity $\omega_2$ marked by a curved arrow on the shaft to its right. Caption: "Motor drive: two inertias coupled by a flexible shaft."

(Motor drive) Consider a motor driving two masses connected by a torsional spring, as shown below.

The motor delivers torque proportional to current. The dynamics are

$$
J_1 \frac{d^2\varphi_1}{dt^2} + c\left(\frac{d\varphi_1}{dt} - \frac{d\varphi_2}{dt}\right) + k(\varphi_1 - \varphi_2) = k_I I,
$$

$$
J_2 \frac{d^2\varphi_2}{dt^2} + c\left(\frac{d\varphi_2}{dt} - \frac{d\varphi_1}{dt}\right) + k(\varphi_2 - \varphi_1) = T_d.
$$

Similar equations arise for robots with flexible arms and for DVD and optical disk drives. Derive a state-space model using the normalized state variables

$$
x_1 = \varphi_1, \quad x_2 = \varphi_2, \quad x_3 = \omega_1/\omega_0, \quad x_4 = \omega_2/\omega_0,
$$

$$
\omega_0 = \sqrt{\frac{k(J_1 + J_2)}{J_1 J_2}},
$$

where $\omega_0$ is the undamped natural frequency when the control signal is zero.

Here $\omega_i = d\varphi_i/dt$; the inputs are motor current $I$ and disturbance torque $T_d$.

## 1.29.medium

Source: problems/medium/29.md; page 12

Figure notes:

(Impulse response and convolution) Let $u$ be a causal, locally integrable input, extended by zero for negative time. Interpret $\delta$ as the Dirac distribution, with the usual causal-convolution convention. Show that

$$
u(t) = \int_{-\infty}^{\infty} \delta(t - \tau) u(\tau)\, d\tau.
$$

Use this identity, linearity, and time invariance to derive the zero-state response

$$
y(t) = \int_0^t h(t - \tau) u(\tau)\, d\tau, \qquad t > 0,
$$

where $h$ is the causal impulse response of the system.

## 1.31.medium

Source: problems/medium/31.md; page 13

Figure notes:

(Keynesian economics) Consider the discrete-time macroeconomic model

$$
\begin{bmatrix} C[t+1] \\ I[t+1] \end{bmatrix} = \begin{bmatrix} a & a \\ ab - b & ab \end{bmatrix} [\, C[t] \quad I[t] \,]^T + [\, a \quad ab \,]^T G[t],
$$

$$
Y[t] = C[t] + I[t] + G[t].
$$

Determine the eigenvalues of the dynamics matrix. When do they have magnitude less than 1? Assume equilibrium with constant consumption $C$, investment $I$, and government expenditure $G$. Explore what happens when government expenditure increases by 10%. Use $a = 0.25$ and $b = 0.5$.

## 1.35.medium

Source: problems/medium/35.md; page 14

Figure notes: Two parts. Left: a cart of mass $M$ on wheels on a horizontal surface, pushed by a horizontal force $F$ from the left; its position $p$ is measured from a fixed reference line to a dashed vertical line through the cart's center. Two identical inverted pendula are hinged to the top of the cart, each a rod of length $l$ with a point mass $m$ at the top; the left one makes angle $\theta_1$ with the vertical and the right one angle $\theta_2$ with the vertical (dashed vertical reference lines at each hinge). Right: a block diagram in which one input line splits into two identical blocks each labeled $S$ (one above the other), each with its own output arrow to the right; the outputs are not combined. Caption: "Figure 6.3: An unreachable system. The two identical pendula are affected by the same input, so their states cannot be controlled arbitrarily."

(Unreachable systems) Consider the system shown in Figure 6.3. Write the dynamics of the two subsystems as

$$
\frac{dx}{dt} = Ax + Bu, \qquad \frac{dz}{dt} = Az + Bu.
$$

If $x$ and $z$ have the same initial condition, they will always have the same state regardless of the input. Show that this violates the definition of reachability and that the reachability matrix $W_r$ is not full rank.

## 1.47.medium

Source: problems/medium/47.md; page 18

Figure notes: Block diagram (same structure as Figure 11.1, without the dashed boxes). Signal $r$ enters block $F(s)$; its output goes to a summing junction $\Sigma$ whose other input comes from below, from the output of a block labeled $-1$. The junction output is $e$, which enters $C(s)$; its output is $u$, which enters a summing junction $\Sigma$ with $d$ entering from above; the sum is $\nu$, which enters $P(s)$; its output is $\eta$, which enters a summing junction $\Sigma$ with $n$ entering from above; the sum is $y$, which exits to the right and is fed back along the bottom into the $-1$ block. No signs are marked on the summing junctions; the sign inversion is the explicit $-1$ block. Implied equations: $e = F r - y$, $u = C e$, $\nu = u + d$, $\eta = P \nu$, $y = \eta + n$. The signal between the disturbance junction and $P(s)$ is the Greek letter $\nu$ (nu); confirmed at 1200 DPI against the embedded figure (it can be misread as Latin v). Caption: "Figure 8.7: Feedback system with reference r, process disturbance d, and measurement noise n."

Using block-diagram algebra, show that the transfer functions from $d$ to $y$ and $n$ to $y$ in Figure 8.7 are

$$
G_{yd} = \frac{P}{1 + PC}, \qquad G_{yn} = \frac{1}{1 + PC}.
$$

## 1.51.medium

Source: problems/medium/51.md; page 19

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

(Atomic force microscope) In tapping mode, cantilever vibrations decay as $\exp(-\zeta\omega_0 t)$, where $\zeta$ is damping ratio and $\omega_0$ the undamped natural frequency. Model the cantilever by

$$
G(s) = \frac{a}{s + a}, \qquad a = \zeta\omega_0.
$$

The averaging process is

$$
y(t) = \frac{1}{\tau} \int_{t-\tau}^{t} u(v)\, dv,
$$

where $\tau$ is a multiple $n$ of the oscillation period $2\pi/\omega_0$. Neglect the much faster piezo-scanner dynamics. The complete model is

$$
P(s) = \frac{a(1 - e^{-s\tau})}{s\tau(s + a)}.
$$

In unity negative feedback with proportional controller $K > 0$, express the Nyquist curve and first stability-boundary gain in terms of the dimensionless product $z = a\tau$. An implicitly defined phase-crossover root is acceptable. For a numerical Nyquist plot and numerical gain value, use $a = 1$ per second and $\tau = 1$ second. Identify the first positive phase-crossover frequency. Both the symbolic and specified numerical parts are required.

Assume $a > 0$ and $\tau > 0$.

## 1.56.medium

Source: problems/medium/56.md; page 21

Figure notes: Two block diagrams side by side. (a) "PID using error feedback": $r$ enters a summing junction $\Sigma$ whose other input comes from below, from a block labeled $-1$ fed by $y$. The junction output is $e$, which branches into three parallel blocks inside a dashed box labeled "Controller": $k_i/s$ (top), $k_p$ (middle), $k_d s$ (bottom). Their outputs enter a second summing junction $\Sigma$ whose output is $u$, which enters $P(s)$; its output is $y$, which exits right and is fed back through the $-1$ block. Implied: $e = r - y$, $u = (k_p + k_i/s + k_d s) e$, $y = P u$. (b) "PID using two degrees of freedom": $r$ enters a summing junction $\Sigma$ whose other input comes from below; its output enters only the $k_i/s$ block. The feedback signal from the $-1$ block (fed by $y$) goes up into that summing junction and also branches right into the $k_p$ block and the $k_d s$ block. The outputs of $k_i/s$, $k_p$ and $k_d s$ enter a second summing junction $\Sigma$ whose output is $u$, which enters $P(s)$; its output is $y$. The whole controller is in a dashed box labeled "Controller". No signs are marked on the summing junctions. Implied: $u = (k_i/s)(r - y) - k_p y - k_d s y$, $y = P u$. Caption: "Figure 10.1: Ideal PID control using error feedback (a) and two degrees of freedom (b)."

*Computational exercise: plotting or simulation software may be used.*

(Ideal PID controllers) Consider the systems in Figure 10.1, with $P(s) = b/(s + a)$. Show that the transfer functions from $r$ to $y$ are

$$
\text{(a)} \quad G_{yr}(s) = \frac{b k_d s^2 + b k_p s + b k_i}{(1 + b k_d) s^2 + (a + b k_p) s + b k_i},
$$

$$
\text{(b)} \quad G_{yr}(s) = \frac{b k_i}{(1 + b k_d) s^2 + (a + b k_p) s + b k_i}.
$$

Choose parameters and compare the step responses.

## 1.59.medium

Source: problems/medium/59.md; page 23

Figure notes: Two figures. Figure 11.1: block diagram with two dashed boxes, "Controller" (left) and "Process" (right). Signal $r$ enters block $F(s)$; its output goes to a summing junction $\Sigma$ whose other input comes from below, from a block labeled $-1$ whose input is $y$ (fed back from the far right, labeled $y$ at the box boundary). The junction output is $e$, which enters $C(s)$; its output is $u$, which leaves the controller box and enters a summing junction $\Sigma$ with $d$ entering from above; the sum is $\nu$, which enters $P(s)$; its output is $\eta$, which enters a summing junction $\Sigma$ with $n$ entering from above; the sum is $y$, which exits right and is fed back to the $-1$ block. No signs are marked on the summing junctions; the sign inversion is the explicit $-1$ block. Implied equations: $e = F r - y$, $u = C e$, $\nu = u + d$, $\eta = P \nu$, $y = \eta + n$. Caption: "Figure 11.1: Basic feedback loop with two degrees of freedom." Figure 11.2: a block $\mathcal{P}$ with two inputs on the left, $w$ (top) and $u$ (bottom), and two outputs on the right, $z$ (top) and $y$ (bottom); $y$ is fed back through a block $\mathcal{C}$ (below) whose output is $u$. Caption: "Figure 11.2: General feedback representation. The process inputs u and w are control and other external signals; y is the measured output and z the outputs of interest." Note on symbols: in the problem text the second output of interest prints as an italic $v$ that is indistinguishable from Latin v at 1200 DPI, while the figure labels the signal entering $P(s)$ with Greek $\nu$; the text's $v$ refers to that figure signal ($\nu = u + d$). The block names in Figure 11.2 are calligraphic $\mathcal{P}$ and $\mathcal{C}$; the problem text writes them as italic $P$ and $C$.

(Equivalence of Figures 11.1 and 11.2) In Figure 11.1 let the outputs of interest be $z = (\eta, v)$ and major disturbances $w = (n, d)$. Show that the system can be represented by Figure 11.2 and give the matrix transfer functions $P$ and $C$. Verify that the entries of the closed-loop transfer function $H_{zw}$ are the Gang of Four.

## 1.60.medium

Source: problems/medium/60.md; page 23

Figure notes:

Consider the spring-mass system with transfer function

$$
P(s) = \frac{1}{ms^2 + cs + k}.
$$

Design a feedforward compensator giving a response with critical damping ($\zeta = 1$).

Use a cascade feedforward compensator $F(s)$, so the reference-to-output transfer function is $P(s)F(s)$. Assume $m, c, k > 0$.

## 1.61.medium

Source: problems/medium/61.md; page 24

Figure notes: Figure 11.1, identical to the one in Medium 59: block diagram with dashed "Controller" and "Process" boxes. $r \to F(s) \to \Sigma$ (other input from a $-1$ block fed by $y$) $\to e \to C(s) \to u \to \Sigma$ (with $d$ from above) $\to \nu \to P(s) \to \eta \to \Sigma$ (with $n$ from above) $\to y$, which exits right and is fed back to the $-1$ block. No signs on summing junctions; sign inversion by the explicit $-1$ block. Implied equations: $e = F r - y$, $u = C e$, $\nu = u + d$, $\eta = P \nu$, $y = \eta + n$. Caption: "Figure 11.1: Basic feedback loop with two degrees of freedom."

(Sensitivity of feedback and feedforward) For Figure 11.1 let $G_{yr}$ relate the measured signal $y$ to reference $r$. Show that its sensitivities to $F$ and $C$ are

$$
\frac{dG_{yr}}{dF} = \frac{CP}{1 + PC}, \qquad \frac{dG_{yr}}{dC} = \frac{FP}{(1 + PC)^2} = \frac{G_{yr} S}{C}.
$$

## 1.63.medium

Source: problems/medium/63.md; page 24

Figure notes:

(Disturbance reduction through feedback) An output has been measured to estimate potential disturbance attenuation by feedback. An analysis shows that a closed-loop system can be designed with sensitivity

$$
S(s) = \frac{s}{s^2 + s + 1}.
$$

Estimate the possible disturbance reduction for measured disturbance

$$
y(t) = 5\sin(0.1t) + 3\sin(0.17t) + 0.5\cos(0.9t) + 0.1t.
$$

## 1.9.hard

Source: problems/hard/09.md; page 28

Figure notes:

(Robust stability under real parameter variation) For $C(s) = 10$ and plant $1/(s - a)$:

(a) Find the range of $a$ for internal stability.

(b) Treat $a$ as a perturbation with nominal plant $P(s) = 1/s$, apply robust stability theory, and compare with (a).

(c) Repeat with nominal plant $P(s) = 1/(s + 100)$.

## 1.17.hard

Source: problems/hard/17.md; page 30

Figure notes:

Compute a stable, stabilizing controller for

$$
P(s) = \frac{(s - 1)(s^2 + s + 1)}{(s - 2)(s - 3)(s + 1)^2}.
$$

Use unity negative feedback and require the controller to be proper.

## 1.18.hard

Source: problems/hard/18.md; page 30

Figure notes:

True or false: For every minimal, strictly proper real-rational plant $P$ that admits internal stabilization and for every $\delta > 1$, there is a proper internally stabilizing unity-feedback controller with $\|T\|_\infty < \delta$, where $T = PC/(1 + PC)$. Give a proof or a concrete counterexample. In constructing a counterexample, you may use that a stable $T$ with a positive real zero $z$ and interpolation value $T(p) = 1$ at a distinct positive real $p$ satisfies $\|T\|_\infty \ge (p + z)/|p - z|$.

## 1.19.hard

Source: problems/hard/19.md; page 30

Figure notes:

Let $P$ and a nonzero weight $W_1$ be fixed stable proper transfer functions with finite H-infinity norms. Let a proper controller internally stabilize unity negative feedback, and define

$$
S = \frac{1}{1 + PC}, \qquad \epsilon = \|W_1 S\|_\infty, \qquad \delta = \|CS\|_\infty.
$$

Using $S + PCS = 1$, derive an inequality involving $\epsilon$, $\delta$, $\|W_1\|_\infty$, and $\|W_1 P\|_\infty$. Show that $\epsilon$ and $\delta$ cannot both tend to zero with $P$, $W_1$ fixed.

## 1.20.hard

Source: problems/hard/20.md; page 31

Figure notes:

Fix a frequency $\omega$ at which $P(i\omega)$ is finite and nonzero. In unity negative feedback, let $S = 1/(1 + PC)$ and $0 < \epsilon = |S(i\omega)| < 1$. Derive a lower bound for $|C(i\omega)|$ in terms of $\epsilon$ and $|P(i\omega)|$. Show that the bound diverges as $\epsilon \to 0$ while the plant and frequency remain fixed.

## 1.21.hard

Source: problems/hard/21.md; page 31

Figure notes:

Solve the model-matching problem

$$
\min_{Q \in RH_\infty} \|T_1 - T_2 Q\|_\infty, \qquad T_1(s) = \frac{s}{s + 10}, \qquad T_2(s) = \frac{s - 1}{s^2 + s + 1}.
$$

Here $RH_\infty$ consists of proper real-rational transfer functions with poles in the open left half-plane. State the optimal value, exhibit an admissible minimizer, and justify the lower bound using high-frequency behavior.

## 1.22.hard

Source: problems/hard/22.md; page 31

Figure notes:

Let $\mathcal{S}_c$ be the proper complex-rational functions analytic and bounded on the closed right half-plane. Find the smallest $\gamma$ for which some $G \in \mathcal{S}_c$ satisfies

$$
\|G\|_\infty \le \gamma, \qquad G(1) = 2, \qquad G(2) = 10.
$$

You may use the Nevanlinna-Pick criterion: interpolation at $s_i$ with values $w_i$ is possible if and only if the Hermitian matrix with entries

$$
\Pi_{ij}(\gamma) = \frac{\gamma^2 - w_i \overline{w_j}}{s_i + \overline{s_j}}
$$

is positive semidefinite. Exhibit an extremal rational interpolant or give a constructive formula for one.

## 1.23.hard

Source: problems/hard/23.md; page 31

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

For $P(s) = (s - 1)(s - 2)/(s + 1)^3$ and $W_1(s) = a/(100s + 1)$, choose $a \ge 1$ and a proper controller $C$ such that unity negative feedback is internally stable and

$$
\|W_1 S\|_\infty < 1, \qquad S = 1/(1 + PC).
$$

You are free to choose $a$ subject to $a \ge 1$; maximizing it is not required. A zero controller is therefore not a feasible solution. Give a concrete feasible design, verify the weighted-sensitivity bound, and sketch the Bode magnitudes of $S$, $W_1$, $CS$.

## 1.24.hard

Source: problems/hard/24.md; page 32

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

For $P(s) = (s - 1)/[(s - 2)(s + 1)]$ and $W_1(s) = a/(100s + 1)$, choose a positive $a$ and a proper controller $C$ that internally stabilizes unity negative feedback and gives $\|W_1 S\|_\infty < 1$. Maximizing $a$ is not required. Give a concrete design and sketch the Bode magnitudes of $S$, $W_1$, $CS$. The controller need not be stable in open loop.

## 1.25.hard

Source: problems/hard/25.md; page 32

Figure notes:

Let $P(s) = 1/(s - 1)$ and

$$
W_2(s) = \frac{as}{0.01s + 1}, \qquad P_\Delta = P(1 + W_2\Delta), \qquad \|\Delta\|_\infty \le 1,
$$

where $a > 0$ and $\Delta$ ranges over stable proper complex-rational transfer functions. Use proper real-rational controllers in unity negative feedback. Determine the supremum of $a$ for which nominal internal stability and $\|W_2 T\|_\infty < 1$ can be achieved. Distinguish a supremum from an attained maximum. Design a controller for at least one smaller positive $a$. You may use $T(1) = 1$ and the maximum-modulus theorem.

## 1.26.hard

Source: problems/hard/26.md; page 32

Figure notes:

Show that

$$
\|\, |W_1 S| + |W_2 T| \,\|_\infty < 1
$$

implies

$$
\|\, |W_1 S|^2 + |W_2 T|^2 \,\|_\infty < 1.
$$

## 1.27.hard

Source: problems/hard/27.md; page 32

Figure notes:

(Least-squares identification) A scalar state satisfies

$$
\dot{x}(t) = \sum_{j=1}^{M} \alpha_j f_j(x(t)),
$$

where the functions $f_j$ are known and the parameters are constant. At $N > M$ sample times, both $x(t_i)$ and $\dot{x}(t_i)$ are measured. Define $H_{ij} = f_j(x(t_i))$ and $b_i = \dot{x}(t_i)$, and assume $H$ has full column rank. Derive the unique least-squares parameter estimate and show that it recovers the parameters from exact data. Explain why having more samples than parameters does not by itself imply identifiability.

## 1.28.hard

Source: problems/hard/28.md; page 33

Figure notes:

(Lyapunov functions) Consider

$$
\frac{dx_1}{dt} = -a x_1, \qquad \frac{dx_2}{dt} = -b x_1 - c x_2,
$$

with $a, b, c > 0$. Investigate whether the following functions are Lyapunov functions, giving any conditions that must hold:

$$
V_1(x) = \frac{1}{2} x_1^2 + \frac{1}{2} x_2^2,
$$

$$
V_2(x) = \frac{1}{2} x_1^2 + \frac{1}{2}\left(x_2 + \frac{b}{c - a} x_1\right)^2.
$$

## 1.29.hard

Source: problems/hard/29.md; page 33

Figure notes:

(Lyapunov equation) For a given symmetric positive-definite matrix $Q$, show that

$$
A^T P + P A = -Q
$$

always has a solution $P$ if all eigenvalues of $A$ lie in the open left half-plane. Hint: Use linearity in $P$ and start with distinct eigenvalues of $A$.

## 1.30.hard

Source: problems/hard/30.md; page 33

Figure notes:

(Discrete-time Lyapunov theorem) Consider $x[k + 1] = f(x[k])$, where $f$ is continuously differentiable near the equilibrium $f(0) = 0$. Suppose a smooth positive-definite function $V$ on a neighborhood of zero has

$$
V(f(x)) - V(x) < 0 \quad (x \ne 0), \qquad V(0) = 0,
$$

where these conditions hold on a sufficiently small neighborhood on which both arguments are defined. Prove local asymptotic stability of the origin. Use a small compact sublevel set and justify its forward invariance.

## 1.31.hard

Source: problems/hard/31.md; page 34

Figure notes: Two circuit diagrams. Top (oscillator): three inverting op-amp stages in a ring, every + input grounded. Stage 1 (left): inverting node fed by $R_2$ from $v_1$ (a wire from the $v_1$ output runs along the top of the drawing back to the left), by $R_{22}$ from the output of a multiplier, and by capacitor $C_2$ from the stage output $v_2$; the multiplier inputs are $a_e$ and $v_2$. Stage 2 (middle): $v_2$ through $R_3$ into the inverting node, feedback resistor $R_4$, output $v_3$. Stage 3 (right): $v_3$ through $R_1$ into the inverting node, which also receives $R_{11}$ from a second multiplier (inputs $a_e$ and $v_1$) and capacitor $C_1$ from the output $v_1$. Bottom (amplitude error): $v_1$ and $v_2$ each pass through a multiplier (squarer) giving $v_1^2$ and $v_2^2$, summed through resistors $R$ into an inverting amplifier with feedback $R$; its output and $v_0^2$ (each through $R$) feed a second inverting amplifier with feedback $R$, whose output is $a_e$. Caption: "Nonlinear oscillator circuit and amplitude-error computation."

(Operational-amplifier oscillator) A linear operational-amplifier oscillator can have a stable but not asymptotically stable oscillatory solution. A modified circuit with nonlinear elements is shown below.

Feedback around each amplifier containing a capacitor is implemented using multipliers. The amplitude error is $a_e = v_1^2 + v_2^2 - v_0^2$. Show that the system is modeled by

$$
\frac{dv_1}{dt} = \frac{R_4}{R_1 R_3 C_1} v_2 + \frac{1}{R_{11} C_1} v_1 (v_0^2 - v_1^2 - v_2^2),
$$

$$
\frac{dv_2}{dt} = -\frac{1}{R_2 C_2} v_1 + \frac{1}{R_{22} C_2} v_2 (v_0^2 - v_1^2 - v_2^2).
$$

Show that the circuit gives an oscillation with a stable limit cycle of amplitude $v_0$.

Assume $v_0 > 0$, all components are positive, and they are matched so that $R_4/(R_1 R_3 C_1) = 1/(R_2 C_2) = \omega_0 > 0$. The nonlinear feedback coefficients $1/(R_{11} C_1)$ and $1/(R_{22} C_2)$ need not be equal. Use the radial energy $v_1^2 + v_2^2$ to justify attraction to the circular orbit.

Model the operational amplifiers as ideal, with infinite open-loop gain, zero input currents, and virtual shorts in their linear operating regime. Model each multiplier as ideal with unit gain: its output equals the product of its two input signals in the normalized voltage units used here. Neglect offsets, bandwidth limits, and saturation.

## 1.32.hard

Source: problems/hard/32.md; page 35

Figure notes:

(Self-activating genetic circuit) A protein activates its own production through positive feedback. The dynamics are

$$
\frac{dm}{dt} = \frac{\alpha p^2}{1 + k p^2} + \alpha_0 - \gamma m, \qquad \frac{dp}{dt} = \beta m - \delta p,
$$

for $p, m \ge 0$. Find the equilibria and analyze their local stability using Lyapunov analysis.

Assume that all rate constants $\alpha, \alpha_0, k, \gamma, \beta, \delta$ are positive.

## 1.33.hard

Source: problems/hard/33.md; page 35

Figure notes:

(Diagonal and real modal forms) Let $A$ be a real n-by-n matrix with n distinct real eigenvalues and corresponding eigenvectors $v_i$.

(a) Prove that the eigenvectors are linearly independent and form a basis.

(b) Show that $T = [v_1 \ \cdots \ v_n]$ gives $T^{-1} A T = \mathrm{diag}(\lambda_1, \ldots, \lambda_n)$.

(c) Now suppose instead that the eigenvalues are distinct but some are complex-conjugate pairs. Construct a real change of coordinates with one scalar block per real eigenvalue and a block

$$
\begin{bmatrix} \sigma & \omega \\ -\omega & \sigma \end{bmatrix}
$$

for each pair $\sigma \pm i\omega$. Explain why distinctness or diagonalizability is needed.

## 1.34.hard

Source: problems/hard/34.md; page 35

Figure notes:

(Matrix exponential) Let $\omega_0 > 0$, $0 \le \zeta < 1$, and $\omega_d = \omega_0\sqrt{1 - \zeta^2}$. Define

$$
A = \begin{bmatrix} -\zeta\omega_0 & \omega_d \\ -\omega_d & -\zeta\omega_0 \end{bmatrix}.
$$

Derive $e^{At}$ explicitly and show that it is $e^{-\zeta\omega_0 t}$ times a planar rotation matrix. Verify the result by differentiating it and checking its value at $t = 0$.

## 1.35.hard

Source: problems/hard/35.md; page 36

Figure notes:

(Lyapunov function for a linear system) Consider $\dot{x} = Ax$ with $\mathrm{Re}\,\lambda_j < 0$ for every eigenvalue of $A$. Show that

$$
P = \int_0^\infty e^{A^T \tau} Q e^{A\tau}\, d\tau
$$

defines a Lyapunov function $V(x) = x^T P x$.

Assume $Q = Q^T$ is given and positive definite. Show both positive definiteness of $P$ and strict decay of $V$ along every nonzero trajectory.

## 1.36.hard

Source: problems/hard/36.md; page 36

Figure notes:

(Nondiagonal Jordan form) Consider a linear system with nondiagonal Jordan form.

(a) Show that if the system has a real eigenvalue $\lambda = 0$ with a nontrivial Jordan block, an initial condition exists whose solution grows in time.

(b) Extend the argument to complex eigenvalues with $\mathrm{Re}\,\lambda = 0$ using the block Jordan form

$$
J_i = \begin{bmatrix} 0 & \omega & 1 & 0 \\ -\omega & 0 & 0 & 1 \\ 0 & 0 & 0 & \omega \\ 0 & 0 & -\omega & 0 \end{bmatrix}.
$$

## 1.37.hard

Source: problems/hard/37.md; page 36

Figure notes:

(Transcriptional regulation) Consider self-repression, where the protein produced by a gene represses that gene. The model is

$$
\frac{dm}{dt} = \frac{\alpha}{1 + k p^2} + \alpha_0 - \gamma m - u, \qquad \frac{dp}{dt} = \beta m - \delta p,
$$

where $u$ is a disturbance affecting RNA transcription and $m, p \ge 0$. Find the equilibrium points. Use the linearized dynamics around each equilibrium to determine local stability and the step response to a disturbance.

Assume all rate constants are positive. Take nominal disturbance $u = 0$ and express the linearized step response for a step perturbation of symbolic amplitude $U$.

## 1.38.hard

Source: problems/hard/38.md; page 37

Figure notes:

(Integral rejection of constant disturbances) Consider $\dot{x} = Ax + Bu + Fd$, $y = Cx$, with scalar input/output, constant $d$, and full state available for feedback. Assume $(A, B)$ is stabilizable, $A$ is nonsingular, and $CA^{-1}B \ne 0$. Introduce the integral state $\dot{\eta} = -y$. Show that gains in $u = -Kx + k_I \eta$ can be chosen to stabilize the augmented system and make $y(t) \to 0$ for every constant $d$. Show the required stabilizability condition at the origin using the given assumptions. Numerical gains are not required for symbolic $A, B, C$.

## 1.39.hard

Source: problems/hard/39.md; page 37

Figure notes:

(Rear-steered bicycle) Consider the model

$$
J\frac{d^2\varphi}{dt^2} - \frac{D v_0}{b}\frac{d\delta}{dt} = mgh\sin\varphi + \frac{m v_0^2 h}{b}\delta.
$$

Here $\varphi$ is lean angle, $\delta$ steering angle, and $v_0$ forward velocity. The physical constants satisfy $J \approx mh^2$ and $D = mah$, with $a$ the longitudinal center-of-mass offset. A rear-wheel-steered model is obtained by replacing $v_0$ with $-v_0$. Using $\sin\varphi \approx \varphi$, determine when the system is reachable and explain the cases in which it is not.

## 1.40.hard

Source: problems/hard/40.md; page 37

Figure notes:

(Non-maintainable equilibria) Consider the normalized pendulum-on-cart model

$$
\frac{d^2 x}{dt^2} = u, \qquad \frac{d^2\theta}{dt^2} = -\theta + u,
$$

where $x$ is cart position and $\theta$ is pendulum angle. Can a prescribed nonzero angle $\theta = \theta_0$ occur as an equilibrium of the full state $(x, \dot{x}, \theta, \dot{\theta})$ under a constant input? Require constant cart position and zero cart and pendulum velocities. Justify the answer using both equations. A trajectory with continuously accelerating cart motion does not count as an equilibrium in this exercise.

## 1.41.hard

Source: problems/hard/41.md; page 37

Figure notes:

(Eigenvalue assignment for an unreachable system) Consider $\dot{x} = Ax + Bu$, $y = Cx$, with

$$
A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad C = [\, 1 \quad 0 \,].
$$

For the control law $u = -k_1 x_1 - k_2 x_2 + k_r r$, show that eigenvalues cannot be assigned arbitrarily.

## 1.42.hard

Source: problems/hard/42.md; page 38

Figure notes:

(Cayley-Hamilton theorem) Let $A \in \mathbb{R}^{n \times n}$ have characteristic polynomial

$$
\lambda(s) = \det(sI - A) = s^n + a_1 s^{n-1} + \cdots + a_{n-1} s + a_n.
$$

Assuming that $A$ can be diagonalized, show that

$$
\lambda(A) = A^n + a_1 A^{n-1} + \cdots + a_{n-1} A + a_n I = 0.
$$

Use the result to show that $A^k$, $k \ge n$, can be rewritten using powers of $A$ of order less than $n$.

## 1.43.hard

Source: problems/hard/43.md; page 38

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

(Motor-drive state feedback) Use the normalized state $x = (\varphi_1, \varphi_2, \omega_1, \omega_2)^T$ and model

$$
\dot{x} = Ax + BI + ET_d, \qquad y = \varphi_2,
$$

$$
A = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ -0.9 & 0.9 & -0.09 & 0.09 \\ 0.1 & -0.1 & 0.01 & -0.01 \end{bmatrix}, \qquad B = \begin{bmatrix} 0 \\ 0 \\ 0.9 \\ 0 \end{bmatrix}, \qquad E = [\, 0 \quad 0 \quad 0 \quad 0.1 \,]^T.
$$

These matrices follow from $J_1 = 10/9$, $J_2 = 10$, $c = 0.1$, $k = k_I = 1$. Verify the open-loop poles: a double zero and approximately $-0.05 \pm 0.99875i$. Find $I = -Kx + k_r r$ giving poles $-2, -1, -1 + i, -1 - i$, with unit steady-state reference gain. From zero states, simulate a unit reference step at $t = 0$ and a unit disturbance-torque step at $t = 10$, over $0 \le t \le 30$.

## 1.44.hard

Source: problems/hard/44.md; page 38

Figure notes:

(Bicycle observability) Let the input be steering angle $\delta$, output the measured tilt $y = \varphi$, and

$$
\ddot{\varphi} = r\varphi + q\dot{\delta} + t\delta, \qquad r = mgh/J, \quad q = D v_0/(Jb), \quad t = m v_0^2 h/(Jb),
$$

with $J, b, m, g, h > 0$. Introduce the proper state realization $x_1 = \varphi$, $x_2 = \dot{\varphi} - q\delta$. Derive $A, B, C$ and determine whether the two-state realization is observable. Discuss whether zero forward velocity changes observability, and distinguish it from loss of reachability.

## 1.45.hard

Source: problems/hard/45.md; page 39

Figure notes: Illustration of Teorell's compartment model: a "Blood circulation" loop drawn as a rounded band, with an inner label "Tissue boundaries" whose leader lines point to the compartment walls. Below the loop, left to right: a syringe labeled "Dose $N_0$" injecting into a dotted compartment labeled "Subcutis etc." (exchange with blood marked $k_1$, arrow up into blood); a compartment drawn with wavy lines; a compartment with organ sketches (arrow labeled $k_4$ up into blood); a compartment of cells (arrows labeled $k_2$ down from blood and $k_3$ up into blood); and an arrow labeled $k_5$ to the right, to "Chemical inactivation \"fixation\" etc." Caption: "Figure 3.17: Teorell's compartmental abstraction of drug distribution. Flow rates are proportional to concentration differences and parameterized by the constants $k_i$." The figure is illustrative; the model is fully given by $A$ and $B$ in the text.

*Computational exercise: plotting or simulation software may be used.*

(Observer for Teorell's compartment model) The model in Figure 3.17 has state-space representation $\dot{x} = Ax + Bu$, with

$$
A = \begin{bmatrix} -k_1 & 0 & 0 & 0 & 0 \\ k_1 & -k_2 - k_4 & 0 & k_3 & 0 \\ 0 & k_4 & 0 & 0 & 0 \\ 0 & k_2 & 0 & -k_3 - k_5 & 0 \\ 0 & 0 & 0 & k_5 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{bmatrix}.
$$

Use $k_1 = 0.02$, $k_2 = 0.1$, $k_3 = 0.05$, and $k_4 = k_5 = 0.005$. The concentration of a drug active in compartment 5 is measured in the bloodstream (compartment 2). Determine which compartments are observable from that measurement and design an estimator for these concentrations by eigenvalue assignment. Choose eigenvalues $-0.03$, $-0.05$, and $-0.1$. Simulate a pulse-injection input.

Use output $y = x_2$, initial state zero, and input $u(t) = 1$ for $0 \le t < 10$, with $u(t) = 0$ thereafter. Simulate to $t = 300$. Set the initial estimated observable states to zero. These pulse and initial-state settings specify the simulation task.

## 1.46.hard

Source: problems/hard/46.md; page 40

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

(Motor-drive feedforward) A motor drive has positive parameters $J_1 = 10/9$, $J_2 = 10$, $c = 0.1$, $k = k_I = 1$ and zero load torque. Its equations are

$$
J_1\ddot{\varphi}_1 + c(\dot{\varphi}_1 - \dot{\varphi}_2) + k(\varphi_1 - \varphi_2) = k_I I,
$$

$$
J_2\ddot{\varphi}_2 + c(\dot{\varphi}_2 - \dot{\varphi}_1) + k(\varphi_2 - \varphi_1) = 0.
$$

From zero initial conditions, design a trajectory generator producing desired motor states and feedforward current so that the desired load angle $y_m = \varphi_2$ satisfies

$$
y_m^{(3)} + 2.5\omega_m \ddot{y}_m + 2.5\omega_m^2 \dot{y}_m + \omega_m^3 y_m = \omega_m^3 r, \qquad \omega_m > 0.
$$

Derive the transfer function $I_{ff}/r$ and explain why it is proper. For a unit reference step, compare the peak absolute feedforward current over $0 \le t \le 100$ at $\omega_m = 0.5, 1, 2, 5, 10$. State how faster trajectories affect the required current.

## 1.47.hard

Source: problems/hard/47.md; page 40

Figure notes:

(Discrete-time random walk) Let $x[0] = 0$ be known exactly and

$$
x[k + 1] = x[k] + u[k], \qquad y[k] = x[k] + v[k],
$$

where $u[k]$ and $v[k]$ are mutually independent Gaussian white-noise sequences with zero mean and variances $Q > 0$ and 1. They are independent of the initial state.

(a) Find the state mean and variance at time $k$.

(b) Derive the scalar Kalman prediction/update equations with initial posterior variance zero, and solve for the steady-state posterior error variance and gain.

(c) Suppose only $u[0]$ has known mean $\mu \ne 0$, with the same variance $Q$; all later process noises have zero mean. Incorporate this known one-time mean in the filter and determine how the state mean and error statistics change.

## 1.48.hard

Source: problems/hard/48.md; page 41

Figure notes:

(Kalman decomposition) Consider $\dot{x} = Ax + Bu$, $y = Cx + Du$, with

$$
A = \begin{bmatrix} -2 & 1 & -1 & 2 \\ 1 & -3 & 0 & 2 \\ 1 & 1 & -4 & 2 \\ 0 & 1 & -1 & -1 \end{bmatrix}, \qquad B = \begin{bmatrix} 2 \\ 2 \\ 2 \\ 1 \end{bmatrix}, \qquad C = [\, 0 \quad 1 \quad -1 \quad 0 \,], \quad D = 0.
$$

Construct a Kalman decomposition. Hint: Try diagonalizing.

## 1.49.hard

Source: problems/hard/49.md; page 41

Figure notes:

(Solutions corresponding to poles and zeros) Consider

$$
\frac{d^n y}{dt^n} + a_1\frac{d^{n-1} y}{dt^{n-1}} + \cdots + a_n y = b_1\frac{d^{n-1} u}{dt^{n-1}} + b_2\frac{d^{n-2} u}{dt^{n-2}} + \cdots + b_n u.
$$

(a) Let $\lambda$ be a root of $s^n + a_1 s^{n-1} + \cdots + a_n = 0$. Show that with $u(t) = 0$ the equation has the solution $y(t) = e^{\lambda t}$.

(b) Let $\kappa$ be a zero of $b(s) = b_1 s^{n-1} + b_2 s^{n-2} + \cdots + b_n$. Show that for input $u(t) = e^{\kappa t}$ there is an identically zero solution for $y$.

## 1.50.hard

Source: problems/hard/50.md; page 42

Figure notes: Op-amp circuit. Input terminal $v_1$ (left, with a ground terminal below) connects through $R_1$ to the inverting input node, labeled $v$. From that node a series branch $R_2$ then capacitor $C$ runs to the op-amp output. The non-inverting (+) input is grounded. A curved arrow labeled $i_0$ between the two inputs marks the amplifier input current. The output terminal is $v_2$, measured to the common ground line. Caption: "Figure 3.10: PI controller formed by feedback around an operational amplifier."

*Computational exercise: plotting or simulation software may be used.*

(Operational amplifier) A PI controller can be constructed by replacing resistor $R_2$ with a resistor and capacitor in series, as in Figure 3.10. The transfer function is

$$
G(s) = -\left(R_2 + \frac{1}{Cs}\right)\frac{kCs}{(kR_1C + R_2C)s + 1},
$$

where $k$ is amplifier gain, $R_1, R_2$ are compensation resistances, and $C$ is capacitance.

(a) Sketch the Bode plot assuming $k \gg R_2 > R_1$. Label low-frequency gain and phase, gain-curve slopes, break frequencies, and other key features.

(b) Include amplifier dynamics by replacing $k$ with $H(s) = k/(1 + sT)$. Compute the resulting transfer function and find its poles and zeros for

$$
R_2/R_1 = 100, \qquad k = 10^6, \qquad R_2 C = 1, \qquad T = 0.01.
$$

(c) Sketch the Bode plot for (b) using straight-line approximations and compare with the exact plot using MATLAB. Label important features.

Take positive component values and interpret all frequency-response plots with zero initial conditions.

## 1.51.hard

Source: problems/hard/51.md; page 43

Figure notes:

(Kalman decomposition) Show that the transfer function depends only on the reachable and observable subspace. Use

$$
\dot{x} = Ax + Bu, \qquad y = Cx + Du,
$$

with states ordered as reachable/observable, reachable/unobservable, unreachable/observable, and unreachable/unobservable, and

$$
A = \begin{bmatrix} A_{ro} & 0 & * & 0 \\ * & A_{ru} & * & * \\ 0 & 0 & A_{uo} & 0 \\ 0 & 0 & * & A_{uu} \end{bmatrix}, \qquad B = \begin{bmatrix} B_{ro} \\ B_{ru} \\ 0 \\ 0 \end{bmatrix}, \qquad C = [\, C_{ro} \quad 0 \quad C_{uo} \quad 0 \,].
$$

Here $*$ denotes an arbitrary compatible block.

## 1.52.hard

Source: problems/hard/52.md; page 43

Figure notes: Block diagram, left to right: $u_1$ enters a block $r/(Js^2)$ whose output is $\theta$; $\theta$ enters a block $-mg$; its output enters a summing junction $\Sigma$. A branch taken from $u_1$ before the first block runs along the top and enters the same summing junction from above. No signs are marked on the junction (both inputs added). The junction output $\nu$ enters a block $1/(ms^2 + cs)$ whose output is $x$. Caption: "Block diagram for lateral aircraft dynamics."

(Vectored-thrust aircraft) Consider the lateral dynamics described by the block diagram below. Show that the transfer functions from $u_1$ to $\theta$ and $x$ satisfy

$$
H_{\theta u_1}(s) = \frac{r}{Js^2}, \qquad H_{x u_1}(s) = \frac{Js^2 - mgr}{Js^2(ms^2 + cs)}.
$$

## 1.53.hard

Source: problems/hard/53.md; page 44

Figure notes: Two parts. Left: a photograph of an off-road race car chassis with exposed suspension, captioned "(Porter Class I race car driven by Todd Cuffaro)"; illustrative only. Right: quarter-car schematic, top to bottom: a "Body" block (height $x_b$, arrow up), an "Actuator" block exerting force $F$ upward on the body and $F$ downward on the wheel, a "Wheel" block (height $x_w$, arrow up), and a coil spring (tire) from the wheel down to a sloped road surface (height $x_r$, arrow up). A feedback path takes the body signal (marked $+$) and the wheel signal (marked $-$) into a summing junction $\Sigma$ whose output drives the actuator, i.e. the actuator uses the rattle space $x_b - x_w$. Caption: "Quarter-car model and a race-car suspension example (Porter Class I car driven by Todd Cuffaro)."

(Vehicle suspension) Active and passive damping provide a smooth ride on a bumpy road. The quarter-car model below represents one quarter of the body mass and a wheel. An actuator exerts force $F$ between them using feedback of their relative displacement (the rattle space).

Let $x_b, x_w, x_r$ be the heights of body, wheel, and road measured from equilibrium. Newton's equations give

$$
m_b\ddot{x}_b = F, \qquad m_w\ddot{x}_w = -F + k_t(x_r - x_w),
$$

where $m_b$ is a quarter of body mass, $m_w$ is the effective unsprung wheel mass including brakes and part of the suspension, and $k_t$ is tire stiffness. A conventional spring-damper gives $F = k(x_w - x_b) + c(\dot{x}_w - \dot{x}_b)$. An active damper permits more general dependence on riding conditions. Rider comfort is characterized by the transfer function $G_{ax_r}$ from road height to body acceleration $a = \ddot{x}_b$. Show that

$$
G_{ax_r}(i\omega_t) = \frac{k_t}{m_b}, \qquad \omega_t = \sqrt{\frac{k_t}{m_w}},
$$

where $\omega_t$ is the tire-hop frequency. Assume a well-posed, stable suspension loop with a finite response at $\omega_t$. This implies a fundamental comfort limitation for any such damper.

## 1.54.hard

Source: problems/hard/54.md; page 45

Figure notes: Mechanical schematic. Mass $m_1$ (top, wide block) with an upward force arrow $F$ on top and displacement $x_1$ (upward arrow, right side). Below $m_1$, a damper $c_1$ and a spring $k_1$ connect $m_1$ to the ground in parallel. A spring $k_2$ hangs from $m_1$ to a second mass $m_2$ (displacement $x_2$, upward arrow, right side); $m_2$ has no other connection. Caption: "Vibration absorber with two masses, two springs, and a damper."

(Vibration absorber) Consider the damper shown below. A sinusoidal disturbance force acts on mass $m_1$; the absorber consists of $m_2$ and spring $k_2$.

Show that the transfer function from disturbance force to displacement $x_1$ is

$$
G_{x_1 F}(s) = \frac{m_2 s^2 + k_2}{m_1 m_2 s^4 + m_2 c_1 s^3 + (m_1 k_2 + m_2(k_1 + k_2))s^2 + k_2 c_1 s + k_1 k_2}.
$$

How should $m_2$ and $k_2$ be chosen to eliminate a sinusoidal oscillation of frequency $\omega_0$?

## 1.55.hard

Source: problems/hard/55.md; page 46

Figure notes:

(Congestion control in overload conditions) A simplified TCP flow model under overload conditions has loop transfer function

$$
L(s) = \frac{k}{s} e^{-s\tau}.
$$

The queue is modeled by an integrator, window control by delay $\tau$, and the controller is proportional. The delay may change significantly during operation. Show that measuring the delay allows a gain choice giving stability margin $s_m \ge 0.6$ for all $\tau$.

## 1.56.hard

Source: problems/hard/56.md; page 46

Figure notes:

(Padé approximation to a time delay) Let $\tau > 0$ and

$$
G_1(s) = e^{-s\tau}, \qquad G_2(s) = \frac{1 - s\tau/2}{1 + s\tau/2}.
$$

Compare their magnitudes and unwrapped phases on the imaginary axis. Show by a Taylor expansion that their low-frequency phases agree to first order, and estimate the first nonzero phase-error term. Locate the pole and zero of $G_2$. Explain the relationship between delay and nonminimum-phase behavior without claiming that minimum phase is a frequency-band property.

## 1.57.hard

Source: problems/hard/57.md; page 46

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

(Windup protection by conditional integration) Conditional integration updates the integral only when the error is sufficiently small. Consider the PI-controlled system

$$
\frac{dx_1}{dt} = u, \qquad u = \mathrm{sat}_{u_0}(k_p e + k_i x_2), \qquad e = r - x_1,
$$

$$
\frac{dx_2}{dt} = e \quad \text{if } |e| < e_0, \qquad \frac{dx_2}{dt} = 0 \quad \text{if } |e| \ge e_0.
$$

Plot the phase portrait for $k_p = k_i = u_0 = e_0 = 1$ and discuss the properties. The example illustrates difficulties caused by ad hoc nonlinearities introduced without careful analysis.

Take a constant reference $r$ and plot in error-integrator coordinates $(e, x_2)$. Here $\mathrm{sat}_{u_0}$ clips its argument to the interval $[-u_0, u_0]$.

## 1.58.hard

Source: problems/hard/58.md; page 47

Figure notes: Two block diagrams. Figure 11.1 (same as in Medium 59): dashed "Controller" box with $r \to F(s) \to \Sigma \to e \to C(s) \to u$, the $\Sigma$ other input coming from a $-1$ block whose input is $y$; dashed "Process" box with $u$ and $d$ (from above) summed to $\nu$, $\nu \to P(s) \to \eta$, $\eta$ and $n$ (from above) summed to $y$, which exits right and is fed back. Implied equations: $e = Fr - y$, $u = Ce$, $\nu = u + d$, $\eta = P\nu$, $y = \eta + n$. Caption: "Figure 11.1: Basic feedback loop with two degrees of freedom." Figure 11.3: $r$ splits into two branches. Upper: $r \to F_u(s) \to u_{fr}$, which enters a summing junction $\Sigma$; that junction also receives $u_{fd}$ from $F_d(s)$, whose input is the disturbance $d$ (tapped from a vertical line on the right). The junction output $u_{ff}$ goes down into a second summing junction. Lower: $r \to F_m(s) \to y_m \to \Sigma \to e \to C(s) \to u_{fb}$; the first $\Sigma$ also receives the output of a $-1$ block whose input is the plant output $y$. $u_{fb}$ and $u_{ff}$ are summed to $\nu$, $\nu \to P_1(s) \to \eta$; $\eta$ and $d$ (from above) are summed into a signal labeled $y$, which enters $P_2(s)$; the output of $P_2(s)$ is also labeled $y$ and is the signal fed back to the $-1$ block. No signs are marked on any junction. Caption as printed (one glyph is missing in the source): "Figure 11.3: Feedforward compensation. F[missing glyph] sets the desired output, $F_u$ generates the feedforward command, and F_d attempts to cancel measured disturbances." From the diagram the missing subscript is $m$ ($F_m$).

Show that the systems in Figures 11.1 and 11.3 give the same response to command signals if

$$
F_m C + F_u = CF.
$$

Set disturbances and measurement noise to zero when comparing command responses, and identify $P = P_1 P_2$ in Figure 11.3.

## 1.59.hard

Source: problems/hard/59.md; page 47

Figure notes:

Consider the lead compensator

$$
C_n(s) = \left(\frac{s\sqrt[n]{k} + a}{s + a}\right)^n,
$$

with $C(0) = 1$ and $C(\infty) = k$. Show that the gain needed for phase lead $\varphi$ is

$$
k = \left(1 + 2\tan^2(\varphi/n) + 2\tan(\varphi/n)\sqrt{1 + \tan^2(\varphi/n)}\right)^n,
$$

and that $\lim_{n \to \infty} k = e^{2\varphi}$.

Assume $a > 0$, $k > 1$, and a positive integer $n$. The requested phase lead is the maximum phase lead.

## 1.60.hard

Source: problems/hard/60.md; page 48

Figure notes:

Consider the loop transfer function

$$
L(s) = k\frac{z - s}{s - p}, \qquad z, p > 0, \quad z \ne p.
$$

Show that the system is stable for $p/z < k < 1$ or $1 < k < p/z$, and that the largest stability margin is

$$
s_m = \frac{|p - z|}{p + z} \qquad \text{at} \quad k = \frac{2p}{p + z}.
$$

Determine the pole-zero ratios giving $s_m = 2/3$.

Use unity negative feedback. The stability margin is $s_m = \inf_\omega |1 + L(i\omega)|$.

## 1.61.hard

Source: problems/hard/61.md; page 48

Figure notes:

For a system with a positive real right-half-plane pole $p$ and a distinct positive real right-half-plane zero $z$ (or a time delay $\tau$), prove the applicable sensitivity bounds for an internally stabilizing controller:

$$
\sup_\omega |S(i\omega)| \ge \frac{p + z}{|p - z|}, \qquad \sup_\omega |T(i\omega)| \ge e^{p\tau}.
$$

Here $S = 1/(1 + PC)$ and $T = PC/(1 + PC)$. Hint: Use the maximum modulus theorem.

## 1.62.hard

Source: problems/hard/62.md; page 48

Figure notes:

(Phase-margin formulas) Show that the relationship between phase margin $\varphi_m$ and sensitivity functions at gain crossover $\omega_{gc}$ is

$$
|S(i\omega_{gc})| = |T(i\omega_{gc})| = \frac{1}{2\sin(\varphi_m/2)}.
$$

## 1.63.hard

Source: problems/hard/63.md; page 49

Figure notes:

(Complementary-sensitivity integral) Let $T$ be a real-rational, strictly proper transfer function with poles in the open left half-plane, no zeros on the imaginary axis, and $T(0) = 1$. List its right-half-plane zeros $z_i$ with multiplicity. Prove

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \frac{\pi}{2} T'(0) + \pi\sum_i \mathrm{Re}\,\frac{1}{z_i}.
$$

You may use Poisson-Jensen factorization or integrate the contributions of individual real roots and conjugate pairs. State the simplified expression when $T'(0) = 0$. Explain why the normalization and derivative term matter.

## 1.64.hard

Source: problems/hard/64.md; page 49

Figure notes:

(Uncertainty paths for a moving zero) Let $P_1 = 1/(s + 1)$ and $P_a = (s + a)/(s + 1)^2$ with nonzero real $a$. Define uncertainties by $P_a = P_1 + \Delta_A$, $P_a = P_1(1 + \Delta_M)$, or $P_a = P_1/(1 + \Delta_F P_1)$. An admissible uncertainty is proper real-rational with poles in the open left half-plane; paths must be continuous and bounded in H-infinity norm. Prove that feedback uncertainty permits a path from $a = 1$ to $a > 0$ but not to $a < 0$, whereas additive and multiplicative uncertainty permit either sign. Plant models along the paths need not be minimum phase.

## 1.65.hard

Source: problems/hard/65.md; page 49

Figure notes:

(Difference in sensitivity functions) Let $T(P, C)$ be complementary sensitivity for process $P$ and controller $C$. Show that

$$
T(P_1, C) - T(P_2, C) = \frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)},
$$

and derive a similar formula for sensitivity.

## 1.66.hard

Source: problems/hard/66.md; page 50

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

(Bode's ideal loop) Use the principal branch of

$$
L(s) = (\omega_c/s)^n, \qquad \omega_c > 0, \quad 1 < n < 2.
$$

Make Bode and Nyquist plots, using $\omega_c = 1$ for numerical illustrations. Derive the phase margin and the distance stability margin $s_m = \inf_{\omega > 0}|1 + L(i\omega)|$. Show that

$$
\varphi_m = 180^\circ - 90^\circ n, \qquad s_m = \sin(\pi(1 - n/2)).
$$

State the gain-crossover frequency and explain the geometry of the straight Nyquist ray.

## 1.67.hard

Source: problems/hard/67.md; page 50

Figure notes: Two block diagrams. (a) "Stable process": the input enters a summing junction $\Sigma$, then block $Q$; the output of $Q$ (the control signal) goes to block $P$, whose output is the system output (arrow to the right), and also to a block $-P$. The output of $P$ (tapped after the block) and the output of $-P$ are added in a second $\Sigma$, whose output is labeled $v$; $v$ passes through a $-1$ block back into the first $\Sigma$. (b) "Unstable process": the input enters $\Sigma$, then block $G_0$, then a second $\Sigma$ that also receives the output of block $Q$ from above; that sum goes through block $F_0^{-1}$, whose output (the control signal) drives block $P$ (output to the right) and also, tapped upward, block $B$. The output of $B$ and the output of block $-A$ (whose input is the process output, tapped upward) are added in a $\Sigma$ whose output is labeled $v$; $v$ runs along the top into $Q$. The process output also passes through a $-1$ block back into the first $\Sigma$. No signs are marked on any junction. Caption: "Figure 12.8: Youla parameterization for a stable process (a) and unstable process (b)."

(Smith predictor) For a process $P(s) = e^{-s\tau} P_0(s)$, the Smith predictor is a special version of Figure 12.8a with

$$
C(s) = \frac{C_0(s)}{1 + C_0(s)P_0(s)(1 - e^{-s\tau})}.
$$

Treat $C_0$ as a given nominal controller for $P_0$. Show that the sensitivity functions are

$$
S(s) = \frac{1 + (1 - e^{-s\tau})P_0(s)C_0(s)}{1 + P_0(s)C_0(s)},
$$

$$
T(s) = \frac{P_0(s)C_0(s)}{1 + P_0(s)C_0(s)} e^{-s\tau}.
$$

Assume $P_0$ is stable strictly proper, $C_0$ is a given proper controller, and the relevant interconnections are well posed. This is an algebraic transfer-function identity exercise; no numerical controller design is requested.

## 1.68.hard

Source: problems/hard/68.md; page 51

Figure notes:

(Ideal delay compensator) Consider $P(s) = e^{-s}$ and ideal delay compensator $C(s) = 1/(1 - e^{-s})$. Show that

$$
T(s) = e^{-s}, \qquad S(s) = 1 - e^{-s},
$$

and that the closed-loop system is unstable for arbitrarily small changes in delay.

Use unity negative feedback and interpret arbitrarily small changes as the existence of unstable perturbed delays approaching the nominal delay.

## 1.69.hard

Source: problems/hard/69.md; page 51

Figure notes:

(H-infinity control) Consider

$$
H(P, C) = \frac{1}{1 + PC}\begin{bmatrix} 1 & P \\ C & PC \end{bmatrix}.
$$

Show that its singular values at each frequency are 0 and

$$
\bar{\sigma}(\omega) = \frac{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}}{|1 + P(i\omega)C(i\omega)|},
$$

so $\|H(P, C)\|_\infty = \sup_\omega \bar{\sigma}(\omega)$. Show also that this norm equals $1/d_v(P, -1/C)$, where $d_v$ is the minimum chordal distance between frequency responses. Explain how its reciprocal generalizes the closest distance from the Nyquist plot to the critical point.

## 1.70.hard

Source: problems/hard/70.md; page 51

Figure notes:

(Chordal separation and closed-loop norm) Let $P, C$ be proper real-rational functions whose unity negative-feedback loop is well posed and internally stable, and define

$$
H(P, C) = \frac{1}{1 + PC}\begin{bmatrix} 1 & P \\ C & PC \end{bmatrix}.
$$

Define the minimum pointwise chordal separation between $P$ and $-1/C$ by

$$
d_{\min} = \inf_\omega \frac{|P(i\omega) + 1/C(i\omega)|}{\sqrt{(1 + |P(i\omega)|^2)(1 + |1/C(i\omega)|^2)}}.
$$

At zeros or poles, use continuous limits on the Riemann sphere. Prove $d_{\min} = 1/\|H(P, C)\|_\infty$. This exercise concerns pointwise chordal separation, not the additional winding-number condition in the v-gap metric.

## 1.71.hard

Source: problems/hard/71.md; page 52

Figure notes:

*Computational exercise: plotting or simulation software may be used.*

Consider $\dot{x} = Ax + Bu$, $y = Cx$, with

$$
A = \begin{bmatrix} -1 & 0 \\ 1 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} a - 1 \\ 1 \end{bmatrix}, \qquad C = [\, 0 \quad 1 \,].
$$

Design state feedback with

$$
\det(sI - A - BK) = s^2 + 2\zeta_c\omega_c s + \omega_c^2,
$$

and an observer with

$$
\det(sI - A - LC) = s^2 + 2\zeta_o\omega_o s + \omega_o^2.
$$

Combine them using the separation principle to obtain output feedback. Choose $a = 1.5$, $\omega_c = 5$, $\zeta_c = 0.6$, $\omega_o = 10$, and $\zeta_o = 0.6$. Compute the perturbed-system eigenvalues when process gain increases by 2%. Compute the loop transfer function and sensitivity functions. Can high sensitivity be predicted beforehand?

Model the 2% process-gain increase by replacing $B$ with $1.02B$, while leaving the designed controller unchanged.

## 1.72.hard

Source: problems/hard/72.md; page 52

Figure notes:

(Nyquist performance test) Let $P$ be the nominal plant, $C$ the controller, and $L = PC$. Let $\Delta$ be a proper real-rational additive plant perturbation, so

$$
\tilde{P} = P + \Delta, \qquad \tilde{L} = C\tilde{P} = L + C\Delta, \qquad \tilde{S} = \frac{1}{1 + \tilde{L}}.
$$

Assume the perturbed unity negative-feedback loop is already known to be well posed and internally stable. Let $S_{\max}(i\omega) > 0$ be a prescribed real-valued sensitivity bound. Prove that $|\tilde{S}(i\omega)| < S_{\max}(i\omega)$ for every $\omega \ge 0$ is equivalent to

$$
|1 + L(i\omega) + C(i\omega)\Delta(i\omega)| > \frac{1}{S_{\max}(i\omega)}.
$$

Describe the corresponding forbidden disk around the critical point in the Nyquist plane. Explain why this magnitude condition alone, without a stability or encirclement check, would not prove internal stability.
