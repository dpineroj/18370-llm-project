You are checking questions submitted for an undergraduate course project in 18-370 Fundamentals of Control (an introductory feedback-control course). The project rules say each question must "be a control theory question, drawing on material from this course". The course's own topic list is:
  A1  Modeling and system representation (ODEs, block diagrams, linearization)
  A2  Transfer functions, poles and zeros
  A3  Time-domain response (transient specs, steady-state error, final value)
  A4  Stability tests (Routh-Hurwitz, pole location, BIBO)
  A5  Root locus
  A6  Frequency response (Bode, Nyquist, gain and phase margin)
  A7  State-space (controllability, observability, eigenvalues, canonical forms)
  A8  Controller design (P, PI, PD, PID, lead/lag, pole placement)
  A9  Discrete-time and sampling
  A10 Other (name it)

For each question, give its single best topic label, then a scope verdict:
  IN          clearly control theory at the level of an introductory feedback-control course
  BORDERLINE  control-related but plausibly beyond or beside such a course (name what is beyond it)
  OUT         not really a control question (e.g. pure signals-and-systems, pure math, circuits, mechanics with no control content)

Reply with exactly one line per question, in order, in this form:
<ID> | <A-label> | <IN, BORDERLINE or OUT> | <for A10, BORDERLINE or OUT: the topic and the reason in one sentence; otherwise ->
Judge only scope, not correctness or clarity. No other text.

=== Q3-034 ===
In normalized time a real linear oscillator has unknown decay $\sigma>0$ and angular frequency $\omega>0$. A unit sample interval gives exact eigenvalues $e^{-1}e^{\pm i\pi/3}$. An independent sampler at interval $3/2$ gives an exact unordered eigenvalue pair $\{+ie^{-3/2},-ie^{-3/2}\}$. Find all compatible frequencies and decide whether this additional experiment separates any alias left by the first.

=== Q3-035 ===
A normalized closed-loop error after a command change is $e(t)=4e^{-2t}-3e^{-t}$ for $t\ge0$. For each $0<\delta<1$, determine the least $T$ for which $|e(t)|\le\delta$ for every $t\ge T$. Resolve the tolerance at which a later boundary contact ceases to determine settling.

=== Q3-036 ===
A unity negative-feedback loop has loop transfer function

$L(s) = \dfrac{6s^2 + 6s + 9}{s^3(s+1)(s+2)}$,

so the closed-loop characteristic equation is $1 + L(s) = 0$.

(a) Write the closed-loop characteristic polynomial $p(s)$ as a monic quintic.

(b) Build the Routh table for $p(s)$. A zero appears in the first column of one row while the other entries of that row are not all zero. Replace that zero with a small number $\epsilon$, complete the table, and examine the first-column signs as $\epsilon \to 0^+$. Also check the limit $\epsilon \to 0^-$.

(c) Give the complete root distribution of $p(s)$ as an ordered triple $(n_{RHP}, n_{LHP}, n_{j\omega})$. Here $n_{RHP}$ is the number of roots with $\mathrm{Re}(s) > 0$, $n_{LHP}$ the number with $\mathrm{Re}(s) < 0$, and $n_{j\omega}$ the number with $\mathrm{Re}(s) = 0$, counted with multiplicity. The three numbers must add up to 5. Prove that $n_{j\omega}$ is correct without computing the roots.

Give the final answer as an exact integer triple.

=== Q3-037 ===
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K}{s(s+2)(s+6)}, \qquad K > 0.
$$

The closed-loop transfer function is $T(s) = L(s)/(1+L(s))$. The closed-loop characteristic polynomial is therefore cubic. For a complex-conjugate pole pair $s = -\sigma \pm j\omega_d$ with $\sigma > 0$, the damping ratio is $\zeta = \sigma/\sqrt{\sigma^2+\omega_d^2}$.

Find the gain $K > 0$ for which the closed loop has a complex-conjugate pole pair with damping ratio exactly $\zeta = 1/\sqrt{2}$. Also find the location of the remaining (third) closed-loop pole.

Give both results as exact closed-form expressions involving square roots. Also give each one as a decimal to 4 significant figures.

=== Q3-038 ===
A unity negative-feedback loop has loop transfer function $L(s) = K\,L_0(s)$, where

$$
L_0(s) = \frac{s+1}{s(s-1)(s+4)}
$$

and $K$ is a real gain that may be positive or negative. The closed-loop poles are the roots of $1 + K L_0(s) = 0$.

Use the Nyquist criterion with a standard clockwise Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented around $s=0$ by a small semicircle $s=\varepsilon e^{j\theta}$ that passes into the right half-plane. Let $Z$ be the number of closed-loop poles with $\operatorname{Re}(s)>0$.

