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
