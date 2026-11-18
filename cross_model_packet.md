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

## 1.58.hard

Source: problems/hard/58.md; page 47

Figure notes: Two block diagrams. Figure 11.1 (same as in Medium 59): dashed "Controller" box with $r \to F(s) \to \Sigma \to e \to C(s) \to u$, the $\Sigma$ other input coming from a $-1$ block whose input is $y$; dashed "Process" box with $u$ and $d$ (from above) summed to $\nu$, $\nu \to P(s) \to \eta$, $\eta$ and $n$ (from above) summed to $y$, which exits right and is fed back. Implied equations: $e = Fr - y$, $u = Ce$, $\nu = u + d$, $\eta = P\nu$, $y = \eta + n$. Caption: "Figure 11.1: Basic feedback loop with two degrees of freedom." Figure 11.3: $r$ splits into two branches. Upper: $r \to F_u(s) \to u_{fr}$, which enters a summing junction $\Sigma$; that junction also receives $u_{fd}$ from $F_d(s)$, whose input is the disturbance $d$ (tapped from a vertical line on the right). The junction output $u_{ff}$ goes down into a second summing junction. Lower: $r \to F_m(s) \to y_m \to \Sigma \to e \to C(s) \to u_{fb}$; the first $\Sigma$ also receives the output of a $-1$ block whose input is the plant output $y$. $u_{fb}$ and $u_{ff}$ are summed to $\nu$, $\nu \to P_1(s) \to \eta$; $\eta$ and $d$ (from above) are summed into a signal labeled $y$, which enters $P_2(s)$; the output of $P_2(s)$ is also labeled $y$ and is the signal fed back to the $-1$ block. No signs are marked on any junction. Caption as printed (one glyph is missing in the source): "Figure 11.3: Feedforward compensation. F[missing glyph] sets the desired output, $F_u$ generates the feedforward command, and F_d attempts to cancel measured disturbances." From the diagram the missing subscript is $m$ ($F_m$).

Show that the systems in Figures 11.1 and 11.3 give the same response to command signals if

$$
F_m C + F_u = CF.
$$

Set disturbances and measurement noise to zero when comparing command responses, and identify $P = P_1 P_2$ in Figure 11.3.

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