(a) Find the frequency $\omega>0$ at which $L_0(j\omega)$ crosses the real axis, and the value of $L_0$ there. Also describe how the image of the small indentation maps.

(b) Give $Z$ for every real $K$ with $K\neq 0$ and $K\neq 6$. Present the answer as a complete set of open intervals of $K$, each with its value of $Z$ as an integer. The intervals together must cover all of $\mathbb{R}\setminus\{0,6\}$. State the set of $K$ for which the closed loop is asymptotically stable.

=== Q3-039 ===
A unity negative-feedback loop has loop transfer function $L(s) = k\,P(s)$ with a real gain $k > 0$ and

$$
P(s) = \frac{s^2 + 3s + 12}{s^3 - 9}.
$$

The closed-loop poles are the roots of $1 + kP(s) = 0$, which is the same as $s^3 + k s^2 + 3k s + (12k - 9) = 0$.

The following table gives exact values of $P(j\omega)$ for several $\omega \geq 0$. Use $P(-j\omega) = \overline{P(j\omega)}$ for negative frequencies.

$$
\begin{array}{c|c}
\omega & P(j\omega) \\
\hline
0 & -\tfrac{4}{3} \\
1 & -\tfrac{51}{41} - \tfrac{8}{41}\,j \\
\sqrt{3} & -1 \\
2 & -\tfrac{24}{29} + \tfrac{2}{29}\,j \\
3 & -\tfrac{1}{3} \\
4 & -\tfrac{732}{4177} - \tfrac{364}{4177}\,j \\
\to\infty & \to 0 \ \text{(approaches 0 from below, } P(j\omega) \sim -j/\omega\text{)}
\end{array}
$$

Use these conventions:
- The Nyquist contour is the imaginary axis traversed from $\omega = -\infty$ to $+\infty$, closed by a large semicircle in the right half-plane. $P$ has no poles on the imaginary axis, so no indentation is needed.
- $N$ is the number of clockwise encirclements of $-1$ by the Nyquist curve of $L$. This equals the number of clockwise encirclements of $-1/k$ by the curve of $P$.
- $P_{\text{ol}}$ is the number of open-loop poles of $L$ in the open right half-plane.
- $Z = N + P_{\text{ol}}$ is the number of closed-loop poles in the open right half-plane.

First, verify from $P(j\omega)$ that the only frequencies $\omega \geq 0$ where $P(j\omega)$ is real are $\omega = 0, \sqrt{3}, 3$ (and $\omega \to \infty$).

Then use the Nyquist criterion to find, for every open interval of $k > 0$ between consecutive critical gains, the values of $N$ and $Z$.

Final answer: give the complete set of $k > 0$ for which the closed loop is asymptotically stable. Write it as a union of open intervals with exact endpoints.

=== Q3-040 ===
A plant has transfer function $P(s) = \dfrac{2}{s(s+3)}$. It is controlled by a proportional controller $C(s) = K$, with $K > 0$, in a standard unity negative-feedback loop. The loop transfer function is $L(s) = C(s)P(s) = K P(s)$.

Definitions:
- The velocity error constant is $K_v = \lim_{s \to 0} s\,L(s)$.
- The gain crossover frequency $\omega_c > 0$ is the frequency where $|L(j\omega_c)| = 1$.
- The phase margin is $\varphi_m = 180^\circ + \arg L(j\omega_c)$, with $\arg L(j\omega)$ taken as the continuous phase starting from $-90^\circ$ as $\omega \to 0^+$.

(a) Find the gain $K$ for which $K_v = 10\ \text{s}^{-1}$.

(b) With this $K$, find the phase margin $\varphi_m$ in degrees, to 4 significant figures.

=== Q3-041 ===
Two carts move without friction along a horizontal line. From left to right the arrangement is:

- a fixed wall,
- a spring $k_1$ in parallel with a viscous damper $c_1$, connecting the wall to cart 1 (mass $m_1$),
- a spring $k_2$ in parallel with a viscous damper $c_2$, connecting cart 1 to cart 2 (mass $m_2$),
- an external force $u(t)$ acting on cart 2, positive to the right.

Parameters: $m_1 = 2$ kg, $m_2 = 1$ kg, $k_1 = 6$ N/m, $c_1 = 2$ N·s/m, $k_2 = 4$ N/m, $c_2 = 1$ N·s/m.

Let $x_1$ and $x_2$ be the displacements of carts 1 and 2 from the equilibrium at $u = 0$. Both are measured positive to the right. Both springs are linear and are unstretched at equilibrium.

The model uses a relative coordinate with this sign convention:
$$
z = x_1 - x_2.
$$
So $z > 0$ when cart 1 is to the right of its equilibrium position relative to cart 2, which means spring 2 is compressed.

