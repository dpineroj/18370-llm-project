## Question 3

### R5-001

**Question:**
A cart moves on a horizontal track. An inverted pendulum is hinged to the cart. Use these modelling assumptions:

- The cart has mass $M = 2$ kg. Its position $p$ (m) is measured along the track and is positive to the right.
- The pendulum is a massless rigid rod of length $\ell = 0.8$ m with a point mass $m = 0.5$ kg at its free end. The rod is attached to the cart by a frictional hinge (pivot).
- $\theta$ (rad) is the angle of the rod from the upward vertical. $\theta > 0$ when the point mass is displaced to the right of the pivot, so the point mass is at horizontal position $p + \ell\sin\theta$ and height $\ell\cos\theta$ above the pivot.
- A horizontal force $F$ (N), positive to the right, acts on the cart. It is the only input.
- The track exerts a viscous friction force $-b\,\dot p$ on the cart, with $b = 0.4$ N s/m.
- The pivot has viscous friction that opposes the relative rotation of the rod with respect to the cart. The torque on the rod about the pivot is $-c\,\dot\theta$ (positive in the direction of increasing $\theta$), with $c = 0.12$ N m s/rad. An equal and opposite torque acts on the cart.
- Gravity is $g = 9.8$ m/s$^2$. The wheels are massless, and there is no other friction or other force.

Take the state $x = [\,p,\ \dot p,\ \theta,\ \dot\theta\,]^T$ and the input $u = F$. Linearize the equations of motion about the upright equilibrium $x = 0$, $u = 0$ to obtain $\dot x = A x + B u$.

Give exact entries for all 16 elements of $A$ and all 4 elements of $B$, as exact fractions or terminating decimals.

**Correct Answer:**
**Kinematics and energies.** The point mass is at $(p+\ell\sin\theta,\ \ell\cos\theta)$.

- Kinetic energy: $T=\tfrac12(M+m)\dot p^2 + m\ell\cos\theta\,\dot p\dot\theta + \tfrac12 m\ell^2\dot\theta^2$.
- Potential energy: $V = mg\ell\cos\theta$.
- Generalized forces: $Q_p = F - b\dot p$ and $Q_\theta = -c\dot\theta$. The reaction torque on the cart does no work in $p$, because the cart only translates.

Lagrange's equations:

$(M+m)\ddot p + m\ell\cos\theta\,\ddot\theta - m\ell\sin\theta\,\dot\theta^2 = F - b\dot p$

$m\ell\cos\theta\,\ddot p + m\ell^2\ddot\theta - mg\ell\sin\theta = -c\dot\theta$

**Linearize** using $\cos\theta\approx1$, $\sin\theta\approx\theta$, and dropping $\dot\theta^2$:

$\begin{bmatrix}M+m & m\ell\\ m\ell & m\ell^2\end{bmatrix}\begin{bmatrix}\ddot p\\ \ddot\theta\end{bmatrix} = \begin{bmatrix}F - b\dot p\\ mg\ell\,\theta - c\dot\theta\end{bmatrix}$

Insert the numbers:

- The mass matrix is $\begin{bmatrix}2.5 & 0.4\\ 0.4 & 0.32\end{bmatrix}$, with determinant $0.64$.
- The right-hand side is $[\,F-0.4\dot p,\ \ 3.92\theta - 0.12\dot\theta\,]^T$.
- The inverse of the mass matrix is $\frac{1}{0.64}\begin{bmatrix}0.32 & -0.4\\ -0.4 & 2.5\end{bmatrix}$.

Solving for the accelerations:

$\ddot p = 0.5F - 0.2\dot p - 2.45\theta + 0.075\dot\theta$

$\ddot\theta = -0.625F + 0.25\dot p + 15.3125\theta - 0.46875\dot\theta$

Final result:

$A=\begin{bmatrix}0&1&0&0\\ 0&-0.2&-2.45&0.075\\ 0&0&0&1\\ 0&0.25&15.3125&-0.46875\end{bmatrix},\qquad B=\begin{bmatrix}0\\ 0.5\\ 0\\ -0.625\end{bmatrix}$

As fractions: $-0.2=-\tfrac15$, $-2.45=-\tfrac{49}{20}$, $0.075=\tfrac{3}{40}$, $0.25=\tfrac14$, $15.3125=\tfrac{245}{16}$, $-0.46875=-\tfrac{15}{32}$, $0.5=\tfrac12$, $-0.625=-\tfrac58$.

**Topic:**
Cart-pendulum linearization with pivot friction

### R5-002

**Question:**
Two open cylindrical tanks are connected in series. Liquid enters Tank 1 from the top at volumetric flow rate $q_{in}(t)$ in $\text{m}^3/\text{s}$.

**Tank 1**
- Constant cross-sectional area $A_1 = 0.5\ \text{m}^2$.
- Liquid level $h_1(t)$ in m, measured upward from the tank bottom.
- Tank 1 drains through a bottom orifice into Tank 2. The orifice flow is $q_1 = c\sqrt{h_1}$, with $c = 0.02\ \text{m}^{2.5}/\text{s}$.

**Tank 2**
- Constant cross-sectional area $A_2 = 0.8\ \text{m}^2$.
- Wall height $H = 2\ \text{m}$.
- Liquid level $h_2(t)$ in m, measured upward from the tank bottom.
- A positive-displacement pump removes liquid from Tank 2 at a constant rate $q_p = 0.01\ \text{m}^3/\text{s}$, regardless of $h_2$.

**Conventions**
- The liquid is incompressible.
- Neither tank overflows or empties during the motion considered.
- Every flow is positive in the direction described: into Tank 1, from Tank 1 to Tank 2, and out of Tank 2.

**Measured output**
The output is the ullage of Tank 2, $y(t) = H - h_2(t)$. This is the distance in m from the top rim of Tank 2 down to its liquid surface. It is positive downward, so $y$ increases when Tank 2 drains.

**Operating point**
The system is linearized about an equilibrium with:
- $q_{in} = q_{in,0}$,
- Tank 1 at its corresponding steady level $h_{1,0}$,
- Tank 2 at $h_{2,0} = 1\ \text{m}$.

Define the deviation variables $\delta q_{in} = q_{in} - q_{in,0}$ and $\delta y = y - y_0$, where $y_0 = H - h_{2,0}$.

**Task**
Derive the linearized transfer function $G(s) = \Delta Y(s)/\Delta Q_{in}(s)$ from $\delta q_{in}$ to $\delta y$, assuming zero initial deviations. Give $G(s)$ as an exact rational function of $s$ with numerical coefficients.

**Correct Answer:**
**Model**

The mass balances for the two tanks are:
- $A_1\dot h_1 = q_{in} - c\sqrt{h_1}$
- $A_2\dot h_2 = c\sqrt{h_1} - q_p$

The output is $y = H - h_2$.

**Equilibrium**

Tank 2 is in equilibrium only if its inflow equals the pump rate: $c\sqrt{h_{1,0}} = q_p$. This gives $\sqrt{h_{1,0}} = 0.01/0.02 = 0.5$, so $h_{1,0} = 0.25\ \text{m}$.

Tank 1 is then in equilibrium when $q_{in,0} = q_p = 0.01\ \text{m}^3/\text{s}$.

Any value of $h_{2,0}$ is an equilibrium, which already signals an integrator.

**Linearization**

Linearize the orifice flow about $h_{1,0}$:
$$
\delta q_1 = \frac{c}{2\sqrt{h_{1,0}}}\,\delta h_1 = \frac{0.02}{2(0.5)}\,\delta h_1 = 0.02\,\delta h_1.
$$

The linearized balances are:
- $0.5\,\dot{\delta h_1} = \delta q_{in} - 0.02\,\delta h_1$
- $0.8\,\dot{\delta h_2} = 0.02\,\delta h_1$, since the pump flow does not vary
- $\delta y = -\delta h_2$

**Laplace transform**

From the Tank 1 balance:
$$
\Delta H_1 = \frac{1}{0.5s + 0.02}\,\Delta Q_{in} = \frac{2}{s + 0.04}\,\Delta Q_{in}.
$$

From the Tank 2 balance:
$$
\Delta H_2 = \frac{0.02}{0.8s}\,\Delta H_1 = \frac{0.025}{s}\cdot\frac{2}{s + 0.04}\,\Delta Q_{in} = \frac{0.05}{s(s + 0.04)}\,\Delta Q_{in}.
$$

Applying the sign flip of the ullage measurement gives the result.

**Final result**
$$
G(s) = -\frac{0.05}{s(s+0.04)} = -\frac{0.05}{s^2 + 0.04s} = -\frac{1.25}{s(25s+1)}.
$$

This is a first-order lag with time constant 25 s, in series with an integrator of gain $1/A_2$, with a negative sign because of the ullage output.

**Topic:**
Series tanks with pumped outflow linearization

### R5-003

**Question:**
An armature-controlled DC motor drives a load inertia through a flexible shaft. Use the following physical description and conventions.

- **Angles.** $\theta_m$ is the motor rotor angle and $\theta_L$ is the load angle, both in rad. Both are measured in the same rotational direction, called "positive". Both are zero when the shaft is untwisted. The speeds are $\omega_m = \dot\theta_m$ and $\omega_L = \dot\theta_L$.
- **Electrical part.** The armature has resistance $R = 1\ \Omega$. Its inductance is negligible, so the current responds instantly. The applied armature voltage is $V$. The back-emf is $e = K_e\,\omega_m$ with $K_e = 0.1$ V·s/rad, and it opposes $V$. The armature current is therefore $i = (V - K_e\omega_m)/R$.
- **Motor torque.** The motor torque on the rotor is $\tau_m = K_t\, i$ with $K_t = 0.1$ N·m/A. It acts in the positive direction when $i > 0$.
- **Inertias.** The rotor inertia is $J_m = 0.01$ kg·m². The load inertia is $J_L = 0.04$ kg·m². There is no bearing friction on either inertia.
- **Shaft.** The shaft has torsional stiffness $k = 2$ N·m/rad and internal viscous damping $c = 0.02$ N·m·s/rad. The shaft torque on the load is $k(\theta_m - \theta_L) + c(\omega_m - \omega_L)$ in the positive direction. An equal and opposite torque acts on the rotor.
- **External load torque.** A torque of magnitude $\tau_L$ acts on the load inertia in the **negative** direction, so it brakes the load when $\tau_L > 0$.

Use the state vector $x = [\theta_m,\ \omega_m,\ \theta_L,\ \omega_L]^T$ in exactly this order. Use the input vector $u = [V,\ \tau_L]^T$ in exactly this order.

(a) Derive the matrices $A$ ($4\times 4$) and $B$ ($4\times 2$) of the model $\dot x = Ax + Bu$. Give all entries as exact numbers.

(b) Take the output $y = \theta_L$ and set $\tau_L = 0$. Give the transfer function $G(s) = \Theta_L(s)/V(s)$ as an exact ratio of polynomials in $s$, with a monic denominator and exact numerical coefficients.

**Correct Answer:**
**Equations of motion.**

The electrical damping coefficient is $b = K_tK_e/R = 0.01$ N·m·s/rad. The motor torque is therefore $\tau_m = (K_t/R)V - b\,\omega_m = 0.1V - 0.01\omega_m$.

The rotor equation is

$J_m\dot\omega_m = \tau_m - [k(\theta_m-\theta_L) + c(\omega_m-\omega_L)]$

The load equation is

$J_L\dot\omega_L = k(\theta_m-\theta_L) + c(\omega_m-\omega_L) - \tau_L$

Substituting the numbers gives:

- $\dot\omega_m = 10V - \omega_m - 200(\theta_m-\theta_L) - 2(\omega_m-\omega_L)$
- $\dot\omega_L = 50(\theta_m-\theta_L) + 0.5(\omega_m-\omega_L) - 25\tau_L$

**(a)** With $x = [\theta_m,\omega_m,\theta_L,\omega_L]^T$ and $u = [V,\tau_L]^T$:

$A = \begin{bmatrix} 0 & 1 & 0 & 0\\ -200 & -3 & 200 & 2\\ 0 & 0 & 0 & 1\\ 50 & 0.5 & -50 & -0.5\end{bmatrix},\qquad B = \begin{bmatrix} 0 & 0\\ 10 & 0\\ 0 & 0\\ 0 & -25\end{bmatrix}$

**(b)** Take Laplace transforms with zero initial conditions and $\tau_L = 0$.

The load equation gives $(J_Ls^2+cs+k)\Theta_L = (cs+k)\Theta_m$.

The rotor equation gives $(J_ms^2+(b+c)s+k)\Theta_m - (cs+k)\Theta_L = (K_t/R)V$.

Eliminating $\Theta_m$ gives

$\big[(J_ms^2+(b+c)s+k)(J_Ls^2+cs+k)-(cs+k)^2\big]\Theta_L = (K_t/R)(cs+k)V$

The bracket simplifies to

$J_mJ_Ls^4 + (J_mc+J_L(b+c))s^3 + (k(J_m+J_L)+bc)s^2 + bk\,s$

With the given numbers this is $0.0004s^4 + 0.0014s^3 + 0.1002s^2 + 0.02s$.

The numerator is $0.1(0.02s+2) = 0.002s + 0.2$.

Dividing numerator and denominator by $0.0004$:

$G(s) = \dfrac{5s+500}{s^4+3.5s^3+250.5s^2+50s} = \dfrac{5(s+100)}{s(s^3+3.5s^2+250.5s+50)}$

As a consistency check, $\operatorname{tr}A = -3.5$, which matches the $s^3$ coefficient.

**Final result:** $A$ and $B$ are as given in (a), and $G(s) = \dfrac{5s+500}{s^4+3.5s^3+250.5s^2+50s}$.

**Topic:**
Flexible-shaft DC motor state model

### R5-004

**Question:**
A solid steel ball rolls without slipping along a beam that pivots about a fixed horizontal axis. The model is planar: everything moves in one vertical plane.

**Geometry and parameters**

- The ball is a uniform solid sphere of radius $R = 0.02$ m and mass $m = 0.05$ kg. Its moment of inertia about its centre is $J = \tfrac{2}{5} m R^2$.
- The ball sits on two parallel rails. The rails are separated by $w = 0.024$ m, measured perpendicular to the plane of motion.
- The ball touches each rail at one point. It rolls about the line joining the two contact points. This gives an effective rolling radius $\rho$, which is the distance from the ball centre to that line.
- The rails are recessed so that the ball centre always lies on a straight line through the pivot axis, fixed in the beam. Ignore any offset of the centre from this line.
- Gravity is $g = 9.81\ \text{m/s}^2$ and acts vertically downward.
- Neglect rolling resistance and air drag.

**Coordinates and sign conventions**

- $\theta(t)$ is the beam angle from the horizontal. $\theta$ is positive counterclockwise, which means the right-hand end of the beam rises.
- $r(t)$ is the position of the ball centre along the beam, measured from the pivot axis. $r$ is positive toward the right-hand end of the beam.

**Actuation**

- The beam angle is set kinematically by a motor. The beam's own dynamics do not matter: treat $\theta(t)$ as a prescribed input.
- The motor shaft angle $\alpha(t)$ drives a crank of length $d = 0.015$ m. The crank is linked to the beam at distance $L = 0.5$ m from the pivot.
- For small angles this gives $\theta = (d/L)\,\alpha$, with $\alpha > 0$ producing $\theta > 0$.

**Tasks**

(a) Derive the equation of motion for $r$. Include the rotational inertia of the ball, and note that the ball's absolute angular velocity also depends on the beam's rotation.

(b) Linearize about the equilibrium $r = 0$, $\theta = 0$, $\alpha = 0$. Find the transfer function $G(s) = R(s)/A(s)$ from the motor angle $\alpha$ to the ball position $r$, with zero initial conditions. Give $G(s)$ **exactly**, as a ratio of polynomials in $s$ with exact rational coefficients.

(c) Give **all** finite zeros of $G(s)$, each to 4 significant figures.

(d) Give the constant $K = \lim_{s\to 0} s^2 G(s)$ to 4 significant figures.

**Correct Answer:**
**Rolling radius.** Each contact point is at distance $R$ from the ball centre and at lateral offset $w/2$ from the plane of motion. So

$$
\rho = \sqrt{R^2 - (w/2)^2} = \sqrt{0.0004 - 0.000144} = 0.016\ \text{m}.
$$

**Rolling constraint.** Use beam-fixed unit vectors: $e_1 = (\cos\theta, \sin\theta)$ along the beam and $e_2 = (-\sin\theta, \cos\theta)$ normal to it. Let $\omega$ be the ball's absolute angular velocity, counterclockwise positive.

The contact line is at $-\rho e_2$ from the centre. The contact point must have zero velocity relative to the beam:

$$
\dot r\, e_1 + (\omega - \dot\theta)\,\hat k \times(-\rho e_2) = \big(\dot r + (\omega - \dot\theta)\rho\big)e_1 = 0.
$$

Therefore $\omega = \dot\theta - \dot r/\rho$.

**Energies.** The ball centre is at $r e_1$.

- Kinetic energy: $T = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) + \tfrac12 J(\dot\theta - \dot r/\rho)^2$.
- Potential energy: $V = m g r \sin\theta$.

**(a) Equation of motion.** Apply Lagrange's equation in $r$:

$$
\Big(m + \frac{J}{\rho^2}\Big)\ddot r - \frac{J}{\rho}\ddot\theta - m r\dot\theta^2 + m g\sin\theta = 0.
$$

**(b) Linearization.** Near the equilibrium, $r\dot\theta^2$ is second order and $\sin\theta \approx \theta$. Dividing by $m$:

$$
\Big(1 + \frac{J}{m\rho^2}\Big)\ddot r = \frac{J}{m\rho}\ddot\theta - g\theta.
$$

The numerical coefficients are:

- $\dfrac{J}{m\rho^2} = \dfrac{0.4 \cdot 0.0004}{0.000256} = \dfrac58$, so $1 + \dfrac{J}{m\rho^2} = \dfrac{13}{8}$.
- $\dfrac{J}{m\rho} = \dfrac{0.4 \cdot 0.0004}{0.016} = 0.01 = \dfrac{1}{100}$ m.

This gives

$$
\frac{R(s)}{\Theta(s)} = \frac{8}{13}\cdot\frac{s^2/100 - 981/100}{s^2} = \frac{8\,(s^2 - 981)}{1300\,s^2}.
$$

With $\Theta = (d/L)A = \tfrac{3}{100}A$:

$$
G(s) = \frac{R(s)}{A(s)} = \frac{24\,(s^2 - 981)}{130000\,s^2} = \frac{3\,(s^2 - 981)}{16250\,s^2} = \frac{3s^2 - 2943}{16250\,s^2}.
$$

**(c) Zeros.** The zeros are $s = \pm\sqrt{981}$, that is, $s \approx +31.32$ and $s \approx -31.32$. These are two real zeros, and one of them is in the right half-plane. The plant also has a double pole at $s = 0$.

**(d) Gain.** $K = \lim_{s\to0} s^2 G(s) = -2943/16250 \approx -0.1811$ m/rad. The gain is negative because with the stated conventions, raising the right end of the beam rolls the ball toward negative $r$.

Final result:

$$
G(s) = \frac{3s^2 - 2943}{16250\,s^2}, \qquad \text{zeros } \{-31.32,\ +31.32\}, \qquad K = -0.1811\ \text{m/rad}.
$$

**Topic:**
Ball on beam with rolling inertia

### R5-005

**Question:**
A metal rod is heated at one end. It is modeled as two lumped thermal masses connected in series:

- Mass 1 (the heated end) has heat capacity $C_1 = 400$ J/K and temperature $T_1(t)$ in °C.
- Mass 2 (the far end) has heat capacity $C_2 = 600$ J/K and temperature $T_2(t)$ in °C.
- Heat is conducted between the masses through a thermal resistance $R_{12} = 0.05$ K/W. The heat flow from mass 1 to mass 2 is $(T_1 - T_2)/R_{12}$.
- Only mass 2 loses heat to the surroundings, which are at a constant ambient temperature $T_a$. This loss passes through a thermal resistance $R_2 = 0.2$ K/W, so the heat flow from mass 2 to ambient is $(T_2 - T_a)/R_2$. Mass 1 is perfectly insulated from the ambient.
- An electric heater delivers power $q(t)$ (W) into mass 1. Positive $q$ adds heat.
- A cooling clamp extracts power $w(t)$ (W) from mass 2. Positive $w$ removes heat from mass 2.

Use these conventions:

- State: $x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} T_1 - T_a \\ T_2 - T_a \end{bmatrix}$, the temperatures measured relative to ambient.
- Input: $u = \begin{bmatrix} q \\ w \end{bmatrix}$.
- Output: $y = T_1 - T_a$, measured by a sensor on the heated end.
- Model: $\dot{x} = Ax + Bu$, $y = Cx + Du$.

(a) Using energy balances, give the matrices $A$, $B$, $C$, $D$ as exact fractions.

(b) Give the DC gain matrix $G(0) = -CA^{-1}B + D$ as exact values in K/W. This is the $1\times 2$ row containing the steady-state change of $y$ per unit constant $q$ and per unit constant $w$.

**Correct Answer:**
**Energy balances.** Each heat capacity times its rate of temperature change equals the net heat flowing in.

Mass 1:
$$
C_1\dot T_1 = q - \frac{T_1 - T_2}{R_{12}}
$$

Mass 2:
$$
C_2\dot T_2 = \frac{T_1 - T_2}{R_{12}} - \frac{T_2 - T_a}{R_2} - w
$$

$T_a$ is constant and $T_1 - T_2 = x_1 - x_2$. Substituting $x_i = T_i - T_a$ gives:

$$
\dot x_1 = -\frac{1}{R_{12}C_1}x_1 + \frac{1}{R_{12}C_1}x_2 + \frac{1}{C_1}q
$$

$$
\dot x_2 = \frac{1}{R_{12}C_2}x_1 - \left(\frac{1}{R_{12}C_2} + \frac{1}{R_2C_2}\right)x_2 - \frac{1}{C_2}w
$$

**Numbers.** The conductances are $1/R_{12} = 20$ W/K and $1/R_2 = 5$ W/K. Then:

- $\frac{20}{400} = \frac{1}{20}$
- $\frac{20}{600} = \frac{1}{30}$
- $\frac{25}{600} = \frac{1}{24}$

**(a)**
$$
A = \begin{bmatrix} -\tfrac{1}{20} & \tfrac{1}{20} \\ \tfrac{1}{30} & -\tfrac{1}{24}\end{bmatrix},\quad B = \begin{bmatrix} \tfrac{1}{400} & 0 \\ 0 & -\tfrac{1}{600}\end{bmatrix},\quad C = \begin{bmatrix} 1 & 0\end{bmatrix},\quad D = \begin{bmatrix} 0 & 0\end{bmatrix}
$$

The units of $A$ are 1/s and the units of $B$ are K/J.

**(b)** The determinant of $A$ is
$$
\det A = \tfrac{1}{20}\cdot\tfrac{1}{24} - \tfrac{1}{20}\cdot\tfrac{1}{30} = \tfrac{1}{480} - \tfrac{1}{600} = \tfrac{1}{2400}.
$$

So the inverse is
$$
A^{-1} = 2400\begin{bmatrix} -\tfrac{1}{24} & -\tfrac{1}{20} \\ -\tfrac{1}{30} & -\tfrac{1}{20}\end{bmatrix} = \begin{bmatrix} -100 & -120 \\ -80 & -120\end{bmatrix}.
$$

Next:
$$
CA^{-1}B = \begin{bmatrix} -100 & -120\end{bmatrix}B = \begin{bmatrix} -\tfrac{100}{400} & \tfrac{120}{600}\end{bmatrix} = \begin{bmatrix} -0.25 & 0.2\end{bmatrix}.
$$

Therefore $G(0) = -CA^{-1}B = \begin{bmatrix} 0.25 & -0.2\end{bmatrix}$.

**Physical check.** At steady state, all of the heater power $q$ flows through $R_{12}$, and the net power $q - w$ leaves through $R_2$. That gives $x_2 = R_2(q - w)$ and $x_1 = x_2 + R_{12}q = (R_{12} + R_2)q - R_2 w$. These match the values above: $R_{12} + R_2 = 0.25$ and $-R_2 = -0.2$.

Final result:
$A = \begin{bmatrix} -1/20 & 1/20 \\ 1/30 & -1/24\end{bmatrix}$, $B = \begin{bmatrix} 1/400 & 0 \\ 0 & -1/600\end{bmatrix}$, $C = \begin{bmatrix}1 & 0\end{bmatrix}$, $D = \begin{bmatrix}0 & 0\end{bmatrix}$.
$G(0) = \begin{bmatrix} 1/4 & -1/5\end{bmatrix}$ K/W.

**Topic:**
Two-mass thermal rod state model

### R5-006

**Question:**
A rigid, massless lever moves in a horizontal plane, so gravity plays no role. It rotates about a frictionless pivot $O$. Let $\theta$ be the lever's rotation from its reference line, positive counterclockwise. Positive $\theta$ moves points to the right of $O$ in the $+$ direction and points to the left of $O$ in the $-$ direction. All translational displacements below are measured perpendicular to the lever's reference line, with $+$ as defined here.

- A point mass $m_1 = 2\ \text{kg}$ is rigidly fixed to the lever at distance $a = 0.6\ \text{m}$ to the left of $O$.
- A linear spring $k_1 = 800\ \text{N/m}$ connects the lever, at distance $c = 0.4\ \text{m}$ to the right of $O$, to the fixed ground.
- At the right end of the lever, at distance $b = 0.5\ \text{m}$ from $O$, a linear spring $k_2 = 500\ \text{N/m}$ connects the lever to a block of mass $m_2 = 1\ \text{kg}$. The block slides without friction along the $\pm$ direction. Its displacement is $y$, with positive $y$ in the $+$ direction.
- Both springs act along the $\pm$ direction and are unstretched when $\theta = 0$ and $y = 0$.
- For small motions, take the displacement of a lever point at distance $d$ from $O$ as $d\,\theta$ (with sign as above). There is no damping and no external input.

Using the generalized coordinates $q = [\theta,\ y]^T$:
(a) Derive the linearized equations of motion in the form $M\ddot q + Kq = 0$.
(b) Find all undamped natural frequencies of the system in rad/s, each as a decimal to 4 significant figures.

**Correct Answer:**
**Kinetic energy.** Mass $m_1$ moves with speed $a\dot\theta$ and the block with speed $\dot y$:
$T = \tfrac12 m_1 a^2\dot\theta^2 + \tfrac12 m_2 \dot y^2$.

**Potential energy.**
- The attachment point of $k_1$ is displaced by $c\theta$, so spring 1 stores $\tfrac12 k_1 c^2\theta^2$.
- The lever end is displaced by $b\theta$ and the block by $y$, so spring 2 stretches by $y - b\theta$ and stores $\tfrac12 k_2 (y-b\theta)^2$.

So $V = \tfrac12 k_1 c^2\theta^2 + \tfrac12 k_2 (y-b\theta)^2$.

**(a) Equations of motion.** Lagrange's equations give
$$
m_1 a^2\ddot\theta + (k_1c^2 + k_2 b^2)\theta - k_2 b\, y = 0,
$$
$$
m_2\ddot y - k_2 b\,\theta + k_2 y = 0.
$$

Hence
$$
M = \begin{bmatrix} m_1a^2 & 0\\ 0 & m_2\end{bmatrix} = \begin{bmatrix}0.72 & 0\\ 0 & 1\end{bmatrix},\qquad K = \begin{bmatrix} k_1c^2+k_2b^2 & -k_2 b\\ -k_2 b & k_2\end{bmatrix} = \begin{bmatrix}253 & -250\\ -250 & 500\end{bmatrix}.
$$

The units are kg·m², kg, N·m/rad, N/rad and N/m as appropriate.

**(b) Natural frequencies.** Set $\det(K - \lambda M) = 0$ with $\lambda = \omega^2$:
$$
(253 - 0.72\lambda)(500-\lambda) - 250^2 = 0 \;\Rightarrow\; 0.72\lambda^2 - 613\lambda + 64000 = 0.
$$

The roots are
$$
\lambda = \frac{613 \pm \sqrt{613^2 - 4(0.72)(64000)}}{1.44} = \frac{613 \pm \sqrt{191449}}{1.44}.
$$

Numerically, $\sqrt{191449} \approx 437.5489$, so $\lambda_1 \approx 121.841$ and $\lambda_2 \approx 729.548$ (rad/s)².

Then $\omega_1 = \sqrt{\lambda_1} \approx 11.038$ rad/s and $\omega_2 = \sqrt{\lambda_2} \approx 27.010$ rad/s.

**Final result:** The system has two natural frequencies, $\omega_1 \approx 11.04$ rad/s and $\omega_2 \approx 27.01$ rad/s (4 significant figures).

**Topic:**
Lever-coupled masses: two-DOF natural frequencies

### R5-007

**Question:**
An analog circuit is built from two ideal op-amps. Each has infinite open-loop gain, zero input current and zero output impedance, and is assumed to operate linearly. All voltages are node voltages measured with respect to ground. All signals are Laplace-transformed with zero initial conditions. The external input is the voltage $r$ and the output is the voltage $y$.

**Op-amp 1 (integrator stage)**
- The non-inverting input is connected to ground.
- The inverting input (node $n_1$) is connected to:
  - $r$ through resistor $R_1 = 100\ \text{k}\Omega$;
  - the circuit output $y$ through resistor $R_2 = 50\ \text{k}\Omega$;
  - the output of op-amp 1 (node $v_1$) through capacitor $C = 1\ \mu\text{F}$.
- Nothing else connects to $n_1$.

**Op-amp 2 (inverting summer)**
- The non-inverting input is connected to ground.
- The inverting input (node $n_2$) is connected to:
  - $r$ through resistor $R_a = 20\ \text{k}\Omega$;
  - $v_1$ through resistor $R_b = 10\ \text{k}\Omega$;
  - the output of op-amp 2 through feedback resistor $R_f = 20\ \text{k}\Omega$.
- Nothing else connects to $n_2$.
- The output of op-amp 2 is the circuit output $y$. This is the same node that feeds back through $R_2$ to $n_1$.

Define the closed-loop transfer function as $G(s) = Y(s)/R(s)$. The sign convention is the one stated above: $G$ is the ratio of the output node voltage to the input node voltage, both measured with respect to ground, so a positive DC gain means $y$ and $r$ have the same sign in steady state. Take $s$ in rad/s.

Give $G(s)$ as an exact ratio of polynomials in $s$ with numerical coefficients, including its sign.

**Correct Answer:**
**Step 1: Virtual grounds.** Both non-inverting inputs are grounded and the op-amps are ideal. So $n_1 = n_2 = 0$, and no current flows into either inverting input.

**Step 2: Stage 1, KCL at $n_1$.**
$$
\frac{r}{R_1} + \frac{y}{R_2} + sC\,v_1 = 0 \;\Rightarrow\; v_1 = -\frac{1}{sC}\left(\frac{r}{R_1} + \frac{y}{R_2}\right).
$$

**Step 3: Stage 2, KCL at $n_2$.**
$$
\frac{r}{R_a} + \frac{v_1}{R_b} + \frac{y}{R_f} = 0 \;\Rightarrow\; y = -\frac{R_f}{R_a}\,r - \frac{R_f}{R_b}\,v_1.
$$

**Step 4: Combine.** Let $k = R_f/R_b = 2$. Substituting $v_1$ into the stage-2 equation:
$$
y = -\frac{R_f}{R_a}\,r + \frac{k}{sC}\left(\frac{r}{R_1} + \frac{y}{R_2}\right).
$$

Multiply through by $sCR_2$ and collect terms:
$$
y\,(sCR_2 - k) = r\left(\frac{kR_2}{R_1} - \frac{R_f}{R_a}\,C R_2\, s\right).
$$

The two inversions in the loop make the feedback through $R_2$ positive. That is why the denominator is $sCR_2 - k$, and its root is in the right half-plane.

**Step 5: Insert the numbers.**
- $CR_2 = 10^{-6}\cdot 5\times10^{4} = 0.05$ s
- $k = 2$
- $kR_2/R_1 = 2\cdot 0.5 = 1$
- $R_f/R_a = 1$

So
$$
G(s) = \frac{1 - 0.05\,s}{0.05\,s - 2} = \frac{20 - s}{s - 40}.
$$

There is no pole-zero cancellation. The zero is at $s = 20$ and the pole is at $s = 40$, so the closed loop is unstable. The DC gain is $G(0) = -1/2$, and the high-frequency gain is $-1$.

Final result:
$$
G(s) = \frac{20 - s}{s - 40} = -\frac{s - 20}{s - 40}.
$$

**Topic:**
Op-amp integrator-summer loop transfer function

### R5-008

**Question:**
A rigid pendulum (point mass $m$ on a massless rod of length $l$) swings in a vertical plane. Let $\theta$ be the angle from the **downward** vertical, positive counterclockwise. A motor at the pivot applies a counterclockwise torque $u$. Air drag gives a quadratic torque $-c\,\dot\theta\,|\dot\theta|$. The equation of motion is

$$
m l^2 \ddot\theta = -m g l \sin\theta - c\,\dot\theta\,|\dot\theta| + u .
$$

Parameters: $m = 0.5$ kg, $l = 0.4$ m, $g = 9.81$ m/s$^2$, $c = 0.002$ N·m·s$^2$/rad$^2$.

The pendulum is to make full revolutions at constant angular velocity $\Omega = 5$ rad/s. The nominal trajectory is $\theta_0(t) = \Omega t$, $\dot\theta_0(t) = \Omega$, with a nominal input $u_0(t)$ that produces this motion exactly.

Define the deviation state and input as
$$
x = \begin{pmatrix} \theta - \theta_0(t) \\ \dot\theta - \Omega \end{pmatrix}, \qquad v = u - u_0(t).
$$

The linearization about this **trajectory** is $\dot x = A(t)\,x + B\,v$. This is not the usual linearization about the hanging equilibrium $\theta = 0,\ \dot\theta = 0$.

Give the following as exact expressions with numerical coefficients, as functions of $t$ where needed:
(a) the nominal input $u_0(t)$;
(b) the matrix $A(t)$ and the vector $B$.

**Correct Answer:**
**(a) Nominal input.** Substitute $\theta_0 = \Omega t$, $\dot\theta_0 = \Omega$ and $\ddot\theta_0 = 0$ into the equation of motion:
$$
0 = -mgl\sin(\Omega t) - c\,\Omega|\Omega| + u_0(t),
$$
so
$$
u_0(t) = c\,\Omega^2 + m g l \sin(\Omega t).
$$
With $c\,\Omega^2 = 0.002\cdot 25 = 0.05$ and $mgl = 0.5\cdot 9.81\cdot 0.4 = 1.962$:
$$
u_0(t) = 0.05 + 1.962\,\sin(5t)\ \text{N·m}.
$$

**(b) Linearization.** Write the system as $\dot\theta = \omega$ and $\dot\omega = f(\theta,\omega,u) = \big(-mgl\sin\theta - c\,\omega|\omega| + u\big)/(ml^2)$. Here $J = ml^2 = 0.08$ kg·m$^2$. Take partial derivatives along the trajectory:

- **Gravity term.** $\partial f/\partial\theta = -(mgl/J)\cos\theta_0(t) = -(g/l)\cos(\Omega t)$. This term survives, but it is time-varying. It is not the constant $-g/l$ you get at the hanging equilibrium. Here $g/l = 24.525$.
- **Drag term.** $\dfrac{d}{d\omega}\big(\omega|\omega|\big) = 2|\omega|$. At $\omega = \Omega = 5 > 0$ this equals $2\Omega$, so $\partial f/\partial\omega = -2c\Omega/J = -0.02/0.08 = -0.25$.
  - Using the "secant" coefficient $c\Omega/J = 0.125$ would be wrong.
  - Linearizing at $\omega = 0$, where the drag has zero slope, would also be wrong.
- **Input term.** $\partial f/\partial u = 1/J = 12.5$.
- **Constant terms.** $c\Omega^2$ and the $\sin$ term cancel exactly against $u_0(t)$, so no constant term remains.

Result:
$$u_0(t) = 0.05 + 1.962\sin(5t),\qquad
A(t) = \begin{pmatrix} 0 & 1 \\ -24.525\cos(5t) & -0.25 \end{pmatrix},\qquad
B = \begin{pmatrix} 0 \\ 12.5 \end{pmatrix}.$$

**Topic:**
Linearizing spinning pendulum with quadratic drag

### R5-009

**Question:**
A horizontal, single-acting hydraulic cylinder drives a load mass. Use these coordinates and sign conventions:

- $x(t)$ [m] is the piston/load position, measured from the operating point. Positive $x$ means the cylinder extends, which enlarges the pressurized chamber.
- $p(t)$ [Pa] is the gauge pressure in the chamber, measured from the operating point. The opposite side of the piston is vented to atmosphere.
- $q(t)$ [m$^3$/s] is the valve flow. Positive $q$ means flow into the chamber.

The physical assumptions are:

1. **Mechanics.** The load mass $m$ moves on a horizontal guide, so gravity plays no role. It experiences viscous friction $b\dot x$ opposing motion. The hydraulic force on it is $A p$ in the $+x$ direction, where $A$ is the piston area.
2. **Fluid compressibility.** The chamber contains a fluid volume that is treated as constant, $V$, for the linearized model. The fluid has bulk modulus $\beta$, so the rate of change of chamber pressure is $\dot p = \frac{\beta}{V}\,(\text{net volumetric inflow})$.
3. **Leakage.** Fluid leaks out of the chamber to tank at the rate $C_L\,p$.
4. **Flow balance.** The net inflow equals the valve flow minus the flow absorbed by piston motion ($A\dot x$) minus the leakage.

The parameter values are:

| Parameter | Value |
|---|---|
| $m$ | 150 kg |
| $b$ | 1200 N·s/m |
| $A$ | $1.5\times10^{-3}$ m$^2$ |
| $V$ | $8\times10^{-4}$ m$^3$ |
| $\beta$ | $1.2\times10^{9}$ Pa |
| $C_L$ | $2.5\times10^{-11}$ m$^3$/(s·Pa) |

**(a)** Derive the open-loop transfer function $G(s)=X(s)/Q(s)$ from valve flow to position, assuming zero initial conditions. It is third order.

**(b)** Position is controlled by the proportional law $q(t)=K\,\big(r(t)-x(t)\big)$, where $r$ is the position reference and $K$ is a real constant in m$^2$/s. This is a negative-feedback convention. Determine the set of all real $K$ for which the closed-loop system is asymptotically stable. Give the answer as an interval, with any finite endpoints expressed as decimals to 4 significant figures.

**Correct Answer:**
**Model equations**

Newton's law in the $+x$ direction:
$$
m\ddot x = A p - b\dot x.
$$

The pressure dynamics follow from the flow balance:
$$
\frac{V}{\beta}\dot p = q - A\dot x - C_L p.
$$

Define $c = V/\beta = 8\times10^{-4}/1.2\times10^{9} = \tfrac{2}{3}\times10^{-12}$ m$^3$/Pa.

**Laplace transform (zero initial conditions)**

The mechanical equation gives
$$
(ms^2+bs)X = A P.
$$

The pressure equation gives
$$
(cs+C_L)P = Q - A s X.
$$

Eliminate $P$ using $P = (ms^2+bs)X/A$:
$$
\big[(ms^2+bs)(cs+C_L) + A^2 s\big]X = A\,Q.
$$

**(a) Open-loop transfer function**

$$
G(s) = \frac{A}{m c\, s^3 + (mC_L + bc)\, s^2 + (bC_L + A^2)\, s}.
$$

The coefficients evaluate to:

- $mc = 150\cdot\tfrac{2}{3}\times10^{-12} = 1.0\times10^{-10}$
- $mC_L + bc = 3.75\times10^{-9} + 8\times10^{-10} = 4.55\times10^{-9}$
- $bC_L + A^2 = 3\times10^{-8} + 2.25\times10^{-6} = 2.28\times10^{-6}$

Therefore
$$
G(s) = \frac{1.5\times10^{-3}}{10^{-10}s^3 + 4.55\times10^{-9}s^2 + 2.28\times10^{-6}s} = \frac{1.5\times10^{7}}{s\,(s^2 + 45.5\,s + 22800)}.
$$

**(b) Closed-loop stability**

With $Q = K(R-X)$, the closed-loop characteristic polynomial is $s(s^2+45.5s+22800) + 1.5\times10^{7}K$, that is
$$
s^3 + 45.5\,s^2 + 22800\,s + 1.5\times10^{7}K = 0.
$$

For a cubic $s^3+a_2s^2+a_1s+a_0$, the Routh–Hurwitz conditions for asymptotic stability are $a_2>0$, $a_0>0$, and $a_2a_1>a_0$. Applying them:

- $a_2 = 45.5 > 0$ holds.
- $a_0 > 0$ requires $K > 0$.
- $a_2 a_1 > a_0$ requires $45.5\cdot 22800 = 1\,037\,400 > 1.5\times10^{7}K$, so $K < 0.06916$.

In general form the upper bound is
$$
K_{\max} = \frac{(mC_L+bc)(bC_L+A^2)}{m c A},
$$
which evaluates to exactly $0.06916$ m$^2$/s.

At $K=0$ there is a pole at the origin, and at $K=K_{\max}$ there is an imaginary-axis pole pair. Neither endpoint is asymptotically stable, so both are excluded.

**Final result:** $G(s)=\dfrac{1.5\times10^{7}}{s(s^2+45.5s+22800)}$, and the closed loop is asymptotically stable exactly for
$$
0 < K < 0.06916\ \text{m}^2/\text{s}.
$$

**Topic:**
Hydraulic cylinder model and P-control stability

### R5-010

**Question:**
A linear system is described by a signal-flow graph. Its nodes are the input $r$, internal signals $x_1, x_2, x_3, x_4$, and the output $y = x_5$. Each node's value is the sum of (branch gain) × (source-node value) over all branches entering it. The input $r$ has no entering branches. All signals are Laplace transforms with zero initial conditions. The complete list of branches is:

| From | To | Gain |
|---|---|---|
| $r$ | $x_1$ | $1$ |
| $x_1$ | $x_2$ | $\dfrac{2}{s+1}$ |
| $x_2$ | $x_3$ | $\dfrac{1}{s}$ |
| $x_3$ | $x_4$ | $3$ |
| $x_4$ | $x_5$ | $\dfrac{1}{s+2}$ |
| $x_1$ | $x_4$ | $4$ |
| $x_2$ | $x_1$ | $-1$ |
| $x_3$ | $x_2$ | $-2$ |
| $x_5$ | $x_4$ | $-1$ |

There are no other branches.

This graph has exactly two forward paths from $r$ to $y$. It has exactly three loops: two of them share a node, and the third touches neither of the others.

Use Mason's gain formula to find the exact transfer function $T(s) = Y(s)/R(s)$. Give $T(s)$ as a ratio of polynomials in $s$ with integer coefficients and a monic denominator, with no common factors between numerator and denominator.

**Correct Answer:**
**Loops** (gains):
- $L_1$: $x_1 \to x_2 \to x_1$, with $L_1 = -\dfrac{2}{s+1}$
- $L_2$: $x_2 \to x_3 \to x_2$, with $L_2 = -\dfrac{2}{s}$
- $L_3$: $x_4 \to x_5 \to x_4$, with $L_3 = -\dfrac{1}{s+2}$

$L_1$ and $L_2$ share node $x_2$, so they touch. $L_3$ touches neither of them.

The branch $x_1 \to x_4$ creates no new loop, because there is no path from $\{x_4, x_5\}$ back to $\{x_1, x_2, x_3\}$.

**Graph determinant.** The non-touching pairs are $L_1L_3$ and $L_2L_3$. There are no non-touching triples.

$$
\Delta = 1 - (L_1+L_2+L_3) + L_1L_3 + L_2L_3
$$
$$
= 1 + \frac{2}{s+1} + \frac{2}{s} + \frac{1}{s+2} + \frac{2}{(s+1)(s+2)} + \frac{2}{s(s+2)}.
$$

Multiplying by $s(s+1)(s+2)$:
$$
s(s+1)(s+2) + 2s(s+2) + 2(s+1)(s+2) + s(s+1) + 2s + 2(s+1) = s^3 + 8s^2 + 17s + 6.
$$

**Forward paths.**
- $P_1$: $r \to x_1 \to x_2 \to x_3 \to x_4 \to x_5$.
  - $P_1 = \dfrac{6}{s(s+1)(s+2)}$.
  - It touches all three loops, so $\Delta_1 = 1$.
- $P_2$: $r \to x_1 \to x_4 \to x_5$.
  - $P_2 = \dfrac{4}{s+2}$.
  - It touches $L_1$ (at $x_1$) and $L_3$ (at $x_4, x_5$), but not $L_2$.
  - So $\Delta_2 = 1 - L_2 = \dfrac{s+2}{s}$, which gives $P_2\Delta_2 = \dfrac{4}{s}$.

**Numerator** (multiplied by $s(s+1)(s+2)$):
$$
6 + 4(s+1)(s+2) = 4s^2 + 12s + 14.
$$

The roots of the numerator are $s = -1.5 \pm j\sqrt{5}/2$. These are not roots of the denominator, so there is no common factor.

**Consistency check:** $T(0) = 14/6 = 7/3$. This matches a direct DC analysis: $x_3 = r$, then $x_4 = 7r - x_5$ with $x_5 = x_4/2$, so $y = 7r/3$.

Final result:
$$
T(s) = \frac{Y(s)}{R(s)} = \frac{4s^2 + 12s + 14}{s^3 + 8s^2 + 17s + 6}
$$

**Topic:**
Mason's gain formula, touching loops

### R5-011

**Question:**
A unity negative-feedback loop has a reference $r$, error $e = r - y$, controller $C(s)$ with $u = C(s)\,e$, and plant $P(s)$ with $y = P(s)\,u$. The transfer functions are

$$
P(s) = \frac{3s}{(s+2)(s+5)}, \qquad C(s) = \frac{4(s+1)}{s}.
$$

The loop transfer function is $L(s) = P(s)C(s)$. Use these definitions:

- The **system type** $N$ is the number of poles at $s = 0$ of $L(s)$ after all common factors of its numerator and denominator have been cancelled. A controller pole at the origin does not by itself count.
- The **step error constant** is $K_p = \lim_{s\to 0} L(s)$. This is finite for a type-0 loop.
- The **steady-state step error** is $e_{ss} = \lim_{t\to\infty} e(t)$ when $r(t)$ is a unit step and all initial conditions are zero.

First verify that the closed-loop transfer function from $r$ to $y$ is stable. Then give the ordered triple $(N, K_p, e_{ss})$, with $K_p$ and $e_{ss}$ as exact rational numbers in lowest terms.

**Correct Answer:**
**Loop transfer function.**
$$
L(s) = \frac{3s}{(s+2)(s+5)}\cdot\frac{4(s+1)}{s} = \frac{12\,s\,(s+1)}{s\,(s+2)(s+5)}.
$$

The factor $s$ cancels, which leaves
$$
L(s) = \frac{12(s+1)}{(s+2)(s+5)}.
$$
This reduced form has no pole at $s=0$. The controller's integrator is cancelled by the plant's zero at the origin, so the system type is $N = 0$, not 1.

**Closed-loop stability from $r$ to $y$.**
$$
1 + L(s) = 0 \;\Rightarrow\; (s+2)(s+5) + 12(s+1) = s^2 + 19s + 22 = 0.
$$
All coefficients of this second-order polynomial are positive, so both roots are in the open left half-plane. The map from $r$ to $y$,
$$
T(s) = \frac{12(s+1)}{s^2+19s+22},
$$
is therefore stable.

Remark: the cancelled factor $s$ still appears in other closed-loop maps. For example, $C/(1+L)$ has a pole at the origin, so $u$ grows without bound for a step in $r$. The loop is therefore not internally stable. However, $e$ and $y$ are governed by $T$ and $S = 1 - T$, which are stable, so $e_{ss}$ is well defined.

**Step error constant.**
$$
K_p = \lim_{s\to0} L(s) = \frac{12\cdot 1}{2\cdot 5} = \frac{6}{5}.
$$

**Steady-state step error.** The final value theorem applies because $S(s)$ is stable:
$$
e_{ss} = \lim_{s\to0} s\cdot\frac{1}{1+L(s)}\cdot\frac{1}{s} = \frac{1}{1+K_p} = \frac{1}{1+6/5} = \frac{5}{11}.
$$

The same result follows from the closed loop: $y(\infty) = T(0) = 12/22 = 6/11$, so $e_{ss} = 1 - 6/11 = 5/11$.

**Final result:** $(N, K_p, e_{ss}) = \left(0,\ \tfrac{6}{5},\ \tfrac{5}{11}\right)$.

**Topic:**
System type with origin pole-zero cancellation

### R5-012

**Question:**
A linear time-invariant system has the transfer function

$$
G(s) = \frac{32\,(s+3)}{(s+1)\,(s^2+2s+5)^2}.
$$

Let $g(t)$, $t \geq 0$, be its impulse response, i.e. the output for input $u(t)=\delta(t)$ with zero initial conditions. Equivalently, $g(t)=\mathcal{L}^{-1}\{G(s)\}$ with the one-sided Laplace transform $\mathcal{L}\{f\}(s)=\int_0^\infty f(t)e^{-st}\,dt$.

Use partial fractions to find $g(t)$ exactly. Write it in the form

$$
g(t) = e^{-t}\left[\,a + b\cos 2t + c\sin 2t + d\,t\cos 2t + e\,t\sin 2t\,\right], \quad t \geq 0,
$$

where $a,b,c,d,e$ are real constants. Give the exact values of all five constants $a, b, c, d, e$.

**Correct Answer:**
**Shift the variable.** Since $s^2+2s+5=(s+1)^2+4$, substitute $u=s+1$. Then $s+3=u+2$ and

$$
G = \frac{32(u+2)}{u(u^2+4)^2} = \frac{32}{(u^2+4)^2} + \frac{64}{u(u^2+4)^2}.
$$

Replacing $s$ by $u=s+1$ multiplies the time function by $e^{-t}$.

**Partial fractions of $\dfrac{1}{u(u^2+4)^2}$.** Write

$$
\frac{1}{u(u^2+4)^2} = \frac{A}{u}+\frac{Bu+C}{u^2+4}+\frac{Du+E}{(u^2+4)^2}.
$$

- The cover-up rule at $u=0$ gives $A=1/16$.
- Clearing denominators gives $1 = \tfrac1{16}(u^4+8u^2+16) + Bu^4 + Cu^3 + 4Bu^2 + 4Cu + Du^2 + Eu$.
- Matching coefficients:
  - $u^4$: $B=-1/16$.
  - $u^3$: $C=0$.
  - $u^2$: $\tfrac12+4B+D=0$, so $D=-1/4$.
  - $u^1$: $4C+E=0$, so $E=0$.

Multiplying by 64:

$$
\frac{64}{u(u^2+4)^2}=\frac{4}{u}-\frac{4u}{u^2+4}-\frac{16u}{(u^2+4)^2}.
$$

**Inverse transforms** with $\omega=2$:

- $\mathcal{L}^{-1}\{1/u\}=1$.
- $\mathcal{L}^{-1}\{u/(u^2+\omega^2)\}=\cos\omega t$.
- $\mathcal{L}^{-1}\{u/(u^2+\omega^2)^2\}=\dfrac{t\sin\omega t}{2\omega}$. This follows from $-\frac{d}{du}\frac{\omega}{u^2+\omega^2}$.
- $\mathcal{L}^{-1}\{1/(u^2+\omega^2)^2\}=\dfrac{\sin\omega t-\omega t\cos\omega t}{2\omega^3}$.

Applying these term by term:

- $4/u \to 4$
- $-4u/(u^2+4) \to -4\cos 2t$
- $-16u/(u^2+4)^2 \to -16\cdot\dfrac{t\sin 2t}{4} = -4t\sin 2t$
- $32/(u^2+4)^2 \to 32\cdot\dfrac{\sin 2t-2t\cos 2t}{16} = 2\sin 2t - 4t\cos 2t$

**Result.**

$$
g(t)=e^{-t}\left[\,4-4\cos 2t+2\sin 2t-4t\cos 2t-4t\sin 2t\,\right],\quad t\geq 0.
$$

**Sanity check.** The relative degree is 4, so $g(0)=g'(0)=0$ should hold. The bracket is $0$ at $t=0$, and its derivative there is $0$, so both conditions are satisfied.

**Final answer:** $a=4,\; b=-4,\; c=2,\; d=-4,\; e=-4$.

**Topic:**
Impulse response, repeated complex poles

### R5-013

**Question:**
Consider a single-input single-output feedback loop with these elements:

- Plant: $P(s) = \dfrac{5(s+4)}{s(s+1)(s+8)}$
- Ideal PD controller: $C_{PD}(s) = 2 + 0.5\,s$
- Lead compensator: $C_{L}(s) = \dfrac{3(s+1)}{s+12}$
- Sensor: $H(s) = \dfrac{20}{s+20}$

The signals are connected as follows. The measured output is $y_m = H(s)\,y$. The error is $e = r - y_m$, so the feedback is negative. The error drives the PD controller, the PD controller's output drives the lead compensator, and the lead compensator's output $u$ is the plant input. The plant output is $y = P(s)\,u$.

Let $T(s)$ be the closed-loop transfer function from $r$ to $y$. Write $T(s)$ in coprime (minimal) form by cancelling every common factor of numerator and denominator. Use these definitions for $T$ in that form:

- $n_z$ is the number of finite zeros, counted with multiplicity.
- $n_p$ is the number of finite poles, counted with multiplicity.
- $n_\infty = n_p - n_z$ is the number of zeros at infinity, which is the relative degree.

Give the exact integer triple $(n_z,\ n_p,\ n_\infty)$.

**Correct Answer:**
**Forward path.** Since $C_{PD}(s) = 0.5(s+4)$, the forward path is

$$
G = C_{PD}\,C_L\,P = \frac{0.5(s+4)\cdot 3(s+1)\cdot 5(s+4)}{(s+12)\,s(s+1)(s+8)}.
$$

The lead zero at $s=-1$ cancels the plant pole at $s=-1$. This leaves

$$
G = \frac{7.5(s+4)^2}{s(s+8)(s+12)}.
$$

The zero at $s=-4$ is now a double zero: one factor comes from the PD controller and one from the plant. Neither of these is a cancellation.

**Relative degrees of the parts.** The PD controller has relative degree $-1$. The lead compensator has $0$. The plant has $2$. So $G$ has relative degree $1$. The loop gain $GH$ has relative degree $2 \geq 1$, so the loop is well posed.

**Closed loop.** The closed-loop transfer function is

$$
T = \frac{G}{1+GH} = \frac{7.5(s+4)^2(s+20)}{s(s+8)(s+12)(s+20) + 150(s+4)^2}.
$$

Expanding the denominator gives

$$
s^4 + 40s^3 + 646s^2 + 3120s + 2400.
$$

**Coprimeness check.** The only possible further cancellations are at the numerator roots.

- At $s=-4$ the denominator equals $-2048 \neq 0$.
- At $s=-20$ it equals $38400 \neq 0$.

So this form is coprime. The mode at $s=-1$ is hidden: it is cancelled and does not appear in $T$.

**Counts.**

- Finite zeros: $-4$ (double) and $-20$, so $n_z = 3$.
- Finite poles: the denominator has degree 4, so $n_p = 4$.
- Zeros at infinity: $n_\infty = 4 - 3 = 1$.

**Final answer:** $(n_z, n_p, n_\infty) = (3, 4, 1)$.

**Topic:**
Zeros at infinity with lead and PD

### R5-014

**Question:**
Consider the stable system

$$
G(s)=\frac{s+b}{s^2+2s+5},
$$

where $b$ is a real parameter. Let $y(t)$ be its unit-step response: input $u(t)=1$ for $t\geq 0$, zero initial conditions. Let $y_{ss}=\lim_{t\to\infty}y(t)$.

Definition: the step response **has undershoot** if there is some $t>0$ with $y(t)\,y_{ss}<0$, that is, $y(t)$ is strictly of the opposite sign to the final value. If $y_{ss}=0$, the response has no undershoot by this definition. Touching zero without crossing it does not count.

Find **all** real $b$ for which the step response has undershoot.

- Give your answer as a set of real numbers written as a union of intervals.
- State clearly whether each endpoint and each isolated point is included.
- Any finite endpoint that is not an integer should be given as a decimal to 4 significant figures.

**Correct Answer:**
**Step response.** The poles are $-1\pm 2j$ and $y_{ss}=G(0)=b/5$. Partial fractions of $G(s)/s$ give

$$
y(t)=\frac{b}{5}-e^{-t}\Big[\frac{b}{5}\cos 2t-\frac{5-b}{10}\sin 2t\Big].
$$

The initial slope is $y'(0^+)=\lim_{s\to\infty}sG(s)=1$. The derivative of the step response is the impulse response:

$$
y'(t)=e^{-t}\Big(\cos 2t+\tfrac{b-1}{2}\sin 2t\Big).
$$

**Splitting the response.** Since $y$ is linear in $b$, write $y=\frac{b}{5}p(t)+q(t)$, where:

- $p(t)=1-e^{-t}(\cos2t+\tfrac12\sin2t)$ is the step response of $5/(s^2+2s+5)$.
- $q(t)=\tfrac12 e^{-t}\sin 2t$.

For all $t>0$, $p(t)>0$. Near $0$ this holds because $p'=\tfrac52e^{-t}\sin2t>0$ on $(0,\pi/2)$. Afterwards it holds because $e^{-t}\sqrt{1.25}<1$ for $t>0.112$.

**Case $b<0$.** Here $y_{ss}<0$, but $y'(0^+)=1>0$, so $y(t)>0$ for small $t>0$. There is undershoot for every $b<0$.

**Case $b=0$.** Here $y_{ss}=0$, so there is no undershoot by the definition. (The response $\tfrac12e^{-t}\sin2t$ does change sign, but the definition excludes this case.)

**Case $b>0$.** Here $y_{ss}>0$. Undershoot means $y(t)<0$ for some $t$, which is equivalent to
$$
b<b^*:=\sup_{t>0}\frac{-5q(t)}{p(t)}.
$$
So the undershoot set for $b>0$ is $(0,b^*)$.

- At $b=b^*$ the minimum of $y$ is exactly $0$: the response touches zero but does not cross it. So $b^*$ is excluded.
- For $b>b^*$, $y(t)\geq \frac{b-b^*}{5}p(t)>0$ for all $t>0$, so there is no undershoot.

**Finding $b^*$.** At $b=b^*$ the first negative lobe of $y$ has $y(t^*)=0$ and $y'(t^*)=0$ at the same time.

1. From $y'=0$: $\cos2t=\frac{1-b}{2}\sin2t$. With the lobe in $2t\in(\pi,3\pi/2)$, this gives $\sin 2t=-2/\sqrt{b^2-2b+5}$ and $t^*=\frac{\pi}{2}+\frac12\arctan\frac{2}{1-b}$.
2. Substituting into $y=0$ gives $2b=-e^{-t}\sin2t\,(b^2-2b+5)$.
3. Combining the two gives the scalar equation
$$
b=\sqrt{b^2-2b+5}\;\exp\!\Big(-\frac{\pi}{2}-\frac12\arctan\frac{2}{1-b}\Big).
$$

Later lobes are smaller by a factor $e^{-\pi}$, so they cannot give a larger threshold.

Solving numerically:
- At $b=0.243$, the right-hand side is $0.242880$.
- The derivative of (RHS $-\,b$) is about $-1.093$.
- Hence $b^*\approx 0.24289$, with $t^*\approx 2.17$.

**Final result.** The step response has undershoot exactly for
$$
b\in(-\infty,0)\cup(0,\,0.2429),
$$
with both $b=0$ and $b=b^*\approx0.2429$ excluded. There is no undershoot for $b=0$ or for $b\geq 0.2429$.

**Topic:**
Undershoot from zero and oscillatory poles

### R5-015

**Question:**
Consider the open-loop (no feedback) single-input single-output plant

$$
G(s)=\frac{s-z}{(s+1)(s+2)(s+4)},
$$

where $z$ is a real parameter, so the plant has a single real zero at $s=z$. If $z$ coincides with a pole, the common factor is cancelled and $G(s)$ is taken in reduced form.

The input is a unit step: $u(t)=1$ for $t\geq 0$ and $u(t)=0$ for $t<0$. All initial conditions are zero. Let $y(t)$ be the resulting step response.

The step response is called **monotone** if one of the following holds:
- $y(t)$ is nondecreasing on $[0,\infty)$, or
- $y(t)$ is nonincreasing on $[0,\infty)$.

Find **all** real values of $z$ for which the step response is monotone. Give your answer as an exact set (for example, an interval or a union of intervals with exact endpoints).

**Correct Answer:**
**Setup.** With zero initial conditions, $\dot y(t)=h(t)$, where $h$ is the impulse response. So $y$ is monotone exactly when $h(t)$ does not change sign on $t\geq 0$.

**Partial fractions.** Expand $G(s)=\sum_i R_i/(s+p_i)$:
- $R_{-1}=\dfrac{-1-z}{(1)(3)}=-\dfrac{z+1}{3}$
- $R_{-2}=\dfrac{-2-z}{(-1)(2)}=\dfrac{z+2}{2}$
- $R_{-4}=\dfrac{-4-z}{(-3)(-2)}=-\dfrac{z+4}{6}$

Hence
$$
h(t)=\tfrac16\left[-2(z+1)e^{-t}+3(z+2)e^{-2t}-(z+4)e^{-4t}\right].
$$

**Change of variable.** Put $x=e^{-t}\in(0,1]$. Then $h=\tfrac16\,x\,p(x)$ with
$$
p(x)=-(z+4)x^3+3(z+2)x-2(z+1).
$$

We have $p(1)=0$, consistent with $h(0)=0$ for relative degree 2. Dividing out the factor $(1-x)$ gives
$$
h=\tfrac16\,x(1-x)\,r(x),\qquad r(x)=(z+4)\,x(x+1)-2(z+1).
$$

For $x\in(0,1)$ the factor $x(1-x)$ is positive. So $h$ has a constant sign on $t>0$ exactly when $r$ has a constant sign on $(0,1)$.

**Endpoint values.** $r(1)=2(z+4)-2(z+1)=6>0$ for every $z$. By continuity $r>0$ near $x=1$, which corresponds to small $t$. Therefore a monotone response must be nondecreasing, and we need $r(x)\geq 0$ on $(0,1)$. Also $r(0)=-2(z+1)$.

**Case analysis.**
- **$z>-1$:** $r(0)<0$, so $r<0$ for small $x$, i.e. large $t$. Then $h>0$ for small $t$ and $h<0$ for large $t$. The response is not monotone.
- **$-4\leq z\leq -1$:** $z+4\geq 0$, so $r$ is nondecreasing in $x$. Its minimum over $[0,1]$ is $r(0)=-2(z+1)\geq 0$. The response is monotone.
- **$z<-4$:** $z+4<0$ and $-2(z+1)>0$. Here $r$ is decreasing in $x$, and its minimum over $[0,1]$ is $r(1)=6>0$. The response is monotone.

In the monotone cases the response is nondecreasing, which agrees with the DC gain $G(0)=-z/8>0$.

**Cancellation cases.** At $z=-1$ the plant reduces to $1/((s+2)(s+4))$. At $z=-2$ it reduces to $1/((s+1)(s+4))$, and at $z=-4$ to $1/((s+1)(s+2))$. Each has a nonnegative impulse response, which is consistent with the result above.

**Cross-check by factorization.** For $z\leq -1$:
$$
\frac{s-z}{s+1}=1+\frac{-z-1}{s+1}
$$
has impulse response $\delta(t)+(-z-1)e^{-t}$, which is nonnegative. The remaining factor $1/((s+2)(s+4))$ has the positive impulse response $\tfrac12(e^{-2t}-e^{-4t})$. Convolving two nonnegative impulse responses gives $h\geq 0$.

Note that the pole-zero cancellation $z=-1$ is only one member of the set, so answering just $z=-1$ is incomplete.

**Final result:** the step response is monotone if and only if
$$
z\in(-\infty,\,-1],
$$
that is, $z\leq -1$.

**Topic:**
Monotone step response versus zero location

### R5-016

**Question:**
Consider the linear time-invariant system with input $u$, output $y$, and transfer function

$$
G(s) = \frac{Y(s)}{U(s)} = \frac{-3s^2 + 2s + 8}{2s^2 + 5s + 4}.
$$

All initial conditions are zero for $t < 0$: $y(0^-) = 0$, $\dot y(0^-) = 0$, and the internal state is zero. At $t = 0$ the input is a step of amplitude 2, so $u(t) = 2$ for $t \geq 0$ and $u(t) = 0$ for $t < 0$. There is no feedback; $G(s)$ is the open-loop system.

Find all four of the following quantities:

(a) The steady-state output $y_\infty = \lim_{t\to\infty} y(t)$.

(b) The output immediately after the step, $y(0^+) = \lim_{t \to 0,\, t>0} y(t)$. This is the signed output value at $t=0^+$, not the size of the jump in $|y|$.

(c) The initial slope $\dot y(0^+) = \lim_{t\to 0,\,t>0} \dot y(t)$. This is the right-hand limit of the derivative for $t>0$, so it excludes any impulse at $t=0$.

(d) The high-frequency gain in decibels, defined here as $H_{\mathrm{dB}} = \lim_{\omega\to\infty} 20\log_{10}\lvert G(i\omega)\rvert$. This is a magnitude, so it carries no sign. It refers to $G$ itself and does not include the input amplitude.

Give (a), (b) and (c) as exact numbers. Give (d) as a decimal to 4 significant figures.

**Correct Answer:**
**Stability.** The denominator $2s^2+5s+4$ has discriminant $25-32<0$. Its roots are $s = -1.25 \pm i\,0.661$, both in the open left half-plane, so $G$ is stable and a steady state exists.

**(a) DC gain.** $G(0) = 8/4 = 2$. With input amplitude 2, the final value theorem gives
$y_\infty = \lim_{s\to 0} s\,G(s)\,\tfrac{2}{s} = 2\,G(0) = 4$.

**(b) Initial value.** $G$ is biproper, with numerator and denominator of the same degree. Its high-frequency gain is $D = \lim_{s\to\infty} G(s) = -3/2$. The initial value theorem gives
$y(0^+) = \lim_{s\to\infty} s\,G(s)\,\tfrac{2}{s} = 2D = -3$.
The response starts by jumping in the opposite direction to its final value of 4.

**(c) Initial slope.** Split off the direct term:
$$
G(s) + \tfrac32 = \frac{(-3s^2+2s+8) + \tfrac32(2s^2+5s+4)}{2s^2+5s+4} = \frac{9.5\,s + 14}{2s^2+5s+4}.
$$
The derivative for $t>0$ has transform $sY(s) - y(0^+) = 2G(s) + 3 = 2\left(G(s)+\tfrac32\right)$. Applying the initial value theorem to it:
$$
\dot y(0^+) = \lim_{s\to\infty} s\cdot 2\,\frac{9.5 s + 14}{2s^2+5s+4} = 2\cdot\frac{9.5}{2} = 9.5.
$$

**(d) High-frequency gain in dB.** $\lvert G(i\omega)\rvert \to \lvert -3/2 \rvert = 1.5$ as $\omega\to\infty$. Therefore
$H_{\mathrm{dB}} = 20\log_{10} 1.5 = 3.52183\ldots \approx 3.522$ dB.
This is not the DC gain in dB ($20\log_{10}2 \approx 6.021$). It also does not include the sign of $D$ or the input amplitude.

Final result:
$y_\infty = 4$, $y(0^+) = -3$, $\dot y(0^+) = 9.5$, $H_{\mathrm{dB}} \approx 3.522$ dB.

**Topic:**
Biproper system: DC versus high-frequency gain

### R5-018

**Question:**
A unity negative-feedback loop has reference $r(t)$, output $y(t)$, and loop transfer function

$$
L(s) = \frac{40\,(s+2)}{s^2\,(s+5)\,(s+10)}.
$$

The closed-loop transfer function from $r$ to $y$ is $T(s) = L(s)/(1+L(s))$. All initial conditions are zero.

Define the acceleration constant as $K_a = \lim_{s\to 0} s^2 L(s)$.

The reference is $r(t) = 3t^2$ for $t \geq 0$, and $r(t) = 0$ for $t < 0$. Note that this is **not** the unit parabola $t^2/2$.

Define the **tracking deviation** as $d(t) = y(t) - r(t)$. This is output minus reference, which is the opposite sign of the usual error $r - y$.

(a) Give the exact value of $K_a$.

(b) First confirm that the closed loop is asymptotically stable. Then give the exact value of $d_\infty = \lim_{t\to\infty} d(t)$ as an exact rational number, including its sign.

**Correct Answer:**
**Stability.** The closed-loop characteristic polynomial is

$s^2(s+5)(s+10) + 40(s+2) = s^4 + 15s^3 + 50s^2 + 40s + 80.$

The Routh array is:
- Row $s^4$: $1,\ 50,\ 80$
- Row $s^3$: $15,\ 40$
- Row $s^2$: $(750-40)/15 = 142/3,\ 80$
- Row $s^1$: $\big((142/3)\cdot 40 - 15\cdot 80\big)/(142/3) = (5680/3 - 1200)/(142/3) = 2080/142 \approx 14.65$
- Row $s^0$: $80$

The first column is entirely positive, so the closed loop is asymptotically stable and the final value theorem applies.

**(a) Acceleration constant.**

$K_a = \lim_{s\to0} s^2 L(s) = \dfrac{40\cdot 2}{5\cdot 10} = \dfrac{8}{5}.$

**(b) Steady-state deviation.** The Laplace transform of the reference is $R(s) = 3\cdot 2/s^3 = 6/s^3$, so $r(t) = 6\cdot(t^2/2)$. The usual error $e = r - y$ has transform $E(s) = R(s)/(1+L(s))$. Applying the final value theorem:

$e_\infty = \lim_{s\to0} \dfrac{s\cdot 6/s^3}{1+L(s)} = \lim_{s\to0}\dfrac{6}{s^2 + s^2L(s)} = \dfrac{6}{K_a} = \dfrac{6}{8/5} = \dfrac{15}{4}.$

The question asks for $d = y - r = -e$. Therefore

$d_\infty = -\dfrac{15}{4} = -3.75.$

Two common mistakes give wrong answers here:
- Using $3/K_a = 15/8$, which treats the amplitude as if $r$ were $3\cdot t^2/2$.
- Reporting $+15/4$, which ignores the sign convention for $d$.

**Final result:** $K_a = 8/5$ and $d_\infty = -15/4$.

**Topic:**
Parabolic-input steady-state error, type-2 loop

### R5-019

**Question:**
A unity-DC-gain plant is given by the transfer function

$G(s) = \dfrac{16}{s^2 + 4.8\,s + 16}$.

It is driven by a unit step input $u(t)=1$ for $t \geq 0$, starting from zero initial conditions, and $y(t)$ is the output (open loop, no feedback). Write the denominator in standard form $s^2 + 2\zeta\omega_n s + \omega_n^2$ with $\omega_n > 0$ and $0<\zeta<1$.

Two settling times are defined using a 2% band:

- The **envelope settling time** $T_{env}$ is the smallest $t \geq 0$ with $\dfrac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}} \leq 0.02$.
- The **true settling time** $T_s$ is the smallest $T \geq 0$ such that $|y(t) - 1| \leq 0.02$ for all $t \geq T$.

(a) Give $T_{env}$ in seconds as an exact closed-form expression.

(b) Give $T_s$ in seconds as a decimal to 4 significant figures.

**Correct Answer:**
**Parameters.** $\omega_n^2 = 16$ gives $\omega_n = 4$. $2\zeta\omega_n = 4.8$ gives $\zeta = 0.6$. So $\sigma = \zeta\omega_n = 2.4$, $\omega_d = \omega_n\sqrt{1-\zeta^2} = 3.2$, and $\sqrt{1-\zeta^2} = 0.8$.

**(a)** Solve $1.25\,e^{-2.4t} = 0.02$. This gives $e^{2.4t} = 62.5$, so
$T_{env} = \dfrac{\ln 62.5}{2.4} = \dfrac{5}{12}\ln\dfrac{125}{2} \approx 1.723$ s.

**(b)** The step response is
$y(t) = 1 - e^{-2.4t}\left(\cos 3.2t + 0.75\sin 3.2t\right)$.
Check: $y(0)=0$ and $\dot y(0)=0$.

Its derivative is $\dot y(t) = \dfrac{\omega_n^2}{\omega_d} e^{-\sigma t}\sin\omega_d t = 5e^{-2.4t}\sin 3.2t$. So the extrema of $y$ are at $t_k = k\pi/3.2$.

At $t_k$, $\cos(k\pi) = (-1)^k$ and $\sin(k\pi) = 0$, so $|y(t_k)-1| = e^{-2.4 k\pi/3.2} = e^{-0.75k\pi}$:
- $k=1$: $e^{-0.75\pi} = 0.09478$, which is greater than $0.02$ (overshoot peak at $t_1 = 0.9817$ s).
- $k=2$: $e^{-1.5\pi} = 0.008983$, which is less than $0.02$. All later extrema are smaller still.

So for $t \geq t_2$ the error stays inside the band. On $[t_1, t_2]$, $y$ decreases monotonically from $1.0948$ to $0.99102$. Hence $y-1$ crosses $+0.02$ exactly once there, and that crossing is $T_s$.

Solve $g(t) = e^{-2.4t}(\cos 3.2t + 0.75\sin 3.2t) + 0.02 = 0$, with $g'(t) = -5e^{-2.4t}\sin 3.2t$, using Newton's method:

- $t=1.5$: $e^{-3.6}=0.0273237$, $\cos 4.8 = 0.0874990$, $\sin 4.8 = -0.9961646$. Then $g = 0.0019769$ and $g' = 0.136096$, so the next iterate is $t = 1.485474$.
- $t = 1.485474$: $g = -4.13\times10^{-5}$ and $g' = 0.141787$, so the next iterate is $t = 1.485766$.
- $t = 1.485766$: $g \approx -1.6\times10^{-8}$, so the next iterate is $t = 1.485777$ (converged).

So $T_s \approx 1.485777$ s. The true settling time is about 0.237 s shorter than the envelope estimate.

**Final result:** (a) $T_{env} = \dfrac{\ln 62.5}{2.4} = \dfrac{5}{12}\ln\dfrac{125}{2}$ s. (b) $T_s = 1.486$ s.

**Topic:**
Envelope versus true 2% settling time

### R5-020

**Question:**
A plant with transfer function $P(s) = \dfrac{1}{s(s+4)}$ is placed in series with a static gain $K$ (real). The loop is closed with unity **negative** feedback, so the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{K}{s^2+4s+K}$. The input is a unit step $r(t)=1$ for $t\geq 0$, with zero initial conditions.

Use these definitions:

- **Admissibility.** A gain $K$ is admissible only if the closed loop is asymptotically stable, meaning every closed-loop pole has strictly negative real part.
- **Overshoot.** Let $y_\infty = \lim_{t\to\infty} y(t)$. The overshoot is $M_p = \dfrac{\max_{t\geq 0} y(t) - y_\infty}{y_\infty}$. If $y(t)\leq y_\infty$ for all $t$, then $M_p = 0$.
- **Settling time (2% envelope).** Let $\sigma = \min_i |\mathrm{Re}(p_i)|$, the decay rate of the slowest closed-loop pole $p_i$. The settling time is $T_s = 4/\sigma$. This definition applies to every admissible $K$, whether the poles are real or complex.

Find the set of **all** real $K$ for which the closed loop is admissible, $M_p \leq 0.10$, and $T_s \leq 2$ s. Give the answer as an interval in exact closed form, stating clearly whether each endpoint is included. Use $\pi$ and natural logarithms; do not give decimals only.

**Correct Answer:**
**Stability.** The characteristic polynomial is $s^2+4s+K$. A second-order polynomial is Hurwitz if and only if all its coefficients are positive, so the closed loop is admissible if and only if $K>0$. At $K=0$ there is a pole at $s=0$, which is not asymptotically stable. For $K>0$, $T(0)=1$, so $y_\infty = 1$.

**Pole locations.** The poles are $p = -2 \pm \sqrt{4-K}$.

- **Case $0<K<4$ (two distinct real poles).** The slowest pole is $-2+\sqrt{4-K}$, so $\sigma = 2-\sqrt{4-K} < 2$. Then $T_s = 4/\sigma > 2$, which fails. (In this case $M_p=0$, but that does not help.)
- **Case $K=4$ (double pole at $-2$).** Here $\sigma = 2$, so $T_s = 2 \leq 2$, which holds. The response $y = 1-(1+2t)e^{-2t}$ is monotone, so $M_p = 0 \leq 0.1$. $K=4$ is **included**.
- **Case $K>4$ (complex poles $-2 \pm j\omega_d$, with $\omega_d=\sqrt{K-4}$).** Here $\sigma = 2$, so $T_s = 2 \leq 2$ holds for every such $K$.

**Overshoot for $K>4$.** The step response is
$$
y(t) = 1 - e^{-2t}\left(\cos\omega_d t + \tfrac{2}{\omega_d}\sin\omega_d t\right).
$$
Its first peak is at $t_p=\pi/\omega_d$, which gives $M_p = e^{-2\pi/\omega_d}$.

The condition $M_p \leq 0.1$ becomes:
$$
\frac{2\pi}{\omega_d} \geq \ln 10 \;\Longleftrightarrow\; \omega_d \leq \frac{2\pi}{\ln 10} \;\Longleftrightarrow\; K \leq 4 + \frac{4\pi^2}{(\ln 10)^2}.
$$
At equality, $M_p = e^{-\ln 10} = 0.1$ exactly. Since the requirement is $\leq$, the upper endpoint is **included**.

Equivalently, with $\zeta = 2/\sqrt{K}$, the condition is $\zeta \geq \ln 10/\sqrt{\pi^2+\ln^2 10}$.

**Combining the cases.** The feasible set is $K=4$ together with $4<K\leq 4+4\pi^2/\ln^2 10$.

Final result:
$$
K \in \left[\,4,\; 4\left(1+\frac{\pi^2}{(\ln 10)^2}\right)\right] \approx [4,\ 11.446],
$$
with **both endpoints included**.

**Topic:**
Gain range for overshoot and settling

### R5-021

**Question:**
A unity-DC-gain second-order system has the transfer function

$$
G(s) = \frac{Y(s)}{U(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}, \qquad \zeta = 0.6,\ \ \omega_n = 5\ \text{rad/s},
$$

so that $G(s) = \dfrac{25}{s^2 + 6s + 25}$. All initial conditions are zero. The input is a unit step, $u(t) = 1$ for $t \geq 0$. The steady-state output is therefore $y_\infty = 1$.

In this question, the **0–100% rise time** $t_r$ is defined as the smallest time $t > 0$ at which the step response first reaches its final value, i.e. the first $t > 0$ with $y(t) = 1$. This is **not** the 10%–90% rise time and **not** the time of the first peak.

Find $t_r$ in seconds as an exact closed-form expression. You may use $\pi$ and inverse trigonometric functions of rational arguments.

**Correct Answer:**
**Step response.** For $0 < \zeta < 1$ let $\omega_d = \omega_n\sqrt{1-\zeta^2}$ and $\varphi = \arccos\zeta$. The unit step response is

$$
y(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\,\sin(\omega_d t + \varphi), \qquad t \geq 0.
$$

At $t=0$ this gives $y(0) = 1 - \sin\varphi/\sqrt{1-\zeta^2} = 0$, as required.

**Condition $y(t)=1$.** The exponential factor is never zero, so $y(t) = 1$ exactly when $\sin(\omega_d t + \varphi) = 0$. That means $\omega_d t + \varphi = k\pi$ for an integer $k$. Because $0 < \varphi < \pi/2$, the smallest solution with $t > 0$ is $k = 1$:

$$
t_r = \frac{\pi - \arccos\zeta}{\omega_n\sqrt{1-\zeta^2}}.
$$

**Numbers.** With $\zeta = 0.6$ and $\omega_n = 5$:
- $\sqrt{1-\zeta^2} = 0.8$, so $\omega_d = 4$ rad/s.
- $\arccos(0.6) = \arctan(4/3)$.

Substituting gives

$$
t_r = \frac{\pi - \arctan(4/3)}{4} = \frac{\pi - \arccos(3/5)}{4} = \frac{1}{4}\left(\frac{\pi}{2} + \arctan\frac{3}{4}\right)\ \text{s} \approx 0.5536\ \text{s}.
$$

For comparison, two nearby quantities that this is easy to confuse with:
- The peak time is $\pi/\omega_d = \pi/4 \approx 0.785$ s.
- The 10–90% rise time is a different, smaller-span quantity.

**Final result:** $t_r = \dfrac{\pi - \arctan(4/3)}{4}$ s $\approx 0.5536$ s.

**Topic:**
Exact 0–100% rise time, underdamped system

### R5-022

**Question:**
A position servo is described by the following equations, valid for $t \geq 0$ with all initial conditions zero:

- Actuator (first-order lag): $\tau \dot w(t) = -w(t) + u(t)$, with $\tau = 0.5$ s.
- Load (pure integrator): $\dot y(t) = w(t) + d(t)$. The disturbance $d$ is added to the actuator output, so it enters before the plant integrator.
- Error is defined as $e(t) = r(t) - y(t)$ (unity negative feedback).
- PI controller: $u(t) = K_p\, e(t) + K_i \int_0^t e(\sigma)\, d\sigma$, with $K_p = 3$ and $K_i$ a real parameter.

The inputs for $t \geq 0$ are:

- A ramp reference $r(t) = 2t$.
- A disturbance with a step part and a ramp part: $d(t) = 1.5 + 0.4\,t$.

Define the steady-state error as $e_{ss} = \lim_{t\to\infty} e(t)$.

(a) Assume the closed loop is asymptotically stable. Give the exact steady-state error contribution, as a function of $K_i$, from each of these three channels acting alone:
(i) the ramp reference $2t$;
(ii) the step disturbance $1.5$;
(iii) the ramp disturbance $0.4t$.
Then give the total $e_{ss}$.

(b) Find the set of all real values of $K_i$ that satisfy both conditions:
- the closed loop is asymptotically stable;
- $|e_{ss}| \leq 0.1$.

Give the set exactly, in interval notation, and state clearly whether each endpoint is included.

**Correct Answer:**
**Transfer functions.** From the equations, $W = U/(\tau s+1)$ and $Y = \frac{1}{s}(W + D)$. The plant is $P(s) = \frac{1}{s(\tau s+1)}$ and the controller is $C(s) = \frac{K_p s + K_i}{s}$. So
$$
L(s) = \frac{K_p s + K_i}{s^2(\tau s+1)}, \qquad E(s) = \frac{1}{1+L}R(s) - \frac{1/s}{1+L}D(s).
$$

With $\Delta(s) = \tau s^3 + s^2 + K_p s + K_i$:
$$
\frac{1}{1+L} = \frac{s^2(\tau s+1)}{\Delta(s)}, \qquad \frac{1/s}{1+L} = \frac{s(\tau s+1)}{\Delta(s)}.
$$

**(a)** Apply the final value theorem to each channel. This is valid when the loop is stable.

(i) Ramp reference, $R = 2/s^2$:
$$
sE = \frac{2s(\tau s+1)}{\Delta} \to 0.
$$
Contribution: $0$. The loop is type 2.

(ii) Step disturbance, $D = 1.5/s$:
$$
sE = -\frac{1.5\, s(\tau s+1)}{\Delta} \to 0.
$$
Contribution: $0$. The integral action is upstream of the disturbance entry point.

(iii) Ramp disturbance, $D = 0.4/s^2$:
$$
sE = -\frac{0.4(\tau s+1)}{\Delta} \to -\frac{0.4}{K_i}.
$$
Contribution: $-0.4/K_i$.

Total: $e_{ss} = -0.4/K_i$.

**(b) Stability.** With the given numbers, $\Delta(s) = 0.5 s^3 + s^2 + 3 s + K_i$. The Routh array is:

- row $s^3$: $0.5,\ 3$
- row $s^2$: $1,\ K_i$
- row $s^1$: $3 - 0.5K_i$
- row $s^0$: $K_i$

Asymptotic stability requires $K_i > 0$ and $3 - 0.5K_i > 0$, so $0 < K_i < 6$. At $K_i = 6$ there are poles at $\pm j\sqrt6$, which is only marginal stability, so $6$ is excluded.

**Error bound.** We need $|{-0.4/K_i}| \leq 0.1$. With $K_i > 0$ this gives $K_i \geq 4$, with equality allowed.

Intersecting the two conditions: $4 \leq K_i < 6$.

Final answer:
- (a) The contributions are $0$ from the ramp reference, $0$ from the step disturbance, and $-0.4/K_i$ from the ramp disturbance. The total is $e_{ss} = -0.4/K_i$.
- (b) The set is $K_i \in [4, 6)$: $4$ is included and $6$ is excluded.

**Topic:**
Ramp error with pre-integrator disturbance

### R5-023

**Question:**
A stable linear time-invariant system is described by the ordinary differential equation

$$
\ddot{y}(t) + 3\dot{y}(t) + 2y(t) = u(t),
$$

with zero initial conditions $y(0)=\dot{y}(0)=0$. The input is $u(t) = t\sin(t)$ for $t \geq 0$. Here $t$ is in seconds and the angle in $\sin$ is in radians.

For $t \geq 0$, the output can be written uniquely as $y(t) = y_{ss}(t) + y_{tr}(t)$. The transient part $y_{tr}(t)$ is a linear combination of $e^{-t}$ and $e^{-2t}$, so $y_{tr}(t) \to 0$. The steady-state part has the form

$$
y_{ss}(t) = t\,\big(a\sin t + b\cos t\big) + c\sin t + d\cos t,
$$

where $a, b, c, d$ are real constants.

Find the exact values of all four constants $a, b, c, d$, as exact rational numbers.

**Correct Answer:**
**Method: undetermined coefficients.** Substitute $y_{ss} = t(a\sin t + b\cos t) + c\sin t + d\cos t$ into the ODE.

Let $P = a\sin t + b\cos t$. Then $P' = a\cos t - b\sin t$ and $P'' = -P$.

- $y_{ss} = tP + c\sin t + d\cos t$
- $\dot y_{ss} = P + tP' + c\cos t - d\sin t$
- $\ddot y_{ss} = 2P' - tP - c\sin t - d\cos t$

Collect the terms multiplied by $t$:

$$
-P + 3P' + 2P = P + 3P'
$$

$$
= (a - 3b)\sin t + (b + 3a)\cos t.
$$

This must equal $t\sin t$, so:

- $a - 3b = 1$
- $3a + b = 0$

Hence $b = -3a$, so $10a = 1$. This gives $a = \tfrac{1}{10}$ and $b = -\tfrac{3}{10}$.

Collect the terms without $t$:

$$
2P' - c\sin t - d\cos t + 3P + 3c\cos t - 3d\sin t + 2c\sin t + 2d\cos t = 0.
$$

Group the $\sin t$ and $\cos t$ terms:

- $\sin t$: $-2b + 3a + c - 3d = 0$
- $\cos t$: $2a + 3b + d + 3c = 0$

Substitute $a = \tfrac{1}{10}$ and $b = -\tfrac{3}{10}$:

- $\tfrac{9}{10} + c - 3d = 0$
- $-\tfrac{7}{10} + 3c + d = 0$

From the first equation, $c = 3d - \tfrac{9}{10}$. Then

$$
9d - \tfrac{27}{10} + d = \tfrac{7}{10},
$$

so $d = \tfrac{34}{100} = \tfrac{17}{50}$. It follows that $c = \tfrac{51}{50} - \tfrac{45}{50} = \tfrac{6}{50} = \tfrac{3}{25}$.

**Cross-check by frequency response.** With $G(s) = 1/(s^2+3s+2)$, the steady state is $y_{ss} = \operatorname{Im}\big[G(j)\,t\,e^{jt} + G'(j)\,e^{jt}\big]$.

- $G(j) = \dfrac{1}{1+3j} = \dfrac{1-3j}{10}$, which gives $a = \tfrac{1}{10}$ and $b = -\tfrac{3}{10}$.
- $G'(j) = -\dfrac{3+2j}{(1+3j)^2} = \dfrac{6+17j}{50}$, which gives $c = \tfrac{6}{50}$ and $d = \tfrac{17}{50}$.

Both methods agree.

Final result:

$$
a = \tfrac{1}{10},\quad b = -\tfrac{3}{10},\quad c = \tfrac{3}{25},\quad d = \tfrac{17}{50}
$$

$$
y_{ss}(t) = \tfrac{t}{10}(\sin t - 3\cos t) + \tfrac{3}{25}\sin t + \tfrac{17}{50}\cos t
$$

**Topic:**
Steady-state response to ramp-modulated sinusoid

### R5-024

**Question:**
Consider the single-input single-output linear time-invariant system

$\dot{x} = A(k)\,x + B\,u, \qquad y = C\,x,$

where $x \in \mathbb{R}^3$, $k$ is a real parameter, and

$A(k) = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -(2k^2 - 2k + 4) & -(k^2 - 3k + 4) & -(k+1) \end{bmatrix}, \qquad B = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}, \qquad C = \begin{bmatrix} 4 & 0 & 1 \end{bmatrix}.$

Use these definitions:
- The system is **BIBO stable** if, from zero initial state, every bounded input $u$ produces a bounded output $y$.
- The realization is **internally stable** (asymptotically stable) if every eigenvalue $\lambda$ of $A(k)$ satisfies $\operatorname{Re}\lambda < 0$.

Find the set of **all** real values of $k$ for which the system is BIBO stable but the realization is **not** internally stable. Give your answer as an explicit finite set of exact numbers.

**Correct Answer:**
**Transfer function.** $(A, B)$ is in controllable canonical form, so

$G(s) = C(sI - A)^{-1}B = \dfrac{N(s)}{D(s)}, \quad N(s) = s^2 + 4,$

$D(s) = \det(sI - A) = s^3 + (k+1)s^2 + (k^2 - 3k + 4)s + (2k^2 - 2k + 4).$

**When the two notions can differ.** The realization is always controllable. It is minimal exactly when $N$ and $D$ have no common root. If it is minimal, the poles of $G$ are the eigenvalues of $A$, so BIBO stability and internal stability coincide. A difference therefore needs a common root of $N$ and $D$. The roots of $N$ are $s = \pm 2j$, so we need $D(2j) = 0$.

**Cancellation condition.** Substitute $s = 2j$:

$D(2j) = -8j - 4(k+1) + 2j(k^2 - 3k + 4) + (2k^2 - 2k + 4)$

$\phantom{D(2j)} = \big(2k^2 - 6k\big) + j\big(2k^2 - 6k\big) = 2k(k-3)(1 + j).$

So $D(2j) = 0$ exactly when $k = 0$ or $k = 3$. Because $D$ has real coefficients, $D(-2j) = 0$ for these values as well.

**Check each candidate.**
- $k = 0$: $D(s) = s^3 + s^2 + 4s + 4 = (s^2 + 4)(s + 1)$.
  - $G(s) = 1/(s+1)$ is BIBO stable.
  - $A$ has eigenvalues $\pm 2j$, so the realization is not internally stable.
- $k = 3$: $D(s) = s^3 + 4s^2 + 4s + 16 = (s^2 + 4)(s + 4)$.
  - $G(s) = 1/(s+4)$ is BIBO stable.
  - $A$ has eigenvalues $\pm 2j$, so the realization is not internally stable.

Both values qualify. The obvious value $k = 0$ is only one member of the set.

**Final result:** $\{0,\ 3\}$

**Topic:**
BIBO vs internal stability with cancellation

### R5-025

**Question:**
Consider the single-input, single-output LTI system

$\dot x = A x + B u,\qquad y = C x$ (no direct feedthrough, $D = 0$),

with state $x \in \mathbb{R}^5$, real parameter $k$, and

$A = \begin{pmatrix} 0 & 2 & 1 & 0 & 0\\ -2 & 0 & 0 & 1 & 0\\ 0 & 0 & 0 & 2 & 0\\ 0 & 0 & -2 & 0 & 0\\ 0 & 0 & 0 & 0 & -1 \end{pmatrix},\qquad B = \begin{pmatrix} 1\\ 1\\ 0\\ 0\\ 1 \end{pmatrix},\qquad C = \begin{pmatrix} k-1 & k^2-1 & k & 2 & 3 \end{pmatrix}.$

The upper-left $4\times 4$ part of $A$ is a real Jordan block. Its eigenvalues are $\pm 2j$, each with algebraic multiplicity 2.

Use these definitions exactly:

- **Marginally stable**: the unforced system $\dot x = Ax$ is marginally stable if every solution, from every initial state $x(0)\in\mathbb{R}^5$, is bounded on $t \geq 0$, and at least one solution does not converge to $0$ as $t\to\infty$.
- **BIBO stable**: the input–output system is BIBO stable if, with $x(0)=0$, every bounded input $u(t)$ on $t \geq 0$ gives a bounded output $y(t)$ on $t \geq 0$. Only the output $y$ counts here, not the state.

Answer both parts as sets of real numbers. Write $\emptyset$ if a set is empty.

(a) Find the set $S_M$ of all real $k$ for which the unforced system is marginally stable.

(b) Find the set $S_B$ of all real $k$ for which the system from $u$ to $y$ is BIBO stable.

**Correct Answer:**
**Structure.** Write $x = (x_a, x_b, x_5)$ with $x_a = (x_1,x_2)$ and $x_b = (x_3,x_4)$. Let $J = \begin{pmatrix}0&2\\-2&0\end{pmatrix}$. Then

- $\dot x_a = J x_a + x_b + b_1 u$, with $b_1 = (1,1)^T$,
- $\dot x_b = J x_b$, since $x_b$ receives no input,
- $\dot x_5 = -x_5 + u$.

**(a) Marginal stability.** $A$ does not depend on $k$. Because $J$ commutes with $I$, the exponential of the upper-left block is

$e^{\begin{pmatrix}J & I\\ 0 & J\end{pmatrix}t} = \begin{pmatrix} e^{Jt} & t\,e^{Jt}\\ 0 & e^{Jt}\end{pmatrix},\qquad e^{Jt} = \begin{pmatrix}\cos 2t & \sin 2t\\ -\sin 2t & \cos 2t\end{pmatrix}.$

Take $x(0) = e_4$. Then $x_a(t) = t\,(\sin 2t,\ \cos 2t)^T$, so $\|x_a(t)\| = t \to \infty$. This solution is unbounded.

The repeated eigenvalues $\pm 2j$ have geometric multiplicity 1. This non-trivial Jordan structure is what produces the $t\cos 2t$ and $t\sin 2t$ terms. So the system is not marginally stable for any $k$:

$S_M = \emptyset$.

**(b) BIBO stability.** With $x(0)=0$, the equation $\dot x_b = Jx_b$ gives $x_b(t) \equiv 0$. The terms $k x_3 + 2x_4$ in $y$ therefore contribute nothing, and the Jordan coupling never acts.

Let $c_a = (k-1,\ k^2-1)$. The transfer function is

$G(s) = c_a (sI-J)^{-1} b_1 + \dfrac{3}{s+1}.$

The resolvent is

$(sI-J)^{-1} = \dfrac{1}{s^2+4}\begin{pmatrix} s & 2\\ -2 & s\end{pmatrix},$

so $(sI-J)^{-1}b_1 = \dfrac{1}{s^2+4}\,(s+2,\ s-2)^T$. Multiplying by $c_a$:

$c_a (sI-J)^{-1} b_1 = \dfrac{(k-1)(s+2) + (k^2-1)(s-2)}{s^2+4} = \dfrac{(k-1)\big[(k+2)s - 2k\big]}{s^2+4}.$

**Case $k \neq 1$.** The numerator $(k-1)[(k+2)s - 2k]$ is a nonzero real polynomial of degree at most 1. Its coefficients $k+2$ and $-2k$ cannot both be zero. So it cannot cancel $s^2+4$, and $G$ has poles at $\pm 2j$. The impulse response then contains a persistent sinusoid of frequency 2 and is not absolutely integrable. Concretely, the bounded input $u = \sin 2t$ produces an output that grows like $t$. The system is not BIBO stable.

**Case $k = 1$.** Here $c_a = 0$ and $G(s) = \dfrac{3}{s+1}$, with impulse response $h(t) = 3e^{-t}$. This is absolutely integrable, so the system is BIBO stable. This holds even though $x_1, x_2$ themselves can grow under a resonant input and the system is internally unstable.

**Final result:** $S_M = \emptyset$ and $S_B = \{1\}$.

**Topic:**
Jordan-block marginal versus BIBO stability

### R5-026

**Question:**
A SISO loop has open-loop transfer function

$$
L(s)=\frac{N(s)}{D(s)}=\frac{2s^4+s^3+4s^2+s+3}{s^4+4s^3+6s^2+5s+2}.
$$

$N(s)$ and $D(s)$ have no common roots. The loop is closed with **positive** feedback: the loop input is $u = r + y$ and the output is $y = L(s)\,u$. The closed-loop transfer function from $r$ to $y$ is therefore $L/(1-L)$.

(a) Write the closed-loop characteristic polynomial $p(s)$ explicitly. Do not change its overall sign; keep the coefficient of $s^4$ exactly as it comes out of the feedback convention above.

(b) Use the Routh–Hurwitz array to find how many closed-loop poles lie in the open right half-plane $\mathrm{Re}(s)>0$. Also state whether any poles lie on the imaginary axis.

Give the answer as a single integer, the number of closed-loop poles with $\mathrm{Re}(s)>0$.

**Correct Answer:**
**(a)** With positive feedback, $1-L(s)=0$ gives $D(s)-N(s)=0$. Since $N$ and $D$ are coprime, there is no cancellation, so

$$
p(s)=D(s)-N(s)=-s^4+3s^3+2s^2+4s-1.
$$

The leading coefficient is negative and the signs are mixed. The necessary condition for stability fails, so at least one pole is unstable.

**(b)** Routh array for $p(s)$:

| row | col 1 | col 2 | col 3 |
|---|---|---|---|
| $s^4$ | $-1$ | $2$ | $-1$ |
| $s^3$ | $3$ | $4$ | |
| $s^2$ | $\frac{3\cdot 2-(-1)\cdot 4}{3}=\frac{10}{3}$ | $\frac{3\cdot(-1)-(-1)\cdot 0}{3}=-1$ | |
| $s^1$ | $\frac{(10/3)\cdot 4-3\cdot(-1)}{10/3}=\frac{49}{10}$ | | |
| $s^0$ | $-1$ | | |

The first column is $-1,\;3,\;10/3,\;4.9,\;-1$.

- There are sign changes at $-1\to 3$ and at $4.9\to -1$, so there are 2 sign changes.
- No first-column entry is zero and no row vanishes, so there are no imaginary-axis poles.

Multiplying $p$ by $-1$ would not change this count, because it flips every entry of the first column.

Cross-check: $p(0)=-1<0$, $p(0.5)\approx 1.81>0$, and $p(s)\to-\infty$ as $s\to\infty$. So there are two positive real roots, which agrees with the array.

If the convention were wrongly taken as negative feedback, the polynomial would be $D+N=3s^4+5s^3+10s^2+6s+5$. Its first column is $3, 5, 6.4, 2.09, 5$, which has 0 sign changes. That polynomial is stable, so the feedback sign decides the answer.

**Final answer:** $p(s)=-s^4+3s^3+2s^2+4s-1$. **2** closed-loop poles lie in $\mathrm{Re}(s)>0$, and none lie on the imaginary axis.

**Topic:**
Routh test, positive feedback, negative leading coefficient

### R5-027

**Question:**
A unity negative-feedback loop has the loop transfer function

$$
L(s) = \frac{K e^{-sT}}{s+1}, \qquad K = 3,
$$

where $T \geq 0$ is a pure time delay in seconds. The closed loop is $\frac{L(s)}{1+L(s)}$. Call it stable when it is asymptotically stable, meaning every root of the characteristic equation $s + 1 + 3e^{-sT} = 0$ satisfies $\mathrm{Re}(s) < 0$. A loop with a closed-loop pole on the imaginary axis does not count as stable.

Find the complete set of all delays $T \geq 0$ for which the closed loop is stable. Give the answer as an interval or a set of intervals. Write each endpoint as an exact closed-form expression, and state whether each endpoint is included.

**Correct Answer:**
**Case $T = 0$.** The characteristic equation is $s + 1 + 3 = 0$, so $s = -4$. The loop is stable, and $T = 0$ is included.

**Case $T > 0$ (Nyquist / crossover argument).**

The magnitude does not depend on $T$:
$$
|L(j\omega)| = \frac{3}{\sqrt{1+\omega^2}}.
$$

The phase is
$$
\angle L(j\omega) = -\omega T - \arctan\omega,
$$
which decreases strictly with $\omega$.

$|L(j\omega)| = 1$ only at $1+\omega^2 = 9$, which gives the single gain-crossover frequency $\omega_c = \sqrt{8} = 2\sqrt{2}$ rad/s. The open loop has no right-half-plane poles. The Nyquist curve therefore leaves the unit circle only once (for $\omega < \omega_c$) and stays inside it for $\omega > \omega_c$.

The point $-1$ can only be reached at $\omega_c$. This happens when the phase there is $-\pi$:
$$
\omega_c T + \arctan\omega_c = \pi \;\Rightarrow\; T^* = \frac{\pi - \arctan(2\sqrt{2})}{2\sqrt{2}}.
$$

Because $L(j\omega)$ is never real and positive at $|L| \geq 1$ except near $\omega = 0$, the phase margin $\varphi_m = \pi - \arctan(2\sqrt 2) - 2\sqrt2\,T$ fully determines stability:

- For $0 \leq T < T^*$, $\varphi_m > 0$. The curve does not encircle $-1$, so there are no right-half-plane closed-loop poles and the loop is stable.
- At $T = T^*$, $L(j\omega_c) = -1$. Closed-loop poles sit at $s = \pm j2\sqrt2$, so the loop is not asymptotically stable and $T^*$ is excluded.
- For $T > T^*$, $\varphi_m < 0$. The curve encircles $-1$ clockwise. Increasing $T$ only rotates the crossover point further clockwise, and $\omega_c$ is unique, so stability is never regained.

Numerically, $T^* \approx 0.6755$ s.

Final result:
$$
\left\{T : 0 \leq T < \frac{\pi - \arctan(2\sqrt{2})}{2\sqrt{2}}\right\} = \left[\,0,\ \tfrac{\pi - \arctan(2\sqrt2)}{2\sqrt2}\right).
$$

The left endpoint $0$ is included and the right endpoint is excluded. An equivalent form of the right endpoint is $\dfrac{\pi/2 + \arctan(1/(2\sqrt2))}{2\sqrt2}$.

**Topic:**
Delay margin of first-order loop

### R5-028

**Question:**
Consider the linear time-invariant system $\dot{x} = A(k)\,x$, $x \in \mathbb{R}^3$, where $k$ is a real parameter and

$$
A(k) = \begin{pmatrix} -1 & 1 & 0 \\ 0 & -1 & 1 \\ -6k-2 & 0 & -k \end{pmatrix}.
$$

$A(k)$ depends affinely on $k$. The system is called asymptotically stable if every eigenvalue of $A(k)$ has strictly negative real part.

Find the set of all real $k$ for which the system is asymptotically stable. Give your answer as an exact set, written as a union of intervals with exact endpoints. State clearly whether each endpoint is included or excluded.

**Correct Answer:**
**Characteristic polynomial.** Expand $\det(sI - A(k))$ along the first row:

$$
\det\begin{pmatrix} s+1 & -1 & 0 \\ 0 & s+1 & -1 \\ 6k+2 & 0 & s+k \end{pmatrix} = (s+1)\big[(s+1)(s+k)\big] - (-1)\big[0\cdot(s+k) - (-1)(6k+2)\big]
$$

$$
= (s+1)^2(s+k) + 6k + 2.
$$

Expanding gives

$$
p(s) = s^3 + (k+2)s^2 + (2k+1)s + (7k+2).
$$

**Routh–Hurwitz for a cubic.** For $s^3 + a_2 s^2 + a_1 s + a_0$, all roots lie in the open left half-plane if and only if $a_2 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$. Together these also force $a_1 > 0$.

- $a_2 = k + 2 > 0 \iff k > -2$.
- $a_0 = 7k + 2 > 0 \iff k > -2/7$.
- $a_2 a_1 - a_0 = (k+2)(2k+1) - (7k+2) = 2k^2 + 5k + 2 - 7k - 2 = 2k(k-1) > 0 \iff k < 0 \text{ or } k > 1$.

Intersecting the three conditions gives $k \in (-2/7, 0) \cup (1, \infty)$. On this set $a_1 = 2k+1 > 0$ as well.

**Boundary checks.** Each endpoint is marginal, so each is excluded.

- At $k = -2/7$: $a_0 = 0$, so $s = 0$ is an eigenvalue.
- At $k = 0$: $p(s) = s^3 + 2s^2 + s + 2 = (s^2+1)(s+2)$, so there are eigenvalues $\pm j$.
- At $k = 1$: $p(s) = s^3 + 3s^2 + 3s + 9 = (s^2+3)(s+3)$, so there are eigenvalues $\pm j\sqrt{3}$.

The stable set has two separate pieces. Finding only one of the intervals is incomplete.

Final result:
$$
\{k \in \mathbb{R} : \text{asymptotically stable}\} = \left(-\tfrac{2}{7},\, 0\right) \cup (1,\, \infty),
$$
with all endpoints excluded.

**Topic:**
Parametric stability set via Routh–Hurwitz

### R5-029

**Question:**
A discrete-time plant with transfer function

$$
G(z) = \frac{1}{(z-0.5)(z-0.2)(z+0.4)}
$$

is placed in a unity **negative** feedback loop with a static real gain $K$ in series, so the loop transfer function is $L(z) = K\,G(z)$ and the closed-loop poles are the roots of $1 + K\,G(z) = 0$. The gain $K$ may be any real number, **positive, zero or negative**.

Define $\mathcal{S}$ as the set of **all** real values of $K$ for which **every** one of the three closed-loop poles satisfies $|z| < 1$ (strictly inside the unit circle).

Use the Jury stability test, or an equivalent necessary-and-sufficient test for cubics, to determine $\mathcal{S}$.

Give $\mathcal{S}$ exactly in interval notation, with both endpoints as exact closed-form expressions (no decimals). Note that $\mathcal{S}$ is not restricted to $K > 0$.

**Correct Answer:**
**Characteristic polynomial.** Expand the plant denominator:

$$
(z-0.5)(z-0.2) = z^2 - 0.7z + 0.1
$$

$$
(z^2 - 0.7z + 0.1)(z+0.4) = z^3 - 0.3z^2 - 0.18z + 0.04
$$

The closed-loop characteristic polynomial is therefore

$$
P(z) = z^3 + a_2 z^2 + a_1 z + a_0,
$$

with $a_2 = -0.3$, $a_1 = -0.18$ and $a_0 = 0.04 + K$.

**Jury conditions for a monic cubic.** All three roots satisfy $|z| < 1$ if and only if all of the following hold:

1. $P(1) > 0$
2. $(-1)^3 P(-1) > 0$, that is, $P(-1) < 0$
3. $|a_0| < 1$
4. $1 - a_0^2 > |a_1 - a_0 a_2|$

**Condition 1.**
$P(1) = 1 - 0.3 - 0.18 + 0.04 + K = 0.56 + K > 0$, which gives $K > -0.56$.

**Condition 2.**
$P(-1) = -1 - 0.3 + 0.18 + 0.04 + K = K - 1.08 < 0$, which gives $K < 1.08$.

**Condition 3.**
$|0.04 + K| < 1$, which gives $-1.04 < K < 0.96$.

**Condition 4.** Let $c = a_0 = 0.04 + K$. The condition becomes

$$
1 - c^2 > |0.3c - 0.18|.
$$

- **Case $c < 0.6$.** Here $0.3c - 0.18 < 0$, so the condition is $1 - c^2 > 0.18 - 0.3c$, i.e. $c^2 - 0.3c - 0.82 < 0$. This holds for $c \in \left(\tfrac{0.3 - \sqrt{3.37}}{2}, \tfrac{0.3 + \sqrt{3.37}}{2}\right) \approx (-0.768, 1.068)$. Condition 1 already forces $c > -0.52$, so this case adds no further restriction.
- **Case $c \geq 0.6$.** Here the condition is $1 - c^2 > 0.3c - 0.18$, i.e. $c^2 + 0.3c - 1.18 < 0$. This requires
$$
c < \frac{-0.3 + \sqrt{4.81}}{2} = \frac{\sqrt{481}}{20} - 0.15,
$$
so
$$
K < \frac{\sqrt{481}}{20} - 0.19 \approx 0.906586.
$$

**Combining the conditions.**

- The lower bound comes from condition 1: $K > -0.56$. At this value a closed-loop pole sits at $z = 1$.
- The upper bound comes from condition 4: $K < \tfrac{\sqrt{481}}{20} - \tfrac{19}{100}$. At this value a complex pair sits on the unit circle.

This upper bound is tighter than the bounds from conditions 2 and 3, which are $1.08$ and $0.96$.

The lower bound is negative. A student who considers only $K > 0$ would wrongly answer $(0, 0.9066)$.

Final result:

$$
\mathcal{S} = \left(-\frac{14}{25},\ \frac{\sqrt{481}}{20} - \frac{19}{100}\right) \approx (-0.56,\ 0.906586)
$$

**Topic:**
Jury test: stabilizing gain range, cubic

### R5-030

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K\,(2-s)(s+3)}{s\,(s+1)(s+5)(s^2+2s+10)},
$$

with real gain $K > 0$. The closed-loop poles are the roots of $1 + L(s) = 0$. Consider the root locus, meaning the paths of all closed-loop poles as $K$ increases from $0$ to $+\infty$ (only $K > 0$).

As $K \to +\infty$, some closed-loop poles tend to infinity. Those branches approach straight-line asymptotes. Each asymptote is a ray $s = \sigma_a + r e^{j\theta}$, $r \geq 0$, that starts from a common real point $\sigma_a$ (the centroid). $\theta$ is measured counterclockwise from the positive real axis.

Determine:
(a) the number of asymptotes;
(b) the set of all asymptote angles $\theta$, in degrees, with each angle in $[0^\circ, 360^\circ)$;
(c) the centroid $\sigma_a$, as an exact rational number.

**Correct Answer:**
**Poles and zeros.**
- Open-loop poles: $0,\ -1,\ -5,\ -1 \pm 3j$, so $n = 5$.
- Open-loop zeros: $s = 2$ (right half plane) and $s = -3$, so $m = 2$.

**(a) Number of asymptotes.** $n - m = 5 - 2 = 3$.

**Sign bookkeeping.** Write $(2-s) = -(s-2)$. In monic form,

$$
L(s) = -K\,\frac{(s-2)(s+3)}{s(s+1)(s+5)(s^2+2s+10)} = -K\,G_0(s),
$$

where $G_0$ has monic numerator and denominator.

The characteristic equation becomes $1 - K G_0(s) = 0$, that is, $K G_0(s) = +1$. For $K > 0$ the phase condition is therefore $\angle G_0(s) = 0^\circ + k\cdot 360^\circ$. This is the complementary ($0^\circ$) locus, not the usual $180^\circ$ locus.

**(b) Angles.** On the $0^\circ$ locus, far from the poles and zeros, $\angle G_0 \approx -(n-m)\theta = -k\cdot 360^\circ$. This gives $\theta = k\cdot 360^\circ/3$:

$$
\theta \in \{0^\circ,\ 120^\circ,\ 240^\circ\}.
$$

The usual $180^\circ$-locus formula would give $\{60^\circ, 180^\circ, 300^\circ\}$, which is wrong here.

**(c) Centroid.**
- Sum of the poles: $0 + (-1) + (-5) + (-1+3j) + (-1-3j) = -8$.
- Sum of the zeros: $2 + (-3) = -1$.

$$
\sigma_a = \frac{\sum p_i - \sum z_j}{n-m} = \frac{-8 - (-1)}{3} = -\frac{7}{3}.
$$

The overall gain sign does not change the centroid.

**Final result:** 3 asymptotes; angles $\{0^\circ, 120^\circ, 240^\circ\}$; centroid $\sigma_a = -7/3$.

**Topic:**
Root-locus asymptotes with RHP zero

### R5-032

**Question:**
A unity-feedback loop uses a proportional controller with gain $K$ in series with the plant

$$
G(s) = \frac{s+1}{s\,(s-1)\,(s+6)^2}.
$$

The loop transfer function is $L(s) = K\,G(s)$ with negative feedback, so the closed-loop poles are the roots of $1 + K\,G(s) = 0$. The root locus is traced for $K > 0$ only, with $K$ increasing from $0^+$ to $+\infty$. The open-loop pole at $s = 0$, which the locus occupies at $K = 0$, does not count as a crossing.

Does any branch of this root locus cross the imaginary axis for some $K > 0$? If so, find **all** pairs $(\omega, K)$ with $\omega \geq 0$ and $K > 0$ for which the closed-loop characteristic equation has a root at $s = j\omega$.

Give each $\omega$ and each $K$ as an exact number. Present the answer as a set of pairs $\{(\omega, K), \dots\}$.

**Correct Answer:**
**Characteristic polynomial.** Expand the open-loop denominator:

$$
s(s-1)(s+6)^2 = (s^2 - s)(s^2 + 12s + 36) = s^4 + 11s^3 + 24s^2 - 36s.
$$

Then $1 + KG(s) = 0$ gives

$$
p(s) = s^4 + 11s^3 + 24s^2 + (K-36)\,s + K = 0.
$$

**Substitute $s = j\omega$.**

- Real part: $\omega^4 - 24\omega^2 + K = 0$.
- Imaginary part: $\omega\,\bigl(-11\omega^2 + K - 36\bigr) = 0$.

**Case $\omega = 0$.** The real part gives $K = 0$. That is excluded, since we need $K > 0$, so there is no crossing at the origin.

**Case $\omega > 0$.** The imaginary part gives $K = 11\omega^2 + 36$. Substituting into the real part:

$$
\omega^4 - 24\omega^2 + 11\omega^2 + 36 = \omega^4 - 13\omega^2 + 36 = (\omega^2 - 4)(\omega^2 - 9) = 0.
$$

So $\omega^2 = 4$ or $\omega^2 = 9$:

- $\omega = 2$ gives $K = 11 \cdot 4 + 36 = 80$.
- $\omega = 3$ gives $K = 11 \cdot 9 + 36 = 135$.

Both gains are positive, so both are genuine crossings.

**Routh confirmation.** The Routh array has these first-column entries:

$$
1,\quad 11,\quad \frac{300 - K}{11},\quad \frac{-(K-80)(K-135)}{300 - K},\quad K.
$$

For $K > 0$, every entry is positive exactly when $80 < K < 135$. A pair of roots therefore enters the left half-plane at $K = 80$ (at $s = \pm 2j$) and leaves it again at $K = 135$ (at $s = \pm 3j$). This makes the loop conditionally stable, and both are true crossings, not tangencies.

**Final answer.** Yes, the locus crosses the imaginary axis twice:

$$
\{(\omega, K)\} = \{(2,\ 80),\ (3,\ 135)\},
$$

that is, at $s = \pm 2j$ when $K = 80$ and at $s = \pm 3j$ when $K = 135$.

**Topic:**
Root locus imaginary-axis crossings, conditional stability

### R5-033

**Question:**
A plant has transfer function

$$
G(s) = \frac{s}{(s+1)(s+2)(s+5)}.
$$

It is placed in a loop with a static gain $K \geq 0$ using **positive feedback**: the control signal is $u = r + K\,y$, where $y$ is the plant output and $r$ is the reference. The closed-loop poles are therefore the roots of $1 - K\,G(s) = 0$, which is the 0° (complementary) root locus. "Asymptotically stable" means all closed-loop poles have strictly negative real part. The "open right half-plane" (RHP) means $\operatorname{Re}(s) > 0$.

Answer all of the following, giving exact values (integers, fractions or surds), not decimals:

(a) The set of all $K \geq 0$ for which the closed loop is asymptotically stable, as an interval.

(b) The frequency $\omega > 0$ (rad/s) at which root-locus branches cross the imaginary axis.

(c) The number of closed-loop poles in the open RHP for every $K$ greater than the upper end of the interval in (a). This number is the same for all such $K$.

(d) As $K$ increases, the two complex branches that enter the RHP meet on the positive real axis at a single point. Give this point $s_b$ and the gain $K_b$ at which they meet.

**Correct Answer:**
**Characteristic polynomial.** Use $1 - K G(s) = 0$, so $(s+1)(s+2)(s+5) - K s = 0$. This gives

$$
s^3 + 8s^2 + (17-K)s + 10 = 0.
$$

**Real-axis locus under the 0° convention.** On the 0° locus, a real-axis point belongs to the locus if an even number of real poles and zeros lie to its right. The open-loop poles are $-1,-2,-5$ and the zero is at $0$.
- $(0,\infty)$: no poles or zeros to the right, so it is on the locus.
- $(-1,0)$: one to the right, so it is not.
- $(-2,-1)$: two to the right, so it is on the locus.
- $(-5,-2)$: three to the right, so it is not.
- $(-\infty,-5)$: four to the right, so it is on the locus.

There are $n-m=2$ asymptotes, at angles $360^\circ k/2$, which are $0^\circ$ and $180^\circ$.

The branch from $-5$ runs to $-\infty$. The branches from $-1$ and $-2$ meet on $(-2,-1)$ and break away into a complex pair. The only remaining endpoints are the zero at $0$ and $+\infty$ along the positive real axis. So the complex pair must cross the $j\omega$ axis and come back to the real axis on $(0,\infty)$. There it splits: one branch goes to the zero at $s=0$ from the right, and the other goes to $+\infty$.

**(a) Routh–Hurwitz.** For $s^3 + a_2 s^2 + a_1 s + a_0$ with $a_2=8$, $a_1=17-K$ and $a_0=10$, stability requires all coefficients positive and $a_2 a_1 > a_0$:

$$
8(17-K) > 10 \;\Rightarrow\; K < \tfrac{63}{4}.
$$

This also implies $17-K>0$. At $K=0$ the poles are $-1,-2,-5$, which are stable. So the stable set is $0 \leq K < 63/4$.

**(b) Crossing.** At $K = 63/4$ the polynomial is $s^3+8s^2+\tfrac54 s+10 = (s+8)(s^2+\tfrac54)$. The crossing is at $s=\pm j\sqrt5/2$, so $\omega = \sqrt5/2$ rad/s.

**(c) RHP count.** For $K>63/4$ the Routh first column is $1,\;8,\;\frac{8(17-K)-10}{8}<0,\;10$. That has two sign changes, so there are 2 RHP poles. The constant term is 10, so $s=0$ is never a closed-loop pole. The only $j\omega$ crossing is at $K=63/4$. So the count stays at 2 for all $K>63/4$.

**(d) Break-in point.** On the real axis, $K(s) = (s+1)(s+2)(s+5)/s$. Setting $dK/ds = 0$ gives $s\,a'(s) - a(s) = 0$ with $a(s)=s^3+8s^2+17s+10$:

$$
2s^3 + 8s^2 - 10 = 0 \;\Leftrightarrow\; (s-1)(s^2+5s+5)=0.
$$

The roots are $s = 1$ and $s=(-5\pm\sqrt5)/2 \approx -1.382,\,-3.618$.
- $-1.382$ lies on $(-2,-1)$. It is the LHP breakaway, at $K=(\sqrt5-1)/2$.
- $-3.618$ is not on the locus.
- $s=1$ lies on $(0,\infty)$, so it is the RHP break-in point.

The gain there is $K_b = a(1)/1 = 1+8+17+10 = 36$. As a check, $s^3+8s^2-19s+10 = (s-1)^2(s+10)$.

Final result:
(a) $0 \leq K < 63/4$
(b) $\omega = \sqrt5/2$ rad/s
(c) 2 closed-loop poles in the open RHP
(d) $s_b = 1$, $K_b = 36$

**Topic:**
Positive-feedback root locus with zero at origin

### R5-034

**Question:**
Consider the open-loop transfer function

$$
G(s) = \frac{20\,(s+1)}{(s-2)(s+4)},
$$

which has a right-half-plane pole at $s = 2$.

Use the following phase convention. The phase $\varphi(\omega)$ is the unique function of $\omega \geq 0$ that satisfies all three conditions:

1. $\varphi$ is continuous on $[0, \infty)$.
2. $G(j\omega) = |G(j\omega)|\, e^{j\varphi(\omega)}$ for every $\omega \geq 0$.
3. The starting value $\varphi(0)$ lies in the interval $(-180^\circ, 180^\circ]$.

$\varphi$ is not reduced modulo $360^\circ$ for $\omega > 0$. It is only required to vary continuously from its value at $\omega = 0$.

Compute $\varphi(4)$, the phase in degrees at $\omega = 4$ rad/s. Give it as an exact expression in terms of elementary functions, and also as a decimal to 4 significant figures.

**Correct Answer:**
**Starting value.** $G(0) = \dfrac{20 \cdot 1}{(-2)(4)} = -2.5$. This is a negative real number, so its phase is $\pm 180^\circ$ modulo $360^\circ$. The interval $(-180^\circ, 180^\circ]$ selects $\varphi(0) = 180^\circ$.

**Phase of each factor for $\omega \geq 0$.** Each factor below has a continuous argument.

- $j\omega + 1$ has argument $\arctan\omega$, which runs from $0$ to $90^\circ$.
- $j\omega + 4$ has argument $\arctan(\omega/4)$.
- $j\omega - 2$ lies in the second quadrant. Its argument is $180^\circ - \arctan(\omega/2)$, which runs from $180^\circ$ down to $90^\circ$.

**Combine the factors.** A continuous phase of $G(j\omega)$ is therefore

$$
\varphi(\omega) = \arctan\omega - \big(180^\circ - \arctan(\omega/2)\big) - \arctan(\omega/4) + 360^\circ k.
$$

The integer $k$ is constant because $\varphi$ is continuous. At $\omega = 0$ this gives $-180^\circ + 360^\circ k = 180^\circ$, so $k = 1$:

$$
\varphi(\omega) = 180^\circ + \arctan\omega + \arctan(\omega/2) - \arctan(\omega/4).
$$

As $\omega$ increases from 0, $G(j\omega)$ moves from the negative real axis into the third quadrant. The phase therefore rises above $180^\circ$. It does not jump to $-180^\circ$.

**Evaluate at $\omega = 4$.**

$$
\varphi(4) = 180^\circ + \arctan 4 + \arctan 2 - 45^\circ.
$$

To simplify, note that $\tan(\arctan 4 + \arctan 2) = \dfrac{6}{1 - 8} = -\dfrac{6}{7}$. Both angles are in $(0^\circ, 90^\circ)$, so their sum lies in $(90^\circ, 180^\circ)$. Hence $\arctan 4 + \arctan 2 = 180^\circ - \arctan(6/7)$.

Final result:

$$
\varphi(4) = 315^\circ - \arctan\!\left(\tfrac{6}{7}\right) \approx 274.3987^\circ \approx \mathbf{274.4^\circ} \text{ (4 s.f.)}
$$

The principal value $(-180^\circ, 180^\circ]$ of the same angle would be $-85.60^\circ$. That value is not what this convention asks for.

**Topic:**
Continuous phase with RHP pole

### R5-035

**Question:**
Consider the open-loop transfer function

$$
G(s) = \frac{50\,(s+10)}{(s+2)^3\,(s+5)}.
$$

Use the following definition of the straight-line (asymptotic) Bode magnitude. First write $G$ in the form $G(s) = K\,\dfrac{(1+s/10)}{(1+s/2)^3\,(1+s/5)}$. The asymptotic magnitude in decibels is $20\log_{10}|K|$ plus the sum of one term per first-order factor $(1+s/a)$, counted with multiplicity:

- For a zero factor $(1+s/a)$ in the numerator, the term is $0$ dB for $\omega \leq a$ and $+20\log_{10}(\omega/a)$ dB for $\omega \geq a$.
- For a pole factor $(1+s/a)$ in the denominator, the term is $0$ dB for $\omega \leq a$ and $-20\log_{10}(\omega/a)$ dB for $\omega \geq a$.

The exact magnitude in decibels is $20\log_{10}|G(j\omega)|$.

At the corner frequency of the repeated pole, $\omega = 2$ rad/s, compute the error

$$
E = 20\log_{10}|G(j2)| - (\text{asymptotic magnitude at } \omega = 2) \quad \text{in dB}.
$$

Give $E$ as a decimal to 4 significant figures.

**Correct Answer:**
**Normalization.** The static gain is

$$
K = \frac{50\cdot 10}{2^3\cdot 5} = 12.5,
$$

so

$$
G(s) = 12.5\,\frac{(1+s/10)}{(1+s/2)^3(1+s/5)}.
$$

$K$ contributes the same $20\log_{10}12.5$ to both the exact and the asymptotic magnitude, so it cancels in $E$. The error is therefore the sum of the per-factor errors.

**Per-factor errors at $\omega = 2$.** For a factor $(1+s/a)$, the exact magnitude is $10\log_{10}(1+\omega^2/a^2)$ dB.

- Triple pole, $a = 2$. Since $\omega = a$, the asymptote term is $0$. The exact value of each factor is $-10\log_{10}(1+1) = -10\log_{10}2 = -3.010300$ dB. Three such factors give $-9.030900$ dB.
- Pole, $a = 5$. Since $\omega < a$, the asymptote term is $0$. The exact value is $-10\log_{10}(1+0.16) = -10\log_{10}1.16 = -0.644580$ dB.
- Zero, $a = 10$. Since $\omega < a$, the asymptote term is $0$. The exact value is $+10\log_{10}(1+0.04) = 10\log_{10}1.04 = +0.170333$ dB.

**Total.**

$$
E = -30\log_{10}2 - 10\log_{10}1.16 + 10\log_{10}1.04 = -9.030900 - 0.644580 + 0.170333 = -9.505147 \text{ dB}.
$$

**Final result:** $E \approx -9.505$ dB.

**Topic:**
Bode asymptote error at repeated pole corner

### R5-036

**Question:**
A unity negative-feedback loop has loop transfer function $L(s) = K\,G_0(s)$ with

$G_0(s) = \dfrac{s+1}{(s^2+4)(s+0.5)}$,

where $K$ is a real, nonzero gain (it may be negative). The closed-loop characteristic equation is $1 + K G_0(s) = 0$.

Nyquist contour $\Gamma$: go up the imaginary axis from $-jR$ to $+jR$, then close with a semicircle of radius $R$ in the right half-plane, so the contour runs clockwise. Let $R \to \infty$. At the open-loop poles $s = \pm 2j$, the contour leaves the axis on small semicircles of radius $\varepsilon \to 0$ that bulge into the right half-plane. These poles therefore lie outside $\Gamma$. Define:

- $P$: the number of open-loop poles enclosed by $\Gamma$.
- $N$: the net number of clockwise encirclements of the point $-1$ by the image of $\Gamma$ under $L$.
- $Z$: the number of closed-loop poles in the open right half-plane.

Use the Nyquist relation $Z = N + P$.

(a) Consider the small indentation around $s = +2j$, traversed in the direction of increasing $\omega$. Its image under $G_0$ is an arc of radius tending to infinity. Give:
- the arc's starting angle and ending angle, in degrees, measured from the positive real axis, taken in $(-180^\circ, 180^\circ]$, to 4 significant figures;
- whether the arc is traversed clockwise or counterclockwise.

(b) Give $N$ and $Z$ for $K = 1$ and for $K = -3$.

(c) Give, as an exact set, all real $K$ for which the closed loop is asymptotically stable. Also give the value of $Z$ on every open interval of the real $K$-axis into which the boundary values of that set (together with $K=0$) divide it.

**Correct Answer:**
**Setup.** The open-loop poles are $\pm 2j$ and $-0.5$. The indentations exclude $\pm 2j$, so $P = 0$ and $Z = N$. Encirclements of $-1$ by $KG_0$ are the same as encirclements of $-1/K$ by $G_0$.

**Frequency response.** We have
$\dfrac{j\omega+1}{j\omega+0.5} = \dfrac{(0.5+\omega^2) - 0.5j\omega}{0.25+\omega^2}$.

Hence
$G_0(j\omega) = \dfrac{(0.5+\omega^2) - 0.5j\omega}{(4-\omega^2)(0.25+\omega^2)}$.

- For $0<\omega<2$, the curve lies in the 4th quadrant.
- As $\omega\to 2^-$, it goes to infinity along the direction $\arg = -\arctan\frac{0.5\cdot 2}{4.5} = -\arctan(2/9) = -12.53^\circ$.
- For $\omega>2$, it lies in the 2nd quadrant and tends to $0$.
- At $\omega=0$, $G_0(0)=0.5$.
- For finite $\omega \neq 0$, $\operatorname{Im}G_0 \neq 0$, so there are no other finite real-axis crossings.
- Negative frequencies give the mirror image.

**(a) Indentation at $+2j$.** Write $s = 2j+\varepsilon e^{j\theta}$ with $\theta$ going from $-90^\circ$ to $+90^\circ$. Near the pole, $G_0 \approx \rho/(s-2j)$, where the residue is
$\rho = \dfrac{1+2j}{4j(0.5+2j)} = \dfrac{-2-9j}{34}$, with $\arg\rho = -102.53^\circ$.

So $G_0 \approx (|\rho|/\varepsilon)\,e^{j(\arg\rho-\theta)}$:

- The angle runs from $-102.53^\circ+90^\circ = -12.53^\circ$ to $-102.53^\circ-90^\circ = -192.53^\circ \equiv 167.47^\circ$.
- The angle decreases by $180^\circ$, so the arc is traversed **clockwise**.
- On the way it passes through $-90^\circ$ and $-180^\circ$, so it crosses the negative real axis at infinity.

By symmetry, the arc at $-2j$ runs clockwise from $192.53^\circ$ to $12.53^\circ$. It also crosses the negative real axis at infinity, again clockwise.

Encirclement count for a point $a$ on the real axis:
- $a<0$: both infinite arcs pass clockwise around it, so $N=2$.
- $0<a<0.5$: the only crossing to the right of $a$ is at $0.5$ ($\omega=0$). There the curve passes from the 1st quadrant ($\omega<0$) to the 4th quadrant ($\omega>0$), which is a downward, i.e. clockwise, crossing. So $N=1$.
- $a>0.5$: $N=0$.

**(b) The two gains.**
- $K=1$: $a=-1/K=-1<0$, so $N=2$ and $Z=2$.
- $K=-3$: $a=1/3\in(0,0.5)$, so $N=1$ and $Z=1$.

**(c) Ranges of $K$.**
- $K>0$ gives $a<0$, so $Z=2$.
- $K<0$ gives $a=1/|K|$:
  - $|K|<2 \Rightarrow a>0.5$, so $Z=0$.
  - $|K|>2 \Rightarrow 0<a<0.5$, so $Z=1$.

**Routh check.** The characteristic polynomial is $s^3+0.5s^2+(4+K)s+(2+K)$. The first column of the Routh array is $1,\ 0.5,\ -K,\ 2+K$. Its sign changes give $Z=2$ for $K>0$, $0$ for $-2<K<0$, and $1$ for $K<-2$, which agrees with the Nyquist count. At $K=0$ the closed-loop poles are $\pm2j$; at $K=-2$ there is a closed-loop pole at $s=0$. Neither is asymptotically stable.

Final result:
- (a) The arc starts at $-12.53^\circ$, ends at $167.5^\circ$ (equivalently $-192.5^\circ$ unwrapped), and is traversed clockwise through $180^\circ$.
- (b) $K=1$: $N=2$, $Z=2$. $K=-3$: $N=1$, $Z=1$.
- (c) The closed loop is asymptotically stable exactly for $K\in(-2,\,0)$. On the other intervals, $Z=1$ for $K<-2$ and $Z=2$ for $K>0$.

**Topic:**
Nyquist with imaginary-axis poles, gain sets

### R5-037

**Question:**
A unity negative-feedback loop has the loop transfer function

$$
L(s)=\frac{(s+6)^2}{s\,(s+1)^2\,(s^2+0.5\,s+36)}.
$$

The quadratic factor is a lightly damped mode with $\omega_0=6$ rad/s and $\zeta=1/24$.

Define a phase crossover frequency as any $\omega>0$ (in rad/s) at which $L(j\omega)$ is real and strictly negative. Equivalently, $\angle L(j\omega)=-180^\circ$ modulo $360^\circ$. Frequencies at which $L(j\omega)$ is real and positive do not count.

Determine how many phase crossover frequencies this loop has. Give all of them as exact closed-form expressions, for example nested square roots of integers.

**Correct Answer:**
**Phase bookkeeping.** For $\omega>0$, write $Q(j\omega)=36-\omega^2+0.5j\omega$. Then

$$
\angle L(j\omega)=2\arctan\tfrac{\omega}{6}-\tfrac{\pi}{2}-2\arctan\omega-\arg Q(j\omega)=-\tfrac{\pi}{2}-\varphi(\omega),
$$

where $\varphi(\omega)=2\theta(\omega)+\arg Q(j\omega)$ and $\theta=\arctan\omega-\arctan(\omega/6)\in(0,\pi/2)$.

Since $\arg Q\in(0,\pi)$, we have $\varphi\in(0,2\pi)$. So $L(j\omega)$ is real exactly when $\varphi=\pi/2$ (negative real, which counts) or $\varphi=3\pi/2$ (positive real, which does not count).

**Reality condition.** $L$ is real if and only if $\operatorname{Im}[N(j\omega)\overline{D(j\omega)}]=0$. We have

$$
(6+j\omega)(1-j\omega)=6+\omega^2-5j\omega.
$$

Squaring gives $a+jb$ with $a=(6+\omega^2)^2-25\omega^2=(x-4)(x-9)$, where $x=\omega^2$, and $b=-10\omega(6+x)$.

Multiplying by $\overline{j\omega}=-j\omega$ and by $\overline{Q}=c-jd$, with $c=36-x$ and $d=0.5\omega$, gives

$$
N\overline{D}=\omega\,(bc-ad)-j\,\omega\,(bd+ac).
$$

The imaginary part vanishes when $ac+bd=0$:

$$
(x-4)(x-9)(36-x)-5x(x+6)=0 \;\Longleftrightarrow\; x^3-44x^2+534x-1296=0.
$$

This factors as

$$
(x-24)(x^2-20x+54)=0,
$$

so $x\in\{10-\sqrt{46},\ 24,\ 10+\sqrt{46}\}$, which is approximately $\{3.218,\ 24,\ 16.782\}$. All three roots are positive, giving three real-axis points.

**Sign check.** The sign of $\operatorname{Re}L$ equals the sign of $bc-ad=\omega[-10(6+x)(36-x)-0.5(x-4)(x-9)]$:

- At $x=24$: $\omega(-3600-150)<0$.
- At $x\approx3.218$: $\omega(-3021.6-2.3)<0$.
- At $x\approx16.782$: $\omega(-4378-50)<0$.

All three points are on the negative real axis.

The same result follows from the phase picture:

- Near $\omega\approx1.79$, the lead–lag term $2\theta$ rises through $\pi/2$, giving the first crossing.
- Near $\omega\approx4.10$, $2\theta$ decays faster than the resonance phase grows, so $\varphi$ falls back through $\pi/2$.
- At $\omega=\sqrt{24}$, just below $\omega_0=6$, the lightly damped mode's rapidly growing phase pushes $\varphi$ up through $\pi/2$ a third time. Then $\varphi\to\pi$ and never reaches $3\pi/2$.

**Final result:** There are **3** phase crossover frequencies:

$$
\omega=\sqrt{10-\sqrt{46}}\approx1.794,\qquad \omega=\sqrt{10+\sqrt{46}}\approx4.097,\qquad \omega=2\sqrt6\approx4.899\ \text{rad/s}.
$$

**Topic:**
Counting phase crossovers with lightly damped mode

### R5-038

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{4}{s(s+1)(s+2)},
$$

so the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

Define the resonant peak as $M_r = \max_{\omega \geq 0} |T(j\omega)|$. Define the resonant frequency $\omega_r$ as the frequency at which this maximum is attained. You may take it as given that there is exactly one such frequency and that it is strictly positive.

(a) Confirm that the closed loop is stable.

(b) Find $\omega_r$ (in rad/s) and $M_r$ as exact closed-form expressions involving square roots only.

(c) Give both values as decimals to 4 significant figures.

**Correct Answer:**
**Closed-loop transfer function.**

$$
T(s) = \frac{4}{s^3 + 3s^2 + 2s + 4}.
$$

**Stability.** All coefficients of the characteristic polynomial are positive. For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$, the Routh–Hurwitz condition is $a_2 a_1 > a_0$. Here $3 \cdot 2 = 6 > 4$, so the closed loop is stable.

**Magnitude.** Substitute $s = j\omega$ into the denominator:

$$
D(j\omega) = (4 - 3\omega^2) + j(2\omega - \omega^3).
$$

Then

$$
|D(j\omega)|^2 = (4-3\omega^2)^2 + (2\omega-\omega^3)^2 = \omega^6 + 5\omega^4 - 20\omega^2 + 16.
$$

Let $x = \omega^2 \geq 0$ and $f(x) = x^3 + 5x^2 - 20x + 16$. Since $|T(j\omega)| = 4/\sqrt{f(x)}$, maximizing $|T|$ is the same as minimizing $f$ on $x \geq 0$.

**Stationary point.** Setting $f'(x) = 3x^2 + 10x - 20 = 0$ gives

$$
x = \frac{-5 \pm \sqrt{85}}{3}.
$$

The only nonnegative root is $x^* = \dfrac{\sqrt{85} - 5}{3} \approx 1.40651$. We have $f(0) = 16$, $f \to \infty$ as $x \to \infty$, and only one critical point on $x > 0$. Therefore $x^*$ is the global minimizer on $x \geq 0$.

**Minimum value.** Use $3x^2 = 20 - 10x$ to reduce powers:

- $x^2 = \dfrac{20 - 10x}{3}$
- $x^3 = \dfrac{160x - 200}{9}$

Substituting,

$$
f(x^*) = \frac{244 - 170x^*}{9} = \frac{1582 - 170\sqrt{85}}{27} \approx 0.54361.
$$

**Resonant peak.**

$$
M_r^2 = \frac{16}{f(x^*)} = \frac{432}{1582 - 170\sqrt{85}}.
$$

Rationalize using $1582^2 - 170^2 \cdot 85 = 2502724 - 2456500 = 46224 = 432 \cdot 107$:

$$
M_r^2 = \frac{1582 + 170\sqrt{85}}{107}.
$$

**Final result.**

$$
\omega_r = \sqrt{\frac{\sqrt{85} - 5}{3}} \approx 1.186 \text{ rad/s}
$$

$$
M_r = \sqrt{\frac{1582 + 170\sqrt{85}}{107}} \approx 5.425
$$

The numerical values are $\omega_r \approx 1.185966$ and $M_r \approx 5.425211$.

**Topic:**
Resonant peak of third-order closed loop

### R5-039

**Question:**
Consider the stable, biproper transfer function

$$
G(s) = \frac{6\,(2-s)\,(s^2-2s+5)}{(s+2)(s+3)(s+5)}.
$$

Factor it as $G(s) = G_{mp}(s)\,G_{ap}(s)$ under the following conventions:

1. $G_{ap}(s)$ is a stable, rational all-pass factor with $|G_{ap}(j\omega)| = 1$ for all real $\omega$. Its zeros are exactly the zeros of $G$ in the open right half-plane, each with the same multiplicity.
2. $G_{mp}(s)$ is rational and stable. It has no zeros in the closed right half-plane $\mathrm{Re}\,s \geq 0$.
3. **Sign/normalization convention:** $G_{ap}(0) = +1$. This differs from the other common convention $\lim_{s\to\infty} G_{ap}(s) = +1$.

Give both $G_{ap}(s)$ and $G_{mp}(s)$ as exact expressions. Write each as a ratio of factored real polynomials with all common factors cancelled. Also give the exact value of $\lim_{s\to\infty} G_{ap}(s)$.

**Correct Answer:**
**Right-half-plane zeros of $G$.**
- $2-s=0$ gives $s=2$.
- $s^2-2s+5=0$ gives $s=1\pm 2j$.

All three zeros are in the open RHP. The poles are $-2,-3,-5$, so $G$ is stable.

**All-pass factor.** Mirror each RHP zero $z$ to a stable pole at $-\bar z$:
- The zero at $2$ maps to a pole at $-2$.
- The zeros at $1\pm2j$ map to poles at $-1\pm2j$, which are the roots of $s^2+2s+5$.

This gives $G_{ap}(s) = c\,\dfrac{(s-2)(s^2-2s+5)}{(s+2)(s^2+2s+5)}$ with $c=\pm1$. Each factor $(s-z)/(s+\bar z)$ has unit modulus on $s=j\omega$, so $|G_{ap}(j\omega)|=1$.

**Fixing the sign.** At $s=0$ the unsigned ratio is $\dfrac{(-2)(5)}{(2)(5)}=-1$. The convention $G_{ap}(0)=+1$ therefore forces $c=-1$:

$$
G_{ap}(s)=\frac{(2-s)(s^2-2s+5)}{(s+2)(s^2+2s+5)}.
$$

Because there is an odd number (three) of RHP zeros, $\lim_{s\to\infty}G_{ap}(s) = -1$. Under the other convention the sign would have flipped onto $G_{mp}$.

**Minimum-phase factor.**

$$
G_{mp}=\frac{G}{G_{ap}}=\frac{6(2-s)(s^2-2s+5)}{(s+2)(s+3)(s+5)}\cdot\frac{(s+2)(s^2+2s+5)}{(2-s)(s^2-2s+5)}=\frac{6(s^2+2s+5)}{(s+3)(s+5)}.
$$

$G_{mp}$ is stable, with poles at $-3$ and $-5$. Its zeros are at $-1\pm2j$, which are in the LHP. As a consistency check, $G_{mp}(0)=30/15=2=G(0)$, which agrees with $G_{ap}(0)=1$.

**Uniqueness.** Any extra all-pass factor would either be unstable itself or would put an RHP pole or zero into $G_{mp}$. The sign is fixed by convention 3, so the factorization is unique.

Final result:

$$
G_{ap}(s)=\frac{(2-s)(s^2-2s+5)}{(s+2)(s^2+2s+5)},\qquad G_{mp}(s)=\frac{6(s^2+2s+5)}{(s+3)(s+5)},\qquad \lim_{s\to\infty}G_{ap}(s)=-1.
$$

**Topic:**
Minimum-phase / all-pass factorization with sign convention

### R5-040

**Question:**
Consider the negative unity-feedback loop with loop transfer function

$$
L(s) = \frac{6}{s(s+3)}.
$$

The **vector margin** (also called the stability margin) $s_m$ is defined as the minimum Euclidean distance from the Nyquist curve of $L$ to the critical point $-1$:

$$
s_m = \inf_{\omega > 0} \left| 1 + L(i\omega) \right|.
$$

This is **not** the distance from $-1$ to the point where the Nyquist curve crosses the unit circle, which is the distance associated with the phase margin. It is also **not** the peak sensitivity $M_s = \sup_{\omega>0} |S(i\omega)|$, where $S = 1/(1+L)$.

Compute $s_m$ and give it as an exact closed-form expression.

**Correct Answer:**
**Set up the squared distance.** With $L(i\omega) = \dfrac{6}{-\omega^2 + 3i\omega}$,

$$
1 + L(i\omega) = \frac{(6-\omega^2) + 3i\omega}{-\omega^2 + 3i\omega},
$$

so, writing $x = \omega^2 > 0$,

$$
|1+L|^2 = \frac{(6-x)^2 + 9x}{x^2 + 9x} = 1 + \frac{36 - 12x}{x^2 + 9x} =: 1 + g(x).
$$

**Minimize $g(x)$.** Set $g'(x) = 0$:

$$
-12(x^2 + 9x) - (36 - 12x)(2x + 9) = 0.
$$

Dividing by $-12$ gives $(x^2+9x) + (3-x)(2x+9) = 0$. Expanding:

$$
x^2 + 9x + 6x + 27 - 2x^2 - 9x = 0 \;\Rightarrow\; -x^2 + 6x + 27 = 0 \;\Rightarrow\; x^2 - 6x - 27 = 0.
$$

The roots are $x = 9$ and $x = -3$. Only $x = 9$ is admissible, so $\omega = 3$ rad/s.

**Evaluate.** At $x = 9$:

$$
g(9) = \frac{36 - 108}{81 + 81} = -\frac{4}{9}, \qquad |1+L|^2 = \frac{5}{9}.
$$

**Check the endpoints.** As $\omega \to 0^+$ or $\omega \to \infty$, $|1+L|^2 \to 1 > 5/9$. The interior stationary point is therefore the global minimum.

**Compare with the nearby quantities.**
- The gain crossover satisfies $x(x+9) = 36$, giving $x = 3$, so $\omega_{gc} = \sqrt3$.
- The phase there is $-120^\circ$, so the phase margin is $60^\circ$.
- The distance from $-1$ at gain crossover is $2\sin 30^\circ = 1$, which is not the minimum distance.
- The peak sensitivity is $M_s = 3/\sqrt5 \approx 1.342$.

Final result:

$$
s_m = \frac{\sqrt5}{3} \approx 0.7454,
$$

attained at $\omega = 3$ rad/s.

**Topic:**
Vector margin of integrator loop

### R5-041

**Question:**
Consider three open-loop transfer functions. Each is used as the loop transfer function $L(s)$ of a unity negative-feedback system, but this question concerns only $L(s)$ itself.

$$
L_1(s)=\frac{5\,(s^2+3s+4)}{(s+2)\,(s^3+2s^2+3s+10)}
$$

$$
L_2(s)=\frac{(s+2)^3-9s}{(s+1)^2\,(s^2+s+4)}
$$

$$
L_3(s)=\frac{3\,(s+1)}{(s+4)\,(s^2+0.2s+1)}
$$

**Definition.** A rational transfer function $L(s)$ with no time delay is *minimum phase* if all three of the following hold:

- all of its poles lie in the open left half-plane $\mathrm{Re}\,s<0$;
- all of its zeros lie in the open left half-plane $\mathrm{Re}\,s<0$;
- its static gain $L(0)$ is positive.

For such a function, Bode's gain-phase relation holds exactly. That is, the phase $\arg L(j\omega)$ is uniquely determined by the gain curve $|L(j\omega)|$, and it is the smallest phase lag of any rational function with that same gain curve. If any condition fails, the actual phase differs from the phase predicted from the gain curve by Bode's relation.

Determine **all** of the loops $L_1, L_2, L_3$ that are minimum phase, and so satisfy Bode's gain-phase relation exactly. The set may contain zero, one, two or three of the loops.

Give your answer as a set of indices; for example, $\{1,3\}$ would mean $L_1$ and $L_3$. Justify each inclusion and each exclusion.

**Correct Answer:**
For each loop, check the static gain, the zeros and the poles. For cubic polynomials, use the Routh–Hurwitz criterion: the polynomial $s^3+a_2s^2+a_1s+a_0$ has all roots in $\mathrm{Re}\,s<0$ if and only if $a_2>0$, $a_1>0$, $a_0>0$ and $a_2a_1>a_0$. A quadratic $s^2+bs+c$ has all roots in $\mathrm{Re}\,s<0$ if and only if $b>0$ and $c>0$.

**Loop $L_1$**

- Static gain: $L_1(0)=\dfrac{5\cdot 4}{2\cdot 10}=1>0$.
- Zeros: $s^2+3s+4$ has positive coefficients, so its zeros are in the left half-plane.
- Pole factor $(s+2)$: pole at $s=-2$, which is in the left half-plane.
- Pole factor $s^3+2s^2+3s+10$: here $a_2a_1=2\cdot3=6<10=a_0$. The Routh test fails.

The first column of the Routh array is $1,\;2,\;(6-10)/2=-2,\;10$. It has two sign changes, so there are two poles in the right half-plane. Numerically, the poles are about $s\approx-2.46$ and $s\approx0.23\pm1.99j$.

Every coefficient is positive and the gain is positive, so $L_1$ looks benign, but it has unstable poles. **$L_1$ is not minimum phase.**

**Loop $L_2$**

- Expand the numerator: $(s+2)^3-9s=s^3+6s^2+12s+8-9s=s^3+6s^2+3s+8$.
- Routh test on the numerator: $a_2a_1=6\cdot3=18>8=a_0$, and all coefficients are positive. All zeros are in the left half-plane. Numerically, they are about $s\approx-5.67$ and $s\approx-0.17\pm1.18j$.
- Poles: a double pole at $s=-1$, and the roots of $s^2+s+4$, whose coefficients are positive. All poles are in the left half-plane.
- Static gain: $L_2(0)=8/(1\cdot4)=2>0$.

The subtracted term $-9s$ makes the numerator look suspicious, but **$L_2$ is minimum phase.**

**Loop $L_3$**

- Zero: $s=-1$.
- Poles: $s=-4$, and the roots of $s^2+0.2s+1$, which are $-0.1\pm0.995j$. These are lightly damped but strictly in the left half-plane.
- Static gain: $L_3(0)=3/4>0$.

**$L_3$ is minimum phase.**

**Conclusion.** $L_2$ and $L_3$ satisfy Bode's gain-phase relation exactly. $L_1$ does not, because its two right-half-plane poles add extra phase beyond what its gain curve predicts.

**Final answer: $\{2,3\}$**

**Topic:**
Minimum-phase test via Bode gain-phase relation

### R5-042

**Question:**
Consider the continuous-time linear system $\dot{x} = A x + B u$ with state $x \in \mathbb{R}^4$ and input $u = (u_1, u_2) \in \mathbb{R}^2$:

$A = \begin{pmatrix} 2 & 1 & 0 & -1 \\ -1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & -1 \end{pmatrix}, \qquad B = \begin{pmatrix} b_1 & b_2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 0 & 0 \\ 0 & 0 \end{pmatrix}.$

Use the following definitions.

(i) The **controllability index** $\mu$ is the smallest positive integer $k$ such that $\operatorname{rank}\begin{pmatrix} B & AB & \cdots & A^{k-1}B \end{pmatrix} = 4$.

(ii) The **controllability indices** $(\mu_1, \mu_2)$ are found by scanning vectors in exactly this order:
$b_1,\ b_2,\ Ab_1,\ Ab_2,\ A^2b_1,\ A^2b_2,\ A^3b_1,\ A^3b_2.$
A vector is kept if it is linearly independent of all vectors kept before it. Otherwise it is discarded. $\mu_i$ is the number of kept vectors of the form $A^j b_i$, with $j \geq 0$, for $i = 1, 2$.

Find $\mu$ and the ordered pair $(\mu_1, \mu_2)$. Give exact integers.

**Correct Answer:**
**Krylov vectors.** The columns of $A$ give the images of the unit vectors:

- $Ae_1 = (2,-1,0,0)^T$
- $Ae_2 = (1,0,1,0)^T$
- $Ae_3 = e_4$
- $Ae_4 = (-1,0,2,-1)^T$

With $b_1 = e_1$ and $b_2 = e_2$, the required vectors are:

- $Ab_1 = (2,-1,0,0)^T$
- $Ab_2 = (1,0,1,0)^T$
- $A^2b_1 = 2Ae_1 - Ae_2 = (3,-2,-1,0)^T$
- $A^2b_2 = Ae_1 + Ae_3 = (2,-1,0,1)^T$

**Controllability index.**

- $\operatorname{rank} B = 2$.
- In $\begin{pmatrix} B & AB \end{pmatrix}$, $Ab_1 = 2b_1 - b_2$ adds nothing, and $Ab_2$ adds an $e_3$ component. So the rank is $3 < 4$.
- In $\begin{pmatrix} B & AB & A^2B \end{pmatrix}$, $A^2b_2$ has a nonzero 4th component while every earlier vector has a zero 4th component. So the rank is $4$.

Hence $\mu = 3$.

**Controllability indices (scan in the prescribed order).**

1. $b_1 = e_1$: kept.
2. $b_2 = e_2$: kept.
3. $Ab_1 = 2b_1 - b_2$: discarded.
4. $Ab_2 = e_1 + e_3$: kept, because it is the first vector with an $e_3$ component.
5. $A^2b_1 = 2Ab_1 - Ab_2 = 4b_1 - 2b_2 - Ab_2$: discarded.
6. $A^2b_2 = (2,-1,0,1)^T$: kept. This makes four kept vectors, so the span is $\mathbb{R}^4$.
7. $A^3b_1$ and $A^3b_2$: discarded.

The kept vectors are $b_1$ from input 1 and $b_2, Ab_2, A^2b_2$ from input 2. So $(\mu_1,\mu_2) = (1,3)$. As a consistency check, $\mu_1 + \mu_2 = 4 = n$ and $\max(\mu_1,\mu_2) = 3 = \mu$.

**A likely confusion.** Scanning input-by-input ($b_1, Ab_1, A^2b_1, \dots$ first) gives a different pair. That order shows $b_1$ alone controls the system: $b_1, Ab_1, A^2b_1, A^3b_1$ form a triangular matrix with nonzero diagonal $1,-1,-1,-1$. It would therefore give $(4,0)$, which is not the quantity defined here.

**Final result:** $\mu = 3$, $(\mu_1, \mu_2) = (1, 3)$.

**Topic:**
Controllability index and controllability indices

### R5-043

**Question:**
Consider the single-input, single-output transfer function

$$
G(s) = \frac{4s^3 + 2s^2 - 6s + 8}{2s^3 + 6s^2 + 4s + 10}.
$$

For a strictly proper part written with a monic denominator, $\dfrac{b_1 s^2 + b_2 s + b_3}{s^3 + a_1 s^2 + a_2 s + a_3}$, define the **controllable canonical form** as the realization $\dot x = Ax + Bu$, $y = Cx + Du$ with

$$
A = \begin{pmatrix} -a_1 & -a_2 & -a_3 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix},\quad B = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix},\quad C = \begin{pmatrix} b_1 & b_2 & b_3 \end{pmatrix}.
$$

$D$ is the scalar feedthrough term, so that $G(s) = C(sI - A)^{-1}B + D$.

Write $G(s)$ as $D$ plus such a strictly proper part. Give the exact integer entries of $A$, $B$, $C$ and $D$ for this controllable canonical form.

**Correct Answer:**
1. **Make the denominator monic.** Divide the numerator and the denominator by 2:
$$
G(s) = \frac{2s^3 + s^2 - 3s + 4}{s^3 + 3s^2 + 2s + 5}.
$$
This gives $a_1 = 3$, $a_2 = 2$, $a_3 = 5$.

2. **Extract the feedthrough term.** The numerator and denominator have the same degree, so divide the polynomials. The quotient is $D = 2$ (the ratio of the leading coefficients). The remainder is
$$
(2s^3 + s^2 - 3s + 4) - 2(s^3 + 3s^2 + 2s + 5) = -5s^2 - 7s - 6.
$$
Therefore
$$
G(s) = 2 + \frac{-5s^2 - 7s - 6}{s^3 + 3s^2 + 2s + 5}.
$$
This gives $b_1 = -5$, $b_2 = -7$, $b_3 = -6$.

3. **Fill in the canonical form.** The numerator $-5s^2 - 7s - 6$ and the denominator $s^3 + 3s^2 + 2s + 5$ have no common factor, because the remainder sequence ends in a nonzero constant. The realization is therefore minimal, and the form is uniquely determined by these coefficients.

Final result:
$$
A = \begin{pmatrix} -3 & -2 & -5 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix},\quad B = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix},\quad C = \begin{pmatrix} -5 & -7 & -6 \end{pmatrix},\quad D = 2.
$$

**Topic:**
Controllable canonical form with feedthrough

### R5-044

**Question:**
Consider the single-input, single-output linear system $\dot x = Ax + Bu$, $y = Cx$, with $x \in \mathbb{R}^4$:

$$
A=\begin{bmatrix}-1&1&-1&1\\0&-1&-1&1\\0&0&-2&0\\0&0&0&-2\end{bmatrix},\qquad B=\begin{bmatrix}1\\2\\2\\1\end{bmatrix},\qquad C=\begin{bmatrix}0&1&0&-1\end{bmatrix}.
$$

**Definitions.**

- Let $\mathcal{R}$ be the reachable (controllable) subspace, i.e. the column space of $W_r=[B,\ AB,\ A^2B,\ A^3B]$.
- Let $\mathcal{N}$ be the unobservable subspace, i.e. the null space of $W_o=\begin{bmatrix}C\\ CA\\ CA^2\\ CA^3\end{bmatrix}$.

The four Kalman-decomposition dimensions are defined as:

- $n_{c\bar o}=\dim(\mathcal{R}\cap\mathcal{N})$ (controllable, unobservable)
- $n_{co}=\dim\mathcal{R}-n_{c\bar o}$ (controllable, observable)
- $n_{\bar c\bar o}=\dim\mathcal{N}-n_{c\bar o}$ (uncontrollable, unobservable)
- $n_{\bar c o}=4-n_{co}-n_{c\bar o}-n_{\bar c\bar o}$ (uncontrollable, observable)

Give the ordered quadruple of integers $(n_{co},\ n_{c\bar o},\ n_{\bar c o},\ n_{\bar c\bar o})$ exactly.

**Correct Answer:**
**Reachable subspace.**

The columns of $W_r$ are:

- $B=(1,2,2,1)^T$
- $AB=(0,-3,-4,-2)^T$
- $A^2B=(-1,5,8,4)^T$
- $A^3B=(2,-9,-16,-8)^T$

Every column satisfies $x_3=2x_4$. The first three columns are linearly independent: $B$ and $AB$ are independent, and $A^2B$ is not in their span because of its first entry. Therefore $\operatorname{rank}W_r=3$ and
$$
\mathcal{R}=\{x: x_3=2x_4\}=\operatorname{span}\{e_1,\ (0,1,0,0)^T,\ (0,1,2,1)^T\},\qquad \dim\mathcal{R}=3.
$$

**Unobservable subspace.**

The rows of $W_o$ are:

- $C=(0,1,0,-1)$
- $CA=(0,-1,-1,3)$
- $CA^2=(0,1,3,-7)$
- $CA^3=(0,-1,-7,15)$

All rows have a zero first entry, so $e_1\in\mathcal{N}$. The first two rows are independent. The $3\times3$ determinant of the $(x_2,x_3,x_4)$ parts of $C$, $CA$, $CA^2$ is $(7-9)-(-3+1)=0$, and $CA^3$ also lies in the span of $C$ and $CA$. Hence $\operatorname{rank}W_o=2$ and $\dim\mathcal{N}=2$.

Solving $x_2-x_4=0$ and $-x_2-x_3+3x_4=0$ gives
$$
\mathcal{N}=\operatorname{span}\{e_1,\ (0,1,2,1)^T\}.
$$

**Intersection.**

Both basis vectors of $\mathcal{N}$ satisfy $x_3=2x_4$, so $\mathcal{N}\subset\mathcal{R}$. Thus $\mathcal{R}\cap\mathcal{N}=\mathcal{N}$ and $n_{c\bar o}=2$.

**Bookkeeping.**

- $n_{co}=3-2=1$
- $n_{\bar c\bar o}=2-2=0$
- $n_{\bar c o}=4-1-2-0=1$

**Consistency check.** $G(s)=C(sI-A)^{-1}B=1/(s+1)$, which has minimal order $1=n_{co}$. The eigenvalue $-1$ is a Jordan block of size 2: one of its directions is controllable but unobservable. The eigenvalue $-2$ has two independent eigenvectors: the controllable direction among them is unobservable, and the other direction is uncontrollable but observable.

**Final answer:** $(n_{co},\ n_{c\bar o},\ n_{\bar c o},\ n_{\bar c\bar o})=(1,\ 2,\ 1,\ 0)$.

**Topic:**
Kalman decomposition subspace dimensions

### R5-045

**Question:**
Consider the single-input single-output linear system

$$
\dot{x} = A x + B u, \qquad y = C x,
$$

with

$$
A = \begin{pmatrix} 0 & 1 \\ -6 & -5 \end{pmatrix}, \quad B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \quad C = \begin{pmatrix} 1 & 0 \end{pmatrix}.
$$

New state coordinates $z$ are defined by

$$
z = T x, \qquad T = \begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix}.
$$

This means $T$ maps the old state $x$ to the new state $z$. It does **not** mean $x = T z$.

In the new coordinates the system is $\dot{z} = \tilde{A} z + \tilde{B} u$, $y = \tilde{C} z$.

Find the exact integer matrices $\tilde{A}$, $\tilde{B}$ and $\tilde{C}$. Give each one entry by entry.

**Correct Answer:**
**Step 1: Derive the transformation formulas.**

With $z = T x$ and $T$ invertible, we have $x = T^{-1} z$. Differentiating $z$ and substituting gives

$$
\dot{z} = T\dot{x} = T A x + T B u = T A T^{-1} z + T B u,
$$

$$
y = C x = C T^{-1} z.
$$

So

$$
\tilde{A} = T A T^{-1}, \qquad \tilde{B} = T B, \qquad \tilde{C} = C T^{-1}.
$$

**Step 2: Invert $T$.**

$\det T = 3 - 2 = 1$, so

$$
T^{-1} = \begin{pmatrix} 3 & -2 \\ -1 & 1 \end{pmatrix}.
$$

**Step 3: Compute $\tilde{A}$.**

$$
T A = \begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix}\begin{pmatrix} 0 & 1 \\ -6 & -5 \end{pmatrix} = \begin{pmatrix} -12 & -9 \\ -18 & -14 \end{pmatrix}
$$

$$
\tilde{A} = (T A)\, T^{-1} = \begin{pmatrix} -12 & -9 \\ -18 & -14 \end{pmatrix}\begin{pmatrix} 3 & -2 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} -27 & 15 \\ -40 & 22 \end{pmatrix}
$$

**Step 4: Sanity check on $\tilde{A}$.**

A similarity transform keeps the trace and determinant unchanged.

- Trace: $-27 + 22 = -5$, which equals $\operatorname{tr}A$.
- Determinant: $(-27)(22) - (15)(-40) = -594 + 600 = 6$, which equals $\det A$.

**Step 5: Compute $\tilde{B}$ and $\tilde{C}$.**

$$
\tilde{B} = T B = \begin{pmatrix} 2 \\ 3 \end{pmatrix}, \qquad \tilde{C} = C T^{-1} = \begin{pmatrix} 3 & -2 \end{pmatrix}.
$$

**Step 6: Check the transfer function.**

In both coordinate systems the transfer function is $1/(s^2+5s+6)$, as it must be.

**Note on the convention.** Using the opposite convention ($x = T z$) would give $T^{-1} A T = \begin{pmatrix} 25 & 63 \\ -12 & -30 \end{pmatrix}$. That is wrong for the convention stated in the question.

Final result:

$$
\tilde{A} = \begin{pmatrix} -27 & 15 \\ -40 & 22 \end{pmatrix}, \quad \tilde{B} = \begin{pmatrix} 2 \\ 3 \end{pmatrix}, \quad \tilde{C} = \begin{pmatrix} 3 & -2 \end{pmatrix}.
$$

**Topic:**
Similarity transform with z = T x

### R5-046

**Question:**
Consider the continuous-time linear system $\dot x = A x + B u$ with state $x \in \mathbb{R}^3$, scalar input $u$, and real parameter $a$:

$$
A = \begin{pmatrix} a & 1 & 0 \\ 1 & a & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}.
$$

Use these definitions:

- The pair $(A,B)$ is **controllable** if the controllability matrix $W_c = [\,B \;\; AB \;\; A^2B\,]$ has rank 3.
- The pair $(A,B)$ is **stabilizable** if there exists a real $1\times 3$ gain $K$ such that every eigenvalue of $A - BK$ has strictly negative real part. Here the state feedback is $u = -Kx$.

Find the set of **all** real values of $a$ for which $(A,B)$ is stabilizable but not controllable. Give your answer as an exact set, written as a union of intervals. State explicitly whether each endpoint is included or excluded, and list any isolated excluded points.

**Correct Answer:**
**Step 1: Controllability.**

$$
B = \begin{pmatrix}1\\1\\1\end{pmatrix},\quad AB = \begin{pmatrix}a+1\\a+1\\1\end{pmatrix},\quad A^2B = \begin{pmatrix}(a+1)^2\\(a+1)^2\\1\end{pmatrix}.
$$

Rows 1 and 2 of $W_c$ are identical for every $a$, so $\operatorname{rank} W_c \leq 2$. The pair $(A,B)$ is therefore never controllable. The condition "not controllable" holds for all real $a$, and the question reduces to finding where the pair is stabilizable.

**Step 2: Find the uncontrollable modes.**

Let $d = x_1 - x_2$. Then
$$
\dot d = (a x_1 + x_2 + u) - (x_1 + a x_2 + u) = (a-1)\,d.
$$
The input cancels, so the eigenvalue $\lambda = a-1$ (eigenvector $(1,-1,0)^T$) is uncontrollable for every $a$.

Now let $s = x_1 + x_2$. The rest of the system is
$$
\dot s = (a+1)s + 2u, \qquad \dot x_3 = x_3 + u.
$$
This is a diagonal system with both input gains nonzero. It is controllable if and only if its two eigenvalues are distinct, i.e. $a + 1 \neq 1$, i.e. $a \neq 0$.

At $a = 0$, take $w = (1,1,-2)$. Then $wA = (1,1,-2) = 1\cdot w$ and $wB = 0$. By the PBH test, the eigenvalue $\lambda = 1$ is also uncontrollable at $a = 0$.

**Step 3: Stabilizability.**

The pair is stabilizable if and only if every uncontrollable eigenvalue has strictly negative real part.

- **Mode $a-1$:** we need $a - 1 < 0$, i.e. $a < 1$.
  - At $a = 1$ this eigenvalue is $0$. No feedback can move it, so $a = 1$ is **excluded**.
- **Point $a = 0$:** the uncontrollable eigenvalue $+1$ is unstable, so $a = 0$ is **excluded**.
- **Other values with $a < 1$, $a \neq 0$:** the only uncontrollable eigenvalue is $a - 1 < 0$, so the pair is stabilizable.
  - At $a = -2$, the eigenvalue $a+1 = -1$ coincides with $a - 1$? No: $a-1=-3$ and $a+1=-1$, so nothing coincides. No other eigenvalue coincidences occur for $a < 1$, $a \neq 0$.

Final result:
$$
a \in (-\infty,\,0)\,\cup\,(0,\,1).
$$
Both $a = 0$ and $a = 1$ are excluded. There is no lower bound.

**Topic:**
Stabilizable but uncontrollable parameter range

### R5-047

**Question:**
Consider the autonomous linear system $\dot{x}(t) = A x(t)$, $x(t) \in \mathbb{R}^3$, with

$$
A = \begin{pmatrix} -1 & 1 & 0 \\ -1 & -3 & 1 \\ 0 & 0 & -2 \end{pmatrix}.
$$

The state transition matrix is $\Phi(t) = e^{At}$, defined by $\Phi(0) = I$ and $\dot{\Phi}(t) = A\Phi(t)$, so that $x(t) = \Phi(t)x(0)$.

(a) Find all eigenvalues of $A$ with their algebraic multiplicities. Determine the size of the Jordan block(s) in the Jordan form of $A$.

(b) Find the exact closed-form expression for $e^{At}$ for all real $t$. Give it as a $3\times 3$ matrix whose nine entries are exact functions of $t$, built from polynomials in $t$ and $e^{-2t}$.

**Correct Answer:**
**(a)** $A$ is block upper triangular. Its blocks are $\begin{pmatrix} -1 & 1\\ -1 & -3\end{pmatrix}$ and $(-2)$.

The $2\times 2$ block has trace $-4$ and determinant $3+1=4$. Its characteristic polynomial is $s^2+4s+4=(s+2)^2$. So

$$
\det(sI-A) = (s+2)^3,
$$

and the only eigenvalue is $\lambda=-2$, with algebraic multiplicity 3.

Let $N = A + 2I = \begin{pmatrix} 1 & 1 & 0 \\ -1 & -1 & 1 \\ 0 & 0 & 0 \end{pmatrix}$. Then

$$
N^2 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & -1 \\ 0 & 0 & 0 \end{pmatrix} \neq 0, \qquad N^3 = N^2 N = 0.
$$

The rank of $N$ is 2, so there is only one eigenvector. The Jordan form is therefore a single $3\times 3$ Jordan block with eigenvalue $-2$.

**(b)** The matrices $-2I$ and $N$ commute, and $N^3=0$. Hence

$$
e^{At} = e^{-2t}\,e^{Nt} = e^{-2t}\left(I + tN + \tfrac{t^2}{2}N^2\right).
$$

Adding the three terms entry by entry gives

$$
I + tN + \tfrac{t^2}{2}N^2 = \begin{pmatrix} 1+t & t & \tfrac{t^2}{2} \\ -t & 1-t & t-\tfrac{t^2}{2} \\ 0 & 0 & 1 \end{pmatrix}.
$$

Two sanity checks hold. At $t=0$ this gives $I$. Differentiating gives $A\Phi$, since $\tfrac{d}{dt}\left[e^{-2t}(I+tN+\tfrac{t^2}{2}N^2)\right] = (-2I+N)\Phi$.

Final result:

$$
e^{At} = e^{-2t}\begin{pmatrix} 1+t & t & \tfrac{t^2}{2} \\ -t & 1-t & t-\tfrac{t^2}{2} \\ 0 & 0 & 1 \end{pmatrix}.
$$

The only eigenvalue is $-2$, with multiplicity 3, in one $3\times3$ Jordan block.

**Topic:**
Matrix exponential of non-diagonalizable system

### R5-048

**Question:**
Consider the continuous-time linear system

$$
\dot{x} = A x + B u, \qquad y = C x + D u,
$$

with state $x \in \mathbb{R}^3$, scalar input $u$, output $y \in \mathbb{R}^2$, and

$$
A = \begin{pmatrix} -2 & 0 & 0 \\ 1 & -1 & -3 \\ 2 & 0 & -4 \end{pmatrix}, \quad B = \begin{pmatrix} 2 \\ 1 \\ 2 \end{pmatrix}, \quad C = \begin{pmatrix} 1 & 1 & 0 \\ 5 & 2 & -3 \end{pmatrix}, \quad D = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Definition: the system is output controllable if, for any initial state and any target output vector $y_f \in \mathbb{R}^2$, there is an input $u(t)$ on some finite interval $[0, t_f]$ that gives $y(t_f) = y_f$. For this system, that holds exactly when the $2 \times 4$ output controllability matrix

$$
\mathcal{W}_o = \begin{pmatrix} CB & CAB & CA^2B & D \end{pmatrix}
$$

has rank 2.

(a) Compute $\mathcal{W}_o$ exactly, entry by entry, and give its rank as an integer.

(b) Decide whether the system is output controllable. Answer "yes" or "no".

**Correct Answer:**
**Step 1: compute $CB$.**

With $B = (2, 1, 2)^T$:

- Row 1: $1\cdot 2 + 1\cdot 1 + 0\cdot 2 = 3$.
- Row 2: $5\cdot 2 + 2\cdot 1 - 3\cdot 2 = 6$.

So $CB = (3, 6)^T$.

**Step 2: compute $AB$ and $CAB$.**

$AB = (-2\cdot 2,\; 2 - 1 - 6,\; 4 - 8)^T = (-4, -5, -4)^T$.

- Row 1: $-4 - 5 = -9$.
- Row 2: $-20 - 10 + 12 = -18$.

So $CAB = (-9, -18)^T$.

**Step 3: compute $A^2B$ and $CA^2B$.**

$A^2B = A(-4,-5,-4)^T = (8,\; -4 + 5 + 12,\; -8 + 16)^T = (8, 13, 8)^T$.

- Row 1: $8 + 13 = 21$.
- Row 2: $40 + 26 - 24 = 42$.

So $CA^2B = (21, 42)^T$.

**Step 4: assemble and find the rank.**

$$
\mathcal{W}_o = \begin{pmatrix} 3 & -9 & 21 & 0 \\ 6 & -18 & 42 & 0 \end{pmatrix}.
$$

The second row is exactly twice the first row, and the matrix is not zero. So $\operatorname{rank}\mathcal{W}_o = 1 < 2$.

Interpretation: the controllability matrix $[B\; AB\; A^2B]$ has equal first and third rows, so it has rank 2. Its column space is orthogonal to $c_2 - 2c_1 = (3, 0, -3)$. The input therefore cannot affect $y_2 - 2y_1$; it can only move $y$ along the direction $(1, 2)^T$.

**Final result:** (a) the rank of $\mathcal{W}_o$ is **1**. (b) **No**, the system is not output controllable.

**Topic:**
Output controllability rank, two-output system

### R5-049

**Question:**
Two carts move on a horizontal frictionless track. They are connected by a linear spring.

**Parameters (SI units)**
- Cart masses: $m_1 = 1$, $m_2 = 2$.
- Spring constant: $k = 3$.
- $x_1, x_2$ are the cart positions and $v_1, v_2$ their velocities.
- The spring force on cart 1 is $-k(x_1 - x_2)$, and on cart 2 it is $+k(x_1 - x_2)$.

**Actuator.** A force $f$ acts on cart 1 only. It is produced by an actuator with first-order dynamics $0.5\,\dot f = -f + u$, where $u$ is the known control input.

**Disturbance.** An unknown constant force $d$ acts on cart 2. It is modelled by $\dot d = 0$.

**Outputs.** There are exactly two measured outputs:
- $y_1 = x_1$, the position of cart 1, measured directly.
- $y_2 = z$, the output of a position sensor on cart 2. The sensor has first-order dynamics $0.2\,\dot z = -z + x_2$.

**Observer requirement.** The observer must reconstruct the complete state of the model, including $f$, $d$ and $z$. It may use only $u$, $y_1$ and $y_2$. The estimation-error dynamics must have eigenvalues that can be placed arbitrarily, subject to complex values appearing in conjugate pairs.

A minimal-order (Luenberger) observer is a dynamic system that meets this requirement and has the smallest possible number of internal state variables.

**Task.** Write the complete state-space model in the form $\dot x = Ax + Bu$, $y = Cx$, and verify any property you need. Then give the order of a minimal-order observer for this system, that is, its number of internal states, as an exact integer.

**Correct Answer:**
**State count.** Each part of the model contributes states:
- Cart mechanics: $x_1, v_1, x_2, v_2$, which is 4 states.
- Actuator lag: $f$, which is 1 state.
- Disturbance model: $d$, which is 1 state.
- Sensor dynamics: $z$, which is 1 state.

The total is $n = 7$, with $x = (x_1, v_1, x_2, v_2, f, d, z)$.

**Model.**
$$
\dot x_1 = v_1,\quad \dot v_1 = -3x_1 + 3x_2 + f,\quad \dot x_2 = v_2,\quad \dot v_2 = 1.5x_1 - 1.5x_2 + 0.5d,
$$
$$
\dot f = -2f + 2u,\quad \dot d = 0,\quad \dot z = 5x_2 - 5z,
$$
$$
y_1 = x_1,\quad y_2 = z.
$$

**Rank of $C$.** The rows of $C$ are $e_1^T$ and $e_7^T$. They are linearly independent, so $\operatorname{rank} C = 2$.

**Observability.** Assume both outputs are identically zero. We show that every state must then be zero.
- $y_2 = z \equiv 0$ together with $\dot z = 5x_2 - 5z$ gives $x_2 \equiv 0$.
- $x_2 \equiv 0$ then gives $v_2 = \dot x_2 \equiv 0$.
- $y_1 = x_1 \equiv 0$ gives $v_1 \equiv 0$.
- $\dot v_1 = -3x_1 + 3x_2 + f$ with all of $\dot v_1, x_1, x_2$ zero gives $f \equiv 0$.
- $\dot v_2 = 1.5x_1 - 1.5x_2 + 0.5d$ with all of $\dot v_2, x_1, x_2$ zero gives $d \equiv 0$.

Only the zero state produces zero output, so $(A, C)$ is observable. The observability matrix has rank 7.

**Observer order.** The two independent outputs already give 2 linear combinations of the state directly. A reduced-order observer therefore only has to estimate the remaining $n - \operatorname{rank} C$ coordinates.

Pick coordinates $\xi$ that complete $y$ to a basis, for example $\xi = (v_1, x_2, v_2, f, d)$. Partition the transformed system as
$$
\begin{bmatrix} \dot y \\ \dot \xi \end{bmatrix} = \begin{bmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix}\begin{bmatrix} y \\ \xi \end{bmatrix} + \cdots
$$
Since $(A, C)$ is observable, the pair $(A_{22}, A_{12})$ is also observable. The reduced-order error dynamics $A_{22} - L A_{12}$ can therefore be given any eigenvalues.

No observer of lower order can work. Fewer states would leave unmeasured directions with no assignable error dynamics.

**Minimal observer order:** $7 - 2 = \mathbf{5}$.

**Topic:**
Minimal-order observer dimension with augmented states

### R5-050

**Question:**
Consider the continuous-time LTI system

$\dot{x} = A x + B u, \quad y = C x$, with $A = \begin{pmatrix} -1 & 1 \\ 0 & -2 \end{pmatrix}$, $B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, $C = \begin{pmatrix} 1 & 0 \end{pmatrix}$.

Here $x \in \mathbb{R}^2$ and $u, y \in \mathbb{R}$. For this question, the **finite-horizon observability Gramian** over $[0, T]$ is defined as

$W_o(T) = \int_0^T e^{A^\top t}\, C^\top C\, e^{A t}\, dt$.

This is the matrix for which $\int_0^T y(t)^2\,dt = x(0)^\top W_o(T)\, x(0)$ when $u \equiv 0$. Do not confuse it with the controllability Gramian $\int_0^T e^{A t} B B^\top e^{A^\top t}\,dt$. Note also that $W_o$ does not involve $B$, and that $A$ is not symmetric.

Compute $W_o(1)$ (that is, $T = 1$). Give all four entries of the $2 \times 2$ matrix as exact closed-form expressions in terms of powers of $e$.

**Correct Answer:**
**Matrix exponential.** $A$ is upper triangular with eigenvalues $-1$ and $-2$. Write $e^{At} = \begin{pmatrix} e^{-t} & \phi(t) \\ 0 & e^{-2t} \end{pmatrix}$. The off-diagonal entry satisfies $\dot\phi = -\phi + e^{-2t}$ with $\phi(0) = 0$, so $\phi(t) = e^{-t} - e^{-2t}$.

**Output row.** The output row is $C e^{At} = \begin{pmatrix} e^{-t} & e^{-t} - e^{-2t} \end{pmatrix}$. Therefore $e^{A^\top t} C^\top C e^{At} = v(t)^\top v(t)$, where $v(t) = C e^{At}$.

**Entries over $[0, 1]$.**
- $W_{11} = \int_0^1 e^{-2t}\,dt = \frac{1 - e^{-2}}{2}$.
- $W_{12} = W_{21} = \int_0^1 \left(e^{-2t} - e^{-3t}\right) dt = \frac{1 - e^{-2}}{2} - \frac{1 - e^{-3}}{3} = \frac{1}{6} - \frac{e^{-2}}{2} + \frac{e^{-3}}{3}$.
- $W_{22} = \int_0^1 \left(e^{-2t} - 2e^{-3t} + e^{-4t}\right) dt = \frac{1 - e^{-2}}{2} - \frac{2(1 - e^{-3})}{3} + \frac{1 - e^{-4}}{4} = \frac{1}{12} - \frac{e^{-2}}{2} + \frac{2e^{-3}}{3} - \frac{e^{-4}}{4}$.

**Final result.**

$W_o(1) = \begin{pmatrix} \dfrac{1 - e^{-2}}{2} & \dfrac{1}{6} - \dfrac{e^{-2}}{2} + \dfrac{e^{-3}}{3} \\[2mm] \dfrac{1}{6} - \dfrac{e^{-2}}{2} + \dfrac{e^{-3}}{3} & \dfrac{1}{12} - \dfrac{e^{-2}}{2} + \dfrac{2e^{-3}}{3} - \dfrac{e^{-4}}{4} \end{pmatrix} \approx \begin{pmatrix} 0.4323 & 0.1156 \\ 0.1156 & 0.04428 \end{pmatrix}$

**Topic:**
Finite-horizon observability Gramian computation

### R5-051

**Question:**
A plant has transfer function $P(s) = \dfrac{4}{s+2}$. It is controlled by a PI controller $C(s) = k_p + \dfrac{k_i}{s}$ in a standard negative unity-feedback loop: $e = r - y$, $U(s) = C(s)E(s)$, $Y(s) = P(s)U(s)$. The gains $k_p$ and $k_i$ are real numbers, and either may be negative.

Define the closed-loop poles as the roots of the characteristic polynomial $s(s+2) + 4(k_p s + k_i)$.

Find the set of **all** gain pairs $(k_p, k_i)$ that satisfy both conditions:

1. The two closed-loop poles coincide at a single real location $s = -p$.
2. That location satisfies $0.5 \leq p \leq 5$.

Give your answer as an exact description of the set, in the form $k_i = f(k_p)$ with the exact closed interval of allowed $k_p$ values. A single gain pair is not a complete answer.

**Correct Answer:**
**Characteristic polynomial**

$s(s+2) + 4(k_p s + k_i) = s^2 + (2 + 4k_p)s + 4k_i$.

**Double-pole condition**

Both poles sit at $s=-p$ exactly when this polynomial equals $(s+p)^2 = s^2 + 2ps + p^2$. Matching coefficients:

- $2 + 4k_p = 2p$, so $k_p = \dfrac{p-1}{2}$.
- $4k_i = p^2$, so $k_i = \dfrac{p^2}{4}$.

These equations are linear in the gains, so each $p$ gives exactly one gain pair.

**Eliminate $p$**

From the first equation, $p = 1 + 2k_p$. Substituting gives $k_i = \dfrac{(1+2k_p)^2}{4}$. This is the same as requiring the discriminant $(2+4k_p)^2 - 16k_i$ to be zero, with the double root at $-(1+2k_p)$.

**Apply the location constraint**

The condition $0.5 \leq p = 1 + 2k_p \leq 5$ gives $-\tfrac14 \leq k_p \leq 2$.

The range includes negative proportional gains. For example, $k_p = -1/4$ and $k_i = 1/16$ give a double pole at $s = -0.5$. Every member of the set has $p > 0$, so every member gives a stable closed loop with $k_i > 0$.

**Final result**

$$
\left\{(k_p,k_i) : k_i = \frac{(1+2k_p)^2}{4},\ -\tfrac14 \leq k_p \leq 2\right\}
$$

An equivalent parametric form is $k_p = (p-1)/2$, $k_i = p^2/4$ for $p \in [0.5, 5]$. The endpoints are $(k_p,k_i) = (-1/4,\ 1/16)$ with $p = 0.5$, and $(2,\ 25/4)$ with $p = 5$.

**Topic:**
PI gain family for double pole

### R5-052

**Question:**
A plant has transfer function

$$
P(s) = \frac{4}{s(0.5\,s+1)},
$$

where $0.5$ s is the time constant. Equivalently, the plant obeys $0.5\,\ddot y(t) + \dot y(t) = 4\,u(t)$.

The plant is controlled by a PD law in which the derivative acts on the measured output only:

$$
u(t) = k_p\big(r(t) - y(t)\big) - k_d\,\dot y(t), \qquad k_p = 2,
$$

where $k_d$ is any real number (negative values are allowed). The feedback is negative as written, with unity sensor gain.

The reference is a unit step, $r(t)=1$ for $t \geq 0$, and all initial conditions are zero.

We call the closed loop **acceptable** for a value of $k_d$ if both of the following hold:

1. The closed-loop system is asymptotically stable (all closed-loop poles have strictly negative real part).
2. The step response has **no overshoot**: $y(t) \leq y_\infty$ for all $t \geq 0$, where $y_\infty = \lim_{t\to\infty} y(t)$.

Determine the set of **all** real values of $k_d$ for which the closed loop is acceptable. Give the answer as an interval (or union of intervals) with exact endpoints. State explicitly whether each endpoint is included.

**Correct Answer:**
**Closed loop.** Substitute the control law into $0.5\ddot y + \dot y = 4u$:

$$
0.5\ddot y + \dot y = 8(r - y) - 4k_d\dot y.
$$

Multiplying by 2 gives

$$
\ddot y + (2 + 8k_d)\dot y + 16y = 16r, \qquad T(s) = \frac{16}{s^2 + (2+8k_d)s + 16}.
$$

This is a standard second-order system with no finite zero, because the derivative acts on $y$ only. Its parameters are $\omega_n = 4$ and $2\zeta\omega_n = 2+8k_d$, so

$$
\zeta = \frac{1+4k_d}{4}.
$$

**Stability.** For a monic quadratic, asymptotic stability requires all coefficients to be positive. So we need $2+8k_d > 0$, i.e. $k_d > -\tfrac14$. Since $T(0)=1$, a stable loop has $y_\infty = 1$.

**Overshoot.** Consider a stable loop ($\zeta > 0$):

- **Underdamped, $0<\zeta<1$.** The response is $y(t) = 1 - e^{-\zeta\omega_n t}\big(\cos\omega_d t + \tfrac{\zeta}{\sqrt{1-\zeta^2}}\sin\omega_d t\big)$. At $t = \pi/\omega_d$ it equals $1 + e^{-\zeta\pi/\sqrt{1-\zeta^2}} > 1$. So there is overshoot, however small.
- **Critically damped, $\zeta = 1$.** The response is $y(t) = 1 - (1+4t)e^{-4t}$. Its derivative is $\dot y = 16t\,e^{-4t} \geq 0$, so $y$ increases monotonically and $y(t) < 1$ for all $t$. There is no overshoot, so this endpoint is **included**.
- **Overdamped, $\zeta > 1$.** There are two distinct negative real poles $-p_1, -p_2$. Then $\dot y(t) = \frac{16}{p_2 - p_1}\big(e^{-p_1 t} - e^{-p_2 t}\big) \geq 0$, so the response is monotone with no overshoot.

Hence a stable loop has no overshoot exactly when $\zeta \geq 1$:

$$
\frac{1+4k_d}{4} \geq 1 \iff k_d \geq \frac34.
$$

**The other edge case.** The damping inequality $(1+4k_d)^2 \geq 16$ also holds on the branch $1+4k_d \leq -4$, i.e. $k_d \leq -\tfrac54$. On that branch the middle coefficient is negative, so the loop is unstable and those values are **excluded**. The value $k_d = -\tfrac14$ gives poles at $\pm 4j$, which are marginally stable, so it is also excluded.

Final result:

$$
k_d \in \left[\tfrac34,\ \infty\right).
$$

The endpoint $k_d = \tfrac34$ (critical damping) is included. There is no upper endpoint.

**Topic:**
PD derivative gain for no overshoot

### R5-053

**Question:**
A plant is described by the ODE $\dot y(t) = -y(t) + 2u(t)$, where $u$ is the control input and $y$ is the output. It is controlled by a two-degree-of-freedom PI controller with setpoint weight $b$ on the proportional term:

$$
u(t) = k_p\big(b\,r(t) - y(t)\big) + k_i \int_0^t \big(r(\tau) - y(\tau)\big)\,d\tau,
$$

with $k_p = 2$ and $k_i = 3$. The integral term uses the true error $r - y$ (unweighted). The loop is negative feedback as written.

All initial conditions are zero. The reference is a unit step: $r(t) = 1$ for $t \geq 0$. Let $y_\infty = \lim_{t\to\infty} y(t)$.

Say the step response has **overshoot** if $y(t) > y_\infty$ for at least one $t > 0$. This definition is strict: any excursion above the final value counts, no matter how small. The question is not about a percentage-overshoot specification. It is also not about cancelling an arbitrary closed-loop pole.

Find the **largest** value of $b$ in the interval $0 \leq b \leq 1$ for which the step response from $r$ to $y$ has no overshoot. Give it as an exact rational number.

**Correct Answer:**
**Step 1: closed-loop transfer function.** Take Laplace transforms with zero initial conditions. The plant is $P(s) = \dfrac{2}{s+1}$ and the controller is $U = k_p(bR - Y) + \dfrac{k_i}{s}(R - Y)$. Then

$$
\frac{Y(s)}{R(s)} = \frac{2(k_p b\, s + k_i)}{s^2 + (1+2k_p)s + 2k_i} = \frac{2(2b\,s + 3)}{s^2 + 5s + 6} = \frac{2(2b\,s+3)}{(s+2)(s+3)}.
$$

- The closed-loop poles are $-a = -2$ (slow) and $-c = -3$ (fast). They do not depend on $b$.
- $y_\infty = 6/6 = 1$.
- For $b > 0$ there is a zero at $-z$, with $z = \dfrac{k_i}{k_p b} = \dfrac{3}{2b}$.
- For $b = 0$ there is no finite zero.

**Step 2: overshoot condition.** Normalise to $G(s) = \dfrac{ac(s+z)}{z(s+a)(s+c)}$ with $0 < a < c$. Partial fractions give

$$
\dot y(t) = \frac{ac}{z(c-a)}\Big[(z-a)e^{-at} - (z-c)e^{-ct}\Big].
$$

Consider the three cases for $z$:

- **$z \geq c$:** $\dfrac{z-a}{z-c} > 1 \geq e^{-(c-a)t}$, so the bracket is positive for all $t$.
- **$a \leq z < c$:** the first term is $\geq 0$ and the second term is $> 0$, so the bracket is positive.
- **$z < a$:** for large $t$ the bracket is dominated by $(z-a)e^{-at} < 0$. So $y$ eventually decreases toward $y_\infty$, which means it approaches from above. That is overshoot.

When the bracket is positive, $y$ increases monotonically to $y_\infty$ and never exceeds it. For $b = 0$ there is no zero and two real poles, so there is also no overshoot.

So there is no overshoot exactly when $z \geq a$, i.e. when the zero lies at or to the left of the slow pole:

$$
\frac{3}{2b} \geq 2 \iff b \leq \frac{3}{4}.
$$

**Step 3: conclusion.** The set of $b \in [0,1]$ with no overshoot is $[0, 3/4]$. Its largest element is the value at which the zero exactly cancels the slow pole at $-2$.

Two values are easy to confuse with this one:
- Cancelling the fast pole at $-3$ gives $b = 1/2$. This is not the largest such $b$.
- The standard choice $b = 1$ does overshoot.

**Final answer: $b = \dfrac{3}{4}$.**

**Topic:**
Setpoint weight preventing PI zero overshoot

### R5-054

**Question:**
A unity-negative-feedback loop has plant

$$
P(s)=\frac{6}{(s+1)(s+2)(s+3)}
$$

and controller $C(s)$. The reference is a unit step $r(t)=1$ for $t \geq 0$. A constant load disturbance $d(t)=0.5$ for $t \geq 0$ enters additively at the plant input. The plant output is therefore $Y(s)=P(s)\,[D(s)+U(s)]$, with controller output $U(s)=C(s)E(s)$ and tracking error $E(s)=R(s)-Y(s)$. "Zero steady-state error" means $\lim_{t\to\infty} e(t)=0$ with the closed loop asymptotically stable (all closed-loop poles in the open left half-plane).

(a) Consider a proportional controller $C(s)=K_p$ with real $K_p$. Decide whether any real $K_p$ gives zero steady-state error. Justify your decision by giving the exact steady-state error as a function of $K_p$ over the whole range of $K_p$ for which the loop is asymptotically stable, and state that range.

(b) The minimal fix is to add integral action, giving the PI controller $C(s)=1+\dfrac{K_i}{s}$, with the proportional gain fixed at $1$. Find the set of all real $K_i$ for which the closed loop is asymptotically stable and the steady-state error is zero. Give the answer as an exact interval (or union of intervals), stating clearly whether each endpoint is included.

**Correct Answer:**
**(a)** With $C=K_p$, the closed-loop characteristic polynomial is

$$
(s+1)(s+2)(s+3)+6K_p = s^3+6s^2+11s+(6+6K_p).
$$

Apply the Routh criterion to this cubic. It needs $6+6K_p>0$ and $6\cdot 11 > 6+6K_p$. So the loop is asymptotically stable exactly when $-1<K_p<10$.

For the steady state, use $P(0)=1$ and the final value theorem, which is valid because the loop is stable. In steady state $y_\infty = P(0)\,(d_0+K_p e_\infty)$ and $e_\infty = 1-y_\infty$. Solving these gives

$$
e_\infty = \frac{1-P(0)\,d_0}{1+K_pP(0)} = \frac{0.5}{1+K_p}.
$$

This is strictly positive for every $K_p\in(-1,10)$. Its smallest value is approached as $K_p \to 10$, where it tends to $1/22$, but it never reaches zero.

**Decision: no.** No real $K_p$ gives zero steady-state error. The plant is type 0 and the P controller adds no integrator.

**(b)** With $C(s)=1+K_i/s$ the characteristic polynomial is

$$
s(s+1)(s+2)(s+3)+6(s+K_i) = s^4+6s^3+11s^2+12s+6K_i.
$$

Routh array:

- $s^4$: $1,\ 11,\ 6K_i$
- $s^3$: $6,\ 12$
- $s^2$: $(66-12)/6 = 9,\ 6K_i$
- $s^1$: $(9\cdot 12-6\cdot 6K_i)/9 = 12-4K_i$
- $s^0$: $6K_i$

Stability requires $12-4K_i>0$ and $6K_i>0$, so $0<K_i<3$. The endpoints behave as follows:

- At $K_i=3$ there is a pair of imaginary-axis poles at $s=\pm j\sqrt{2}$, so the loop is not asymptotically stable.
- At $K_i=0$ there is a pole at $s=0$, and the integrator vanishes anyway.

For any $K_i\neq 0$, the controller has a pole at the origin. Then $S(0)=0$ and $P(0)/(1+P(0)C(0))=0$, so both the reference step and the input-disturbance step give $e_\infty=0$ whenever the loop is stable. Every member of the stability interval therefore works, and no other value does.

**Final result:** (a) No; $e_\infty = 0.5/(1+K_p) \neq 0$ on the stable range $-1<K_p<10$. (b) $K_i \in (0,\,3)$, i.e. $0<K_i<3$, with both endpoints excluded.

**Topic:**
P vs PI: zero error under disturbance

### R5-055

**Question:**
Consider the single-input, single-output system

$$
\dot x = A x + B u,\qquad y = C x,\qquad A=\begin{pmatrix}0 & 1\\ 2 & -1\end{pmatrix},\quad B=\begin{pmatrix}0\\ 1\end{pmatrix},\quad C=\begin{pmatrix}3 & 1\end{pmatrix}.
$$

It is controlled by static output feedback $u = -k\,y$, where $k$ is a real scalar gain of either sign. The closed-loop poles are the eigenvalues of $A - kBC$.

For a closed-loop pole $s$ with $\mathrm{Re}(s) < 0$, define its damping ratio as $\zeta(s) = -\mathrm{Re}(s)/|s|$. A negative real pole therefore has $\zeta = 1$.

Find the set of all real $k$ for which every closed-loop pole satisfies both
1. $\mathrm{Re}(s) \leq -2$, and
2. $\zeta(s) \geq 0.9$.

Give the set exactly, as an interval whose endpoints are exact expressions with radicals simplified. Also give each finite endpoint as a decimal to 4 significant figures.

**Correct Answer:**
**Closed-loop characteristic polynomial**

The open-loop characteristic polynomial is $\det(sI-A) = s^2 + s - 2$, with poles at $1$ and $-2$.

The transfer function is $C(sI-A)^{-1}B = \dfrac{s+3}{s^2+s-2}$.

With $u=-ky$, the closed-loop characteristic polynomial is
$$
p_k(s) = s^2 + s - 2 + k(s+3) = s^2 + (1+k)s + (3k-2).
$$

**Discriminant**

$\Delta = (1+k)^2 - 4(3k-2) = k^2 - 10k + 9 = (k-1)(k-9)$.

The poles are real for $k \leq 1$ or $k \geq 9$. They are a complex pair for $1<k<9$.

**Condition 1: $\mathrm{Re}(s) \leq -2$**

Substitute $s = z - 2$:
$$
(z-2)^2 + (1+k)(z-2) + 3k - 2 = z^2 + (k-3)z + k.
$$

The condition requires every root $z$ to have $\mathrm{Re}(z) \leq 0$. For a monic quadratic, that holds if and only if both coefficients are nonnegative, so $k \geq 3$ and $k \geq 0$.

At $k=3$ the roots are $z=\pm j\sqrt3$, which have real part exactly $0$ and are therefore allowed. Condition 1 is thus equivalent to $k \geq 3$.

**Condition 2 on the real-pole branch ($k \geq 9$)**

The roots have sum $-(1+k) < 0$ and product $3k-2 > 0$. Both poles are therefore negative real, so $\zeta = 1 \geq 0.9$. Every $k \geq 9$ satisfies condition 2.

**Condition 2 on the complex branch ($3 \leq k < 9$)**

For the complex pair, $\mathrm{Re}(s) = -(1+k)/2$ and $|s|^2 = 3k-2$, which is the product of the roots. Hence
$$
\zeta^2 = \frac{(1+k)^2}{4(3k-2)} \geq 0.81 \iff (1+k)^2 \geq 3.24(3k-2).
$$

This expands to $k^2 - 7.72k + 7.48 \geq 0$, or equivalently $25k^2 - 193k + 187 \geq 0$.

The roots of this quadratic are
$$
k = \frac{193 \pm \sqrt{193^2 - 100\cdot 187}}{50} = \frac{193 \pm \sqrt{18549}}{50} = \frac{193 \pm 9\sqrt{229}}{50},
$$
that is, $k \approx 1.1361$ and $k \approx 6.5839$.

On $[3,9)$, condition 2 therefore holds exactly when $k \geq \frac{193+9\sqrt{229}}{50}$.

**Combining the conditions**

For $k < 3$, condition 1 fails. For $3 \leq k < \frac{193+9\sqrt{229}}{50}$, condition 2 fails. For $\frac{193+9\sqrt{229}}{50} \leq k < 9$, both conditions hold. At $k=9$ there is a double pole at $-5$, which is fine. For $k>9$, both poles are real and satisfy $\mathrm{Re} \leq -2$.

Final result:
$$
k \in \left[\frac{193 + 9\sqrt{229}}{50},\ \infty\right), \qquad \frac{193 + 9\sqrt{229}}{50} \approx 6.584.
$$

**Topic:**
Static output feedback pole region constraints

### R5-056

**Question:**
A car of mass $m = 1200$ kg drives in a straight line up a road with a constant grade. Let $x$ be the position along the road, positive in the direction of travel, and let $v = \dot x$ be the car's speed, with $v > 0$ meaning forward motion. All forces below are components along the positive $x$ direction.

**Forces on the car**

- **Engine (traction) force $F$.** Positive $F$ pushes the car forward. The engine responds to the commanded force $u$ through a first-order lag: $\tau \dot F = -F + u$, with $\tau = 0.5$ s.
- **Aerodynamic drag.** There is a steady headwind of speed $w = 5$ m/s, meaning the air moves in the negative $x$ direction relative to the ground. The car's airspeed is therefore $v + w$. The drag force component is $-c\,(v+w)\,|v+w|$, with $c = \tfrac12 \rho C_d A$, $\rho = 1.2$ kg/m$^3$ and $C_d A = 0.75$ m$^2$.
- **Rolling resistance.** The force is $-F_r$, with $F_r = 150$ N, constant for $v > 0$.
- **Gravity.** The road climbs in the direction of travel at angle $\theta$, with $\sin\theta = 0.02$ and $g = 9.81$ m/s$^2$. The gravity component along the road is $-m g \sin\theta$.

**Controller**

A PI cruise controller sets the commanded force $u = k_p e + k_i z$, where $e = r - v$ and $\dot z = e$. Here $r$ is the speed set-point (negative unity feedback on speed). The gains are $k_p = 573$ N·s/m and $k_i = 60$ N/m.

**Task**

Take the constant set-point $r = 25$ m/s. The closed-loop system has a unique equilibrium with $v = 25$ m/s. Linearize the closed-loop dynamics about this equilibrium using the state $(\delta v, \delta F, \delta z)$.

Give the closed-loop characteristic polynomial $\det(sI - A_{cl})$ of the linearized system as a monic polynomial in $s$, with exact (rational or terminating-decimal) coefficients.

**Correct Answer:**
**Model.** Newton's law along $x$ gives
$m\dot v = F - c(v+w)|v+w| - F_r - m g\sin\theta$,
with $\tau\dot F = -F + u$ and $\dot z = r - v$.

**Parameters.** $c = \tfrac12(1.2)(0.75) = 0.45$ N·s$^2$/m$^2$. At $v_0 = 25$ the airspeed is $v_0 + w = 30 > 0$, so the drag is $-c(v+w)^2$ near the equilibrium.

**Equilibrium.**
$F_0 = 0.45\cdot 900 + 150 + 1200\cdot 9.81\cdot 0.02 = 790.44$ N.
Since $u_0 = F_0$ and $e_0 = 0$, we get $z_0 = F_0/k_i$. These values do not affect the linearization: the constant forces drop out.

**Linearization.**
The drag slope is $\partial/\partial v\,[c(v+w)^2] = 2c(v_0+w) = 2(0.45)(30) = 27$ N·s/m. Call it $b = 27$. Then:

- $m\,\delta\dot v = \delta F - b\,\delta v$
- $\tau\,\delta\dot F = -\delta F + u_\delta$, where $u_\delta = -k_p\delta v + k_i\delta z$ (with $\delta r = 0$)
- $\delta\dot z = -\delta v$

**Characteristic polynomial.**
Equivalently, the loop is $C(s)P(s)$ with $P(s) = \dfrac{1}{(\tau s+1)(ms+b)}$ and $C(s) = k_p + k_i/s$. This gives
$s(\tau s+1)(ms+b) + k_p s + k_i = \tau m s^3 + (m+\tau b)s^2 + (b+k_p)s + k_i$.

Substituting the numbers:
$600 s^3 + 1213.5 s^2 + 600 s + 60$.

Dividing by $600$ gives the monic form.

Final result:
$$
\det(sI - A_{cl}) = s^3 + 2.0225\,s^2 + s + 0.1 = s^3 + \tfrac{809}{400}s^2 + s + \tfrac{1}{10}.
$$

**Topic:**
Linearized cruise control with PI controller

### R5-057

**Question:**
A process is described by the ODE $\tau \dot y(t) + y(t) = K u(t)$, where $y$ is the measured output, $u$ is the control input, $\tau = 2$ s and $K = 3$.

It is controlled by a PI controller in a unity negative-feedback loop:
$$
e(t) = r(t) - y(t), \qquad u(t) = k_p e(t) + k_i \int_0^t e(\sigma)\,d\sigma,
$$
with fixed proportional gain $k_p = 1.5$ and integral gain $k_i > 0$.

**Definitions.**

- Write the closed-loop characteristic polynomial (from $r$ to $y$) in monic form $s^2 + 2\zeta\omega_n s + \omega_n^2$, with $\omega_n > 0$.
- This defines the damping ratio $\zeta$ for every $k_i > 0$. It covers both the complex-pole and real-pole cases, so $\zeta$ may exceed 1.

**Question.** Among all $k_i > 0$, find the maximum integral gain $k_i$ for which the closed loop satisfies $\zeta \geq 0.5$. The boundary value $\zeta = 0.5$ counts as satisfying the requirement.

Give your answer as an exact rational number.

**Correct Answer:**
**Transfer functions.** The plant is $P(s) = \dfrac{K}{\tau s + 1} = \dfrac{3}{2s+1}$. The controller is $C(s) = k_p + \dfrac{k_i}{s} = \dfrac{k_p s + k_i}{s}$.

**Characteristic polynomial.** With unity negative feedback, the closed-loop characteristic polynomial is the numerator of $1 + PC$:
$$
s(2s+1) + 3(1.5\,s + k_i) = 2s^2 + 5.5\,s + 3k_i .
$$

Dividing by 2 gives the monic form:
$$
s^2 + 2.75\,s + 1.5\,k_i .
$$

**Damping ratio.** Match coefficients with $s^2 + 2\zeta\omega_n s + \omega_n^2$:

- $\omega_n^2 = 1.5\,k_i$, so $\omega_n = \sqrt{1.5\,k_i} > 0$ for $k_i > 0$.
- $2\zeta\omega_n = 2.75$, so
$$
\zeta = \frac{2.75}{2\sqrt{1.5\,k_i}} .
$$

**Monotonicity.** $\zeta$ is strictly decreasing in $k_i$ on $k_i > 0$, and $\zeta \to \infty$ as $k_i \to 0^+$. So the set satisfying $\zeta \geq 0.5$ is an interval $(0, k_i^{\max}]$.

**Boundary.** Solve $\zeta \geq 0.5$:
$$
\frac{2.75}{2\sqrt{1.5k_i}} \geq \frac12 \;\Longleftrightarrow\; \sqrt{1.5k_i} \leq 2.75 \;\Longleftrightarrow\; 1.5k_i \leq 7.5625 \;\Longleftrightarrow\; k_i \leq \frac{121}{24}.
$$

**Endpoint check.** At $k_i = 121/24$ the polynomial is $s^2 + 2.75s + 7.5625$. Its roots are $-1.375 \pm j\,1.375\sqrt{3}$, which gives exactly $\zeta = 0.5$. Because the boundary is included, the maximum is attained.

**Final answer:** $k_i^{\max} = \dfrac{121}{24}$ (approximately 5.042).

**Topic:**
PI integral gain limit for damping

### R5-058

**Question:**
A plant has the transfer function

$$
P(s)=\frac{2}{(s+1)(s+2)(s+3)}=\frac{2}{s^3+6s^2+11s+6},
$$

with input $u$ and output $y$. It is controlled by an ideal two-degree-of-freedom PID controller with no derivative filter:

$$
u(t)=k_p\big(b\,r(t)-y(t)\big)+k_i\int_0^t\big(r(\tau)-y(\tau)\big)\,d\tau+k_d\big(c\,\dot r(t)-\dot y(t)\big),
$$

where $r$ is the reference. The controller has five real parameters: $k_p, k_i, k_d$ and the setpoint weights $b, c$. The loop is negative feedback as written, and there are no other signals. The closed-loop system has order 4: three plant states plus the integrator state.

The design has two requirements:

- **(R1)** All four closed-loop poles lie at one common real location $s=-\alpha$ with $\alpha>0$. The closed-loop characteristic polynomial must equal $(s+\alpha)^4$.
- **(R2)** The steady-state error $e=r-y$ is zero for the unit ramp reference $r(t)=t$ for $t\geq 0$.

Answer the following.

(a) Find all values of $\alpha>0$ for which (R1) can be met. Give exact values.

(b) For each such $\alpha$, find $k_p$, $k_i$, $k_d$ as exact rational numbers.

(c) With (R1) met, find all values of $b$ for which (R2) also holds. Give exact values.

(d) Call a controller parameter *free* if it can be varied arbitrarily without violating (R1) or (R2). Find the number $N$ of free parameters once (R1) and (R2) are both imposed. Then give the resulting family of closed-loop transfer functions $G_{yr}(s)=Y(s)/R(s)$, written in terms of the free parameter(s), with exact coefficients.

**Correct Answer:**
**Closed-loop polynomial.** Write $P=B/A$ with $B=2$ and $A=s^3+6s^2+11s+6$.

The feedback part of the controller is $k_p+k_i/s+k_d s$. The characteristic polynomial is therefore

$$
sA(s)+B(k_d s^2+k_p s+k_i)=s^4+6s^3+(11+2k_d)s^2+(6+2k_p)s+2k_i .
$$

The weights $b$ and $c$ act only on $r$, so they do not appear here. The $s^3$ coefficient is fixed at 6 by the plant, so no PID gain can change it.

**(a)** Expand the target polynomial:

$$
(s+\alpha)^4=s^4+4\alpha s^3+6\alpha^2s^2+4\alpha^3s+\alpha^4 .
$$

Matching the $s^3$ coefficient gives $4\alpha=6$, so $\alpha=3/2$ is the only possibility.

**(b)** With $\alpha=3/2$ the target is $s^4+6s^3+\tfrac{27}{2}s^2+\tfrac{27}{2}s+\tfrac{81}{16}$. Matching the remaining coefficients:

- $11+2k_d=\tfrac{27}{2}$, so $k_d=\tfrac54$.
- $6+2k_p=\tfrac{27}{2}$, so $k_p=\tfrac{15}{4}$.
- $2k_i=\tfrac{81}{16}$, so $k_i=\tfrac{81}{32}$.

The solution is unique.

**Reference transfer function.** The feedforward part of the controller is $k_p b+k_i/s+k_d c\,s$. This gives

$$G_{yr}(s)=\frac{2(ck_d s^2+bk_p s+k_i)}{(s+3/2)^4}
=\frac{\tfrac52 c\,s^2+\tfrac{15}{2}b\,s+\tfrac{81}{16}}{(s+3/2)^4}.$$

**(c)** For a unit ramp, the steady-state error is $\lim_{s\to0}\frac{1-G_{yr}(s)}{s}$. Write $G_{yr}=N/D$.

- $N(0)=D(0)=\tfrac{81}{16}$, so $G_{yr}(0)=1$ for every $b$ and $c$. The limit is therefore finite and equals $-G_{yr}'(0)$.
- $G_{yr}'(0)=\dfrac{N'(0)-D'(0)}{D(0)}=\dfrac{\tfrac{15}{2}b-\tfrac{27}{2}}{81/16}$.

Setting this to zero gives $b=\tfrac{27}{15}=\tfrac95$. That is the only value.

**(d)** Bookkeeping of the five parameters $(k_p,k_i,k_d,b,c)$:

- (R1) imposes four coefficient equations. The $s^3$ equation contains no controller parameter, so it fixes $\alpha$ rather than a gain. The other three equations fix $k_p$, $k_i$ and $k_d$ uniquely. That uses 3 parameters.
- The steady-state step error is zero automatically because of integral action. It costs no parameter.
- (R2) is one equation that is linear in $b$, which fixes $b=9/5$. That uses 1 parameter.
- The weight $c$ affects neither the poles nor $G_{yr}(0)$ nor $G_{yr}'(0)$, because it only multiplies $s^2$ in the numerator.

So $N=5-3-1=1$, and the free parameter is $c$. The family of closed-loop transfer functions is

$$
G_{yr}(s)=\frac{\tfrac52 c\,s^2+\tfrac{27}{2}s+\tfrac{81}{16}}{(s+\tfrac32)^4},\qquad c\in\mathbb{R}.
$$

Final result:

- (a) $\alpha=3/2$ only.
- (b) $k_p=15/4$, $k_i=81/32$, $k_d=5/4$.
- (c) $b=9/5$ only.
- (d) $N=1$ (the free parameter is $c$), with $G_{yr}(s)=\dfrac{\frac52 c\,s^2+\frac{27}{2}s+\frac{81}{16}}{(s+3/2)^4}$ for $c\in\mathbb{R}$.

**Topic:**
PID pole placement: leftover free parameters

### R5-059

**Question:**
Consider the single-input linear system $\dot x = Ax + Bu$ with state $x \in \mathbb{R}^3$, where

$$
A = \begin{bmatrix} 0 & 1 & 0 \\ 1 & -1 & 1 \\ 3 & 1 & -3 \end{bmatrix}, \qquad B = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}.
$$

State feedback $u = -Kx$ is applied, with a real row vector $K = [k_1 \;\; k_2 \;\; k_3]$. The closed-loop characteristic polynomial is $\det(sI - (A - BK)) = s^3 + a_2 s^2 + a_1 s + a_0$.

(a) The system is not controllable. Find the set of all real triples $(a_2, a_1, a_0)$ that can be obtained as closed-loop characteristic-polynomial coefficients for some real $K$. Give the answer as one exact equation that $(a_2, a_1, a_0)$ must satisfy, and state whether every real triple satisfying it can be achieved.

(b) Find all real gain vectors $K$ for which the closed-loop eigenvalues are exactly $-3$, $-2 + j$ and $-2 - j$. Give the complete set as an exact parametrized expression. A single gain vector is not a complete answer.

**Correct Answer:**
**Closed-loop characteristic polynomial.**

$$
A - BK = \begin{bmatrix} 0 & 1 & 0 \\ 1-k_1 & -1-k_2 & 1-k_3 \\ 3 & 1 & -3 \end{bmatrix},
$$

so

$$
\det(sI - A + BK) = \det \begin{bmatrix} s & -1 & 0 \\ k_1 - 1 & s+1+k_2 & k_3 - 1 \\ -3 & -1 & s+3 \end{bmatrix}.
$$

Expanding along the first row:

$$
= s\big[(s+1+k_2)(s+3) + (k_3 - 1)\big] + (k_1 - 1)(s+3) + 3(k_3 - 1).
$$

Collecting powers of $s$:

$$
s^3 + (4 + k_2)\, s^2 + (k_1 + 3k_2 + k_3 + 1)\, s + 3(k_1 + k_3) - 6.
$$

The gains $k_1$ and $k_3$ enter only through the sum $k_1 + k_3$.

**Uncontrollable mode.** Take $q^T = [1 \;\; 0 \;\; -1]$. Then $q^T B = 0$ and $q^T A = [-3 \;\; 0 \;\; 3] = -3\, q^T$. By the PBH test, the eigenvalue $-3$ is uncontrollable. Hence $s = -3$ is a root of the closed-loop polynomial for every $K$.

Check: substituting $s = -3$ gives
$$
-27 + 9(4 + k_2) - 3(k_1 + 3k_2 + k_3 + 1) + 3(k_1 + k_3) - 6 = 0.
$$

**(a) Achievable coefficient set.** The condition $p(-3) = 0$ reads $-27 + 9a_2 - 3a_1 + a_0 = 0$. Equivalently:

$$
a_0 = 3a_1 - 9a_2 + 27.
$$

Conversely, take any $(a_2, a_1)$. Choosing $k_2 = a_2 - 4$ and $k_1 + k_3 = a_1 - 3a_2 + 11$ produces those two coefficients. The constant term is then $3(a_1 - 3a_2 + 11) - 6 = 3a_1 - 9a_2 + 27$, which matches the equation.

So the achievable set is exactly the plane $\{(a_2, a_1, a_0) \in \mathbb{R}^3 : a_0 = 3a_1 - 9a_2 + 27\}$, and every real triple on that plane can be achieved. In terms of poles, a pole set is achievable exactly when it is closed under complex conjugation and contains $-3$. The other two poles are then arbitrary.

**(b) Gain family.** The desired polynomial is
$$
(s+3)(s^2 + 4s + 5) = s^3 + 7s^2 + 17s + 15,
$$
which lies on the plane: $3 \cdot 17 - 9 \cdot 7 + 27 = 15$. Matching coefficients:

- $4 + k_2 = 7 \Rightarrow k_2 = 3$
- $k_1 + 9 + k_3 + 1 = 17 \Rightarrow k_1 + k_3 = 7$
- $3 \cdot 7 - 6 = 15$, which is automatically satisfied.

This leaves one free parameter. The free direction is $q^T = [1, 0, -1]$, consistent with $\det(sI - A_{cl} + tBq^T) = \det(sI - A_{cl})$ because $q^T B = 0$.

**Final result.**

(a) The achievable set is $\{(a_2, a_1, a_0) : a_0 = 3a_1 - 9a_2 + 27\}$, equivalently $p(-3) = 0$. Every real triple satisfying this equation is achievable.

(b) The complete set of gains is $K = [\,t \;\; 3 \;\; 7 - t\,]$ for all $t \in \mathbb{R}$, i.e. $K = [0, 3, 7] + t\,[1, 0, -1]$.

**Topic:**
Pole placement with an uncontrollable mode

### R5-060

**Question:**
A unity-feedback loop has the plant

$$
P(s)=\frac{1}{(s+1)(s+2)}
$$

The plant output is $y$, and the input to the plant is $u+d$. Here $u$ is the controller output and $d$ is a load disturbance that is added directly to the control signal at the plant input. The output $y$ is measured perfectly, with no sensor dynamics and no noise. All initial conditions are zero.

The controller is a two-degree-of-freedom PID controller. It uses set-point weighting on the proportional term and puts the derivative on the measurement only:

$$
u(t)=k_p\big(b\,r(t)-y(t)\big)+k_i\int_0^t\big(r(\tau)-y(\tau)\big)\,d\tau-k_d\,\frac{dy(t)}{dt}
$$

The parameters are $k_p=3$, $k_i=4$, $k_d=1$ and $b=0.5$. The derivative is ideal and has no filter.

Define the **regulator (load-disturbance) transfer function** $G_{yd}(s)$ as the transfer function from $d$ to $y$ when $r\equiv 0$, that is, $Y(s)=G_{yd}(s)\,D(s)$. This is **not** the transfer function from $r$ to $y$. It is also **not** the sensitivity function $1/(1+PC)$, which describes a disturbance added at the plant output.

Give $G_{yd}(s)$ as an exact ratio of polynomials in $s$ with integer coefficients, in lowest terms, with a monic denominator.

**Correct Answer:**
**Step 1: Feedback part of the controller.** With $r\equiv 0$, the set-point weight $b$ and the reference path play no role. The control law becomes

$$
U(s)=-C(s)Y(s),\qquad C(s)=k_p+\frac{k_i}{s}+k_d s=3+\frac{4}{s}+s=\frac{s^2+3s+4}{s}
$$

**Step 2: Close the loop for an input disturbance.** Since $Y=P(U+D)=P(-CY+D)$,

$$
G_{yd}=\frac{P}{1+PC}
$$

**Step 3: Substitute.**

$$
G_{yd}(s)=\frac{\frac{1}{(s+1)(s+2)}}{1+\frac{s^2+3s+4}{s(s+1)(s+2)}}=\frac{s}{s(s+1)(s+2)+s^2+3s+4}
$$

The denominator expands as

$$
s(s+1)(s+2)+s^2+3s+4=s^3+3s^2+2s+s^2+3s+4=s^3+4s^2+5s+4
$$

**Step 4: Check lowest terms and stability.** The only zero of the numerator is $s=0$. The denominator at $s=0$ equals $4\neq 0$, so there is no cancellation. The Routh–Hurwitz condition holds ($4\cdot 5=20>4$, all coefficients positive), so the closed loop is stable. The zero at $s=0$ follows from the integral action: a constant load disturbance is rejected in steady state.

**Contrast with the nearby quantities.**
- The servo response is $G_{yr}=\dfrac{1.5s+4}{s^3+4s^2+5s+4}$. It has the same denominator but a different numerator, set by $b$ and the derivative-on-measurement choice.
- The sensitivity $1/(1+PC)$ is $\dfrac{s(s+1)(s+2)}{s^3+4s^2+5s+4}$.

Neither of these is the quantity asked for.

Final result:

$$
G_{yd}(s)=\frac{s}{s^3+4s^2+5s+4}
$$

**Topic:**
Load-disturbance response of 2DOF PID loop

### R5-061

**Question:**
A plant with negative static gain (for example, a cooling process) has transfer function

$$
P(s)=\frac{Y(s)}{U(s)}=\frac{-2}{(s+1)(s+3)}.
$$

It is controlled by a PID controller that uses the **direct-acting sign convention**. The error is defined as **measurement minus reference**:

$$
e(t)=y(t)-r(t),
$$

and all three gains are positive: $k_p=1.5$, $k_i=2$, $k_d=0.25$. Under this convention the loop has negative feedback overall, because the plant gain is negative. There is no derivative filter. Two structures are considered.

- **Structure E (derivative on error):**
 $u(t)=k_p\,e(t)+k_i\int_0^t e(\tau)\,d\tau+k_d\,\dfrac{de(t)}{dt}$
- **Structure M (derivative on measurement):**
 $u(t)=k_p\,e(t)+k_i\int_0^t e(\tau)\,d\tau+k_d\,\dfrac{dy(t)}{dt}$

All initial conditions are zero.

(a) Find, as exact expressions, the closed-loop transfer functions from reference to output, $G^{(E)}_{yr}(s)$ and $G^{(M)}_{yr}(s)$. Write each as a ratio of polynomials in lowest terms, with a **monic** denominator and exact rational coefficients.

(b) Give the set of **all** finite zeros of $G^{(E)}_{yr}(s)$ and the set of **all** finite zeros of $G^{(M)}_{yr}(s)$, as exact numbers.

**Correct Answer:**
Write $P=N/D$ with $N=-2$ and $D=s^2+4s+3$. In the Laplace domain the error is $E=Y-R$.

**Structure E.** Let $C(s)=k_p+\dfrac{k_i}{s}+k_d s=\dfrac{k_d s^2+k_p s+k_i}{s}$. Then

$$
U=C\,(Y-R),\qquad Y=PU.
$$

Substituting gives $Y(1-PC)=-PC\,R$, so

$$
G^{(E)}_{yr}=\frac{-PC}{1-PC}=\frac{-N(k_d s^2+k_p s+k_i)}{sD-N(k_d s^2+k_p s+k_i)}=\frac{2(k_d s^2+k_p s+k_i)}{sD+2(k_d s^2+k_p s+k_i)}.
$$

**Structure M.** The control law is

$$
U=\Big(k_p+\frac{k_i}{s}\Big)(Y-R)+k_d sY.
$$

Substitute $DY=NU$ and multiply by $s$:

$$
sDY=N\big[(k_p s+k_i)(Y-R)+k_d s^2 Y\big].
$$

Collecting terms:

$$
G^{(M)}_{yr}=\frac{-N(k_p s+k_i)}{sD-N(k_d s^2+k_p s+k_i)}=\frac{2(k_p s+k_i)}{sD+2(k_d s^2+k_p s+k_i)}.
$$

Both structures have the same denominator (the same closed-loop poles). Only the numerator differs: the derivative term acting on $r$ is absent in Structure M.

**Numbers.** The common denominator is

$$
s^3+4s^2+3s+0.5s^2+3s+4=s^3+4.5s^2+6s+4.
$$

- Routh check: $4.5\cdot 6=27>4$, so the loop is stable.
- DC gain: $4/4=1$.
- The sign convention matters. Using $e=r-y$ by mistake would give the denominator $s^3+3.5s^2-4$, which is unstable.

Neither numerator shares a root with the denominator. The denominator evaluates to $2$ at $s=-2$, to $-12$ at $s=-4$, and to $44/27$ at $s=-4/3$. So both transfer functions are already in lowest terms.

**Final result.**

(a)
$$
G^{(E)}_{yr}(s)=\frac{\tfrac12 s^2+3s+4}{s^3+\tfrac92 s^2+6s+4},\qquad G^{(M)}_{yr}(s)=\frac{3s+4}{s^3+\tfrac92 s^2+6s+4}.
$$

(b) The zeros of $G^{(E)}_{yr}$ are the roots of $\tfrac12(s+2)(s+4)$, so they are $\{-2,\,-4\}$. The only zero of $G^{(M)}_{yr}$ is $\{-4/3\}$.

**Topic:**
PID derivative placement and closed-loop zeros

### R5-062

**Question:**
A continuous-time plant with input $u(t)$ and output $y(t)$ is

$$
G(s) = \frac{2\,e^{-1.2 s}}{s+1}.
$$

The time constant and the delay are in seconds. The plant is driven by a zero-order hold (ZOH) with sample period $h = 0.5$ s, so $u(t) = u_k$ for $kh \leq t < (k+1)h$. The output is sampled synchronously, $y_k = y(kh)$. The delay $1.2$ s is not an integer multiple of $h$.

Let $H(z)$ be the exact pulse transfer function from the sequence $\{u_k\}$ to the sequence $\{y_k\}$, where $z$ is the forward-shift operator ($z\,y_k = y_{k+1}$). Write $H(z)$ as a ratio of polynomials in $z$ with all common factors cancelled.

Find all finite zeros of $H(z)$, meaning all finite complex $z$ where the numerator polynomial is zero. This does not mean the poles of $H(z)$, the zeros at infinity, or the factor $z^{-d}$ that accounts for the delay. Also state how many such finite zeros there are.

Give each zero as an exact closed-form expression and also as a decimal to 4 significant figures.

**Correct Answer:**
**Split the delay.** Write $\tau = 1.2 = d\,h + \tau'$ with $d = 2$ and $\tau' = 0.2$, so $0 < \tau' < h$. Then $h - \tau' = 0.3$.

**Integrate over one sample interval.** Take $a = 1$ and $K = 2$. Over $[kh, kh+h)$, the delayed input $u(t-\tau)$ equals $u_{k-d-1}$ on $[kh, kh+\tau')$ and $u_{k-d}$ on $[kh+\tau', kh+h)$. Integrating $\dot x = -a x + K\,u(t-\tau)$ over the interval gives

$$
x_{k+1} = \Phi x_k + b_1 u_{k-d} + b_2 u_{k-d-1},
$$

where

- $\Phi = e^{-ah} = e^{-0.5}$,
- $b_1 = \frac{K}{a}\left(1 - e^{-a(h-\tau')}\right) = 2\left(1 - e^{-0.3}\right)$,
- $b_2 = \frac{K}{a}\left(e^{-a(h-\tau')} - e^{-ah}\right) = 2\left(e^{-0.3} - e^{-0.5}\right)$.

**Form the pulse transfer function.** Since $y_k = x_k$,

$$
H(z) = \frac{b_1 z + b_2}{z^{d+1}(z - \Phi)} = \frac{b_1 z + b_2}{z^{3}\,(z - e^{-0.5})}.
$$

No factors cancel, because $-b_2/b_1 \neq 0$ and $-b_2/b_1 \neq \Phi$.

**Find the zeros.** The numerator $b_1 z + b_2$ is first-order, so there is exactly one finite zero:

$$
z_0 = -\frac{b_2}{b_1} = -\frac{e^{-0.3} - e^{-0.5}}{1 - e^{-0.3}}.
$$

Numerically, $e^{-0.3} = 0.7408182$ and $e^{-0.5} = 0.6065307$. This gives $z_0 = -0.1342876 / 0.2591818 = -0.518121\ldots$

This zero comes only from the fractional part of the delay. A common mistake is to use $\tau'$ where $h - \tau'$ belongs (or the reverse). That gives $-(e^{-0.2} - e^{-0.5})/(1 - e^{-0.2}) \approx -1.155$, which is wrong.

**Final result:** there is exactly one finite zero,
$$
z_0 = -\dfrac{e^{-0.3}-e^{-0.5}}{1-e^{-0.3}} \approx -0.5181.
$$

**Topic:**
ZOH pulse transfer function, fractional delay zero

### R5-063

**Question:**
A plant with transfer function $P(s) = \dfrac{1}{s}$ is controlled digitally with sample period $h > 0$ in a negative unity-feedback loop. The reference is zero, so the controller input is $e = -y$. The continuous-time design is the PI controller

$$
C(s) = K_p + \frac{K_i}{s}, \qquad K_p = 5,\; K_i = 5.
$$

The plant is preceded by a zero-order hold and its output is sampled synchronously. Its exact sampled model is therefore the zero-order-hold (step-invariant) discretization $P_d(z)$ of $P(s)$.

The controller is implemented in two alternative ways:

1. **ZOH controller:** $C_{\mathrm{ZOH}}(z)$ is the step-invariant discretization of $C(s)$, $C_{\mathrm{ZOH}}(z) = \dfrac{z-1}{z}\,\mathcal{Z}\!\left\{ \left.\mathcal{L}^{-1}\!\left[\tfrac{C(s)}{s}\right]\right|_{t=kh} \right\}$.
2. **Tustin controller:** $C_{\mathrm{T}}(z) = C(s)\big|_{s = \frac{2}{h}\frac{z-1}{z+1}}$.

For each implementation, the closed-loop characteristic polynomial is the numerator of $1 + C_d(z)P_d(z)$ after the common denominator is cleared; there are no pole–zero cancellations. The sampled closed loop is called asymptotically stable if all roots of this polynomial lie strictly inside the unit circle $|z| < 1$. Roots on $|z| = 1$ do not count as stable.

Determine the set of all sample periods $h > 0$ for which both the ZOH-controller loop and the Tustin-controller loop are asymptotically stable. Give the answer as an exact interval, stating clearly whether each endpoint is included.

**Correct Answer:**
**Plant.** The step response of $1/s$ is $t$. Hence
$$
P_d(z) = \frac{z-1}{z}\cdot\frac{hz}{(z-1)^2} = \frac{h}{z-1}.
$$

**ZOH controller.** The step response of $C(s)$ is $K_p + K_i t$. Hence
$$
C_{\mathrm{ZOH}}(z) = K_p + \frac{K_i h}{z-1} = \frac{5(z-1) + 5h}{z-1}.
$$

The characteristic polynomial is
$$
(z-1)^2 + h\,[5(z-1) + 5h] = z^2 + (5h-2)z + (1 - 5h + 5h^2).
$$

For $z^2 + a_1 z + a_0$, stability holds if and only if $|a_0| < 1$, $1 + a_1 + a_0 > 0$ and $1 - a_1 + a_0 > 0$.

- $1 + a_1 + a_0 = 5h^2 > 0$. This always holds.
- $a_0 < 1$: $5h^2 - 5h < 0$, so $h < 1$.
- $a_0 > -1$: $5h^2 - 5h + 2 > 0$. The discriminant is $25 - 40 < 0$, so this always holds.
- $1 - a_1 + a_0 = 5h^2 - 10h + 4 > 0$. This requires $h < 1 - \tfrac{1}{\sqrt5}$ or $h > 1 + \tfrac{1}{\sqrt5}$.

So the ZOH loop is stable if and only if $0 < h < 1 - 1/\sqrt5 \approx 0.5528$.

**Tustin controller.**
$$
C_{\mathrm{T}}(z) = 5 + \frac{5h}{2}\cdot\frac{z+1}{z-1}.
$$

The characteristic polynomial is
$$
(z-1)^2 + h\Big[5(z-1) + \tfrac{5h}{2}(z+1)\Big] = z^2 + \big(-2 + 5h + 2.5h^2\big)z + \big(1 - 5h + 2.5h^2\big).
$$

- $1 + a_1 + a_0 = 5h^2 > 0$. This always holds.
- $1 - a_1 + a_0 = 4 - 10h > 0$, so $h < 2/5$.
- $a_0 < 1$: $2.5h^2 < 5h$, so $h < 2$.
- $a_0 > -1$: $2.5h^2 - 5h + 2 > 0$. This fails only for $1 - 1/\sqrt5 \leq h \leq 1 + 1/\sqrt5$.

So the Tustin loop is stable if and only if $0 < h < 2/5$.

**Endpoint.** At $h = 2/5$ the Tustin polynomial is $z^2 + 0.4z - 0.6 = (z+1)(z-0.6)$. It has a root at $z = -1$, on the unit circle, so this value is not stable and is excluded. The left end is open because $h > 0$ is required.

**Intersection.** Since $2/5 < 1 - 1/\sqrt5$, both loops are stable exactly for

$$
\boxed{\,0 < h < \tfrac{2}{5},\ \text{i.e. } h \in (0,\ 0.4),\ \text{both endpoints excluded}\,}
$$

**Topic:**
Sample-period stability: Tustin vs ZOH PI

### R5-064

**Question:**
A discrete-time unity-feedback loop runs at sampling instants $k = 0, 1, 2, \dots$. Write $q = z^{-1}$ for the backward shift.

The plant has a load disturbance $d$ added at its input:
$$
y = P(z)\,(u + d), \qquad P(z) = \frac{z^{-1} + 0.5\,z^{-2}}{1 - 0.5\,z^{-1}}.
$$
In difference-equation form:
$$
y(k) = 0.5\,y(k-1) + v(k-1) + 0.5\,v(k-2), \qquad v = u + d.
$$

The controller acts on the error $e = r - y$ through $u = C(z)\,e$, with
$$
C(z) = \frac{13 - 5z^{-1}}{12 - 7z^{-1} - 5z^{-2}}.
$$
In difference-equation form:
$$
12\,u(k) = 7\,u(k-1) + 5\,u(k-2) + 13\,e(k) - 5\,e(k-1).
$$

All signals are zero for $k < 0$. The inputs are:
- a unit reference step, $r(k) = 1$ for $k \geq 0$;
- a load-disturbance step of amplitude $0.6$ starting at $k = 5$, so $d(k) = 0.6$ for $k \geq 5$ and $d(k) = 0$ otherwise.

For a signal $x$, define its exact settling index $N_x$ as the smallest integer $N$ such that $x(k) = x(N)$ for every $k \geq N$. "Settled" here means exactly equal, with no tolerance band.

Find both $N_y$ (for the plant output) and $N_u$ (for the controller output $u$). Give the answer as the exact integer pair $(N_y, N_u)$.

**Correct Answer:**
**Step 1: Closed-loop characteristic polynomial.**

Write the plant as $P = B/A$ with $A = 1 - 0.5q$ and $B = q + 0.5q^2$.

Write the controller as $C = S_c/R_c$ with $S_c = \tfrac{13}{12} - \tfrac{5}{12}q$ and $R_c = (1-q)(1 + \tfrac{5}{12}q)$. Expanding gives $12R_c = 12 - 7q - 5q^2$, which matches the stated denominator.

Compute the two products:
- $AR_c = 1 - \tfrac{13}{12}q - \tfrac18 q^2 + \tfrac{5}{24}q^3$
- $BS_c = \tfrac{13}{12}q + \tfrac18 q^2 - \tfrac{5}{24}q^3$

Their sum is $AR_c + BS_c = 1$. So every closed-loop transfer function is a polynomial in $q$, i.e. finite impulse response (FIR), and the loop is deadbeat.

**Step 2: Closed-loop transfer functions.**

| Path | Transfer function | Expression |
|---|---|---|
| $r \to y$ | $T = BS_c$ | $\tfrac{13}{12}q + \tfrac18 q^2 - \tfrac{5}{24}q^3$ (degree 3) |
| $d \to y$ | $BR_c$ | $(1-q)\,(q + 0.5q^2)(1 + \tfrac{5}{12}q)$ |
| $r \to u$ | $AS_c$ | degree 2 |
| $d \to u$ | $-BS_c = -T$ | degree 3 |

**Step 3: Settling of each step response.**

The step response of an FIR filter $H(q)$ is its impulse response passed through $1/(1-q)$.

*Reference to output.* The partial sums of $T$ at lags 1, 2, 3 are $\tfrac{13}{12}, \tfrac{29}{24}, 1$. The response first equals its final value at lag 3 and stays there, so this contribution settles at $k = 3$.

*Disturbance to output.* The step response is
$$
\frac{BR_c}{1-q} = B\left(1 + \tfrac{5}{12}q\right) = q + \tfrac{11}{12}q^2 + \tfrac{5}{24}q^3.
$$
This deviation is nonzero at lags 1, 2, 3 and zero from lag 4 onward. With amplitude $0.6$ and onset at $k = 5$, this contribution settles at $5 + 4 = 9$. In particular, $y(8) = 1 + 0.6\cdot\tfrac{5}{24} = 1.125 \neq 1$.

*Reference to control signal.* $AS_c$ has degree 2, so this contribution settles at $k = 2$. Its final value is $A(1)S_c(1) = 0.5 \cdot \tfrac23 = \tfrac13$.

*Disturbance to control signal.* The step response is $-0.6$ times the partial sums of $T$, which are $\tfrac{13}{12}, \tfrac{29}{24}, 1$ at lags 1, 2, 3. It reaches its final value $-0.6$ at lag 3, so this contribution settles at $5 + 3 = 8$. In particular, $u(7) = \tfrac13 - 0.6\cdot\tfrac{29}{24} \neq \tfrac13 - 0.6$.

**Step 4: Combine the contributions.**

Each signal settles when its last contribution settles:
- $N_y = \max(3, 9) = 9$. The final value is $y = 1$, by integral action.
- $N_u = \max(2, 8) = 8$. The final value is $u = \tfrac13 - 0.6 = -\tfrac{4}{15}$.

**Final answer:** $(N_y, N_u) = (9, 8)$.

**Topic:**
Deadbeat loop exact settling sample count

### R5-065

**Question:**
A scalar discrete-time plant is described by the difference equation

$$
y[k+1] = a\,y[k] + b\,u[k], \qquad a = -0.2,\; b = 1,
$$

with initial condition $y[0] = 0$. The loop is closed with a static output-feedback controller. The **negative-feedback convention** is used:

$$
u[k] = r[k] - K\,y[k], \qquad K = 0.8.
$$

Note the explicit minus sign: a positive gain $K$ subtracts $K\,y[k]$ from the reference. The reference is a unit step, $r[k] = 1$ for all $k \geq 0$. The one-sided z-transform is defined as $Y(z) = \sum_{k=0}^{\infty} y[k]\,z^{-k}$.

(a) Find the closed-loop transfer function from $R(z)$ to $Y(z)$ and the z-transform $Y(z)$ of the output sequence.

(b) Decide whether the limit $\lim_{k\to\infty} y[k]$ exists. If it exists, give its exact value. If it does not exist, answer "does not exist" and justify this from the pole locations of $Y(z)$. Also explain why evaluating $\lim_{z\to 1}(z-1)Y(z)$ alone is not a valid justification.

**Correct Answer:**
**(a)** Substitute the controller into the plant:

$$
y[k+1] = a\,y[k] + b\,(r[k] - K y[k]) = (a - bK)\,y[k] + b\,r[k].
$$

With $a - bK = -0.2 - 0.8 = -1$, this gives $y[k+1] = -y[k] + r[k]$.

The closed-loop transfer function is

$$
T(z) = \frac{b}{z - (a - bK)} = \frac{1}{z+1}.
$$

Since $y[0]=0$, the zero-state response applies, and $R(z) = \dfrac{z}{z-1}$. Therefore

$$
Y(z) = \frac{z}{(z-1)(z+1)}.
$$

**(b)** The final value theorem $\lim_{k\to\infty} y[k] = \lim_{z\to1}(z-1)Y(z)$ is valid only if every pole of $(z-1)Y(z)$ lies strictly inside the unit circle. Here $(z-1)Y(z) = z/(z+1)$ has a pole at $z=-1$, which is on the unit circle. The theorem therefore does not apply.

Formally evaluating it would give $1/2$, but that number is meaningless here.

Partial fractions confirm this:

$$
\frac{Y(z)}{z} = \frac{1/2}{z-1} - \frac{1/2}{z+1} \;\Rightarrow\; y[k] = \tfrac12\left(1 - (-1)^k\right).
$$

The output sequence is $0, 1, 0, 1, \dots$, a sustained oscillation between 0 and 1. This can be checked directly from the recursion: $y[1] = 1$, $y[2] = -1 + 1 = 0$, and so on.

Note on the convention: if positive feedback $u = r + Ky$ had been used, the pole would be at $0.6$ and the limit would be $2.5$. The stated negative-feedback convention places the pole at $-1$.

**Final result:** $\lim_{k\to\infty} y[k]$ **does not exist**. The output oscillates as $y[k] = \tfrac12(1-(-1)^k)$ because of the closed-loop pole at $z=-1$.

**Topic:**
Discrete final value theorem, pole at -1

### R5-067

**Question:**
A discrete-time system has sampling period $T = 0.2$ s. Its characteristic polynomial has a complex-conjugate pole pair at

$$
z = r e^{\pm j\theta}, \qquad r = \tfrac{1}{2}, \quad \theta = \tfrac{2\pi}{3}\ \text{rad}.
$$

**Definition (use exactly this).** The *discrete damping ratio* $\zeta$ of this pole pair is the damping ratio of the continuous-time pole pair $s = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$, with $\omega_n > 0$ and $0 \leq \zeta < 1$, that maps onto the given $z$-plane poles under $z = e^{sT}$. The imaginary parts of $s$ are restricted to the principal strip $-\pi/T < \operatorname{Im}(s) < \pi/T$.

Note that $\zeta$ is **not** any of the following:
- the per-sample decay factor $r$;
- $1 - r$;
- $\cos\theta$;
- the damping ratio obtained by treating the $z$-plane polynomial as if it were an $s$-plane polynomial.

Give:
- (a) $\zeta$ as an exact closed-form expression in terms of $\ln 2$ and $\pi$;
- (b) $\zeta$ as a decimal to 4 significant figures;
- (c) the corresponding $\omega_n$ in rad/s, as an exact expression.

**Correct Answer:**
**Mapping to the $s$-plane.** Invert $z = e^{sT}$ on the principal branch:

$$
s = \frac{1}{T}\ln z = \frac{1}{T}\left(\ln r \pm j\theta\right),
$$

with $\theta = 2\pi/3 \in (0, \pi)$, so the principal-strip condition holds. Here $\ln r = -\ln 2$, which gives

$$
\operatorname{Re}(s) = -\frac{\ln 2}{T}, \qquad \operatorname{Im}(s) = \pm\frac{2\pi}{3T}.
$$

**Matching to the standard form.** For $s = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$, we have $|s| = \omega_n$ and $\zeta = -\operatorname{Re}(s)/|s|$. The factor $1/T$ cancels, so $\zeta$ does not depend on $T$:

$$
\zeta = \frac{-\ln r}{\sqrt{(\ln r)^2 + \theta^2}} = \frac{\ln 2}{\sqrt{(\ln 2)^2 + 4\pi^2/9}} = \frac{3\ln 2}{\sqrt{9(\ln 2)^2 + 4\pi^2}}.
$$

**Numerical value.** $3\ln 2 \approx 2.079442$ and $\sqrt{9(\ln 2)^2 + 4\pi^2} \approx \sqrt{43.80249} \approx 6.618345$. Therefore $\zeta \approx 0.314194$.

**Natural frequency.**

$$
\omega_n = |s| = \frac{1}{T}\sqrt{(\ln 2)^2 + \frac{4\pi^2}{9}} = 5\sqrt{(\ln 2)^2 + \frac{4\pi^2}{9}} = \frac{5}{3}\sqrt{9(\ln 2)^2 + 4\pi^2} \approx 11.03\ \text{rad/s}.
$$

**Contrast with the distractors.** $r = 0.5$, $1 - r = 0.5$ and $|\cos\theta| = 0.5$ all differ from $\zeta \approx 0.3142$.

Final result:
- (a) $\zeta = \dfrac{3\ln 2}{\sqrt{9(\ln 2)^2 + 4\pi^2}}$
- (b) $\zeta \approx 0.3142$
- (c) $\omega_n = \dfrac{5}{3}\sqrt{9(\ln 2)^2 + 4\pi^2}$ rad/s ($\approx 11.03$ rad/s)

**Topic:**
Discrete damping ratio from z-plane poles

### R5-069

**Question:**
A static nonlinearity maps its input $e$ to its output $u$ as follows:
$$
u = \begin{cases} 2e, & |e| \leq 0.5,\\ +1, & e > 0.5,\\ -1, & e < -0.5.\end{cases}
$$
So the linear-region slope is $2$, the **output** saturation level is $\pm 1$, and saturation begins at input magnitude $0.5$.

The input is $e(t) = A\sin(\omega t)$ with $A = 1$ and any $\omega > 0$. The output $u(t)$ is periodic. Write its first harmonic as $a_1\cos(\omega t) + b_1\sin(\omega t)$, where
$$
a_1 = \frac{1}{\pi}\int_0^{2\pi} u\cos\theta\,d\theta,\qquad b_1 = \frac{1}{\pi}\int_0^{2\pi} u\sin\theta\,d\theta,\qquad \theta = \omega t.
$$
The describing function is defined as the complex number
$$
N(A) = \frac{b_1 + j\,a_1}{A}.
$$

Find $N(1)$ for this nonlinearity. Note that this is the describing function itself, not the critical locus $-1/N(A)$. Also note that the input amplitude is measured relative to the input breakpoint $0.5$, not relative to the output level $1$.

Give $N(1)$ as an exact closed-form expression. Also give its decimal value to 4 significant figures.

**Correct Answer:**
**Symmetry.** The nonlinearity is memoryless and odd, so $u(\theta)$ is odd and has half-wave symmetry. Therefore $a_1 = 0$, and $N(1)$ is real:
$$
b_1 = \frac{4}{\pi}\int_0^{\pi/2} u(\theta)\sin\theta\,d\theta.
$$

**Saturation onset.** With $A = 1$ and input breakpoint $\delta = 0.5$, saturation starts at $\sin\theta_0 = \delta/A = 1/2$. This gives $\theta_0 = \pi/6$ and $\cos\theta_0 = \sqrt{3}/2$.

**Integration.**

On the linear part, $0 \leq \theta \leq \pi/6$, we have $u = 2\sin\theta$:
$$
\int_0^{\pi/6} 2\sin^2\theta\,d\theta = \left[\theta - \tfrac{1}{2}\sin 2\theta\right]_0^{\pi/6} = \frac{\pi}{6} - \frac{\sqrt{3}}{4}.
$$

On the saturated part, $\pi/6 \leq \theta \leq \pi/2$, we have $u = 1$:
$$
\int_{\pi/6}^{\pi/2} \sin\theta\,d\theta = \cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}.
$$

Adding the two parts gives
$$
b_1 = \frac{4}{\pi}\left(\frac{\pi}{6} - \frac{\sqrt{3}}{4} + \frac{\sqrt{3}}{2}\right) = \frac{4}{\pi}\left(\frac{\pi}{6} + \frac{\sqrt{3}}{4}\right) = \frac{2}{3} + \frac{\sqrt{3}}{\pi}.
$$

The same result follows from the general formula $N(A) = \frac{2k}{\pi}\left[\arcsin\frac{\delta}{A} + \frac{\delta}{A}\sqrt{1 - \frac{\delta^2}{A^2}}\right]$ with $k = 2$, $\delta = 0.5$, $A = 1$.

**Common errors.**
- Using the output level $1$ as the breakpoint would give $A = \delta$ and the wrong value $N = 2$.
- Reporting $-1/N$ would give about $-0.8210$.

Final result:
$$
N(1) = \frac{2}{3} + \frac{\sqrt{3}}{\pi} \approx 1.218
$$
This value is real, with zero phase shift.

**Topic:**
Describing function of ideal saturation

### R5-070

**Question:**
Consider the feedback loop below. A linear, time-invariant plant has transfer function

$$
G(s) = \frac{3}{(s+1)^3},
$$

input $u$ and output $y$. The loop is closed through a static, possibly time-varying, nonlinearity with **negative** feedback: $u(t) = -\varphi(y(t), t)$. There is no external input. The nonlinearity is only known to lie in the sector $[0, k]$ for some constant $k > 0$. This means $0 \leq y\,\varphi(y,t) \leq k\,y^2$ for all $y$ and $t$.

Use the following form of the circle criterion. Since $G$ is Hurwitz and strictly proper, the closed loop is guaranteed to be globally uniformly asymptotically stable for **every** nonlinearity in the sector $[0,k]$ if

$$
\operatorname{Re}\big[\,1 + k\,G(j\omega)\,\big] > 0 \quad \text{for all real } \omega,
$$

with **strict** inequality required at every $\omega$.

Determine the set of **all** $k > 0$ for which this test certifies stability. Give your answer as an interval with exact rational endpoints, and state explicitly whether each endpoint is included.

**Correct Answer:**
**Real part of $G(j\omega)$.** Multiply by the conjugate:

$$
G(j\omega) = \frac{3(1-j\omega)^3}{(1+\omega^2)^3}.
$$

Expanding gives $(1-j\omega)^3 = (1 - 3\omega^2) + j(\omega^3 - 3\omega)$. Therefore

$$
\operatorname{Re}G(j\omega) = \frac{3(1-3\omega^2)}{(1+\omega^2)^3}.
$$

**Minimum over $\omega$.** Let $x = \omega^2 \geq 0$ and $f(x) = \dfrac{3(1-3x)}{(1+x)^3}$.

The derivative is

$$
f'(x) = \frac{3\,[-3(1+x) - 3(1-3x)]}{(1+x)^4} = \frac{18(x-1)}{(1+x)^4}.
$$

- $f$ decreases on $[0,1)$ and increases on $(1,\infty)$.
- At the endpoints, $f(0) = 3$ and $f(x) \to 0^-$ as $x \to \infty$.
- The global minimum is $f(1) = 3(-2)/8 = -3/4$. It is attained at the finite frequency $\omega = 1$.

**Condition on $k$.** We need $1 + k\,\operatorname{Re}G(j\omega) > 0$ for all $\omega$.

- For $\omega$ where $\operatorname{Re}G \geq 0$, this holds automatically for $k > 0$.
- Otherwise the binding constraint is at $\omega = 1$: $1 - \tfrac{3}{4}k > 0$, which means $k < 4/3$.

**Endpoints.**
- At $k = 4/3$ we get $1 + k\,\operatorname{Re}G(j1) = 1 - 1 = 0$. That is not strictly positive, so the test fails and $k = 4/3$ is excluded.
- The left endpoint $0$ is excluded because the problem requires $k > 0$.

For comparison, the Nyquist plot crosses the negative real axis at $\omega = \sqrt3$, where $G = -3/8$. So linear gains alone would be stable up to $k < 8/3$. The circle criterion is more conservative because it must cover all sector nonlinearities.

**Final answer:** $k \in (0,\, 4/3)$. Both endpoints are excluded, so the set is $0 < k < 4/3$.

**Topic:**
Circle criterion sector bound

### R5-071

**Question:**
A cart of mass $m = 0.5$ kg moves on a frictionless horizontal track under a control force $u(t)$ in newtons. Its position is $y(t)$ in metres, so $m\ddot y = u$. Define the state $x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} y \\ \dot y \end{bmatrix}$.

Use state feedback $u = -Kx$ with $K = \begin{bmatrix} k_1 & k_2 \end{bmatrix}$. Choose $K$ to minimize the infinite-horizon cost

$$
J = \int_0^\infty \left( 9\,y(t)^2 + 4\,u(t)^2 \right) dt,
$$

that is, the LQR cost $\int_0^\infty (x^T Q x + u^T R u)\,dt$ with $Q = \mathrm{diag}(9, 0)$ and $R = 4$. The gain must be the one obtained from the unique symmetric positive definite (stabilizing) solution $P$ of the continuous-time algebraic Riccati equation

$$
A^T P + P A - P B R^{-1} B^T P + Q = 0, \qquad K = R^{-1} B^T P.
$$

(a) Write the state-space matrices $A$ and $B$.

(b) Give the optimal gain $K = \begin{bmatrix} k_1 & k_2 \end{bmatrix}$ as exact expressions in simplest radical form.

**Correct Answer:**
**(a)** From $\dot x_1 = x_2$ and $\dot x_2 = u/m = 2u$:
$$
A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, \quad B = \begin{bmatrix} 0 \\ 2 \end{bmatrix}.
$$

**(b)** Let $P = \begin{bmatrix} p_1 & p_2 \\ p_2 & p_3 \end{bmatrix}$.

Compute the pieces of the Riccati equation:
- $A^T P + P A = \begin{bmatrix} 0 & p_1 \\ p_1 & 2p_2 \end{bmatrix}$
- $B^T P = \begin{bmatrix} 2p_2 & 2p_3 \end{bmatrix}$
- $P B R^{-1} B^T P = \tfrac{1}{4}\begin{bmatrix} 4p_2^2 & 4p_2p_3 \\ 4p_2p_3 & 4p_3^2 \end{bmatrix} = \begin{bmatrix} p_2^2 & p_2p_3 \\ p_2p_3 & p_3^2 \end{bmatrix}$

The Riccati equation then splits into three scalar equations.

- **(1,1) entry:** $-p_2^2 + 9 = 0$, so $p_2 = \pm 3$.
- **(2,2) entry:** $2p_2 - p_3^2 = 0$, so $p_3^2 = 2p_2$. A real $p_3$ requires $p_2 = 3$, which gives $p_3^2 = 6$. Positive definiteness requires $p_3 > 0$, so $p_3 = \sqrt6$.
- **(1,2) entry:** $p_1 - p_2 p_3 = 0$, so $p_1 = 3\sqrt6$.

Check that $P$ is positive definite: $p_1 = 3\sqrt6 > 0$ and $\det P = 3\sqrt6\cdot\sqrt6 - 9 = 18 - 9 = 9 > 0$. So
$$
P = \begin{bmatrix} 3\sqrt6 & 3 \\ 3 & \sqrt6 \end{bmatrix}.
$$

The gain is
$$
K = R^{-1}B^T P = \tfrac14\begin{bmatrix} 2\cdot 3 & 2\sqrt6 \end{bmatrix} = \begin{bmatrix} \tfrac32 & \tfrac{\sqrt6}{2} \end{bmatrix}.
$$

Check that the closed loop is stable:
$$
A - BK = \begin{bmatrix} 0 & 1 \\ -3 & -\sqrt6 \end{bmatrix}.
$$
Its characteristic polynomial is $s^2 + \sqrt6\,s + 3$. All coefficients are positive, so the closed loop is stable, with $\omega_n = \sqrt3$ and $\zeta = 1/\sqrt2$.

**Final result:** $K = \begin{bmatrix} \dfrac{3}{2} & \dfrac{\sqrt6}{2} \end{bmatrix} \approx \begin{bmatrix} 1.5 & 1.2247 \end{bmatrix}$.

**Topic:**
LQR gain for scaled double integrator

### R5-072

**Question:**
A plant has transfer function $P(s) = \dfrac{4}{s+1}$. It is controlled by a proportional controller $C(s) = 2$ in a unity negative-feedback loop: the control input is $u = 2(r - y)$, where $r$ is the reference and $y$ is the plant output. Let $T(s)$ be the closed-loop transfer function from $r$ to $y$.

For a stable, strictly proper transfer function $G(s)$, use this definition of the $H_2$ norm:
$$
\|G\|_2 = \left( \frac{1}{2\pi} \int_{-\infty}^{\infty} |G(j\omega)|^2 \, d\omega \right)^{1/2}.
$$

Compute $\|T\|_2$. This is the square root of the integral expression, not its square. It is also not the peak gain $\sup_\omega |T(j\omega)|$.

Give the answer as an exact simplified expression.

**Correct Answer:**
**Closed loop.** The loop transfer function is $L(s) = P(s)C(s) = \dfrac{8}{s+1}$. Therefore
$$
T(s) = \frac{L}{1+L} = \frac{8}{s+9}.
$$
The pole is at $-9$, so $T$ is stable. It is also strictly proper, so its $H_2$ norm is finite.

**$H_2$ norm.** We have $|T(j\omega)|^2 = \dfrac{64}{\omega^2 + 81}$. Using $\int_{-\infty}^{\infty} \frac{d\omega}{\omega^2 + a^2} = \frac{\pi}{a}$ with $a = 9$:
$$
\|T\|_2^2 = \frac{1}{2\pi} \cdot 64 \cdot \frac{\pi}{9} = \frac{32}{9}.
$$

The time domain gives the same result by Parseval's theorem. The impulse response is $h(t) = 8e^{-9t}$, and $\int_0^\infty 64 e^{-18t} \, dt = 64/18 = 32/9$.

Taking the square root:
$$
\|T\|_2 = \sqrt{\tfrac{32}{9}} = \frac{4\sqrt{2}}{3} \approx 1.886.
$$

Two nearby quantities should not be confused with this answer:
- The squared norm is $32/9 \approx 3.556$.
- The $H_\infty$ norm (peak gain) is $|T(0)| = 8/9$.

**Final answer:** $\|T\|_2 = \dfrac{4\sqrt{2}}{3}$.

**Topic:**
H2 norm of first-order closed loop

### R5-073

**Question:**
A small electric pizza oven has no thermostat. Its heater is switched on at $t = 0$ and stays on. Model the oven interior (air, walls and stone) as a single lumped body at uniform temperature $T(t)$ in °C, with total heat capacity $C = 5000$ J/K. Heat flows into the body are counted as positive.

The body exchanges heat in three ways:

1. **Heater.** The heating element's resistance rises with temperature, so the electrical power it delivers to the body is $P(T) = 2400\,[1 - 0.0005\,(T - 20)]$ W.
2. **Wall loss to the kitchen.** The kitchen is at a constant $20$ °C. The heat flow out of the body through the walls is $q_w = 3\,(T - 20)$ W. It is counted positive when heat leaves the oven.
3. **Vent loss to the outdoors.** A flue vents directly to outdoor air at a constant $-5$ °C. The heat flow out of the body through the flue is $q_v = 0.8\,(T - (-5))$ W. It is counted positive when heat leaves the oven.

At $t = 0$ the oven is at kitchen temperature, $T(0) = 20$ °C.

Using the deviation coordinate $x = T - 20$ (°C above kitchen temperature), derive the first-order ODE for $x(t)$ from an energy balance. Identify its time constant and equilibrium value. Then find the time $t_1 > 0$ at which the oven first reaches $T = 377$ °C.

Give $t_1$ in seconds as an exact closed-form expression, and also as a decimal to 4 significant figures.

**Correct Answer:**
**Energy balance.** With inflows positive:
$C\,\dot T = P(T) - q_w - q_v$.

Write each term in terms of $x = T - 20$:

- $P = 2400 - 1.2\,x$
- $q_w = 3\,x$
- $q_v = 0.8\,(T + 5) = 0.8\,(x + 25) = 0.8\,x + 20$

Substituting, and using $\dot x = \dot T$:

$5000\,\dot x = 2400 - 1.2x - 3x - 0.8x - 20 = 2380 - 5x$

**Time constant and equilibrium.** This is $\tau \dot x + x = x^*$, with:

- time constant $\tau = C/G = 5000/5 = 1000$ s, where $G = 1.2 + 3 + 0.8 = 5$ W/K;
- equilibrium $x^* = 2380/5 = 476$ °C, which corresponds to $T^* = 496$ °C.

**Solution.** With $x(0) = 0$:
$x(t) = 476\,(1 - e^{-t/1000})$.

This is monotonically increasing toward 476, so $T = 377$ °C (that is, $x = 357$) is reached exactly once.

**Crossing time.** Setting $x = 357$:
$e^{-t_1/1000} = 1 - 357/476 = 119/476 = 1/4$.

Final result:
$t_1 = 1000\ln 4 = 2000\ln 2$ s $\approx 1386$ s (4 significant figures; the value is 1386.294…).

**Topic:**
Lumped thermal oven model, heating time

### R5-074

**Question:**
A water process has a pump that feeds tank 1. Tank 1 drains through a valve into tank 2, and tank 2 drains through a valve to the atmosphere. All variables are small deviations from a fixed equilibrium operating point. Use these definitions and conventions:

- $h_1(t)$ and $h_2(t)$ [m] are the liquid-level deviations in tanks 1 and 2. They are positive when the level is **above** its equilibrium value.
- $q(t)$ [m$^3$/s] is the pump flow deviation **into** tank 1. It is positive when the inflow is larger than at equilibrium.
- Tank cross-sections are $A_1 = 2$ m$^2$ and $A_2 = 2$ m$^2$.
- The valves have been linearized:
  - The flow from tank 1 into tank 2 is $h_1/R_1$, with $R_1 = 1$ s/m$^2$.
  - The flow from tank 2 to the atmosphere is $h_2/R_2$, with $R_2 = 2$ s/m$^2$.
  - The flow out of tank 2 does not affect tank 1.
- The pump responds to its command voltage deviation $u(t)$ [V] with first-order dynamics: $\tau_p \dot q = -q + k_p u$, where $\tau_p = 1$ s and $k_p = 0.5$ m$^3$/(s·V).
- The level in tank 2 is measured by an ultrasonic sensor mounted **above** the liquid. Its output voltage deviation is $y_m = -k_s h_2$ with $k_s = 1$ V/m. The output therefore **decreases** when the level rises.
- The controller is a proportional controller acting on the measured signal: $u = K\,(r - y_m)$. Here $r$ is the reference voltage and $K$ is a real constant, which may be positive or negative.

Do the following:

1. Derive the linear model from the mass balances.
2. Find the closed-loop characteristic polynomial.
3. Determine the set of **all** real gains $K$ for which the closed-loop system is asymptotically stable, meaning all closed-loop poles lie strictly in the open left half-plane.

Give your answer as an interval with exact (rational) endpoints.

**Correct Answer:**
**Mass balances**

$$
A_1\dot h_1 = q - \frac{h_1}{R_1}, \qquad A_2\dot h_2 = \frac{h_1}{R_1} - \frac{h_2}{R_2}, \qquad \tau_p\dot q = -q + k_p u.
$$

**Transfer functions**

Define the time constants $\tau_1 = A_1R_1 = 2$ s and $\tau_2 = A_2R_2 = 4$ s.

- The tank-1 equation gives $H_1 = \dfrac{R_1}{\tau_1 s+1}Q$, so the flow into tank 2 is $\dfrac{H_1}{R_1} = \dfrac{Q}{\tau_1 s+1}$.
- The tank-2 equation gives $H_2 = \dfrac{R_2}{\tau_2 s+1}\cdot\dfrac{H_1}{R_1}$.
- The pump equation gives $Q = \dfrac{k_p}{\tau_p s+1}U$.

Combining these:

$$
G(s) = \frac{H_2}{U} = \frac{k_pR_2}{(s+1)(2s+1)(4s+1)} = \frac{1}{(s+1)(2s+1)(4s+1)}.
$$

Expanding the denominator gives $(s+1)(2s+1)(4s+1) = 8s^3 + 14s^2 + 7s + 1$.

**Feedback sign**

Substitute the sensor equation into the controller: $u = K(r + k_s h_2) = Kr + K h_2$.

This means that, for $K>0$, the loop is a positive-feedback loop. With $H_2 = G U$:

$$
H_2\,(1 - K G) = K G\,R.
$$

The closed-loop characteristic polynomial is

$$
p(s) = 8s^3 + 14s^2 + 7s + (1 - K).
$$

**Routh–Hurwitz test for a cubic** $a_3s^3 + a_2s^2 + a_1s + a_0$

The conditions are: all coefficients positive, and $a_2a_1 > a_3a_0$.

- $a_0 = 1 - K > 0$ gives $K < 1$. At $K = 1$ there is a pole at $s = 0$.
- $14\cdot 7 > 8(1-K)$ gives $98 > 8 - 8K$, so $K > -\tfrac{90}{8} = -\tfrac{45}{4}$. At $K = -45/4$ there is a pole pair at $s = \pm j\sqrt{7/8}$.

Both endpoints are excluded, because each one puts a pole on the imaginary axis.

**Result**

$$
K \in \left(-\tfrac{45}{4},\ 1\right), \quad \text{i.e. } -11.25 < K < 1.
$$

**Topic:**
Coupled tanks P-control stability range

### R5-075

**Question:**
A passive lead network is built from two resistors and one capacitor:

- Node $a$ is driven by an ideal voltage source. $v_{in}(t)$ is the voltage of node $a$ relative to ground.
- Resistor $R_1 = 30\ \text{k}\Omega$ and capacitor $C = 1\ \mu\text{F}$ are connected in parallel between node $a$ and node $b$.
- Resistor $R_2 = 10\ \text{k}\Omega$ is connected between node $b$ and ground.
- $v_{out}(t)$ is the voltage of node $b$ relative to ground (positive when $b$ is above ground). Node $b$ is unloaded, so no current leaves the network at node $b$.
- All initial conditions are zero, and components are ideal.

The phase of the network at angular frequency $\omega$ is defined as $\angle G(j\omega)$, taken in $(-\pi, \pi]$. Here $G(s) = V_{out}(s)/V_{in}(s)$.

(a) Derive $G(s)$ from the circuit laws. Give it as an exact rational function of $s$, with $s$ in s$^{-1}$.

(b) The phase $\angle G(j\omega)$ for $\omega > 0$ has a maximum value $\varphi_{max}$. Give $\varphi_{max}$ as an exact closed-form expression in radians, and also in degrees to 4 significant figures.

(c) Give the exact angular frequency $\omega_{max}$ (in rad/s) at which the maximum occurs. Only one such $\omega > 0$ exists.

**Correct Answer:**
**(a) Transfer function.** The parallel $R_1$–$C$ branch has impedance
$Z_1(s) = \dfrac{R_1}{1 + R_1 C s}$.

Node $b$ is unloaded, so the same current flows through $Z_1$ and $R_2$. The circuit is therefore a voltage divider:
$$
G(s) = \frac{R_2}{R_2 + Z_1} = \frac{R_2(1+R_1Cs)}{R_1 + R_2 + R_1R_2Cs}.
$$

With $R_1 = 3\times10^4$, $R_2 = 10^4$ and $C = 10^{-6}$:

- $R_1C = 0.03$ s
- $R_1R_2C = 300$
- $R_1+R_2 = 4\times10^4$

Substituting:
$$
G(s) = \frac{10^4(1+0.03s)}{4\times10^4 + 300s} = \frac{0.03s+1}{0.03s+4} = \frac{s + 100/3}{s + 400/3} = \frac{3s+100}{3s+400}.
$$

This has a zero at $-100/3$, a pole at $-400/3$, and DC gain $1/4$.

**(b) Maximum phase lead.**
$$
\angle G(j\omega) = \arctan\frac{\omega}{z} - \arctan\frac{\omega}{p}, \quad z = \tfrac{100}{3},\ p = \tfrac{400}{3}.
$$

Setting the derivative to zero gives $\omega^2 = zp$. At that frequency:
$$
\tan\varphi_{max} = \frac{p - z}{2\sqrt{zp}}.
$$

Here $p - z = 100$ and $\sqrt{zp} = 200/3$, so $\tan\varphi_{max} = \dfrac{100}{400/3} = \dfrac{3}{4}$. Equivalently, $\sin\varphi_{max} = \dfrac{p/z - 1}{p/z + 1} = \dfrac{3}{5}$.

$$
\varphi_{max} = \arctan(3/4) = \arcsin(3/5)\ \text{rad} \approx 0.6435\ \text{rad} = 36.87^\circ.
$$

**(c) Frequency of the maximum.**
$$
\omega_{max} = \sqrt{zp} = \sqrt{\tfrac{100}{3}\cdot\tfrac{400}{3}} = \tfrac{200}{3}\ \text{rad/s} \approx 66.67\ \text{rad/s}.
$$

Final result:
- $G(s) = \dfrac{3s+100}{3s+400}$
- $\varphi_{max} = \arcsin(3/5) = \arctan(3/4)$ rad $\approx 36.87^\circ$
- $\omega_{max} = 200/3$ rad/s

**Topic:**
RC lead network maximum phase lead

### R5-076

**Question:**
A DC motor drives a load through an ideal gearbox. The motor sits inside a fast current loop, so the motor current equals the commanded current $i(t)$ (in A). The current limit is ignored. A PI controller sets $i(t)$ to regulate the load-shaft speed.

**Physical description**

- **Motor shaft.** Rotor inertia $J_m = 2\times10^{-4}\ \mathrm{kg\,m^2}$ and viscous friction $b_m = 1\times10^{-4}\ \mathrm{N\,m\,s/rad}$. The torque constant is $k_t = 0.05\ \mathrm{N\,m/A}$. The motor angular velocity $\omega_m$ is positive counterclockwise (CCW) as seen from a fixed observer. A positive current produces a positive (CCW) electromagnetic torque $k_t i$ on the rotor.
- **Gearbox.** It is ideal: rigid, massless, lossless and backlash-free, with ratio $n = 10$. The gearbox reverses the direction of rotation. When the motor turns CCW at speed $|\omega_m|$, the load shaft turns clockwise (CW) at speed $|\omega_m|/n$.
- **Load shaft.** Inertia $J_L = 0.03\ \mathrm{kg\,m^2}$ and viscous friction $b_L = 0.01\ \mathrm{N\,m\,s/rad}$. No other external torque acts.
- **Measured output.** The output $y(t)$ is the load-shaft angular velocity in rad/s, defined positive **CCW** as seen by the same observer.

**Controller and feedback convention**

The controller is
$$
i(t) = k_p\, e(t) + k_i \int_0^t e(\tau)\,d\tau, \qquad e = r - y,
$$
where $r$ is the speed reference in rad/s, positive CCW. Equivalently, $I(s) = (k_p + k_i/s)\,E(s)$, with unity negative feedback.

**Design specification**

Choose $k_p$ and $k_i$ so that the closed-loop characteristic polynomial (from $r$ to $y$) equals
$$
s^2 + 2\zeta\omega_0 s + \omega_0^2, \qquad \omega_0 = 20\ \mathrm{rad/s},\quad \zeta = 0.8.
$$
Exactly one pair $(k_p, k_i)$ meets this specification.

**Task.** Derive the transfer function from $i$ to $y$ from the physical description, then give the exact values of $k_p$ (in A·s/rad) and $k_i$ (in A/rad). Pay attention to sign.

**Correct Answer:**
**Plant model**

Let $\tau_m$ be the torque that the motor shaft delivers into the gearbox, taken positive CCW.

- Motor shaft: $J_m\dot\omega_m = k_t i - b_m\omega_m - \tau_m$.
- Kinematics of the reversing gear: $\omega_m = -n y$.
- The gearbox is lossless, so power in equals power out: $\tau_m\omega_m = \tau_L y$. This gives the torque on the load shaft as $\tau_L = -n\tau_m$.
- Load shaft: $J_L\dot y = \tau_L - b_L y$.

Eliminate the internal torque. From the motor equation with $\omega_m = -ny$:
$$
\tau_m = k_t i + n b_m y + n J_m \dot y.
$$
Substituting into the load equation:
$$
(J_L + n^2 J_m)\,\dot y = -n k_t\, i - (b_L + n^2 b_m)\,y.
$$

Insert the numbers:

- $J_{eq} = 0.03 + 100(2\times10^{-4}) = 0.05\ \mathrm{kg\,m^2}$
- $b_{eq} = 0.01 + 100(10^{-4}) = 0.02\ \mathrm{N\,m\,s/rad}$
- $n k_t = 0.5\ \mathrm{N\,m/A}$

The plant transfer function is
$$
G(s) = \frac{Y(s)}{I(s)} = \frac{-n k_t}{J_{eq}s + b_{eq}} = \frac{-0.5}{0.05s + 0.02}.
$$
Its gain is negative because the gearbox reverses the rotation.

**Closed loop**

With $C(s) = k_p + k_i/s$, the closed-loop characteristic equation $1 + CG = 0$ becomes
$$
J_{eq}s^2 + (b_{eq} - n k_t k_p)\,s - n k_t k_i = 0.
$$
Dividing by $J_{eq}$ and matching coefficients with $s^2 + 2\zeta\omega_0 s + \omega_0^2$ gives:
$$
k_p = \frac{b_{eq} - 2\zeta\omega_0 J_{eq}}{n k_t} = \frac{0.02 - 1.6}{0.5} = -3.16,
$$
$$
k_i = -\frac{\omega_0^2 J_{eq}}{n k_t} = -\frac{400(0.05)}{0.5} = -40.
$$

The closed-loop poles are $-16 \pm 12j$. The DC gain from $r$ to $y$ is 1, because of the integrator.

**Final result:** $k_p = -3.16\ \mathrm{A\,s/rad}$ and $k_i = -40\ \mathrm{A/rad}$. Both gains are negative because the gearbox reverses the direction of rotation.

**Topic:**
PI speed loop design through reversing gearbox

### R5-077

**Question:**
A permanent-magnet DC motor drives a load through a single-stage external spur-gear mesh. Backlash, gear compliance and gear losses are neglected, so the gear is ideal: no slip and no power loss.

**Coordinates and sign conventions**
- $\theta_m(t)$ is the motor shaft angle and $\theta_L(t)$ is the load shaft angle, both in rad.
- Both angles are measured positive counterclockwise, as seen by an observer looking at the front face of the gearbox. The motor and load shafts are parallel.
- The external mesh reverses the sense of rotation. The motor gear turns exactly $N$ revolutions for each revolution of the load gear.
- The armature voltage $v(t)$ (V) and armature current $i(t)$ (A) are defined so that $v>0$ drives $i>0$. A positive $i$ produces motor torque $k_t\, i$ in the positive $\theta_m$ direction.
- The back-emf is $k_e\,\dot\theta_m$. It opposes the applied voltage in the armature loop.

**Parameters**

| Quantity | Symbol | Value |
|---|---|---|
| Armature resistance | $R$ | $1\ \Omega$ |
| Armature inductance | $L$ | $0.1$ H |
| Torque constant | $k_t$ | $0.1$ N·m/A |
| Back-emf constant | $k_e$ | $0.1$ V·s/rad |
| Motor rotor + pinion inertia | $J_m$ | $0.01$ kg·m² |
| Motor-side viscous friction | $b_m$ | $0.001$ N·m·s/rad |
| Load + load-gear inertia | $J_L$ | $0.25$ kg·m² |
| Load-side viscous friction | $b_L$ | $0.025$ N·m·s/rad |
| Gear ratio | $N$ | $5$ |

All initial conditions are zero. No external disturbance torque acts.

Derive the transfer function $G(s) = \Theta_L(s)/V(s)$ from armature voltage to load angle. Give it as an exact rational function of $s$ with numerical coefficients, with the denominator written as a monic polynomial in $s$.

**Correct Answer:**
**Kinematics.** The mesh reverses direction and the motor turns $N$ times per load turn, so
$\theta_L = -\theta_m/N$.

**Torque transmission.** Let $\tau_m$ be the reaction torque that the mesh exerts on the motor shaft, opposing $\theta_m$. Let $\tau_L$ be the torque the mesh exerts on the load in the $+\theta_L$ direction. Because the gear is lossless, $\tau_m\dot\theta_m = \tau_L\dot\theta_L$. Combining this with the kinematics gives $\tau_L = -N\tau_m$.

**Equations of motion.**
- Motor shaft: $J_m\ddot\theta_m + b_m\dot\theta_m = k_t i - \tau_m$
- Load shaft: $J_L\ddot\theta_L + b_L\dot\theta_L = \tau_L = -N\tau_m$

Substitute $\theta_L=-\theta_m/N$ into the load equation and solve for $\tau_m$:
$\tau_m = (J_L/N^2)\ddot\theta_m + (b_L/N^2)\dot\theta_m$.

The motor equation then becomes
$J_{eq}\ddot\theta_m + b_{eq}\dot\theta_m = k_t i$, where

- $J_{eq} = J_m + J_L/N^2 = 0.01 + 0.25/25 = 0.02$ kg·m²
- $b_{eq} = b_m + b_L/N^2 = 0.001 + 0.025/25 = 0.002$ N·m·s/rad

**Armature loop.** $L\,\dot i + R\,i = v - k_e\dot\theta_m$.

**Laplace transform.** With zero initial conditions,
$$
\frac{\Theta_m}{V} = \frac{k_t}{s\left[(J_{eq}s+b_{eq})(Ls+R)+k_tk_e\right]}.
$$

Insert the numbers:
- $(0.02s+0.002)(0.1s+1) = 0.002s^2 + 0.0202s + 0.002$
- Adding $k_tk_e = 0.01$ gives $0.002s^2 + 0.0202s + 0.012$

Dividing numerator and denominator by $0.002$:
$$
\frac{\Theta_m}{V} = \frac{50}{s(s^2+10.1s+6)}.
$$

Finally, $\Theta_L = -\Theta_m/5$.

Final result:
$$
G(s)=\frac{\Theta_L(s)}{V(s)} = \frac{-10}{s^3+10.1\,s^2+6\,s}.
$$

**Topic:**
Geared DC motor reflected-inertia transfer function

### R5-078

**Question:**
Two coils are magnetically coupled. Each coil has one terminal marked with a dot. They are connected in two loops.

**Primary loop.**
- An ideal voltage source $u(t)$ has its $+$ terminal connected to one end of a resistor $R_1$.
- The other end of $R_1$ connects to the dotted terminal of coil 1.
- The undotted terminal of coil 1 connects back to the $-$ terminal of the source.
- The current $i_1$ is defined as flowing out of the source's $+$ terminal, through $R_1$, and into the dotted terminal of coil 1.

**Secondary loop.**
- The undotted terminal of coil 2 connects to one end of a resistor $R_2$.
- The other end of $R_2$ connects to plate $a$ of a capacitor $C$.
- Plate $b$ of the capacitor connects back to the dotted terminal of coil 2.
- The current $i_2$ is defined as entering the dotted terminal of coil 2, leaving its undotted terminal, passing through $R_2$, and entering plate $a$.
- The capacitor voltage is $v_C = v_a - v_b$, so $C\,\dot v_C = i_2$.

**Coupled-coil law.** Let $v_k$ be the voltage of the dotted terminal of coil $k$ relative to its undotted terminal. Then
$$
v_1 = L_1\dot i_1 + M\dot i_2,\qquad v_2 = L_2\dot i_2 + M\dot i_1,
$$
with $M>0$. Equivalently, the coupling is additive when both currents enter the dotted terminals.

**Data.** $R_1 = 1\ \Omega$, $R_2 = 2\ \Omega$, $L_1 = 2$ H, $L_2 = 1$ H, $M = 1$ H, $C = 0.5$ F.

**Model.** The input is $u$ and the output is $y = v_C$. Use the state $x = [\,i_1,\ i_2,\ v_C\,]^T$ in that order, with the model $\dot x = Ax + Bu$, $y = Cx$.

**Questions.**
(a) Derive the matrices $A$ and $B$ exactly, as integer or rational entries.
(b) Give the transfer function $G(s) = Y(s)/U(s)$ as an exact ratio of polynomials in $s$, with a monic denominator.

**Correct Answer:**
**Kirchhoff's voltage law (KVL), primary loop.** Going around the loop in the direction of $i_1$, the source raises the voltage by $u$. The voltage then drops by $R_1 i_1$ across the resistor and by $v_1$ across coil 1:
$$
u = R_1 i_1 + L_1\dot i_1 + M\dot i_2.
$$

**KVL, secondary loop.** Going around in the direction of $i_2$, the voltage drops are:
- $v_2$ across coil 2 (dot to undot),
- $R_2 i_2$ across the resistor,
- $v_C$ across the capacitor (plate $a$ to plate $b$).

These sum to zero:
$$
0 = L_2\dot i_2 + M\dot i_1 + R_2 i_2 + v_C.
$$

**Capacitor.** $\dot v_C = i_2/C = 2 i_2$.

**Solving for the derivatives.** Write the two inductive equations in matrix form:
$$
\begin{bmatrix}2&1\\1&1\end{bmatrix}\begin{bmatrix}\dot i_1\\\dot i_2\end{bmatrix}=\begin{bmatrix}u-i_1\\-2i_2-v_C\end{bmatrix}.
$$
The inductance matrix has determinant $1$, and its inverse is $\begin{bmatrix}1&-1\\-1&2\end{bmatrix}$. Therefore:
- $\dot i_1 = (u-i_1) - (-2i_2-v_C) = -i_1 + 2i_2 + v_C + u$
- $\dot i_2 = -(u-i_1) + 2(-2i_2-v_C) = i_1 - 4i_2 - 2v_C - u$
- $\dot v_C = 2 i_2$

**(a)**
$$
A=\begin{bmatrix}-1&2&1\\1&-4&-2\\0&2&0\end{bmatrix},\quad B=\begin{bmatrix}1\\-1\\0\end{bmatrix},\quad C=[0\ \ 0\ \ 1].
$$

**(b) Transfer function.** In the Laplace domain the loop equations are:
$$
(L_1 s + R_1)I_1 + M s I_2 = U
$$
$$
M s I_1 + \left(L_2 s + R_2 + \tfrac{1}{Cs}\right)I_2 = 0
$$

Solving these gives
$$
V_C = \frac{I_2}{Cs} = \frac{-M\,U}{(L_1s+R_1)(L_2Cs^2+R_2Cs+1)-M^2Cs^3}\,s.
$$

Substituting the numbers, the denominator is
$$
(2s+1)(0.5s^2+s+1) - 0.5s^3 = 0.5s^3 + 2.5s^2 + 3s + 1.
$$

Hence:
$$
G(s)=\frac{-2s}{s^3+5s^2+6s+2}=\frac{-2s}{(s+1)(s^2+4s+2)}.
$$

This agrees with $C(sI-A)^{-1}B$. The characteristic polynomial of $A$ is $s^3+5s^2+6s+2$.

**Final result.**
- $A=\begin{bmatrix}-1&2&1\\1&-4&-2\\0&2&0\end{bmatrix}$
- $B=[1,\,-1,\,0]^T$
- $G(s)=\dfrac{-2s}{s^3+5s^2+6s+2}$

**Topic:**
Coupled RLC circuit with mutual inductance

### R5-079

**Question:**
A plant is $P(s) = \dfrac{1}{s(s+1)(s+5)}$. It is controlled by an ideal PD controller $C(s) = K_p + K_d s$ with no derivative filter, in a unity negative-feedback loop. The proportional gain is fixed at $K_p = 4$. The derivative gain $K_d$ is the only free parameter.

(a) Write the closed-loop characteristic equation in root-locus form $1 + K_d\,G_{eq}(s) = 0$, and state the poles and zeros of the equivalent loop $G_{eq}(s)$.

(b) As $K_d$ goes from $0$ to $+\infty$, the three closed-loop poles trace a root locus. Find the set of all $K_d \geq 0$ for which all three closed-loop poles are real. Repeated real poles count as real.

Give the set as an interval with exact endpoints in simplest radical form. Note that the requested quantity is a set of **gain values $K_d$**, not the locations $s$ of the break-in or breakaway points.

**Correct Answer:**
**(a) Root-locus form.** The closed-loop characteristic equation is $s(s+1)(s+5) + K_d s + 4 = 0$, which expands to

$$
s^3 + 6s^2 + (5+K_d)s + 4 = 0.
$$

Dividing by the part that does not contain $K_d$ gives

$$
1 + K_d\,\frac{s}{s^3+6s^2+5s+4} = 0, \qquad G_{eq}(s) = \frac{s}{s^3+6s^2+5s+4}.
$$

- $G_{eq}$ has one zero, at $s=0$.
- It has three poles, which are the closed-loop poles under pure P control with $K_p=4$.
- One pole is real, at approximately $-5.13$, since $f(-5)=4>0$ and $f(-6)=-26<0$.
- The other two poles are a complex pair at approximately $-0.43 \pm 0.79j$.
- There are $n-m=2$ asymptotes, at $\pm 90^\circ$, with centroid at $(-6-0)/2 = -3$.
- For $K_d>0$, the real-axis part of the locus is the segment between the real pole near $-5.13$ and the zero at $0$.

**(b) Break points.** Along the real axis, the gain is

$$
K_d(s) = -\frac{s^3+6s^2+5s+4}{s}.
$$

Setting $dK_d/ds = 0$ gives

$$
-\frac{(3s^2+12s+5)s - (s^3+6s^2+5s+4)}{s^2} = -\frac{2s^3+6s^2-4}{s^2} = 0,
$$

which reduces to

$$
s^3+3s^2-2 = (s+1)(s^2+2s-2) = 0.
$$

The candidate points are $s=-1$ and $s=-1\pm\sqrt3$. Evaluating the gain at each:

- $s=-1$: $K_d = 4$. Check: $s^3+6s^2+9s+4=(s+1)^2(s+4)$.
- $s=-1-\sqrt3 \approx -2.732$: $K_d = \dfrac{13+\sqrt3}{1+\sqrt3} = 6\sqrt3-5 \approx 5.392$.
- $s=-1+\sqrt3$: $K_d = -(6\sqrt3+5)<0$. This point belongs to the complementary locus and is rejected.

Branch behavior as $K_d$ increases:

1. For $0 \leq K_d < 4$, the complex pair moves toward the real axis while the real pole moves right from about $-5.13$.
2. At $K_d=4$, the pair meets the real axis at $s=-1$ (break-in), with the third pole at $-4$.
3. For $4 < K_d < 6\sqrt3-5$, one pole moves right toward the zero at $0$. A second pole moves left from $-1$ and meets the pole coming from the left. All three poles are real.
4. At $K_d = 6\sqrt3-5$, those two poles collide at $s=-1-\sqrt3$ (breakaway). The double pole is $(s+1+\sqrt3)^2$, and the third pole is at $4/(1+\sqrt3)^2 \approx 0.536$ in magnitude, i.e. $s\approx -0.536$.
5. For $K_d > 6\sqrt3-5$, those two poles leave the real axis and follow the $\pm 90^\circ$ asymptotes at $\mathrm{Re}\,s=-3$. They never return.

The discriminant of the cubic in $s$, viewed as a polynomial in $K_d$, has roots $4$, $6\sqrt3-5$ and $-6\sqrt3-5$. It is nonnegative only on $[4,\,6\sqrt3-5]$ within $K_d\geq 0$, which confirms the result.

Final result:

$$
\{K_d \geq 0 : \text{all closed-loop poles real}\} = \left[\,4,\; 6\sqrt3-5\,\right] \approx [4,\ 5.392].
$$

**Topic:**
Root locus in derivative gain

### R5-080

**Question:**
A savings account is modelled month by month. Let $y[k]$ (euros) be the account balance immediately after the bank finishes its end-of-month processing at the end of month $k$. Let $u[k]$ (euros) be the net transfer the account holder orders at the end of month $k$, right after observing $y[k]$. The sign convention is: $u[k] > 0$ is a deposit into the account, and $u[k] < 0$ is a withdrawal from the account.

At the end of each month $k+1$, the bank applies the following rules, all computed from quantities known at that time:

1. Interest of $0.6\%$ of the previous balance $y[k]$ is added.
2. An automatic standing order removes $2\%$ of the previous balance $y[k]$ from the account.
3. Transfer orders take one extra month to process. The order $u[k-1]$, placed at the end of month $k-1$, is executed now, at the end of month $k+1$. A transaction fee of $1.5\%$ of the ordered amount is retained, so the balance changes by $0.985\,u[k-1]$. The order earns no interest before execution.

There are no other cash flows.

(a) Derive the difference equation relating $y$ and $u$. Then give the exact transfer function $G(z) = Y(z)/U(z)$ from $u$ to $y$, with zero initial conditions, as a ratio of polynomials in $z$. List all poles of $G(z)$ exactly.

(b) The holder uses negative-feedback proportional control to steer the balance toward a target $r$ (euros): $u[k] = K\,(r - y[k])$ with $K = 0.2$. Give all poles of the closed-loop transfer function from $r$ to $y$, each to 4 significant figures.

**Correct Answer:**
**(a)** Rules 1–3 change the balance between the end of month $k$ and the end of month $k+1$ as follows:

$y[k+1] = y[k] + 0.006\,y[k] - 0.02\,y[k] + 0.985\,u[k-1]$

which simplifies to

$y[k+1] = 0.986\,y[k] + 0.985\,u[k-1]$.

Take the z-transform with zero initial conditions:

$z\,Y(z) = 0.986\,Y(z) + 0.985\,z^{-1}U(z)$.

Solving for $Y(z)/U(z)$ gives

$G(z) = \dfrac{Y(z)}{U(z)} = \dfrac{0.985}{z(z-0.986)} = \dfrac{0.985}{z^2 - 0.986\,z}$.

The poles of $G(z)$ are $z = 0$ and $z = 0.986$:
- $z = 0$ comes from the one-step input delay.
- $z = 0.986$ comes from net balance growth of $1 + 0.006 - 0.02$ per month.

**(b)** The control law is $U = K(R - Y)$. The closed-loop transfer function is $Y/R = KG/(1+KG)$. Its poles are the roots of $z(z-0.986) + 0.985K = 0$.

With $K = 0.2$, the characteristic equation is

$z^2 - 0.986\,z + 0.197 = 0$.

The discriminant is $0.972196 - 0.788 = 0.184196$, and $\sqrt{0.184196} \approx 0.429181$. The roots are

$z = \dfrac{0.986 \pm 0.429181}{2}$, so $z \approx 0.707590$ and $z \approx 0.278410$.

Final result:
- (a) $G(z) = \dfrac{0.985}{z^2 - 0.986\,z}$, with poles $\{0,\ 0.986\}$.
- (b) The closed-loop poles are $\{0.7076,\ 0.2784\}$, both real.

**Topic:**
Delayed savings-account model and its poles

### R5-081

**Question:**
A stable linear time-invariant system, with no feedback, has the transfer function from input $u$ to output $y$

$$
G(s) = \frac{3s^2 + 6s + 4}{s^3 + 3s^2 + 4s + 2}.
$$

The system starts at rest (all initial conditions zero). At $t = 0$ a unit step $u(t) = 1$ for $t \geq 0$ is applied. Let $y(t)$ be the resulting step response.

Observe the response on the open time window $0 < t < 5\pi$. A *local extremum* is an interior time $t^*$ in this window at which $y$ has a strict local maximum or a strict local minimum. A point where $\dot y = 0$ but $\dot y$ does not change sign is **not** a local extremum.

(a) State how many local extrema $y(t)$ has in $0 < t < 5\pi$.

(b) Give the set of all times at which they occur, as exact expressions in terms of $\pi$, and label each one as a maximum or a minimum.

**Correct Answer:**
**Approach.** The step response satisfies $\dot y(t) = h(t)$, where $h$ is the impulse response. Every local extremum of $y$ is therefore a time where $h$ changes sign.

**Partial fractions.** The denominator factors as $s^3+3s^2+4s+2 = (s+1)(s^2+2s+2)$. Write

$$
G(s) = \frac{A}{s+1} + \frac{Bs + C}{s^2+2s+2}.
$$

- Evaluating at $s = -1$ gives $A = \dfrac{3-6+4}{1-2+2} = 1$.
- Matching the remaining terms: $3s^2+6s+4 - (s^2+2s+2) = 2s^2+4s+2 = 2(s+1)^2 = (Bs+C)(s+1)$. So $B = C = 2$.

This gives

$$
G(s) = \frac{1}{s+1} + \frac{2(s+1)}{(s+1)^2+1}.
$$

**Impulse response.**

$$
h(t) = e^{-t} + 2e^{-t}\cos t = e^{-t}\,(1 + 2\cos t).
$$

Integrating $h$ gives the step response:

$$
y(t) = 2 + e^{-t}(\sin t - \cos t - 1).
$$

**Zeros of $\dot y$.** Since $e^{-t} > 0$, $\dot y = 0$ exactly when $\cos t = -\tfrac12$. This gives two separate families of roots:

- Family 1: $t = \tfrac{2\pi}{3} + 2k\pi$.
- Family 2: $t = \tfrac{4\pi}{3} + 2k\pi$.

Each root is simple because $\tfrac{d}{dt}(1+2\cos t) = -2\sin t \neq 0$ there. So $\dot y$ changes sign at every root, and every root is a strict extremum.

**Maximum or minimum.**

- At $t = 0^+$, $h(0) = 3 > 0$, so $y$ starts out increasing.
- At family 1 roots, $\sin t > 0$, so $1 + 2\cos t$ goes from positive to negative. These are maxima.
- At family 2 roots, $\sin t < 0$, so $1 + 2\cos t$ goes from negative to positive. These are minima.

**Bookkeeping in $(0, 5\pi)$, where $5\pi \approx 15.71$.**

- Family 1: $\tfrac{2\pi}{3}$, $\tfrac{8\pi}{3}$, $\tfrac{14\pi}{3} \approx 14.66$ are inside. The next one, $\tfrac{20\pi}{3}$, is outside. That is 3 maxima.
- Family 2: $\tfrac{4\pi}{3}$, $\tfrac{10\pi}{3}$ are inside. The next one, $\tfrac{16\pi}{3} \approx 16.76$, is outside. That is 2 minima.

**Final result.**

(a) There are **5** local extrema in $0 < t < 5\pi$.

(b) The times are $\left\{\tfrac{2\pi}{3}\ (\max),\ \tfrac{4\pi}{3}\ (\min),\ \tfrac{8\pi}{3}\ (\max),\ \tfrac{10\pi}{3}\ (\min),\ \tfrac{14\pi}{3}\ (\max)\right\}$.

**Topic:**
Step response extrema of third-order system

### R5-082

**Question:**
Consider a unity negative-feedback loop with loop transfer function

$$
L(s) = \frac{100\,(s+1)^2}{s^3\,(s+10)^2}.
$$

The Nyquist curve of $L$ is the image $L(i\omega)$ for $\omega > 0$. In this question, consider only $\omega \in (0, \infty)$. Ignore the mirror-image branch for $\omega < 0$ and any indentation arc around the poles at $s=0$.

A crossing of the negative real axis is a frequency $\omega > 0$ at which $\operatorname{Im} L(i\omega) = 0$ and $\operatorname{Re} L(i\omega) < 0$.

(a) State how many crossings of the negative real axis the curve has for $\omega \in (0,\infty)$.

(b) Give all crossing frequencies as exact expressions.

(c) For each crossing, give the real-axis point $L(i\omega)$ to 4 significant figures.

**Correct Answer:**
**Phase bookkeeping.** For $\omega > 0$ the phase is built from four contributions:

- The triple pole at the origin contributes $-270^\circ$ at every frequency.
- The double zero at $-1$ contributes $+2\arctan\omega$.
- The double pole at $-10$ contributes $-2\arctan(\omega/10)$.
- The gain $100 > 0$ contributes nothing.

So the phase is
$$
\varphi(\omega) = -270^\circ + 2\left[\arctan\omega - \arctan(\omega/10)\right].
$$

The bracketed difference is positive and lies strictly between $0^\circ$ and $90^\circ$. It tends to $0$ both as $\omega \to 0$ and as $\omega \to \infty$. Its maximum is at $\omega = \sqrt{10}$, where it equals about $54.9^\circ$.

So $\varphi$ starts near $-270^\circ$, rises to a maximum of about $-160.2^\circ$, and falls back toward $-270^\circ$. Over its whole range $\varphi \in (-270^\circ, -160.2^\circ]$. This range contains $-180^\circ$ but not $0^\circ$ or $-360^\circ$.

Therefore $\operatorname{Im} L = 0$ only when $\varphi = -180^\circ$, and every such point lies on the negative real axis.

**Crossing condition.** $\varphi = -180^\circ$ requires $\arctan\omega - \arctan(\omega/10) = 45^\circ$. Taking the tangent of both sides gives
$$
\frac{\omega - \omega/10}{1 + \omega^2/10} = 1.
$$
This simplifies to
$$
\omega^2 - 9\omega + 10 = 0,
$$
so
$$
\omega = \frac{9 \mp \sqrt{41}}{2}.
$$
Both roots are positive: $\omega_1 \approx 1.2984$ and $\omega_2 \approx 7.7016$. The phase passes through $-180^\circ$ once on the way up and once on the way down, so there are exactly two crossings.

**Crossing points.** At each crossing, $L(i\omega) = -|L(i\omega)|$, where
$$
|L(i\omega)| = \frac{100\,(1+\omega^2)}{\omega^3\,(100+\omega^2)}.
$$

- At $\omega_1$: $\omega_1^2 = 9\omega_1 - 10 \approx 1.68594$, which gives $L(i\omega_1) \approx -1.20662$.
- At $\omega_2$: $\omega_2^2 \approx 59.3141$, which gives $L(i\omega_2) \approx -0.0828758$.

**Final result.**

(a) The curve crosses the negative real axis exactly **2** times.

(b) The crossing frequencies are $\omega_1 = \dfrac{9-\sqrt{41}}{2}$ and $\omega_2 = \dfrac{9+\sqrt{41}}{2}$.

(c) The crossing points are $L(i\omega_1) \approx -1.207$ and $L(i\omega_2) \approx -0.08288$.

**Topic:**
Nyquist negative real axis crossings

### R5-083

**Question:**
Consider the single-input, single-output plant

$$
\dot x = A x + B u,\qquad y = C x,
$$

with

$$
A=\begin{pmatrix} 1 & 4\\ -1 & -3\end{pmatrix},\qquad B=\begin{pmatrix}0\\ 1\end{pmatrix},\qquad C=\begin{pmatrix}1 & 1\end{pmatrix}.
$$

The loop is closed with static output feedback $u=-k\,y$, where the gain $k$ is a real number. Negative feedback is already built into the minus sign; $k$ itself may be positive, zero or negative. The closed-loop system matrix is $A_{cl}(k)=A-kBC$.

Call $A_{cl}(k)$ *real-diagonalizable* if there is a real invertible $2\times 2$ matrix $T$ such that $T^{-1}A_{cl}(k)\,T$ is a real diagonal matrix.

Determine the set of **all** real $k$ for which $A_{cl}(k)$ is real-diagonalizable. Give the answer as an exact set, written as a union of intervals with exact endpoints. State explicitly whether each endpoint is included.

**Correct Answer:**
**Closed-loop matrix.**
$BC=\begin{pmatrix}0&0\\1&1\end{pmatrix}$, so

$$
A_{cl}(k)=\begin{pmatrix}1 & 4\\ -1-k & -3-k\end{pmatrix}.
$$

**Characteristic polynomial.**
- $\operatorname{tr}A_{cl}=-2-k$
- $\det A_{cl}=(1)(-3-k)-4(-1-k)=1+3k$

So $\lambda^2+(2+k)\lambda+(1+3k)=0$.

**Discriminant.**
$\Delta(k)=(2+k)^2-4(1+3k)=k^2-8k=k(k-8)$.

**Criterion for a real $2\times2$ matrix to be real-diagonalizable.** One of the following must hold:
- the eigenvalues are real and distinct ($\Delta>0$), or
- the eigenvalue is real and repeated ($\Delta=0$) and the matrix is a scalar multiple of the identity.

If $\Delta<0$ the eigenvalues are complex, so no real diagonal form exists.

**Interior.**
- $\Delta>0 \iff k<0$ or $k>8$, so these values are included.
- $0<k<8$ gives $\Delta<0$ and complex eigenvalues, so these values are excluded.

**Endpoints.** In both cases $\Delta=0$ and $A_{cl}$ is not scalar, because the $(1,2)$ entry is $4\neq 0$.
- $k=0$: $A_{cl}=A$, with double eigenvalue $-1$. $A+I=\begin{pmatrix}2&4\\-1&-2\end{pmatrix}$ has rank 1, so there is only one independent eigenvector. This is a Jordan block, not diagonalizable, so $k=0$ is excluded.
- $k=8$: $A_{cl}=\begin{pmatrix}1&4\\-9&-11\end{pmatrix}$, with trace $-10$, determinant $25$, and double eigenvalue $-5$. $A_{cl}+5I=\begin{pmatrix}6&4\\-9&-6\end{pmatrix}$ has rank 1. This is a Jordan block, not diagonalizable, so $k=8$ is excluded.

Result:

$$
\{k\in\mathbb R : A_{cl}(k)\text{ real-diagonalizable}\}=(-\infty,\,0)\,\cup\,(8,\,\infty),
$$

with both endpoints $k=0$ and $k=8$ excluded.

**Topic:**
Diagonalizability range of output-feedback gain

### R5-084

**Question:**
A plant is a series connection of two blocks. The input $u$ drives block 1, block 1's output drives block 2, and block 2's output is the plant output $y$:

$$
G_1(s)=\frac{1}{s+2},\qquad G_2(s)=\frac{(s+2)(s+10)}{(s+1)(s+3)}.
$$

Each block is implemented separately by its own minimal state-space realization: order 1 for $G_1$ and order 2 for $G_2$. The plant therefore has 3 states.

The plant is controlled by a PID controller with a first-order filter on the derivative term:

$$
C(s)=k_p+\frac{k_i}{s}+\frac{k_d\,s}{1+T_f s},\qquad T_f=0.1,
$$

with gains tied to a single tuning parameter $K>0$:

$$
k_p=0.46K,\qquad k_i=0.4K,\qquad k_d=0.054K.
$$

The controller is implemented by a minimal state-space realization of order 2, one integrator state and one derivative-filter state. The loop uses negative unity feedback: $u=C(s)\,(r-y)$.

The closed-loop poles are the eigenvalues of the 5-state closed-loop system matrix. Counted with multiplicity, how many of these 5 closed-loop poles are the same for every $K>0$? Give this count as an integer, and give the set of all such fixed pole locations as exact numbers.

**Correct Answer:**
**1. Controller in factored form.**
Put $C(s)$ over the common denominator $s(s+10)$, using $\frac{k_d s}{1+0.1s}=\frac{10k_d s}{s+10}$:

$$
C(s)=\frac{(k_p+10k_d)s^2+(10k_p+k_i)s+10k_i}{s(s+10)}.
$$

Substitute the gains:
- $k_p+10k_d=0.46K+0.54K=K$
- $10k_p+k_i=4.6K+0.4K=5K$
- $10k_i=4K$

So

$$
C(s)=\frac{K(s^2+5s+4)}{s(s+10)}=\frac{K(s+1)(s+4)}{s(s+10)}.
$$

The controller poles are $0$ and $-10$; its zeros are $-1$ and $-4$.

**2. Plant.**
The pole of $G_1$ at $-2$ is cancelled by the zero of $G_2$ at $-2$. In this series realization that mode is unobservable from $y$. It is therefore an eigenvalue of the closed-loop matrix for every controller (contribution 1: $s=-2$).

The input-output plant is

$$
P(s)=\frac{s+10}{(s+1)(s+3)}.
$$

**3. Cancellations between plant and controller.**
- The controller zero at $-1$ cancels the plant pole at $-1$. That plant mode is not affected by feedback, so $s=-1$ is a fixed closed-loop pole (contribution 2).
- The plant zero at $-10$ cancels the controller (filter) pole at $-10$. That controller mode is also fixed, so $s=-10$ is a fixed closed-loop pole (contribution 3).

**4. Full characteristic polynomial.**
Take the product of all open-loop denominators, plus the numerators, keeping the cancelled factors:

$$
(s+2)\big[(s+1)(s+3)\,s(s+10)+K(s+10)(s+1)(s+4)\big]=(s+2)(s+1)(s+10)\big[s^2+(3+K)s+4K\big].
$$

This has degree $5$, which matches the 5 states.

**5. The remaining factor has no fixed root.**
Suppose $s^2+(3+K)s+4K=0$ for every $K$. Then both $r^2+3r=0$ and $r+4=0$ must hold. But $r=-4$ gives $16-12=4\neq 0$, so no root of the quadratic is fixed. Its two roots move with $K$.

**Result.** Exactly **3** closed-loop poles are fixed for all $K>0$, at $\{-1,\,-2,\,-10\}$.

**Topic:**
Fixed closed-loop poles from pole-zero cancellation

### R5-086

**Question:**
A cascade control system is built from three blocks, all in transfer-function form with Laplace variable $s$ and time in seconds.

- **Fast actuator.** Input $u(t)$, output $w(t)$: $W(s) = \dfrac{1}{0.1s+1}\,U(s)$.
- **Inner loop.** It measures $w$ and applies proportional control $u = k_a\,(v - w)$ with $k_a = 4$. Here $v(t)$ is the inner-loop setpoint, produced by the outer controller. Feedback is negative.
- **Slow plant.** Input $w$, output $y$: $Y(s) = \dfrac{1}{2s+1}\,W(s)$.
- **Outer loop.** It measures $y$ and computes the error $e = r - y$, where $r$ is the reference. Feedback is negative and unity. A PI controller then sets
$$
V(s) = \left(K_p + \frac{K_i}{s}\right)E(s).
$$
$K_p$ and $K_i$ are real constants, and either may be zero or negative.

The overall closed-loop system, from $r$ to $y$, is called asymptotically stable if every root of its characteristic polynomial has strictly negative real part. The characteristic polynomial is the one obtained after clearing all denominators, with no cancellations.

Determine the set of **all** real pairs $(K_p, K_i)$ for which the overall closed-loop system is asymptotically stable. Give the answer as an exact set of inequalities in $K_p$ and $K_i$, with numerical constants as exact decimals or fractions.

**Correct Answer:**
**Inner loop.** The actuator is $G_a = 1/(0.1s+1)$ under proportional gain $k_a = 4$ with negative feedback:
$$
\frac{W}{V} = \frac{4/(0.1s+1)}{1 + 4/(0.1s+1)} = \frac{4}{0.1s+5} = \frac{0.8}{0.02s+1}.
$$
Its pole at $s = -50$ is stable.

**Outer loop.** The loop transfer function is
$$
L(s) = \frac{K_p s + K_i}{s}\cdot\frac{0.8}{0.02s+1}\cdot\frac{1}{2s+1}.
$$
The characteristic polynomial is $s(0.02s+1)(2s+1) + 0.8(K_p s + K_i)$. Since $(0.02s+1)(2s+1) = 0.04s^2 + 2.02s + 1$, this becomes
$$
p(s) = 0.04s^3 + 2.02s^2 + (1+0.8K_p)s + 0.8K_i.
$$
Clearing the inner-loop denominator in its unnormalised form $0.1s+5$ instead gives $5\,p(s)$, which has the same roots.

**Routh–Hurwitz for a cubic** $a_3s^3 + a_2s^2 + a_1s + a_0$ with $a_3 > 0$: all roots lie in the open left half-plane if and only if $a_2 > 0$, $a_1 > 0$, $a_0 > 0$ and $a_2a_1 > a_3a_0$.

- $a_2 = 2.02 > 0$ always holds.
- $a_0 = 0.8K_i > 0$ gives $K_i > 0$.
- $a_1 = 1 + 0.8K_p > 0$ gives $K_p > -1.25$.
- $a_2a_1 > a_3a_0$ means $2.02(1 + 0.8K_p) > 0.032K_i$, which gives $K_i < 63.125(1 + 0.8K_p) = 63.125 + 50.5K_p$.

The last two conditions together imply $63.125 + 50.5K_p > 0$, so $K_p > -1.25$ follows automatically and is not a separate constraint.

On the boundary $K_i = 63.125 + 50.5K_p$ (with $K_p > -1.25$), there is a pair of imaginary-axis roots at $s = \pm j\sqrt{(1+0.8K_p)/0.04}$. On $K_i = 0$ there is a root at $s = 0$. Both boundaries are therefore excluded.

The set is not a single interval for one gain. It is an unbounded wedge in the $(K_p, K_i)$ plane that also includes negative $K_p$ down to $-1.25$.

Final result:
$$
\{(K_p, K_i)\in\mathbb{R}^2 : 0 < K_i < 63.125 + 50.5K_p\}.
$$
Equivalently: $K_p > -1.25$ and $0 < K_i < \tfrac{505}{8} + \tfrac{101}{2}K_p$.

**Topic:**
Cascade PI stability region in gain plane

### R5-087

**Question:**
A plant has output $y$, control input $u$ and a measurable disturbance $d$:

$$
Y(s) = P(s)\,U(s) + P_d(s)\,D(s), \qquad P(s) = \frac{2}{(s+1)(s+4)}, \qquad P_d(s) = \frac{3}{s+2}.
$$

The loop uses negative-feedback proportional control plus feedforward from the measured disturbance. With the reference set to zero:

$$
U(s) = -C(s)\,Y(s) - F(s)\,D(s), \qquad C(s) = 5.
$$

The feedforward filter is a first-order lead–lag

$$
F(s) = K\,\frac{T_1 s + 1}{T_2 s + 1},
$$

with real parameters $K$, $T_1$, $T_2$.

Choose $K$, $T_1$, $T_2$ so that the closed-loop transfer function from $d$ to $y$ is exactly zero at $s = 0$ (steady state) and at $s = j\omega_0$ with $\omega_0 = 1$ rad/s. In other words, both a constant disturbance and a sinusoidal disturbance at $1$ rad/s have no effect on $y$ in steady state.

Give exact values (integers or fractions) of $K$, $T_1$ and $T_2$. Then confirm that the resulting $F(s)$ is stable.

**Correct Answer:**
**Disturbance-to-output transfer function**

Substitute $U = -CY - FD$ into $Y = PU + P_dD$:

$$
Y(1 + PC) = (P_d - PF)\,D \quad\Rightarrow\quad \frac{Y}{D} = \frac{P_d - PF}{1 + PC}.
$$

At points where $1 + PC \neq 0$, this is zero exactly when $F = P_d/P =: G$. The controller $C$ therefore plays no role in the conditions.

$$
G(s) = \frac{3}{s+2}\cdot\frac{(s+1)(s+4)}{2} = \frac{3(s+1)(s+4)}{2(s+2)}.
$$

**Steady state ($s = 0$)**

$F(0) = K$ and $G(0) = \dfrac{3\cdot 1\cdot 4}{2\cdot 2} = 3$, so $K = 3$.

**Frequency $\omega_0 = 1$ ($s = j$)**

First evaluate $G(j)$:

- $(1+j)(4+j) = 3 + 5j$
- $\dfrac{3+5j}{2+j} = \dfrac{(3+5j)(2-j)}{5} = \dfrac{11+7j}{5}$
- $G(j) = \dfrac{3}{2}\cdot\dfrac{11+7j}{5} = 3.3 + 2.1j$

Divide by $K$: $z = G(j)/K = 1.1 + 0.7j$.

The condition is $\dfrac{1 + jT_1}{1 + jT_2} = z$, which gives $1 + jT_1 = (1.1 + 0.7j)(1 + jT_2) = (1.1 - 0.7T_2) + j(0.7 + 1.1T_2)$.

- Real part: $1 = 1.1 - 0.7T_2$, so $T_2 = \dfrac{0.1}{0.7} = \dfrac{1}{7}$.
- Imaginary part: $T_1 = 0.7 + 1.1\cdot\dfrac{1}{7} = \dfrac{4.9 + 1.1}{7} = \dfrac{6}{7}$.

The equations are linear in $T_1$ and $T_2$ once $K$ is fixed, so the solution is unique.

**Check of the closed loop and of $F$**

$1 + PC = 1 + \dfrac{10}{(s+1)(s+4)}$ is finite and nonzero at $s = 0$ (value $3.5$) and at $s = j$, so the zeros of $Y/D$ are genuine. $F(s) = \dfrac{3(6s+7)}{s+7}$ has its pole at $s = -7$, so it is stable.

**Final result:** $K = 3$, $T_1 = \dfrac{6}{7}$, $T_2 = \dfrac{1}{7}$, i.e. $F(s) = \dfrac{3\left(\tfrac{6}{7}s + 1\right)}{\tfrac{1}{7}s + 1} = \dfrac{3(6s+7)}{s+7}$, which is stable.

**Topic:**
Feedforward cancellation at DC and one frequency

### R5-088

**Question:**
A stable first-order plant has transfer function

$$
P(s) = \frac{4}{5s+1},
$$

with time in seconds. The plant is controlled by internal model control (IMC) with a perfect plant model. The IMC controller is

$$
Q(s) = \frac{F(s)}{P(s)}, \qquad F(s) = \frac{\beta s + 1}{(\lambda s + 1)^2},
$$

where $\lambda > 0$ is the filter time constant and $\beta$ is a real number that depends on $\lambda$. The value of $\beta$ is fixed by one requirement: $1 - P(s)Q(s) = 1 - F(s)$ must equal zero at $s = -1/5$. This makes the slow plant pole disappear from the closed-loop response to input disturbances.

The IMC scheme is equivalent to a standard unity negative-feedback loop. In that loop the control law is $u = C(s)\,(r - y)$ and

$$
C(s) = \frac{Q(s)}{1 - P(s)Q(s)}.
$$

Write $C(s)$ in parallel PID form, $C(s) = K_p + \dfrac{K_i}{s} + K_d s$.

(a) Find $\beta$ as an exact expression in $\lambda$.

(b) Find $K_p$, $K_i$ and $K_d$ as exact expressions in $\lambda$. The expression for $C(s)$ must be exact, with no approximation.

(c) Find the set of all $\lambda > 0$ for which $K_p > 0$ and $K_i > 0$ both hold strictly. Give it as an interval, and state explicitly whether each endpoint is included.

**Correct Answer:**
**(a) Finding $\beta$**

We need $F(-1/5) = 1$, which means $(1 - \lambda/5)^2 = 1 - \beta/5$. Solving for $\beta$:

$$
\beta = 5\left[1 - \left(1 - \tfrac{\lambda}{5}\right)^2\right] = 2\lambda - \frac{\lambda^2}{5}.
$$

**(b) The gains**

Start from the controller:

$$
C = \frac{F/P}{1-F} = \frac{(5s+1)(\beta s+1)}{4\left[(\lambda s+1)^2 - (\beta s+1)\right]}.
$$

Expand the bracket in the denominator:

$$
(\lambda s+1)^2 - (\beta s+1) = s\,(\lambda^2 s + 2\lambda - \beta).
$$

From part (a), $2\lambda - \beta = \lambda^2/5$, so the bracket becomes

$$
s\,\lambda^2\left(s + \tfrac{1}{5}\right) = \frac{\lambda^2 s\,(5s+1)}{5}.
$$

The factor $(5s+1)$ cancels, leaving

$$
C(s) = \frac{5(\beta s + 1)}{4\lambda^2 s} = \frac{5\beta}{4\lambda^2} + \frac{5}{4\lambda^2 s}.
$$

Substituting $\beta$ gives

$$
K_p = \frac{5(2\lambda - \lambda^2/5)}{4\lambda^2} = \frac{10 - \lambda}{4\lambda}, \qquad K_i = \frac{5}{4\lambda^2}, \qquad K_d = 0.
$$

The equivalent controller is therefore exactly a PI controller.

Check at $\lambda = 5$: here $\beta = 5$ and $F = 1/(5s+1)$. Then $C = (5s+1)/(20s) = 0.25 + 0.05/s$, which matches the formulas.

**(c) Range of $\lambda$**

- $K_i = 5/(4\lambda^2) > 0$ for every $\lambda > 0$.
- $K_p = (10-\lambda)/(4\lambda) > 0$ holds exactly when $\lambda < 10$.
- At $\lambda = 10$, $K_p = 0$ and $C(s) = 1/(80s)$ is pure integral action, so the strict inequality fails there.
- For $\lambda > 10$, $K_p < 0$.
- The left endpoint $\lambda = 0$ is excluded because $\lambda > 0$ is required.

Final result:
$\beta = 2\lambda - \lambda^2/5$, $K_p = \dfrac{10-\lambda}{4\lambda}$, $K_i = \dfrac{5}{4\lambda^2}$, $K_d = 0$.
Both gains are strictly positive exactly for $\lambda \in (0, 10)$, the open interval, with both endpoints excluded.

**Topic:**
IMC-PI gains and positivity range

### R5-089

**Question:**
A steady-state (DC) test of a two-input, two-output process gave the gains in the table below. Inputs are $u_1, u_2$ and outputs are $y_1, y_2$, all as deviation variables. **Orientation convention:** each row is an input and each column is an output. The entry in row $u_i$, column $y_j$ is the steady-state change in $y_j$ per unit step change in $u_i$, with the other input held at zero.

```
            y1      y2
   u1      1.5    -2.0
   u2      4.0     1.0
```

Write the plant as $y = G(0)\,u$ with $y = (y_1, y_2)^T$, $u = (u_1, u_2)^T$, and $G_{ij}(0)$ = gain from $u_j$ to $y_i$. Define the relative gain array (RGA) as $\Lambda = G(0) \circ \left(G(0)^{-1}\right)^T$, where $\circ$ is the element-wise product. Thus $\lambda_{ij}$ is the relative gain for pairing output $y_i$ with input $u_j$.

**Pairing rule:** among the two possible one-to-one pairings, use only one whose paired relative gains are all positive. If both qualify, choose the one whose paired relative gains are closest to 1.

Each loop of the chosen pairing will use a pure integral controller $u_{\text{paired}}(t) = k \int_0^t \big(r(\tau) - y(\tau)\big)\,d\tau$, which is negative feedback with error $r - y$. For the sign question, treat each loop alone as the static gain from its input to its output, with the other loop open.

Give:
(a) all four RGA entries $\lambda_{11}, \lambda_{12}, \lambda_{21}, \lambda_{22}$ as exact fractions;
(b) the recommended pairing as a set of (output, input) pairs;
(c) for each loop of that pairing, the sign of $k$ (positive or negative) that makes that single loop stable.

**Correct Answer:**
**Building $G(0)$.** Rows of the table are inputs, so the table is the transpose of $G(0)$:

$G_{11} = 1.5$ ($u_1\to y_1$), $G_{12} = 4.0$ ($u_2\to y_1$), $G_{21} = -2.0$ ($u_1\to y_2$), $G_{22} = 1.0$ ($u_2\to y_2$).

$$
G(0) = \begin{pmatrix} 1.5 & 4.0 \\ -2.0 & 1.0 \end{pmatrix}, \qquad \det G(0) = 1.5 - (4)(-2) = 9.5.
$$

**(a) RGA.** For a $2\times 2$ plant, $\lambda_{11} = \dfrac{G_{11}G_{22}}{G_{11}G_{22} - G_{12}G_{21}} = \dfrac{1.5}{9.5} = \dfrac{3}{19}$. The rows and columns of $\Lambda$ each sum to 1, so:

$$
\lambda_{11} = \lambda_{22} = \tfrac{3}{19}, \qquad \lambda_{12} = \lambda_{21} = \tfrac{16}{19}.
$$

**(b) Pairing.** Both pairings have positive relative gains.
- The diagonal pairing ($y_1$–$u_1$, $y_2$–$u_2$) has $3/19 \approx 0.158$.
- The off-diagonal pairing has $16/19 \approx 0.842$, which is much closer to 1.

Recommended pairing: $\{(y_1, u_2),\ (y_2, u_1)\}$.

**(c) Integral gain signs.** A single loop with static gain $g$ and $u = k\int (r-y)$ gives $\dot u = k(r - g u)$. Its pole is at $-kg$, so the loop is stable iff $kg > 0$.
- Loop $y_1$–$u_2$: $g = G_{12} = 4.0 > 0$, so $k > 0$.
- Loop $y_2$–$u_1$: $g = G_{21} = -2.0 < 0$, so $k < 0$.

Reading the table with the wrong orientation would swap these two signs.

As a consistency check, take $k_{y_1} = 1$ and $k_{y_2} = -1$ with both loops closed. The matrix $\mathrm{diag}(k)\,G_p = \begin{pmatrix}4 & 1.5\\ -1 & 2\end{pmatrix}$ has trace 6 and determinant 9.5, so it is stable. The Niederlinski index is $9.5/8 > 0$.

Final result:
- $\lambda_{11} = \lambda_{22} = 3/19$, and $\lambda_{12} = \lambda_{21} = 16/19$.
- Pairing: $\{(y_1,u_2),(y_2,u_1)\}$.
- Integral gain for the $y_1$–$u_2$ loop: positive.
- Integral gain for the $y_2$–$u_1$ loop: negative.

**Topic:**
RGA pairing and loop gain signs

### R5-090

**Question:**
A two-input, two-output plant has the steady-state (DC) gain matrix

$G(0) = \begin{bmatrix} 4 & -1 \\ 3 & 2 \end{bmatrix}$, so that $y = G(0)\,u$ at steady state, with $y = [y_1, y_2]^T$ and $u = [u_1, u_2]^T$.

A static decoupler $D$ is placed **between the controller and the plant**: the controller outputs $v = [v_1, v_2]^T$, and the plant input is $u = D\,v$. The steady-state map from $v$ to $y$ is therefore $G(0)\,D$. Note the order: this is $G(0)\,D$ (decoupler on the plant input side), not $D\,G(0)$.

The decoupler has **unit diagonal**:

$D = \begin{bmatrix} 1 & d_{12} \\ d_{21} & 1 \end{bmatrix}$,

and is chosen so that $G(0)\,D$ is exactly diagonal. In other words, both off-diagonal entries of $G(0)\,D$ are zero.

Find the exact values (as fractions) of:
1. $d_{12}$ and $d_{21}$;
2. both diagonal entries of the decoupled DC gain matrix $G(0)\,D$, that is, its $(1,1)$ and $(2,2)$ entries.

**Correct Answer:**
Write $G(0) = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ with $a=4$, $b=-1$, $c=3$, $d=2$. Then

$G(0)D = \begin{bmatrix} a + b\,d_{21} & a\,d_{12} + b \\ c + d\,d_{21} & c\,d_{12} + d \end{bmatrix}$.

Off-diagonal entries set to zero:
- $(1,2)$ entry: $a\,d_{12} + b = 0$, so $d_{12} = -b/a = 1/4$.
- $(2,1)$ entry: $c + d\,d_{21} = 0$, so $d_{21} = -c/d = -3/2$.

Diagonal entries of the decoupled gain:
- $(1,1)$: $a + b\,d_{21} = 4 + (-1)(-3/2) = 11/2$, which equals $\det G(0)/d = 11/2$.
- $(2,2)$: $c\,d_{12} + d = 3/4 + 2 = 11/4$, which equals $\det G(0)/a = 11/4$.

Here $\det G(0) = 8 + 3 = 11$.

**Common trap.** Placing the decoupler on the output side, $D\,G(0)$, gives different values: $d_{12} = -b/d = 1/2$ and $d_{21} = -c/a = -3/4$. Those are not the answer to the question as posed.

**Final result:** $d_{12} = \tfrac{1}{4}$ and $d_{21} = -\tfrac{3}{2}$, giving $G(0)D = \mathrm{diag}\!\left(\tfrac{11}{2},\ \tfrac{11}{4}\right)$.

**Topic:**
Static decoupler with unit diagonal

### R5-091

**Question:**
A lightly damped structural mode is modelled by the nominal plant

$$
P(s) = \frac{100}{s^2 + 0.4\,s + 100},
$$

which has natural frequency $10$ rad/s and damping ratio $0.02$. A notch filter is placed in series with the plant:

$$
N(s) = \frac{s^2 + \beta_1 s + \beta_0}{s^2 + 10\,s + 100},
$$

where $\beta_1$ and $\beta_0$ are real constants still to be chosen. The notch denominator is fixed as given.

(a) Find the exact values of $\beta_1$ and $\beta_0$ for which $N(s)P(s) = \dfrac{100}{s^2+10s+100}$ holds identically in $s$.

(b) Keep the $\beta_1, \beta_0$ from part (a). Suppose the true mode frequency differs from its nominal value by a factor $r>0$, with the damping ratio unchanged. The actual plant is then

$$
P_r(s) = \frac{100\,r^2}{s^2 + 0.4\,r\,s + 100\,r^2}.
$$

Define the residual peak magnitude as the gain of the series connection evaluated at the actual mode frequency $\omega = 10r$:

$$
M(r) = \left| N(j10r)\,P_r(j10r) \right|.
$$

Find **all** $r>0$ for which $M(r) \geq 3$. Give the answer as a set (a union of intervals) with exact closed-form endpoints.

(c) Define the residual phase deviation

$$
\varphi(r) = \angle\big(N(j10r)P_r(j10r)\big) + 90^\circ,
$$

wrapped into $(-180^\circ, 180^\circ]$. With this definition $\varphi(1)=0$. Decide whether $\varphi(r)$ is positive (phase lead) or negative (phase lag) for each of the two 10% shifts, $r = 1.1$ and $r = 0.9$.

Report the answer as: exact $\beta_1, \beta_0$; the set from (b) with exact endpoints; and the sign of $\varphi(1.1)$ and of $\varphi(0.9)$.

**Correct Answer:**
**(a) Notch parameters.**

$N(s)P(s) = \dfrac{100\,(s^2+\beta_1 s+\beta_0)}{(s^2+10s+100)(s^2+0.4s+100)}$.

This equals $100/(s^2+10s+100)$ identically if and only if $s^2+\beta_1 s+\beta_0 = s^2+0.4s+100$. Hence $\beta_1 = 0.4$ and $\beta_0 = 100$. The notch zeros sit exactly on the plant poles (frequency 10, damping 0.02), and the notch poles have damping 0.5.

**(b) Residual peak magnitude.**

Let $\omega = 10r$.

- Plant at its own resonance: $P_r(j10r) = \dfrac{100r^2}{-100r^2 + j4r^2 + 100r^2} = \dfrac{25}{j} = -25j$, so $|P_r| = 25$ and $\angle P_r = -90^\circ$.
- Notch: $N(j10r) = \dfrac{100(1-r^2) + j4r}{100(1-r^2) + j100r} = \dfrac{(1-r^2) + j0.04r}{(1-r^2) + jr}$.

Therefore

$$
M(r) = 25\sqrt{\frac{(1-r^2)^2 + 0.0016r^2}{(1-r^2)^2 + r^2}}.
$$

The condition $M \geq 3$ becomes

$$
(1-r^2)^2 + 0.0016r^2 \geq 0.0144\left[(1-r^2)^2 + r^2\right].
$$

Rearranging gives $0.9856(1-r^2)^2 \geq 0.0128\,r^2$, i.e.

$$
\left(\frac{1-r^2}{r}\right)^2 \geq \frac{0.0128}{0.9856} = \frac{1}{77}.
$$

So we need $\left|r - \frac{1}{r}\right| \geq \frac{1}{\sqrt{77}}$. Since $r - 1/r$ is increasing on $r>0$, there are two branches:

- Upper branch: $r - 1/r \geq 1/\sqrt{77}$ gives $r \geq \dfrac{1+\sqrt{309}}{2\sqrt{77}}$, using $\left(1/\sqrt{77}\right)^2 + 4 = 309/77$.
- Lower branch: $r - 1/r \leq -1/\sqrt{77}$ gives $r \leq \dfrac{\sqrt{309}-1}{2\sqrt{77}}$.

The two endpoints are reciprocals. Numerically they are $\approx 0.94464$ and $1.05860$.

Sanity checks:
- $M(1) = 25 \cdot 0.04 = 1 < 3$, so $r=1$ is correctly excluded.
- $M \to 25$ as $r \to 0$ or $r \to \infty$, so both outer regions are included.

A shift in *either* direction of more than about 5.5% gives a residual peak of at least 3. Both $r=0.9$ and $r=1.1$ lie in the set.

**(c) Residual phase sign.**

Since $\angle P_r(j10r) = -90^\circ$, we have $\varphi(r) = \angle N(j10r) = \operatorname{atan2}(0.04r,\,1-r^2) - \operatorname{atan2}(r,\,1-r^2)$.

- **$r = 1.1$:** Here $1-r^2 = -0.21$, so both angles lie in the second quadrant.
  $\varphi = \left[\pi - \arctan\frac{0.044}{0.21}\right] - \left[\pi - \arctan\frac{1.1}{0.21}\right] = 1.3822 - 0.2065 \approx +1.1756$ rad $\approx +67.4^\circ$.
  This is **positive (lead)**: the mode moved above the notch zeros, so the zero pair now comes before the pole pair in frequency.
- **$r = 0.9$:** Here $1-r^2 = 0.19$, so both angles lie in the first quadrant.
  $\varphi = \arctan\frac{0.036}{0.19} - \arctan\frac{0.9}{0.19} = 0.1873 - 1.3627 \approx -1.1755$ rad $\approx -67.35^\circ$.
  This is **negative (lag)**.

Final result:
- $\beta_1 = 0.4$, $\beta_0 = 100$.
- $\{\,r>0 : M(r) \geq 3\,\} = \left(0,\ \dfrac{\sqrt{309}-1}{2\sqrt{77}}\right] \cup \left[\dfrac{\sqrt{309}+1}{2\sqrt{77}},\ \infty\right)$, approximately $(0, 0.94464] \cup [1.05860, \infty)$.
- $\varphi(1.1) > 0$ (phase lead) and $\varphi(0.9) < 0$ (phase lag).

**Topic:**
Notch cancellation of lightly damped mode

### R5-092

**Question:**
Consider the unity negative-feedback loop with loop transfer function

$$
L(s) = \frac{2}{s(s+1)}.
$$

Define the sensitivity function $S(s) = \dfrac{1}{1+L(s)}$ and the complementary sensitivity function $T(s) = \dfrac{L(s)}{1+L(s)}$. The closed loop is stable. Define

- the sensitivity peak $M_s = \sup_{\omega \geq 0} |S(i\omega)|$, and
- the complementary sensitivity peak $M_t = \sup_{\omega \geq 0} |T(i\omega)|$.

Note that $M_s$ is the peak of the sensitivity function. It is not the peak of $|L(i\omega)|$, and it is not the closed-loop resonance peak $M_t$.

For any stable loop, the gain margin $g_m$ satisfies two guaranteed lower bounds:

$$
g_m \geq B_S := \frac{M_s}{M_s - 1}, \qquad g_m \geq B_T := 1 + \frac{1}{M_t}.
$$

(a) Give $M_s$ and $M_t$ as exact closed-form expressions.

(b) Give $B_S$ and $B_T$ as decimals to 4 significant figures.

(c) State which of the two bounds is larger, $B_S$ or $B_T$. The larger one is the tighter guaranteed lower bound on $g_m$.

**Correct Answer:**
**Complementary sensitivity.** 

$T(s) = \dfrac{2}{s^2 + s + 2}$.

This is a standard second-order system with $\omega_n^2 = 2$ and $2\zeta\omega_n = 1$. So $\zeta = \dfrac{1}{2\sqrt{2}}$ and $\zeta^2 = \tfrac18$.

Since $\zeta < 1/\sqrt{2}$, $|T|$ has an interior peak. It occurs at $\omega^2 = \omega_n^2(1 - 2\zeta^2) = 3/2$. The peak value is

$$
M_t = \frac{1}{2\zeta\sqrt{1-\zeta^2}} = \frac{1}{\frac{1}{\sqrt 2}\cdot\frac{\sqrt 7}{2\sqrt 2}} = \frac{4}{\sqrt 7} \approx 1.5119.
$$

This exceeds $T(0) = 1$, and $|T| \to 0$ as $\omega \to \infty$, so the interior value is the supremum.

**Sensitivity.** 

$S(s) = \dfrac{s(s+1)}{s^2 + s + 2}$. Let $x = \omega^2$. Then

$$
|S(i\omega)|^2 = f(x) = \frac{x(x+1)}{(2-x)^2 + x} = \frac{x^2 + x}{x^2 - 3x + 4}.
$$

Set $f'(x) = 0$:

$$
(2x+1)(x^2 - 3x + 4) - (x^2 + x)(2x - 3) = -4x^2 + 8x + 4 = 0.
$$

This gives $x^2 - 2x - 1 = 0$. The positive root is $x^* = 1 + \sqrt 2$.

Using $x^{*2} = 2x^* + 1$:

- numerator $= 3x^* + 1 = 4 + 3\sqrt2$
- denominator $= 5 - x^* = 4 - \sqrt2$

Therefore

$$
f(x^*) = \frac{4 + 3\sqrt2}{4 - \sqrt2} = \frac{(4+3\sqrt2)(4+\sqrt2)}{14} = \frac{11 + 8\sqrt2}{7} \approx 3.18767.
$$

Compare with the endpoints: $f(0) = 0$ and $f \to 1$ as $x \to \infty$. Since $f(x^*) > 1$, the interior maximum is the supremum:

$$
M_s = \sqrt{\frac{11 + 8\sqrt2}{7}} \approx 1.785406.
$$

**Bounds.**

- $B_S = \dfrac{M_s}{M_s - 1} = \dfrac{1.785406}{0.785406} \approx 2.273226$, which is $2.273$ to 4 s.f.
- $B_T = 1 + \dfrac{\sqrt7}{4} \approx 1.661438$, which is $1.661$ to 4 s.f.

Remark: the actual gain margin is infinite, because the phase of $L$ never reaches $-180^\circ$. Both bounds are therefore satisfied.

Final result:

- (a) $M_s = \sqrt{(11 + 8\sqrt2)/7} \approx 1.785$ and $M_t = 4/\sqrt7 \approx 1.512$.
- (b) $B_S \approx 2.273$ and $B_T \approx 1.661$.
- (c) $B_S$, the bound from the sensitivity peak, is larger and gives the tighter guaranteed lower bound $g_m \geq 2.273$.

**Topic:**
Sensitivity peaks and gain-margin bounds

### R5-093

**Question:**
A unity negative-feedback loop has loop transfer function $L(s)=P(s)C(s)$ and sensitivity function $S(s)=\dfrac{1}{1+L(s)}$. The following is known about $L$:

- $L(s)$ is real-rational with relative degree (number of poles minus number of zeros) equal to $3$.
- After all cancellations, the poles of $L(s)$, counted with multiplicity, are exactly $0,\ 2,\ 1+2j,\ 1-2j,\ -10,\ -10$.
- $L(s)$ has a zero at $s=3$. Its other zeros are in the open left half-plane.
- The closed loop is asymptotically stable.

The design must meet these frequency-domain bounds:

1. Low-frequency performance: $|S(j\omega)| \leq 0.25$ for all $0 \leq \omega \leq 1$ rad/s.
2. Bandwidth restriction: $|L(j\omega)| \leq \frac{1}{4}\left(\frac{10}{\omega}\right)^2$ for all $\omega \geq 10$ rad/s.

Define $M = \max_{1 \leq \omega \leq 10} |S(j\omega)|$.

Use the Bode sensitivity integral. On each band, bound $\ln|S(j\omega)|$ as follows:

- On $[0,1]$, use bound 1.
- On $[1,10]$, use $M$.
- On $[10,\infty)$, use the bound on $|S|$ that follows from bound 2 via the triangle inequality.

Determine the largest lower bound $\underline{M}$ on $M$ that this argument yields. Give $\underline{M}$ as an exact closed-form expression and also as a decimal to 4 significant figures.

**Correct Answer:**
**Bode integral.** $L$ has relative degree $3 \geq 2$ and the closed loop is stable. Therefore
$$
\int_0^\infty \ln|S(j\omega)|\,d\omega=\pi\sum_{\operatorname{Re}p_k>0}\operatorname{Re}p_k .
$$

Only poles with strictly positive real part count. These are $2$ and $1\pm2j$:

- The pole at $0$ has real part zero and contributes nothing.
- The poles at $-10$ are stable and do not count.
- The zero at $3$ does not enter the integral.

So $\sum \operatorname{Re}p_k = 2+1+1 = 4$, and the right-hand side is $4\pi$. Because the relative degree is at least 2, there is no correction term.

**Low band, $[0,1]$.** $\ln|S| \leq \ln 0.25$. The contribution is at most $1\cdot\ln(1/4) = -2\ln 2$. The shared endpoint $\omega=1$ has measure zero and does not matter.

**Middle band, $[1,10]$.** The contribution is at most $9\ln M$.

**Tail, $[10,\infty)$.** Here $|L| \leq a/\omega^2 < 1$ with $a=25$. By the triangle inequality, $|S| \leq 1/(1-|L|) \leq 1/(1-a/\omega^2)$. With $c=10$ and $\sqrt a=5$:
$$
\int_c^\infty -\ln\!\left(1-\tfrac{a}{\omega^2}\right)d\omega = c\ln\!\left(1-\tfrac{a}{c^2}\right)-\sqrt a\ln\frac{c-\sqrt a}{c+\sqrt a}.
$$
This uses the antiderivative $\omega\ln(1-a/\omega^2)-\sqrt a\ln\frac{\omega-\sqrt a}{\omega+\sqrt a}$, which tends to $0$ as $\omega\to\infty$. Evaluating:
$$
10\ln\tfrac34 - 5\ln\tfrac13 = 15\ln3-20\ln2 \approx 2.6162.
$$

**Combine.**
$$
4\pi \leq -2\ln2 + 9\ln M + 15\ln3 - 20\ln2.
$$
Rearranging:
$$
\ln M \geq \frac{4\pi+22\ln2-15\ln3}{9}\approx 1.25960.
$$

Final result:
$$
\underline{M}=2^{22/9}\,3^{-5/3}\,e^{4\pi/9}\approx 3.524
$$

**Topic:**
Bode integral peak sensitivity lower bound

### R5-094

**Question:**
A unity-feedback loop has nominal plant
$$
P(s) = \frac{1}{(s+1)^2}
$$
and a static controller $C(s) = k$, where $k$ is a real gain that may be positive, negative or zero. The loop transfer function is $L(s) = kP(s)$, and the feedback is negative: the closed loop from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

The true plant is uncertain and belongs to the multiplicative uncertainty set
$$
P_\Delta(s) = P(s)\bigl(1 + W(s)\Delta(s)\bigr), \qquad W(s) = 0.5,
$$
where $\Delta(s)$ is any stable, proper transfer function with $\sup_{\omega} |\Delta(j\omega)| \leq 1$.

Use this definition. The loop is **robustly stable** if the closed loop with $C(s)=k$ is internally stable for every $P_\Delta$ in the set. For this class this holds exactly when two conditions are met:
1. The nominal closed loop is stable.
2. $|W(j\omega)T(j\omega)| < 1$ for all $\omega \geq 0$, with strict inequality.

Find the **set of all** real values of $k$ for which the loop is robustly stable. Give the answer as an exact interval or union of intervals, with rational endpoints. Show whether each endpoint is included.

**Correct Answer:**
**Nominal stability.** The closed-loop characteristic polynomial is $s^2 + 2s + 1 + k$. A second-order polynomial is stable when all its coefficients are positive, so the nominal loop is stable if and only if $k > -1$. For $k = 0$ the closed-loop poles are the stable plant poles, and $T = 0$.

**Peak of $|T|$.** The complementary sensitivity is
$$
T(s) = \frac{k}{s^2 + 2s + 1 + k}.
$$
Its squared magnitude is $|T(j\omega)|^2 = k^2 / D(x)$, where $x = \omega^2 \geq 0$ and
$$
D(x) = (1+k-x)^2 + 4x = x^2 - 2(k-1)x + (1+k)^2.
$$

The peak of $|T|$ comes from the smallest value of $D(x)$ over $x \geq 0$. $D$ is a parabola in $x$ with its vertex at $x = k-1$.

- **Case $-1 < k \leq 1$.** The vertex is at $x \leq 0$, so $D$ is increasing on $x \geq 0$. The minimum is $D(0) = (1+k)^2$. The peak is therefore $\sup_\omega |T| = |k|/(1+k)$, reached at $\omega = 0$.
- **Case $k > 1$.** The vertex lies in $x > 0$. The minimum is $D(k-1) = (1+k)^2 - (k-1)^2 = 4k$. The peak is $\sup_\omega |T| = \sqrt{k}/2$, reached at $\omega = \sqrt{k-1}$.

**Robust condition.** The condition is $0.5\,\sup_\omega |T| < 1$. Check it on each sub-range:

- **$-1 < k < 0$:** $0.5(-k) < 1 + k \iff k > -2/3$.
- **$k = 0$:** $WT = 0$, so the condition holds.
- **$0 < k \leq 1$:** $0.5k < 1 + k$ is always true.
- **$k > 1$:** $0.5\sqrt{k}/2 < 1 \iff \sqrt{k} < 4 \iff k < 16$.

**Endpoints.** Both endpoints are excluded.
- At $k = -2/3$, $|WT| = 1$ at $\omega = 0$.
- At $k = 16$, $|WT| = 1$ at $\omega = \sqrt{15}$.

The strict inequality fails at both, so neither is included.

A common error is to consider only $k > 0$, which gives the upper bound alone. The lower bound comes from negative gains (positive feedback), which are still nominally stable for $k > -1$ but are limited by the uncertainty at $\omega = 0$.

Final result:
$$
k \in \left(-\tfrac{2}{3},\; 16\right).
$$
This is a single open interval, with both endpoints excluded.

**Topic:**
Robust gain set, multiplicative uncertainty

### R5-095

**Question:**
A plant with a constant input disturbance is modeled by

$\dot x_1 = x_2,\qquad \dot x_2 = -2x_1 - 3x_2 + 2\,(u + d),\qquad y = x_1,$

where $u$ is the known control input, $y$ is the measured output, and $d$ is an unknown **constant** disturbance. It is expressed in the same units as $u$, so it enters the plant through the same gain of 2.

To estimate $d$, augment the state as $z = (x_1,\ x_2,\ d)^T$ with $\dot d = 0$. Write the augmented model as $\dot z = A_a z + B_a u$, $y = C_a z$. Use the full-order observer

$\dot{\hat z} = A_a \hat z + B_a u + L\,(y - C_a \hat z),\qquad L = (l_1,\ l_2,\ l_3)^T,$

where the third component $\hat z_3 = \hat d$ is the disturbance estimate. Note that the innovation is $y - C_a\hat z$, the measured output minus the predicted output.

Find the observer gain vector $L$ that places all eigenvalues of the estimation-error dynamics matrix $A_a - L C_a$ at $-4$, $-5$ and $-6$. Note that $L$ is the observer gain, not a state-feedback gain for the plant. Also note that $\hat d$ estimates $d$ in input units, not the scaled quantity $2d$.

Give $L$ as an exact integer vector $(l_1, l_2, l_3)$.

**Correct Answer:**
**Augmented model.** The disturbance enters with the same gain as $u$:

$A_a = \begin{pmatrix}0&1&0\\-2&-3&2\\0&0&0\end{pmatrix},\quad B_a = \begin{pmatrix}0\\2\\0\end{pmatrix},\quad C_a = \begin{pmatrix}1&0&0\end{pmatrix}.$

The pair $(A_a, C_a)$ is observable. The observability matrix has rows $(1,0,0)$, $(0,1,0)$ and $(-2,-3,2)$, and its determinant is $2 \neq 0$.

**Error dynamics.** The error is $e = z - \hat z$, which gives $\dot e = (A_a - LC_a)e$ with

$A_a - LC_a = \begin{pmatrix}-l_1&1&0\\-2-l_2&-3&2\\-l_3&0&0\end{pmatrix}.$

**Characteristic polynomial.**

$\det\begin{pmatrix}s+l_1&-1&0\\2+l_2&s+3&-2\\l_3&0&s\end{pmatrix} = (s+l_1)(s^2+3s) + (2+l_2)s + 2l_3$

$= s^3 + (3+l_1)s^2 + (3l_1+2+l_2)s + 2l_3.$

**Desired polynomial.**

$(s+4)(s+5)(s+6) = s^3 + 15s^2 + 74s + 120.$

**Matching coefficients.**
- $s^2$: $3 + l_1 = 15$, so $l_1 = 12$.
- $s^1$: $36 + 2 + l_2 = 74$, so $l_2 = 36$.
- $s^0$: $2l_3 = 120$, so $l_3 = 60$.

A common error is to model the disturbance entering with gain 1, i.e. estimating $2d$ instead of $d$. That would give $l_3 = 120$.

**Final answer:** $L = (12,\ 36,\ 60)^T$.

**Topic:**
Disturbance observer gain for constant input disturbance

### R5-096

**Question:**
Consider the single-input, single-output linear time-invariant system

$$
\dot x = A x + B u,\qquad y = C x,
$$

with state $x \in \mathbb{R}^2$ and

$$
A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix},\qquad B = \begin{bmatrix} 1 \\ p \end{bmatrix},\qquad C = \begin{bmatrix} 1 & p \end{bmatrix},
$$

where $p$ is a real parameter. The actuator and the sensor act on the same combination of states: $C = B^{T}$.

Definitions:
- The eigenvalues of $A$ are the system modes.
- PBH (Popov–Belevitch–Hautus) test: a mode $\lambda$ of $A$ is uncontrollable if $\operatorname{rank}\,[\,\lambda I - A \;\; B\,] < 2$.
- A mode $\lambda$ is unobservable if $\operatorname{rank}\begin{bmatrix} \lambda I - A \\ C \end{bmatrix} < 2$.

Find all real values of $p$ for which the system is not both controllable and observable. Give your answer as a set of exact values. For each value of $p$ in the set, state:
1. which mode ($\lambda = -1$ or $\lambda = -2$) is affected, and
2. whether that mode is uncontrollable or unobservable.

**Correct Answer:**
**Modes.** The characteristic polynomial is $\det(\lambda I - A) = \lambda^2 + 3\lambda + 2 = (\lambda+1)(\lambda+2)$. The modes are therefore $\lambda_1 = -1$ and $\lambda_2 = -2$. They are distinct, so each mode has a one-dimensional eigenspace.

**PBH in eigenvector form.** $\operatorname{rank}[\lambda I - A \;\; B] < 2$ holds exactly when some left eigenvector $w$ satisfies $w^T(\lambda I - A) = 0$ and $w^T B = 0$. Likewise, the observability rank condition fails exactly when some right eigenvector $v$ satisfies $(\lambda I - A)v = 0$ and $Cv = 0$.

**Right eigenvectors.** $(\lambda I - A)v = 0$ gives $v = [1,\ \lambda]^T$.
- $v_1 = [1,\ -1]^T$ for $\lambda = -1$
- $v_2 = [1,\ -2]^T$ for $\lambda = -2$

**Left eigenvectors.** $w^T A = \lambda w^T$ with $w = [w_1, w_2]$ gives $w_1 = (3+\lambda) w_2$.
- $w_1^T = [2,\ 1]$ for $\lambda = -1$. Check: $[2,1]A = [-2,-1]$.
- $w_2^T = [1,\ 1]$ for $\lambda = -2$. Check: $[1,1]A = [-2,-2]$.

**Controllability.**
- $\lambda=-1$: $w_1^T B = 2 + p = 0 \Rightarrow p = -2$.
- $\lambda=-2$: $w_2^T B = 1 + p = 0 \Rightarrow p = -1$.

**Observability.**
- $\lambda=-1$: $C v_1 = 1 - p = 0 \Rightarrow p = 1$.
- $\lambda=-2$: $C v_2 = 1 - 2p = 0 \Rightarrow p = 1/2$.

The four values are distinct, so in each case exactly one mode is lost. The system is never uncontrollable and unobservable at the same time.

**Cross-check with the transfer function.**

$$
G(s) = C(sI-A)^{-1}B = \frac{(1+p^2)s + (3-p)}{(s+1)(s+2)}.
$$

- The zero cancels the pole at $-1$ when $3-p = 1+p^2$, i.e. $p^2 + p - 2 = 0$, giving $p \in \{1, -2\}$.
- The zero cancels the pole at $-2$ when $3-p = 2(1+p^2)$, i.e. $2p^2 + p - 1 = 0$, giving $p \in \{1/2, -1\}$.

This agrees with the PBH results.

**Final result.** The system fails to be controllable and observable exactly for $p \in \{-2,\ -1,\ 1/2,\ 1\}$:
- $p=-2$: mode $\lambda=-1$ is uncontrollable.
- $p=-1$: mode $\lambda=-2$ is uncontrollable.
- $p=1/2$: mode $\lambda=-2$ is unobservable.
- $p=1$: mode $\lambda=-1$ is unobservable.

For every other real $p$ the system is both controllable and observable.

**Topic:**
PBH test: parameter-dependent loss of modes

### R5-098

**Question:**
A continuous-time plant
$$
G_c(s)=\frac{Y(s)}{U(s)}=\frac{1}{s(s+1)}
$$
starts at rest ($y(0)=\dot y(0)=0$). It is driven through a zero-order hold, so $u(t)=u_k$ for $kT\leq t<(k+1)T$. The sampling period is $T=1$ s. The output is sampled at $t=kT$, giving $y_k=y(kT)$.

The loop uses unity negative feedback. The error is $e_k=r_k-y_k$ and the control is $U(z)=D(z)E(z)$. The reference is a unit step: $r(t)=1$ and $r_k=1$ for all $k\geq 0$.

The controller $D(z)$ is the minimal-prototype deadbeat controller. It is defined as the unique $D(z)$ for which the closed-loop pulse transfer function from $r_k$ to $y_k$ is exactly $Y(z)/R(z)=z^{-1}$.

Definition: the continuous output is **ripple-free** if there is a finite $N$ such that $y(t)=1$ for all real $t\geq NT$. Note that this condition is about the continuous signal $y(t)$, not the samples $y_k$.

(a) Find $D(z)$.

(b) Decide whether $y(t)$ is ripple-free, and justify your answer.

(c) Find $\max_{t\geq 0} y(t)$, the maximum of the **continuous** output over all real $t\geq 0$. This is not the maximum of the samples $y_k$. Give it to 4 significant figures.

**Correct Answer:**
**Step 1: ZOH discretization.**

With $T=1$ and $a=e^{-1}$, the ZOH equivalent of $1/(s(s+1))$ is
$$
G(z)=\frac{(T-1+e^{-T})z+(1-e^{-T}-Te^{-T})}{(z-1)(z-e^{-T})}=\frac{e^{-1}z+(1-2e^{-1})}{(z-1)(z-e^{-1})}.
$$

This can be written as $G(z)=K\dfrac{z-b}{(z-1)(z-a)}$, with
- $K=e^{-1}$,
- $a=e^{-1}\approx 0.3679$,
- $b=-(1-2e^{-1})/e^{-1}=2-e\approx-0.7183$.

**Step 2 (a): the controller.**

The target closed loop is $T_{cl}(z)=z^{-1}$. Then
$$
D(z)=\frac{T_{cl}}{G(1-T_{cl})}=\frac{z^{-1}}{G(z)\,(z-1)/z}=\frac{(z-1)(z-a)}{K(z-b)(z-1)}=\frac{e\,(z-e^{-1})}{z-2+e}.
$$

**Step 3 (b): ripple.**

The control sequence is
$$
U(z)=\frac{T_{cl}(z)}{G(z)}R(z)=\frac{z-a}{K(z-b)}.
$$

Expanding this gives
- $u_0=e$,
- $u_k=e\,(b-a)\,b^{k-1}$ for $k\geq1$.

Here $b-a=2-e-e^{-1}\approx-1.0862$, so $u_k\neq0$ for every $k$. The control alternates in sign and decays only geometrically, with ratio $b=2-e$.

The controller cancels the plant zero at $z=2-e$. That zero is a stable but oscillatory zero on the negative real axis. Because of the cancellation, the cancelled mode remains in $u_k$ forever.

A constant $y(t)\equiv1$ on an interval requires $\dot y=0$ there, which in turn requires $u=0$. Since $u_k$ never becomes zero, $y(t)$ keeps oscillating between the samples. The samples satisfy $y_k=1$ for all $k\geq1$, but **$y(t)$ is not ripple-free**.

**Step 4 (c): peak of the continuous output.**

Let $v=\dot y$. On the interval $[k,k+1)$, with $\tau=t-k$:
$$
y=y_k+u_k\tau+(v_k-u_k)(1-e^{-\tau}).
$$

For $k\geq1$, impose $y_k=y_{k+1}=1$. This gives $v_k=-u_k/(e-1)$, so
$$
y(t)-1=u_k\big[\tau-c(1-e^{-\tau})\big],\qquad c=\frac{e}{e-1}.
$$

The bracket is minimized at $\tau^*=\ln c$, where it equals $\ln c-c+1\approx-0.12330<0$. The term $u_k f(\tau^*)$ is therefore positive whenever $u_k<0$. The largest such $|u_k|$ is
$$
|u_1|=e(e+e^{-1}-2)=(e-1)^2.
$$

On $[0,1)$, $y=e(\tau-1+e^{-\tau})$ rises monotonically from 0 to 1. Hence
$$
\max_{t\geq0}y(t)=1+(e-1)^2\Big[\tfrac{1}{e-1}-1+\ln(e-1)\Big]=1+(e-1)-(e-1)^2+(e-1)^2\ln(e-1)\approx1.364048.
$$

This peak occurs at $t=1+\ln\frac{e}{e-1}\approx1.4587$ s. The maximum of the samples is only $1$.

Final result:
- (a) $D(z)=e(z-e^{-1})/(z-2+e)$.
- (b) Not ripple-free, because the cancelled plant zero at $z=2-e$ keeps $u_k\neq0$ for all $k$.
- (c) $\max_{t\geq0}y(t)\approx\mathbf{1.364}$.

**Topic:**
Deadbeat control intersample ripple

### R5-099

**Question:**
A continuous-time plant has transfer function $G(s) = \dfrac{2}{s+1}$. It is controlled by a computer with sampling period $h = \ln 2$ seconds, with a zero-order hold (ZOH) on the plant input and an ideal sampler on the plant output. The discrete-time controller is the PI controller

$$
C(z) = K_p + K_i\,\frac{z}{z-1}, \qquad K_p = 0.8,
$$

acting on the sampled error $e[k] = r[k] - y[k]$. The loop uses negative unity feedback.

Let $P(z)$ be the exact ZOH-equivalent pulse transfer function of $G(s)$. Write $P(z) = n_P(z)/d_P(z)$ and $C(z) = n_C(z)/d_C(z)$ as ratios of polynomials. The closed-loop characteristic polynomial is defined as $d_C(z)\,d_P(z) + n_C(z)\,n_P(z)$, with no pole-zero cancellations performed. The closed loop is called asymptotically stable if every root of this polynomial satisfies $|z| < 1$ strictly.

Find the set of all real values of $K_i$ for which the closed loop is asymptotically stable. Give the answer as an interval with exact endpoints, and state explicitly whether each endpoint is included.

**Correct Answer:**
**ZOH discretization.** For $G(s) = \dfrac{b}{s+a}$ with $a = 1$ and $b = 2$, the ZOH equivalent is

$$
P(z) = \frac{\frac{b}{a}\,(1 - e^{-ah})}{z - e^{-ah}}.
$$

With $h = \ln 2$ we have $e^{-h} = \tfrac12$, so

$$
P(z) = \frac{2\cdot\tfrac12}{z - \tfrac12} = \frac{1}{z - 0.5}.
$$

**Characteristic polynomial.** The polynomial parts are $n_C(z) = (K_p + K_i)z - K_p$, $d_C(z) = z - 1$, $n_P(z) = 1$ and $d_P(z) = z - 0.5$. Then

$$
\chi(z) = (z-1)(z-0.5) + (K_p + K_i)z - K_p = z^2 + (K_p + K_i - 1.5)z + (0.5 - K_p).
$$

With $K_p = 0.8$ this becomes

$$
\chi(z) = z^2 + (K_i - 0.7)z - 0.3.
$$

**Jury conditions for $z^2 + a_1 z + a_0$.** Both roots lie strictly inside the unit circle if and only if $|a_0| < 1$, $\chi(1) > 0$ and $\chi(-1) > 0$.

- $|a_0| = 0.3 < 1$, which holds for every $K_i$.
- $\chi(1) = 1 + (K_i - 0.7) - 0.3 = K_i > 0$.
- $\chi(-1) = 1 - (K_i - 0.7) - 0.3 = 1.4 - K_i > 0$, so $K_i < 1.4$.

**Endpoints.**

- At $K_i = 0$: $\chi(z) = z^2 - 0.7z - 0.3 = (z-1)(z+0.3)$. This has a root at $z = 1$, so the loop is not asymptotically stable. The endpoint is excluded.
- At $K_i = 1.4$: $\chi(z) = z^2 + 0.7z - 0.3 = (z+1)(z-0.3)$. This has a root at $z = -1$, so the endpoint is excluded.

At $K_i = 0.8$ the controller zero cancels the plant pole at $0.5$. The characteristic polynomial is then $(z-0.5)(z+0.6)$, which is stable, so this does not affect the interval.

**Final result:** the closed loop is asymptotically stable exactly for $0 < K_i < 1.4$, i.e. $K_i \in (0,\ 1.4)$. Both endpoints are excluded.

**Topic:**
Discrete PI integral gain stability range

### R5-100

**Question:**
A small aluminium block is temperature-controlled by a Peltier element. Let $y(t)$ be the block temperature minus the constant ambient temperature, in K. Let $u(t)$ be the commanded Peltier power in W. **Positive $u$ removes heat from the block** (cooling), and negative $u$ adds heat.

The block has heat capacity $C_{th} = 400$ J/K. Its thermal resistance to ambient is $R = 0.125$ K/W. The power commanded at time $t$ reaches the block only after a pure transport delay of exactly $\tau = 20$ s. The energy balance is therefore

$$
C_{th}\,\dot y(t) = -\frac{y(t)}{R} - u(t-\tau).
$$

A computer samples $y$ every $h = 10$ s, with $y(k) := y(kh)$. It applies $u$ through a zero-order hold, so $u(t) = u(k)$ for $kh \leq t < (k+1)h$. The loop is a one-degree-of-freedom error feedback

$$
u(k) = C(z)\,[\,r(k) - y(k)\,],
$$

where $r$ is the temperature setpoint (same coordinates as $y$) and $z$ is the forward-shift operator. All signals are zero for $k < 0$.

(a) Derive the exact pulse transfer function $H(z)$ from $u(k)$ to $y(k)$, including the sign.

(b) Find the deadbeat controller $C(z)$. It must have the following property: after a setpoint step $r(k) = r_0$ for $k \geq 0$, of any amplitude $r_0$, the sampled output satisfies $y(k) = r_0$ for all $k \geq N$, with $N$ as small as possible. Give $C(z)$ as an exact rational function of $z$, using $e^{-0.2}$ where needed. Also state the minimal $N$.

(c) For a setpoint step $r_0 = 2$ K, give the first control sample $u(0)$ in W to 4 significant figures.

**Correct Answer:**
**(a) Pulse transfer function.**

The time constant is $RC_{th} = 0.125 \cdot 400 = 50$ s. Divide the energy balance by $C_{th}$:

$$
\dot y = -\frac{1}{50}y - \frac{1}{400}u(t-20).
$$

The delay is $20$ s $= 2h$. Therefore, over $kh \leq t < (k+1)h$ the delayed input is the constant $u(k-2)$.

Integrate the first-order system exactly over one sampling interval:

$$
y(k+1) = a\,y(k) - b\,u(k-2),
$$

with
- $a = e^{-h/(RC_{th})} = e^{-0.2}$,
- $b = R(1-a) = 0.125(1-e^{-0.2}) \approx 0.0226587$.

Take the z-transform:

$$
H(z) = \frac{-b}{z^2(z-a)} = -\frac{0.125(1-e^{-0.2})}{z^2(z-e^{-0.2})}.
$$

**(b) Deadbeat controller.**

From the recursion, $y(1)$ and $y(2)$ do not depend on any control action, so both are 0. The first sample that $u(0)$ can affect is $y(3) = -b\,u(0)$. Hence the minimal settling index is $N = 3$, and the closed-loop map must be

$$
\frac{Y}{R} = T(z) = z^{-3}.
$$

Uniqueness: requiring $y(3) = y(4) = \dots = r_0$ fixes the sequence
- $u(0) = -r_0/b$,
- $u(k) = -(1-a)r_0/b$ for $k \geq 1$.

This determines the closed-loop step response, hence $T(z)$ and $C(z)$, uniquely.

With $u = C(r-y)$ we have $T = \dfrac{CH}{1+CH}$. Solving for $C$:

$$
C = \frac{T}{H(1-T)} = \frac{1}{z^3-1}\cdot\frac{-z^2(z-a)}{b}.
$$

So

$$
C(z) = -\frac{z^2\,(z-e^{-0.2})}{0.125(1-e^{-0.2})\,(z^3-1)}.
$$

As a difference equation:

$$
u(k) = u(k-3) - \frac{1}{b}\big[e(k) - a\,e(k-1)\big], \qquad e = r - y.
$$

The overall minus sign is expected: positive $u$ cools the block, so raising $y$ requires negative $u$, i.e. heating.

**(c) First control sample.**

$$
u(0) = -\frac{r_0}{b} = -\frac{2}{0.125(1-e^{-0.2})} = -88.2665\ldots
$$

For checking, the control then settles at $u(k) = -(1-a)r_0/b = -r_0/R = -16$ W for $k \geq 1$, which holds $y = 2$ K in steady state.

Final result:
- $H(z) = -\dfrac{0.125(1-e^{-0.2})}{z^2(z-e^{-0.2})}$
- $C(z) = -\dfrac{z^2(z-e^{-0.2})}{0.125(1-e^{-0.2})(z^3-1)}$, with minimal $N = 3$
- $u(0) \approx -88.27$ W

**Topic:**
Deadbeat control of delayed thermal process

### R5-101

**Question:**
Four stable continuous-time controllers are given. Time is in seconds.

$C_1(s) = \dfrac{s+1}{s+15}$, $\quad C_2(s) = \dfrac{10}{s+25}$, $\quad C_3(s) = \dfrac{s+2}{s^2+4s+404}$, $\quad C_4(s) = \dfrac{40}{s^2+12s+100}$

Each controller is converted to a discrete-time transfer function $C_d(z)$ with sample period $T = 0.1$ s. Three methods are used. Each one substitutes for $s$ in $C(s)$:

- Forward Euler: $s \leftarrow \dfrac{z-1}{T}$
- Backward Euler: $s \leftarrow \dfrac{z-1}{zT}$
- Tustin (bilinear): $s \leftarrow \dfrac{2}{T}\dfrac{z-1}{z+1}$

After substitution, $C_d(z)$ is reduced to a ratio of polynomials in $z$ in lowest terms. $C_d(z)$ is called stable if all its poles satisfy $|z| < 1$. It is called unstable if at least one pole satisfies $|z| \geq 1$.

Find all (controller, method) pairs, out of the 12 possible pairs, for which the discrete controller $C_d(z)$ is unstable. Give your answer as a set of pairs such as $\{(C_i,\text{method}),\dots\}$. If no pair is unstable, give the empty set.

**Correct Answer:**
**Pole mapping.** The numerators and denominators share no common factors, so the poles of $C_d$ are exactly the images of the continuous poles $p$ under each map.

- Forward Euler: $z = 1 + pT$.
- Backward Euler: $z = \dfrac{1}{1 - pT}$.
- Tustin: $z = \dfrac{1 + pT/2}{1 - pT/2}$.

**General facts.**

- Backward Euler: if $\operatorname{Re} p < 0$, then $|1 - pT| \geq 1 - \operatorname{Re}(pT) > 1$. So $|z| < 1$, and every stable continuous pole stays stable.
- Tustin: $|1 + pT/2| < |1 - pT/2|$ holds exactly when $\operatorname{Re} p < 0$. So Tustin also always preserves stability.
- Forward Euler: stability is preserved only if $|1 + pT| < 1$. For $p = -\sigma \pm j\omega$, this condition is $T < 2\sigma/(\sigma^2 + \omega^2)$. Having $\sigma > 0$ is not enough.

**Pole-by-pole check at $T = 0.1$.**

$C_1$: the pole is $p = -15$.
- Forward Euler: $z = 1 - 1.5 = -0.5$, stable.
- Backward Euler: $z = 1/2.5 = 0.4$, stable.
- Tustin: $z = 0.25/1.75 \approx 0.143$, stable.

$C_2$: the pole is $p = -25$.
- Forward Euler: $z = 1 - 2.5 = -1.5$, so $|z| = 1.5 > 1$. **Unstable.**
- Backward Euler: $z = 1/3.5 \approx 0.286$, stable.
- Tustin: $z = -0.25/2.25 \approx -0.111$, stable.

$C_3$: the poles are $p = -2 \pm j20$.
- Forward Euler: $z = 0.8 \pm j2$, so $|z| = \sqrt{4.64} \approx 2.154 > 1$. **Unstable.** The check $2\sigma/|p|^2 = 4/404 \approx 0.0099 < 0.1$ confirms this.
- Backward Euler: $|z| = 1/\sqrt{1.2^2 + 2^2} = 1/\sqrt{5.44} \approx 0.429$, stable.
- Tustin: $|z|^2 = (0.81 + 1)/(1.21 + 1) \approx 0.819$, so $|z| \approx 0.905$, stable.

$C_4$: the poles are $p = -6 \pm j8$.
- Forward Euler: $z = 0.4 \pm j0.8$, so $|z| = \sqrt{0.8} \approx 0.894 < 1$, stable. The check $2\sigma/|p|^2 = 12/100 = 0.12 > 0.1$ confirms this.
- Backward Euler: $|z| = 1/\sqrt{1.6^2 + 0.8^2} = 1/\sqrt{3.2} \approx 0.559$, stable.
- Tustin: $|z|^2 = 0.65/1.85 \approx 0.351$, so $|z| \approx 0.593$, stable.

Two pairs are unstable, and both use forward Euler. $C_2$ fails because its real pole is too fast. $C_3$ fails because its poles are lightly damped, even though their real part is small.

**Final result:** $\{(C_2,\text{forward Euler}),\ (C_3,\text{forward Euler})\}$

**Topic:**
Discretization methods and stability preservation

### R5-102

**Question:**
A unity negative-feedback loop has plant $P(s)=\dfrac{1}{s+1}$ and PI controller $C(s)=k_p+\dfrac{k_i}{s}$ with $k_p=1$ and $k_i=5$. The controller acts on the error $e(t)=r(t)-y(t)$, where $y$ is the plant output. The reference is a unit step, $r(t)=1$ for $t \geq 0$, and all initial conditions are zero.

The integrated absolute error is defined as
$$
\mathrm{IAE}=\int_0^\infty |e(t)|\,dt .
$$
This is the integral of the absolute value of the error. It is not the integral of the signed error $\int_0^\infty e(t)\,dt$, and it is not the time-weighted criterion $\int_0^\infty t\,|e(t)|\,dt$ (ITAE).

Find the exact value of IAE for this loop as a closed-form expression with no infinite sums. For example, it may be written using elementary functions of $\pi$.

**Correct Answer:**
**Error transform.** The loop transfer function is $L(s)=C(s)P(s)=\dfrac{s+5}{s(s+1)}$. The error is

$$
E(s)=\frac{1}{1+L(s)}\cdot\frac1s=\frac{s(s+1)}{s^2+2s+5}\cdot\frac1s=\frac{s+1}{(s+1)^2+4}.
$$

Taking the inverse transform gives $e(t)=e^{-t}\cos 2t$ for $t \geq 0$.

For comparison, the signed integral is $\int_0^\infty e\,dt=E(0)=1/5$. This is not the quantity asked for, because the error changes sign.

**Antiderivative.** Let $F(t)=\tfrac15 e^{-t}\left(2\sin 2t-\cos 2t\right)$. Then $F'(t)=e^{-t}\cos 2t$. Its limits are $F(0)=-\tfrac15$ and $F(\infty)=0$.

**Sign changes.** The error $e$ changes sign at $t_n=\pi/4+n\pi/2$ for $n=0,1,2,\dots$. At these points $\cos 2t_n=0$ and $\sin 2t_n=(-1)^n$. Therefore $F(t_n)=\tfrac25(-1)^n e^{-t_n}$.

Let $q=e^{-\pi/2}$, so that $e^{-t_n}=e^{-\pi/4}q^n$.

**Summing the pieces.**

- The first interval $[0,t_0]$ contributes $F(t_0)-F(0)=\tfrac25 e^{-\pi/4}+\tfrac15$.
- Each interval $[t_{n-1},t_n]$ with $n \geq 1$ contributes $|F(t_n)-F(t_{n-1})|=\tfrac25 e^{-t_{n-1}}(1+q)$.

Adding the later intervals:

$$
\sum_{n\geq1}\tfrac25(1+q)e^{-t_{n-1}}=\tfrac25 e^{-\pi/4}\frac{1+q}{1-q}.
$$

Adding the first interval:

$$
\mathrm{IAE}=\tfrac15+\tfrac25 e^{-\pi/4}\left(1+\frac{1+q}{1-q}\right)=\tfrac15+\frac45\,\frac{e^{-\pi/4}}{1-e^{-\pi/2}}.
$$

Since $\dfrac{e^{-\pi/4}}{1-e^{-\pi/2}}=\dfrac{1}{2\sinh(\pi/4)}$, this simplifies.

Final result:

$$
\mathrm{IAE}=\frac15+\frac{2}{5\sinh(\pi/4)}=\frac15+\frac{4}{5\,(e^{\pi/4}-e^{-\pi/4})}\approx 0.66047.
$$

**Topic:**
Exact IAE of oscillatory PI-loop step error

### R5-103

**Question:**
An open cylindrical tank has a constant horizontal cross-sectional area $A = 2\ \text{m}^2$. Its rim is $H = 2\ \text{m}$ above the bottom of the tank. Water enters at a volumetric rate $q_{in}(t)$ (m$^3$/s). It leaves the tank in two ways:

- an outlet valve at the bottom, with outflow $q_v = k\sqrt{h}$, where $k = 0.5\ \text{m}^{2.5}/\text{s}$ and $h$ (m) is the water depth above the bottom;
- a pump that withdraws a constant $q_p = 0.1\ \text{m}^3/\text{s}$.

Conventions:

- Mass balance: $A\,\dot h = q_{in} - q_v - q_p$.
- The measured output is the ullage $y = H - h$. This is the distance from the rim down to the water surface, so it is positive downward. An increase in water level therefore decreases $y$.
- The nominal operating point is $q_{in} = \bar q_{in} = 0.5\ \text{m}^3/\text{s}$, with the tank in equilibrium at depth $\bar h$ and ullage $\bar y$.
- Deviation variables are $\delta q = q_{in} - \bar q_{in}$, $\delta h = h - \bar h$ and $\delta y = y - \bar y$.
- The valve law is linearized by a first-order Taylor expansion of $k\sqrt{h}$ about $\bar h$. All answers below refer to this linearized model, not to the nonlinear model.

At $t = 0$ the tank is at the operating point. The inflow then steps to $q_{in} = 0.55\ \text{m}^3/\text{s}$ and stays there.

Give exact values (in decimal form) for:

(a) the transfer function $G(s) = \Delta Y(s)/\Delta Q(s)$ from $\delta q$ to $\delta y$, written in the form $G(s) = K/(\tau s + 1)$ with numerical $K$ and $\tau$ including the sign of $K$;

(b) the time constant $\tau$ of the step response, in seconds;

(c) the final ullage $y(\infty)$ predicted by the linearized model, in metres.

**Correct Answer:**
**Equilibrium.** At equilibrium $\dot h = 0$, so $k\sqrt{\bar h} = \bar q_{in} - q_p = 0.5 - 0.1 = 0.4$. This gives $\sqrt{\bar h} = 0.8$, so $\bar h = 0.64$ m and $\bar y = H - \bar h = 1.36$ m.

**Linearization.** The derivative of the valve law at the operating point is
$\partial q_v/\partial h\,|_{\bar h} = k/(2\sqrt{\bar h}) = 0.5/1.6 = 0.3125\ \text{m}^2/\text{s}$.
The pump flow is constant, so it drops out of the deviation equation:
$A\,\dot{\delta h} = \delta q - 0.3125\,\delta h$.

**Change to the output coordinate.** Since $y = H - h$, we have $\delta y = -\delta h$. Substituting gives
$-A\,\dot{\delta y} = \delta q + 0.3125\,\delta y$, which rearranges to
$2\,\dot{\delta y} + 0.3125\,\delta y = -\delta q$.

Taking Laplace transforms:
$G(s) = \dfrac{-1}{2s + 0.3125} = \dfrac{-3.2}{6.4\,s + 1}$.

**Step response.** For $\delta q = 0.05$:
$\delta y(t) = -3.2 \cdot 0.05\,(1 - e^{-t/6.4}) = -0.16\,(1 - e^{-t/6.4})$ m.
So $\delta y(\infty) = -0.16$ m and $y(\infty) = 1.36 - 0.16 = 1.20$ m. The linearized depth rises to $0.80$ m. For comparison, the nonlinear model would settle at $h = 0.81$ m, but the question asks for the linearized value.

Final result:
(a) $G(s) = \dfrac{-3.2}{6.4\,s + 1}$, so $K = -3.2$ s/m$^2$ and $\tau = 6.4$ s.
(b) $\tau = 6.4$ s.
(c) $y(\infty) = 1.2$ m.

**Topic:**
Linearized tank level step response

### R5-104

**Question:**
A stable plant has transfer function

$$
P(s) = \frac{1 - s}{(s+1)(s+2)(s+3)}.
$$

It is connected in a single loop with a static (constant, real) controller gain $k$ using a **positive** feedback convention: the plant input is $u = r + k\,y$ and the plant output is $y = P(s)\,u$, where $r$ is the reference signal. So the closed-loop transfer function from $r$ to $y$ is $\dfrac{P(s)}{1 - k P(s)}$. The loop has no other dynamics, delays or hidden pole-zero cancellations.

Call the closed loop *stable* when every root of its characteristic polynomial has strictly negative real part. The gain $k$ may be any real number: positive, negative or zero.

Find the set of **all** real values of $k$ for which the closed loop is stable. Give the answer as an exact set, for example an interval or a union of intervals with exact rational endpoints, and say whether each endpoint is included.

**Correct Answer:**
**Characteristic polynomial.** Write $P = N/D$ with $N(s) = 1 - s$ and $D(s) = (s+1)(s+2)(s+3) = s^3 + 6s^2 + 11s + 6$.

The closed-loop poles are the roots of $1 - kP(s) = 0$, which means $D(s) - kN(s) = 0$:

$$
s^3 + 6s^2 + (11 + k)s + (6 - k) = 0.
$$

**Routh–Hurwitz.** For $s^3 + a_2 s^2 + a_1 s + a_0$, all roots lie in the open left half-plane exactly when $a_2 > 0$, $a_1 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$.

- $a_2 = 6 > 0$ always holds.
- $a_1 = 11 + k > 0$ gives $k > -11$.
- $a_0 = 6 - k > 0$ gives $k < 6$.
- $6(11 + k) > 6 - k$ gives $66 + 6k > 6 - k$, so $7k > -60$, so $k > -60/7$.

Combining these, $-60/7 < k < 6$. The condition $k > -60/7$ is stricter than $k > -11$.

**Boundary behaviour.**

- At $k = 6$: $a_0 = 0$, so $s = 0$ is a closed-loop pole. A real pole crosses into the right half-plane through the origin. This is the destabilising effect of positive feedback, where the loop gain $kP(0) = k/6$ reaches 1.
- At $k = -60/7$: the Routh condition is an equality. A complex pair sits on the imaginary axis at $s = \pm j\omega$, where $\omega^2 = a_1 = 11 - 60/7 = 17/7$.

Both endpoints are therefore excluded.

A quick answer that only looks for the positive-gain limit $k < 6$ misses the lower bound. Negative $k$ is equivalent to ordinary negative feedback through the non-minimum-phase zero, and it destabilises the loop at $k = -60/7$.

Final result:

$$
\{k \in \mathbb{R} : -\tfrac{60}{7} < k < 6\} = \left(-\tfrac{60}{7},\, 6\right),
$$

an open interval with both endpoints excluded.

**Topic:**
Gain range with positive feedback convention

### R5-105

**Question:**
A closed-loop system has the characteristic polynomial

$p(s) = a_4 s^4 + a_3 s^3 + a_2 s^2 + a_1 s + a_0$

The coefficients are uncertain. Each one varies independently within these closed intervals:

| coefficient | lower bound | upper bound |
|---|---|---|
| $a_0$ | 2 | 6 |
| $a_1$ | 4 | 6 |
| $a_2$ | 5 | 8 |
| $a_3$ | 1.5 | 3 |
| $a_4$ | 1 | 1 |

Write $a_i^-$ for the lower bound and $a_i^+$ for the upper bound of each interval. Define the four Kharitonov polynomials, with coefficients listed in ascending powers $(s^0, s^1, s^2, s^3, s^4)$, as:

- $K_1(s)$: $(a_0^-, a_1^-, a_2^+, a_3^+, a_4^-)$
- $K_2(s)$: $(a_0^+, a_1^+, a_2^-, a_3^-, a_4^+)$
- $K_3(s)$: $(a_0^+, a_1^-, a_2^-, a_3^+, a_4^+)$
- $K_4(s)$: $(a_0^-, a_1^+, a_2^+, a_3^-, a_4^-)$

A polynomial is called Hurwitz if all of its roots lie strictly in the open left half-plane. The interval family is called robustly stable if every polynomial in the family is Hurwitz.

Answer both parts:

(a) Give the set $\mathcal{H} \subseteq \{1,2,3,4\}$ of all indices $i$ for which $K_i(s)$ is Hurwitz. Note that this set is not the same thing as the yes/no verdict in part (b). List every index in the set.

(b) Using Kharitonov's theorem, state whether the interval family is robustly stable (yes or no).

**Correct Answer:**
**Hurwitz test for a quartic**

Take $a_4 s^4 + a_3 s^3 + a_2 s^2 + a_1 s + a_0$ with all coefficients positive. The Routh–Hurwitz conditions reduce to two inequalities:

- $D_2 = a_3 a_2 - a_4 a_1 > 0$
- $D_3 = a_1(a_3 a_2 - a_4 a_1) - a_3^2 a_0 > 0$

Every coefficient in the family is positive, and the leading coefficient $a_4 = 1$ never vanishes.

**$K_1 = s^4 + 3s^3 + 8s^2 + 4s + 2$**
- $D_2 = 24 - 4 = 20 > 0$
- $D_3 = 4 \cdot 20 - 9 \cdot 2 = 62 > 0$
- Result: Hurwitz.

**$K_2 = s^4 + 1.5s^3 + 5s^2 + 6s + 6$**
- $D_2 = 7.5 - 6 = 1.5 > 0$
- $D_3 = 6 \cdot 1.5 - 2.25 \cdot 6 = 9 - 13.5 = -4.5 < 0$
- Result: not Hurwitz. The Routh array shows two sign changes, so there are two right-half-plane roots.

**$K_3 = s^4 + 3s^3 + 5s^2 + 4s + 6$**
- $D_2 = 15 - 4 = 11 > 0$
- $D_3 = 4 \cdot 11 - 9 \cdot 6 = 44 - 54 = -10 < 0$
- Result: not Hurwitz.

**$K_4 = s^4 + 1.5s^3 + 8s^2 + 6s + 2$**
- $D_2 = 12 - 6 = 6 > 0$
- $D_3 = 6 \cdot 6 - 2.25 \cdot 2 = 36 - 4.5 = 31.5 > 0$
- Result: Hurwitz.

**Kharitonov's theorem**

The interval family is robustly stable if and only if all four Kharitonov polynomials are Hurwitz. $K_2$ and $K_3$ fail, and both are members of the family. The family therefore contains unstable polynomials.

Final result:
(a) $\mathcal{H} = \{1, 4\}$
(b) No, the family is not robustly stable.

**Topic:**
Kharitonov test for interval polynomial

### R5-106

**Question:**
A cart of mass $m = 1$ kg moves on a horizontal line. Its position $x(t)$ (in m) is measured from the point where the spring is unstretched, and positive $x$ is to the right. The cart is connected to a fixed wall by a linear spring of constant $k > 0$ (N/m) and a linear viscous damper of coefficient $c = 4$ N·s/m. Both act along the line of motion, so the spring force on the cart is $-kx$ and the damper force is $-c\dot{x}$.

An actuator applies a force $F(t)$ (in N) to the cart, with positive $F$ pointing to the right (positive $x$). A velocity-feedback controller drives the actuator, and the actuator has first-order lag:
$$
\tau \dot{F}(t) + F(t) = -g\,\dot{x}(t), \qquad \tau = 1 \text{ s}, \quad g = 0.78125 \text{ N·s/m}.
$$
All initial conditions are irrelevant. Only the closed-loop characteristic polynomial matters.

(a) Derive the closed-loop characteristic equation in $s$. Write it in the root-locus form $1 + k\,L(s) = 0$, where $L(s)$ is a rational function of $s$ that does not depend on $k$. Give $L(s)$ as an exact rational function.

(b) Treat the spring constant $k$ as the root-locus parameter. Find the set of all $k > 0$ for which all closed-loop poles are real (repeated real poles count as real). Give the answer as an exact set or interval with rational endpoints.

**Correct Answer:**
**Model.** Newton's law along $+x$:
$$
m\ddot{x} = -kx - c\dot{x} + F, \qquad \tau\dot{F} + F = -g\dot{x}.
$$
Laplace transform with zero initial conditions:
$$
(s^2 + 4s + k)X = F, \qquad (s+1)F = -g\,s\,X.
$$

Eliminating $F$ gives $\big[(s^2+4s+k)(s+1) + g s\big]X = 0$. The characteristic polynomial is therefore
$$
p(s) = (s^2+4s+k)(s+1) + gs = s^3 + 5s^2 + (4 + g + k)s + k.
$$
With $g = 25/32$, $4 + g = 153/32$, so
$$
p(s) = s^3 + 5s^2 + \tfrac{153}{32}s + k(s+1).
$$

**(a)** Divide by the $k$-independent part:
$$
1 + k\,L(s) = 0, \qquad L(s) = \frac{s+1}{s\left(s^2 + 5s + \tfrac{153}{32}\right)} = \frac{32(s+1)}{s\,(32s^2 + 160s + 153)}.
$$

**Open-loop structure.**
- The open-loop poles are $0$ and $s = \big(-5 \pm \sqrt{47/8}\big)/2 \approx -1.288,\ -3.712$. All three are real and distinct.
- There is one zero at $-1$.
- The real-axis parts of the locus (for $k > 0$) are $[-1, 0]$ and $[-3.712, -1.288]$.
- The pole at $0$ moves to the zero at $-1$, so that branch stays real for every $k$.
- The poles at $-1.288$ and $-3.712$ move toward each other and break away. For large $k$ they follow the $\pm 90^\circ$ asymptotes with centroid $(-5 - (-1))/2 = -2$.

**Breakaway point.** On the real axis, $k = -N(s)/D(s)$ with $N = s^3 + 5s^2 + \tfrac{153}{32}s$ and $D = s + 1$. Setting $dk/ds = 0$ means $N'D - ND' = 0$:
$$
2s^3 + 8s^2 + 10s + \tfrac{153}{32} = 0 \;\Longleftrightarrow\; \left(s + \tfrac94\right)\left(2s^2 + \tfrac72 s + \tfrac{17}{8}\right) = 0.
$$
- The quadratic factor has discriminant $12.25 - 17 < 0$, so its roots are complex.
- The only real candidate is therefore $s = -9/4$, which lies on the segment $[-3.712, -1.288]$.

At this point:
$$
k = -\frac{(-\tfrac94)\left(\tfrac{81}{16} - \tfrac{45}{4} + \tfrac{153}{32}\right)}{-\tfrac94 + 1} = \frac{81}{32}.
$$

**Check.** At $k = 81/32$:
$$
p(s) = s^3 + 5s^2 + \tfrac{117}{16}s + \tfrac{81}{32} = \left(s + \tfrac94\right)^2\left(s + \tfrac12\right).
$$
This has a double real pole at $-9/4$ and a simple pole at $-1/2$.

**Conclusion.**
- For $0 < k \leq 81/32$, all three poles are real.
- For $k > 81/32$, the pair leaves the real axis and never returns, because there is no other real breakaway or break-in point. Only the pole on $[-1, 0]$ remains real.

**Final result:** $L(s) = \dfrac{s+1}{s\,(s^2 + 5s + 153/32)}$. All closed-loop poles are real exactly for $k \in \left(0, \tfrac{81}{32}\right] = (0, 2.53125]$ N/m.

**Topic:**
Root locus in spring constant, real poles

### R5-107

**Question:**
Consider the single-input, single-output linear time-invariant system

$$
\dot{x} = A x + B u, \qquad y = C x + D u,
$$

with

$$
A = \begin{pmatrix} -1 & 2 \\ -1 & -4 \end{pmatrix}, \quad B = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \quad C = \begin{pmatrix} 0 & 1 \end{pmatrix}, \quad D = 1.
$$

**Definition.** A *transmission zero* of this system is a finite complex number $s_0$ at which the Rosenbrock system matrix

$$
P(s) = \begin{pmatrix} sI - A & -B \\ C & D \end{pmatrix}
$$

loses rank, that is, $\det P(s_0) = 0$. Here $I$ is the $2\times 2$ identity matrix.

The feedthrough term $D$ is part of the system and must be included. The requested quantity is not the set of zeros of the strictly proper part $C(sI-A)^{-1}B$. It is also not the set of poles (eigenvalues of $A$).

Find **all** transmission zeros of this system. Give each one as an exact closed-form expression.

**Correct Answer:**
**Step 1: compute the resolvent.**

$$
sI - A = \begin{pmatrix} s+1 & -2 \\ 1 & s+4 \end{pmatrix}.
$$

Its determinant is

$$
\Delta(s) = (s+1)(s+4) + 2 = s^2 + 5s + 6 = (s+2)(s+3).
$$

The inverse is

$$
(sI-A)^{-1} = \frac{1}{\Delta(s)}\begin{pmatrix} s+4 & 2 \\ -1 & s+1 \end{pmatrix}.
$$

**Step 2: compute the transfer function.**

$$
(sI-A)^{-1}B = \frac{1}{\Delta(s)}\begin{pmatrix} s+4 \\ -1 \end{pmatrix}, \qquad C(sI-A)^{-1}B = \frac{-1}{\Delta(s)}.
$$

The strictly proper part has no finite zeros. Adding the feedthrough term gives

$$
G(s) = \frac{-1}{s^2+5s+6} + 1 = \frac{s^2+5s+5}{s^2+5s+6}.
$$

**Step 3: relate the transfer function to the rank condition.**

By the Schur complement, $\det P(s) = \det(sI-A)\,\big(D + C(sI-A)^{-1}B\big)$. This gives

$$
\det P(s) = s^2 + 5s + 5.
$$

**Step 4: check for cancellations.**

- Controllability: $[B,\ AB] = \begin{pmatrix} 1 & -1 \\ 0 & -1 \end{pmatrix}$ has determinant $-1 \neq 0$.
- Observability: $\begin{pmatrix} C \\ CA \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & -4 \end{pmatrix}$ has determinant $1 \neq 0$.

The realization is minimal, so no pole–zero cancellation occurs. The zeros also differ from the poles $-2$ and $-3$.

**Step 5: solve for the zeros.**

$$
s^2 + 5s + 5 = 0 \;\Rightarrow\; s = \frac{-5 \pm \sqrt{5}}{2}.
$$

**Final result:** the system has exactly two transmission zeros,

$$
s = \frac{-5+\sqrt{5}}{2} \approx -1.382 \quad\text{and}\quad s = \frac{-5-\sqrt{5}}{2} \approx -3.618.
$$

**Topic:**
Transmission zeros with feedthrough term

### R5-108

**Question:**
Consider the 2-input, 1-output system with transfer vector

$$
G(s) = \begin{bmatrix} g_1(s) & g_2(s) \end{bmatrix}, \qquad g_1(s) = \frac{s^2 + 3s + c}{(s+2)(s+5)}, \qquad g_2(s) = \frac{s^2 + c\,s + 3}{(s+2)(s+4)},
$$

where $c$ is a real parameter. A complex number $z$ is a **common zero** of $G$ if both of these hold:

- after any pole-zero cancellations within each entry, neither $g_1$ nor $g_2$ has a pole at $z$;
- $g_1(z) = 0$ and $g_2(z) = 0$, so the row vector $G(z)$ is the zero vector.

Find **all** real values of $c$ for which $G$ has at least one common zero. Give your answer as a set of exact numbers. For each value, also state the common zero(s).

**Correct Answer:**
Let $n_1(s) = s^2 + 3s + c$ and $n_2(s) = s^2 + cs + 3$.

**Reduce to common roots of the numerators.** Suppose $z$ is a common zero. Then $g_1(z) = g_2(z) = 0$ with both entries finite at $z$. Each denominator has only simple roots, so $g_i(z) = 0$ requires $n_i(z) = 0$. Hence $z$ is a common root of $n_1$ and $n_2$.

Conversely, a common root $z$ of $n_1$ and $n_2$ is a common zero provided $z \notin \{-2, -4, -5\}$. We check this condition at the end.

**Common roots.** If $n_1(z) = n_2(z) = 0$, then

$$
n_1(z) - n_2(z) = (3 - c)z + (c - 3) = (3 - c)(z - 1) = 0.
$$

This splits into two cases.

**Case 1: $c \neq 3$.** Then $z = 1$. Substituting into $n_1$ gives $1 + 3 + c = 0$, so $c = -4$.

- Check: $n_1 = s^2 + 3s - 4 = (s+4)(s-1)$.
- Check: $n_2 = s^2 - 4s + 3 = (s-1)(s-3)$.
- The common root is $z = 1$, which is not a pole of either entry.
- The root $s = -4$ of $n_1$ is irrelevant, because $n_2(-4) \neq 0$.
- So $c = -4$ works, with common zero $z = 1$.

**Case 2: $c = 3$.** Then $n_1 = n_2 = s^2 + 3s + 3$, so the two numerators share both roots:

$$
z = \frac{-3 \pm i\sqrt{3}}{2}.
$$

Neither root lies in $\{-2, -4, -5\}$, so both are common zeros. So $c = 3$ works.

A quick solution that divides by $(3 - c)$ finds only $c = -4$ and misses $c = 3$.

**Cross-check by resultant.** The resultant of $n_1$ and $n_2$ with respect to $s$ is $(c-3)^2(c+4)$. Its real roots are exactly $c = 3$ and $c = -4$.

Final result:

$$
c \in \{-4,\ 3\}.
$$

- For $c = -4$, the common zero is $z = 1$.
- For $c = 3$, the common zeros are $z = \dfrac{-3 \pm i\sqrt{3}}{2}$.

**Topic:**
Common zeros of a 1x2 transfer vector

### R5-111

**Question:**
Consider the autonomous nonlinear system

$\dot{x} = -x + y, \qquad \dot{y} = -x^3,$

with state $(x,y) \in \mathbb{R}^2$ and equilibrium at the origin.

Consider the family of candidate Lyapunov functions

$V(x,y) = a\,x^{2n} + b\,y^2,$

where $n$ is a positive integer ($n \in \{1,2,3,\dots\}$) and $a, b$ are real constants. Call a triple $(n,a,b)$ *admissible* if both of the following hold:

1. $V$ is positive definite: $V(0,0)=0$ and $V(x,y)>0$ for all $(x,y)\neq(0,0)$.
2. $\dot{V}(x,y) \leq 0$ for **all** $(x,y)\in\mathbb{R}^2$, where $\dot V$ is the derivative of $V$ along trajectories of the system.

(a) Determine the complete set of admissible triples $(n,a,b)$. Give it as an explicit set, for example in the form $\{(n,a,b) : \text{conditions}\}$.

(b) Using any admissible $V$ from part (a), decide whether the origin is globally asymptotically stable. Answer "yes" or "no" and justify the answer, naming the theorem you use and checking every hypothesis it needs.

**Correct Answer:**
**Derivative along trajectories.** With $V = a x^{2n} + b y^2$,

$\dot V = 2n a x^{2n-1}\dot x + 2b y \dot y = 2n a x^{2n-1}(-x+y) - 2b x^3 y = -2n a\,x^{2n} + \big(2n a\,x^{2n-1} - 2b\,x^3\big)\,y.$

**Positive definiteness.** $V(x,0)=a x^{2n}>0$ for $x\neq 0$ requires $a>0$. $V(0,y)=b y^2>0$ for $y\neq0$ requires $b>0$. Conversely, $a>0$ and $b>0$ make $V$ positive definite for every $n\geq 1$.

**Sign condition.** For fixed $x$, $\dot V$ is affine in $y$ with slope $g(x) = 2n a x^{2n-1} - 2b x^3$. If $g(x_0)\neq 0$ for some $x_0$, choose $y$ with large magnitude and the same sign as $g(x_0)$. Then $\dot V(x_0,y)\to+\infty$, which violates $\dot V\leq 0$. So $g(x)\equiv 0$ is necessary, meaning $n a x^{2n-1} = b x^3$ for all $x$.

- If $2n-1\neq 3$ (i.e. $n\neq 2$), the two monomials are linearly independent. Then $a=b=0$, which contradicts positive definiteness.
- If $n=2$, the condition becomes $2a = b$.

With $n=2$ and $b=2a$, $\dot V = -4a x^4 \leq 0$ for all $(x,y)$ when $a>0$, so the condition is also sufficient. The given $V = x^4/4 + y^2/2$ is the single member with $a=1/4$. It is not the whole answer.

**(a) Admissible set:** $\{(n,a,b) : n=2,\ a>0,\ b=2a\}$, i.e. $V = a\,(x^4 + 2y^2)$ for any $a>0$.

**(b)** Take any admissible $V$, for example $V = x^4/4+y^2/2$, which gives $\dot V = -x^4\leq 0$. Use the LaSalle / Barbashin–Krasovskii theorem. Check its hypotheses:

- $V$ is $C^1$ and positive definite.
- $V$ is radially unbounded: $V\to\infty$ as $\|(x,y)\|\to\infty$.
- $\dot V\leq 0$ on $\mathbb{R}^2$.
- The set where $\dot V=0$ is $\{x=0\}$. On any trajectory that stays in this set, $x\equiv 0$, so $\dot x = -0 + y = 0$, giving $y\equiv 0$. The only invariant subset is therefore the origin.

All hypotheses hold, so every trajectory converges to the origin and the origin is stable. **Yes, the origin is globally asymptotically stable.**

**Final result:** (a) $\{(2,a,2a) : a>0\}$; (b) yes, globally asymptotically stable.

**Topic:**
Lyapunov function family and LaSalle GAS

### R5-112

**Question:**
A unity-feedback servo has a prefilter, an outer controller, and an inner rate-feedback (minor) loop around the plant. All signals are scalar Laplace transforms with zero initial conditions. The interconnection is defined by these equations:

- Prefilter: $w = F(s)\,r$, with $F(s) = \dfrac{4}{s+4}$.
- Outer error: $e = w - y$ (negative feedback of the plant output $y$).
- Outer controller: $v = C(s)\,e$, with $C(s) = 5$.
- Minor loop, negative feedback: $u = v - H(s)\,y$, with $H(s) = 0.5\,s$.
- Plant: $y = P(s)\,u$, with $P(s) = \dfrac{4}{s(s+2)}$.

In this question the **control signal** is $u$, the plant input. It is not the outer-controller output $v$.

Derive the exact transfer function $G_{ur}(s) = U(s)/R(s)$ from the reference $r$ to the control signal $u$. Give it as a ratio of polynomials in lowest terms, with the numerator and denominator expanded and the denominator monic.

**Correct Answer:**
Eliminate $y$ using $y = Pu$.

Minor loop: $u = v - HPu$, so $(1 + HP)\,u = v$.

Outer loop: $v = C(Fr - Pu)$.

Substituting gives $(1 + HP + CP)\,u = CF\,r$, so
$$
G_{ur} = \frac{CF}{1 + HP + CP}.
$$

Insert the numbers:
- $HP = 0.5s \cdot \dfrac{4}{s(s+2)} = \dfrac{2}{s+2}$
- $CP = \dfrac{20}{s(s+2)}$

Then
$$
1 + HP + CP = \frac{s(s+2) + 2s + 20}{s(s+2)} = \frac{s^2 + 4s + 20}{s(s+2)}.
$$

Also $CF = \dfrac{20}{s+4}$. Therefore
$$
G_{ur}(s) = \frac{20\,s(s+2)}{(s+4)(s^2 + 4s + 20)}.
$$

The numerator has roots $0$ and $-2$. The denominator has roots $-4$ and $-2 \pm 4j$. There are no common factors, so the expression is in lowest terms.

A common error is to give the transfer to $v$ instead. That is $G_{vr} = G_{ur}(1 + HP) = \dfrac{20s}{s^2 + 4s + 20}$, which is not the requested quantity.

Final result:
$$
G_{ur}(s) = \frac{20s^2 + 40s}{s^3 + 8s^2 + 36s + 80}
$$

**Topic:**
Reference-to-control transfer with minor loop

### R5-113

**Question:**
A DC motor drives a load through a pair of ideal external spur gears. The gears are rigid, massless, and have no backlash and no friction losses.

- **Shaft 1 (motor side):** rotor inertia $J_1 = 0.02\ \text{kg m}^2$ and viscous friction $b_1 = 0.01\ \text{N m s/rad}$ to ground. It carries gear 1, which has $N_1 = 20$ teeth. The motor applies an external torque $\tau(t)$ to shaft 1.
- **Shaft 2 (load side):** inertia $J_2 = 0.9\ \text{kg m}^2$, viscous friction $b_2 = 0.3\ \text{N m s/rad}$ to ground, and a torsional spring $k_2 = 4.5\ \text{N m/rad}$ to ground. The spring is relaxed at $\theta_2 = 0$. It carries gear 2, which has $N_2 = 60$ teeth.

**Sign convention.** The shafts are parallel. Both angles $\theta_1$ and $\theta_2$ are measured positive counterclockwise, as seen by one observer looking along the shafts from the same side. The motor torque $\tau$ is positive in the positive $\theta_1$ direction. Because the gears are external, the shafts turn in opposite directions, so the kinematic constraint is
$$
\theta_2 = -\frac{N_1}{N_2}\,\theta_1 .
$$
All initial conditions are zero.

(a) Derive the exact equation of motion relating $\theta_2(t)$ to $\tau(t)$, written as a single second-order ODE in $\theta_2$.

(b) Give the exact transfer function $G(s) = \Theta_2(s)/T(s)$ from motor torque to load angle. Write it as a ratio of polynomials with integer coefficients. Any equivalent exact form is acceptable, but the sign must be correct.

**Correct Answer:**
**Gear relations.** The gear ratio is $n = N_1/N_2 = 1/3$. The constraint gives $\theta_1 = -3\theta_2$, and therefore $\dot\theta_1 = -3\dot\theta_2$.

Let $T_1$ be the torque that gear 1 transmits into the mesh, so the reaction torque on shaft 1 is $-T_1$. Let $T_2$ be the torque the mesh applies to shaft 2.

The gears are ideal, so power is conserved: $T_1\dot\theta_1 = T_2\dot\theta_2$. Substituting $\dot\theta_1 = -3\dot\theta_2$ gives $T_2 = -3T_1$, which means $T_1 = -T_2/3$.

**Shaft 1.**
$$
J_1\ddot\theta_1 + b_1\dot\theta_1 = \tau - T_1 = \tau + T_2/3.
$$
Substitute $\theta_1 = -3\theta_2$:
$$
-3(J_1\ddot\theta_2 + b_1\dot\theta_2) = \tau + T_2/3,
$$
which gives
$$
T_2 = -9J_1\ddot\theta_2 - 9b_1\dot\theta_2 - 3\tau.
$$

**Shaft 2.**
$$
J_2\ddot\theta_2 + b_2\dot\theta_2 + k_2\theta_2 = T_2.
$$
Insert the expression for $T_2$:
$$
(J_2 + 9J_1)\ddot\theta_2 + (b_2 + 9b_1)\dot\theta_2 + k_2\theta_2 = -3\tau.
$$
This is the reflected inertia and damping $n^{-2}J_1$, $n^{-2}b_1$ added to the load side, with input gain $-1/n$. The minus sign comes from the opposite rotation of the shafts.

The numerical coefficients are:
- $J_2 + 9J_1 = 0.9 + 0.18 = 1.08$
- $b_2 + 9b_1 = 0.3 + 0.09 = 0.39$
- $k_2 = 4.5$

**(a)**
$$
1.08\,\ddot\theta_2 + 0.39\,\dot\theta_2 + 4.5\,\theta_2 = -3\,\tau(t)
$$

**(b)** Multiply through by $100/3$ to get integer coefficients:
$$
G(s) = \frac{\Theta_2(s)}{T(s)} = \frac{-3}{1.08s^2 + 0.39s + 4.5} = -\frac{100}{36s^2 + 13s + 150}.
$$

**Final result:** $G(s) = -\dfrac{100}{36s^2+13s+150}$.

**Topic:**
Gear train equation of motion with sign

### R5-114

**Question:**
A translational mechanical network moves along one horizontal axis. All displacements and velocities are measured relative to a fixed wall (ground), positive to the right. The network has the following elements:

| Element | Type | Value | Connected between |
|---|---|---|---|
| $m_1$ | mass | $2$ kg | body 1 (and ground, inertially) |
| $m_2$ | mass | $3$ kg | body 2 (and ground, inertially) |
| $m_3$ | mass | $1$ kg | body 3 (and ground, inertially) |
| $k_1$ | linear spring | $50$ N/m | wall – body 1 |
| $k_2$ | linear spring | $20$ N/m | body 1 – body 2 |
| $c_1$ | linear viscous damper | $4$ N·s/m | body 2 – body 3 |
| $c_2$ | linear viscous damper | $6$ N·s/m | body 3 – wall |
| $b$ | ideal inerter | $0.5$ kg | body 1 – body 3 |

An external force $F(t)$ acts on body 2.

The element laws are as follows. A spring between points $i$ and $j$ exerts force $k(x_i - x_j)$. A damper exerts force $c(\dot x_i - \dot x_j)$. An ideal inerter is a massless two-terminal element. It exerts equal and opposite forces of magnitude $b(\ddot x_i - \ddot x_j)$ on its two terminals, where $b$ is its inertance.

Construct the electrical analog using the **force–current (mobility) analogy**:
- Force corresponds to current, with $1$ N $\leftrightarrow$ $1$ A.
- The velocity of each body relative to ground corresponds to a node voltage relative to the ground node, with $1$ m/s $\leftrightarrow$ $1$ V.
- The circuit has three non-ground nodes, $1, 2, 3$, one for each body.
- The circuit must be built from two-terminal ideal R, L, C elements and one current source. Kirchhoff's current law at each node must reproduce Newton's law for the corresponding body, term by term. Each mechanical element maps to exactly one circuit element.
- The capacitor law is $i = C\,dv/dt$, where $v$ is the voltage across the capacitor.

Identify **all** mechanical elements whose analog circuit element is a capacitor. Give your answer as a set. For each element in the set, state:
- its capacitance in farads (exact),
- the pair of circuit nodes it connects (use "g" for ground).

**Correct Answer:**
In the force–current analogy, Newton's law for each body is a KCL equation at its velocity node. An element whose force is proportional to the **derivative of a velocity difference** has the form $i = C\,dv/dt$, so it is a capacitor between the corresponding nodes.

Classify each element:

- **Masses.** Each mass satisfies $F = m\,\dot v_i = m\,\frac{d}{dt}(v_i - 0)$, because Newton's law uses acceleration relative to the inertial ground. Each mass is therefore a capacitor $C = m$ from its body's node to ground.
  - $m_1$: $2$ F, between nodes 1 and g.
  - $m_2$: $3$ F, between nodes 2 and g.
  - $m_3$: $1$ F, between nodes 3 and g.
- **Inerter.** It satisfies $F = b\,\frac{d}{dt}(v_1 - v_3)$. It is therefore a capacitor $C = b = 0.5$ F between nodes 1 and 3. It is **not** grounded.
- **Springs.** They satisfy $F = k\int (v_i - v_j)\,dt$, so they are inductors with $L = 1/k$. Here $k_1$ gives $1/50$ H and $k_2$ gives $1/20$ H. They are not capacitors.
- **Dampers.** They satisfy $F = c\,(v_i - v_j)$, so they are resistors with $R = 1/c$. They are not capacitors.
- **Force $F$.** It is a current source into node 2.

Check with the KCL at node 1, using $V_i(s)$:
$$
\left(2s + 0.5s + \tfrac{50}{s} + \tfrac{20}{s}\right)V_1 - \tfrac{20}{s}V_2 - 0.5s\,V_3 = 0.
$$
This matches Newton's law for body 1. Its inertial part, $2.5\,sV_1 - 0.5\,sV_3$, is $2s\,(V_1-0) + 0.5s\,(V_1 - V_3)$. That is, a $2$ F capacitor to ground plus a $0.5$ F capacitor to node 3.

A quick answer that lists only the masses misses the inerter.

**Final result.** The set of elements mapped to capacitors is $\{m_1, m_2, m_3, b\}$:
- $m_1 \to 2$ F, nodes (1, g)
- $m_2 \to 3$ F, nodes (2, g)
- $m_3 \to 1$ F, nodes (3, g)
- $b \to 0.5$ F, nodes (1, 3)

**Topic:**
Force-current analogy: capacitor elements