The state vector is $\xi = \begin{bmatrix} x_1 & z & \dot x_1 & \dot z \end{bmatrix}^T$, in exactly this order. The input is $u$. The model is $\dot\xi = A\xi + Bu$.

Give the exact $4\times 4$ matrix $A$ and the exact $4\times 1$ matrix $B$, with every entry written as an exact number (integer or exact decimal/fraction).

=== Q3-042 ===
A continuous-time controller $C(s)$ is discretized with sampling period $T = 0.1$ s using the bilinear (Tustin) transformation with frequency prewarping at $\omega_0 = 10$ rad/s:
$$
s = c\,\frac{z-1}{z+1}, \qquad c = \frac{\omega_0}{\tan(\omega_0 T/2)}.
$$
The discrete controller is $C_d(z) = C\!\left(c\,\frac{z-1}{z+1}\right)$, and its frequency response at the real frequency $\omega$ (rad/s) is $C_d(e^{j\omega T})$.

Say that a frequency $\omega$ is *exactly matched* if the substitution sends the unit-circle point $z = e^{j\omega T}$ to the imaginary-axis point $s = j\omega$, with the same $\omega$. When this holds, $C_d(e^{j\omega T}) = C(j\omega)$ for every rational $C$. Here $s = \infty$ does not count as $j\omega$ for any finite $\omega$.

(a) Determine the exact set $S$ of all exactly matched frequencies in the closed interval $0 \leq \omega \leq \pi/T$. Explicitly decide whether each endpoint $\omega = 0$ and $\omega = \pi/T$ belongs to $S$.

(b) $C(s)$ contains an ideal notch with numerator $s^2 + 400$, which places a transmission zero at $\omega = 20$ rad/s in continuous time. Find the discrete frequency $\omega_d \in (0, \pi/T)$ at which $|C_d(e^{j\omega_d T})| = 0$. Give $\omega_d$ in rad/s to 4 significant figures.

Give your final answer as the set $S$ (exact) together with $\omega_d$ (4 significant figures).

=== Q3-043 ===
A block of mass $m_1 = 2$ kg rests on a fixed, frictionless plane inclined at $\theta = 30^\circ$ to the horizontal. A massless, frictionless pulley is mounted at the top of the incline. A linear spring of stiffness $k = 50$ N/m is attached to the block and lies parallel to the incline. Its other end connects to a massless, inextensible rope. The rope runs up the incline, passes over the pulley, and hangs vertically. A mass $m_2 = 1$ kg is attached to the free end of the rope. The hanging mass moves through a fluid that exerts a viscous force of magnitude $c\,|\dot{x}_2|$ opposing its velocity, with $c = 3$ N·s/m. There is no other friction or damping. Gravity is $g = 9.81$ m/s$^2$. Assume the rope stays taut and the masses never reach the pulley.

A control force $u(t)$ (in N) acts on the block, parallel to the incline. Positive $u$ pushes the block **up** the incline, toward the pulley.

With $u = 0$, the system can rest in a static equilibrium. Measure all coordinates from that configuration:
- $x_1$ (m) is the displacement of the block along the incline, positive **down** the incline (away from the pulley).
- $x_2$ (m) is the displacement of the hanging mass, positive **upward**.

Use the state vector $x = \begin{bmatrix} x_1 & \dot{x}_1 & x_2 & \dot{x}_2 \end{bmatrix}^T$ and write the model as $\dot{x} = A x + B u$.

Give the exact matrices $A$ (4×4) and $B$ (4×1), with every entry as an exact number.

=== Q3-044 ===
Two identical planar pendulums hang from fixed pivots $O_1$ (left) and $O_2$ (right). The pivots are at the same height and a horizontal distance $d = 0.6$ m apart. Each pendulum is a point mass $m = 0.5$ kg on a massless rigid rod of length $L = 1$ m.

A linear spring with stiffness $k = 20$ N/m connects the two rods. On each rod it is attached at a distance $a = 0.4$ m below the pivot. Its natural length equals $d$, so the spring is unstretched when both pendulums hang straight down.

Each pivot has viscous friction that produces a torque $-c\,\dot\theta_i$, with $c = 0.1$ N·m·s/rad. Use $g = 9.8$ m/s².

Conventions:
- $\theta_1$ and $\theta_2$ are the angles of the left and right rods from the downward vertical.
- Both angles are positive counterclockwise as seen by the viewer, so a positive angle moves that bob to the right.
- A control torque $u$ (N·m) acts on the left pendulum about $O_1$ only, positive counterclockwise.

Linearize the equations of motion about $\theta_1=\theta_2=0$, $\dot\theta_1=\dot\theta_2=0$, $u=0$ for small angles. Write the result as $\dot x = A x + B u$ with state $x = [\theta_1,\ \dot\theta_1,\ \theta_2,\ \dot\theta_2]^T$.

Give the matrices $A$ ($4\times 4$) and $B$ ($4\times 1$) with every entry as an exact number (terminating decimals are acceptable).

=== Q3-045 ===
A stable linear time-invariant system has the transfer function

$$
G(s)=\frac{Y(s)}{U(s)}=\frac{6.375}{(s+1.5)\,(s^2+s+4.25)},
$$

with time $t$ in seconds. It is open loop, with no feedback. The system starts from rest (all initial conditions zero), and at $t=0$ a unit step $u(t)=1$ for $t\geq 0$ is applied. Let $y(t)$ be the resulting step response.

Define the peak time $t_p$ as the time $t_p>0$ at which $y(t)$ reaches its maximum over all $t\geq 0$. This maximum is attained at exactly one instant. Define the peak value as $y_{\max}=y(t_p)$.

Find $t_p$ (in seconds) and $y_{\max}$, each to 4 significant figures.

=== Q3-046 ===
A unit-feedback control loop has plant $P(s) = \dfrac{K}{s(s+a)}$ with unknown constants $K > 0$ and $a > 0$, and controller $C(s) = 1$. The loop uses negative feedback: $u = r - y$, and $Y(s) = P(s)U(s)$. The system starts at rest. A unit step $r(t) = 1$ for $t \geq 0$ is applied.

The measured closed-loop step response has these properties:
- Its largest value is $1.10$. The percent overshoot is defined as $(y_{\max} - y_\infty)/y_\infty$, so it is $10\%$, since $y_\infty = 1$.
- The peak time is $t_p = 1.000$ s. This is the time at which $y_{\max}$ occurs.

Work in three stages:

1. Find the closed-loop damping ratio $\zeta$ and natural frequency $\omega_n$.
2. From these, find the plant constants $K$ and $a$.
3. The loop gain is now multiplied by 4. The plant becomes $4K/(s(s+a))$ with the same $a$, and everything else is unchanged. For the new closed loop's unit-step response, call the local maxima of $y(t)$ for $t > 0$ that exceed $1$ the overshoot peaks, numbered in time order. Find the time $t_2$ of the **second** overshoot peak and its height $y(t_2)$.

Give $t_2$ (in seconds) and $y(t_2)$, each as a decimal to 4 significant figures.

=== Q3-047 ===
Consider the stable, linear time-invariant system with transfer function

$$
G(s) = \frac{(s-1)(s-2)}{(s+1)(s+2)(s+3)}.
$$

It has two real right-half-plane zeros, at $s=1$ and $s=2$. Let $y(t)$ be its unit-step response: the input is $u(t)=1$ for $t \geq 0$ and all initial conditions are zero. There is no feedback; $G$ is the open-loop system.

A *sign change* of $y$ is a time $t^\ast > 0$ such that $y(t^\ast)=0$ and, for all sufficiently small $\varepsilon>0$, $y(t^\ast-\varepsilon)$ and $y(t^\ast+\varepsilon)$ are nonzero with opposite signs. The instant $t=0$ is not counted.

(a) How many sign changes does $y(t)$ have on $t>0$? Give an integer.

(b) Give the time $t_1$ of the first sign change. State it as an exact closed-form expression and also as a decimal to 4 significant figures.

=== Q3-048 ===
A plant $P(s) = \dfrac{1}{s(s+1)}$ is controlled by a lead-type controller $C(s) = k\,(s+a)$ with $k = 5$ and $a = 2$. The loop is closed with **unity negative feedback**: $u = C(s)\,(r - y)$, where $r$ is the reference and $y$ the plant output. So the closed-loop transfer function from $r$ to $y$ is $T(s) = \dfrac{L(s)}{1 + L(s)}$ with $L(s) = C(s)P(s)$.

Define percent overshoot for a unit step in $r$ (zero initial conditions) as $PO = 100\,\dfrac{\max_{t \geq 0} y(t) - y_\infty}{y_\infty}$, where $y_\infty = \lim_{t\to\infty} y(t)$.

(a) Compute the percent overshoot of $T(s)$ to 4 significant figures. Note that $T(s)$ has a left-half-plane zero at $s = -a$.

(b) Consider the "no-zero" reference system $T_0(s) = \dfrac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$. It has the same denominator as $T(s)$ and unit DC gain. Does the percent overshoot of $T(s)$ exceed that of $T_0(s)$? Answer yes or no, and give the percent overshoot of $T_0(s)$ to 4 significant figures.
