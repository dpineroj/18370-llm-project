## Question 3

### R3-001

**Question:**
A horizontal robot arm rotates in a horizontal plane, so gravity does not act about its joint. A permanent-magnet DC motor drives it through an ideal gear train. The gears are massless, lossless and have no backlash. The motor pinion meshes directly with a single gear fixed to the arm shaft. This is one external spur-gear mesh, so the motor shaft and the arm turn in opposite physical directions. The gear ratio is $N = 50$, meaning the motor shaft turns $N$ times as far as the arm.

Sign conventions:
- Both shafts are parallel and are viewed from the same side. Positive angles are counterclockwise as viewed from that side, for both the motor angle $\theta_m$ and the arm angle $\theta_a$ (in rad).
- The armature voltage $v$ (V) and the armature current $i$ (A) have polarities chosen so that a positive $v$ drives a positive $i$. A positive $i$ produces a motor torque $K i$ in the positive (counterclockwise) $\theta_m$ direction.
- The back-emf is $K\dot\theta_m$. It opposes $v$ in the armature loop, so $v = R i + L\,\frac{di}{dt} + K\dot\theta_m$.

Parameters:

    Armature resistance            R   = 2        Ohm
    Armature inductance            L   = 0.01     H
    Torque / back-emf constant     K   = 0.05     N m/A  (= V s/rad)
    Motor rotor inertia            J_m = 2e-5     kg m^2
    Motor viscous friction         b_m = 1e-5     N m s/rad   (on motor shaft)
    Arm inertia about its joint    J_a = 0.04     kg m^2
    Arm viscous friction           b_a = 0.02     N m s/rad   (at arm joint)

Assume zero initial conditions. Derive the exact transfer function $G(s) = \Theta_a(s)/V(s)$ from armature voltage to arm angle. Give it as an exact ratio of polynomials in $s$ with exact rational coefficients, with the sign fixed by the stated conventions. Do not drop or approximate any term, including the inductance.

**Correct Answer:**
**Kinematics and sign.** There is one external mesh and both angles are measured counterclockwise from the same side. So the arm turns opposite to the motor, and $\theta_a = -\theta_m/N$.

**Torque transmission.** The gear is ideal, so the power it absorbs is zero. Let $\tau_m$ and $\tau_a$ be the gear torques on the motor shaft and on the arm, each positive counterclockwise. Then
$\tau_m\dot\theta_m + \tau_a\dot\theta_a = 0$.
Substituting $\dot\theta_a = -\dot\theta_m/N$ gives $\tau_m = \tau_a/N$.

**Arm equation:** $J_a\ddot\theta_a + b_a\dot\theta_a = \tau_a$.

**Reflection to the motor shaft.** Substitute $\theta_a = -\theta_m/N$ into the arm equation:
$\tau_a = -(J_a\ddot\theta_m + b_a\dot\theta_m)/N$, so $\tau_m = -(J_a\ddot\theta_m + b_a\dot\theta_m)/N^2$.

**Motor equation.** Start from $J_m\ddot\theta_m + b_m\dot\theta_m = K i + \tau_m$. Moving $\tau_m$ to the left gives
$J_{eq}\ddot\theta_m + b_{eq}\dot\theta_m = K i$, where

- $J_{eq} = J_m + J_a/N^2 = 2\times10^{-5} + 0.04/2500 = 3.6\times10^{-5}$
- $b_{eq} = b_m + b_a/N^2 = 10^{-5} + 0.02/2500 = 1.8\times10^{-5}$

**Electrical equation:** $(Ls + R)I = V - Ks\Theta_m$.

Eliminate $I$:
$$
\frac{\Theta_m}{V} = \frac{K}{s\left[(Ls+R)(J_{eq}s + b_{eq}) + K^2\right]}.
$$

Bracket term:
$(0.01s+2)(3.6\times10^{-5}s + 1.8\times10^{-5}) + 0.0025 = 3.6\times10^{-7}s^2 + 7.218\times10^{-5}s + 2.536\times10^{-3}$.

**Arm angle.** Use $\Theta_a = -\Theta_m/N$, with $K/N = 10^{-3}$:
$$
G(s) = \frac{-10^{-3}}{s\,(3.6\times10^{-7}s^2 + 7.218\times10^{-5}s + 2.536\times10^{-3})}.
$$

**Clear decimals.** Divide through by $3.6\times10^{-7}$:

- $10^{-3}/3.6\times10^{-7} = 25000/9$
- $7.218\times10^{-5}/3.6\times10^{-7} = 200.5$
- $2.536\times10^{-3}/3.6\times10^{-7} = 63400/9$

Final result:
$$
G(s) = \frac{\Theta_a(s)}{V(s)} = -\frac{50000}{18s^3 + 3609s^2 + 126800s} = -\frac{25000/9}{s^3 + \tfrac{401}{2}s^2 + \tfrac{63400}{9}s}.
$$

**Topic:**
Geared DC motor arm transfer function

### R3-002

**Question:**
Three open water tanks with vertical walls are arranged as follows. All levels are measured in metres above each tank's own bottom, all flows are in m$^3$/s, and time is in seconds.

- **Tank 1** has cross-sectional area $A_1 = 2$ m$^2$ and level $h_1$. A pump delivers volumetric flow $u_1$ into tank 1. Positive $u_1$ means water is added.
- **Tanks 1 and 2** are joined at their bottoms, at equal elevation, by a horizontal pipe with linear resistance $R_{12} = 0.5$ s/m$^2$. The flow from tank 1 to tank 2 is $q_{12} = (h_1 - h_2)/R_{12}$. This flow may be negative, meaning water moves from tank 2 to tank 1.
- **Tank 2** has area $A_2 = 1$ m$^2$ and level $h_2$. It also has two bottom outlets:
  - one outlet drains to the floor with flow $q_{20} = h_2/R_{20}$, where $R_{20} = 4$ s/m$^2$;
  - the other outlet discharges through free air into the top of tank 3 with flow $q_{23} = h_2/R_{23}$, where $R_{23} = 2$ s/m$^2$. This flow does not depend on $h_3$.
- **Tank 3** has area $A_3 = 4$ m$^2$ and level $h_3$. It drains to the floor through a bottom outlet with flow $q_{30} = h_3/R_3$, where $R_3 = 1$ s/m$^2$. A second pump *withdraws* water from tank 3 at volumetric flow $u_2$. Positive $u_2$ means water is removed from tank 3.

Assume all levels stay positive, so every relation above holds exactly.

Use the state vector $x = (h_1, h_2, h_3)^T$ and the input vector $u = (u_1, u_2)^T$. Write the model as $\dot x = A x + B u$.

Give the exact $3\times 3$ matrix $A$ and the exact $3\times 2$ matrix $B$, with every entry written as an exact rational number.

**Correct Answer:**
Apply volume conservation to each tank: area times $\dot h_i$ equals inflow minus outflow.

**Tank 1.**
$A_1\dot h_1 = u_1 - (h_1 - h_2)/R_{12}$, which gives $2\dot h_1 = u_1 - 2h_1 + 2h_2$.
Therefore $\dot h_1 = -h_1 + h_2 + \tfrac12 u_1$.

**Tank 2.**
$A_2\dot h_2 = (h_1 - h_2)/R_{12} - h_2/R_{23} - h_2/R_{20}$, which gives $\dot h_2 = 2h_1 - 2h_2 - \tfrac12 h_2 - \tfrac14 h_2$.
Therefore $\dot h_2 = 2h_1 - \tfrac{11}{4}h_2$.

**Tank 3.**
$A_3\dot h_3 = h_2/R_{23} - h_3/R_3 - u_2$, which gives $4\dot h_3 = \tfrac12 h_2 - h_3 - u_2$.
Therefore $\dot h_3 = \tfrac18 h_2 - \tfrac14 h_3 - \tfrac14 u_2$.

Two points need care:
- Because tank 2 discharges into tank 3 through free air, $h_3$ does not appear in tank 2's equation. This is why $A_{23} = 0$.
- Because positive $u_2$ removes water from tank 3, the entry $B_{32}$ is negative.

Final result:

$$
A=\begin{pmatrix}-1 & 1 & 0\\ 2 & -\tfrac{11}{4} & 0\\ 0 & \tfrac18 & -\tfrac14\end{pmatrix},\qquad B=\begin{pmatrix}\tfrac12 & 0\\ 0 & 0\\ 0 & -\tfrac14\end{pmatrix}.
$$

**Topic:**
Three-tank chain state-space derivation

### R3-003

**Question:**
A steel ball of mass $m = 0.05$ kg hangs below an electromagnet. Let $x > 0$ be the air gap in metres, measured **downward** from the magnet face to the ball, so gravity ($g = 9.81$ m/s$^2$) acts to increase $x$. The magnet pulls the ball **upward** with force of magnitude $F = k\,i^2/x^2$, where $i$ is the coil current and $k = 2.0\times10^{-4}$ N·m$^2$/A$^2$. The equation of motion is

$$
m\ddot x = m g - \frac{k\,i^2}{x^2}.
$$

The coil is driven by a voltage source $v$ (the input). The coil has resistance $R = 15\ \Omega$ and gap-dependent inductance $L(x) = L_1 + \dfrac{2k}{x}$ with $L_1 = 0.3$ H, so its flux linkage is $\lambda = L(x)\,i$. The electrical equation is

$$
v = R\,i + \frac{d}{dt}\big(L(x)\,i\big).
$$

This includes the motional back-EMF term $L'(x)\,\dot x\, i$.

Consider the equilibrium with constant current $i_0 = 0.8$ A, the corresponding constant voltage $v_0$, and the constant gap $x_0$. Linearize the model about this equilibrium with states $(\delta x, \delta\dot x, \delta i)$ and input $\delta v$. The open-loop transfer function from $\delta v$ to $\delta x$ has exactly one pole with positive real part.

Give that pole in s$^{-1}$, to 4 significant figures.

**Correct Answer:**
**Equilibrium**

Setting $\ddot x = 0$ gives $k i_0^2/x_0^2 = mg$, so

$$
x_0 = i_0\sqrt{k/(mg)} = 0.8\sqrt{2\times10^{-4}/0.4905} = 0.0161542 \text{ m}.
$$

The inductance at the equilibrium is

$$
L_0 = L(x_0) = 0.3 + \frac{4\times10^{-4}}{0.0161542} = 0.324761 \text{ H}.
$$

**Mechanical linearization**

Linearizing the equation of motion gives

$$
\delta\ddot x = a\,\delta x - b\,\delta i,
$$

with coefficients

$$
a = \frac{2k i_0^2}{m x_0^3} = \frac{2g}{x_0} = 1214.548\ \text{s}^{-2}, \qquad b = \frac{2k i_0}{m x_0^2} = \frac{2g}{i_0} = 24.525.
$$

**Electrical linearization**

Expanding the coil equation gives $v = R i + L(x)\,\dot i + L'(x)\,\dot x\, i$, where $L'(x) = -2k/x^2$. Linearizing about the equilibrium gives

$$
L_0\,\delta\dot i - c\,\delta\dot x + R\,\delta i = \delta v, \qquad c = \frac{2k i_0}{x_0^2} = m b.
$$

**Transfer function**

Taking Laplace transforms gives

$$
(s^2 - a)X = -bI, \qquad (L_0 s + R)\,I - c\,s\,X = V.
$$

Eliminating $I$:

$$
\frac{X(s)}{V(s)} = \frac{-b}{(s^2 - a)(L_0 s + R) + b c\, s}.
$$

There is no cancellation, because the numerator is a constant.

**Characteristic polynomial**

The coupling term simplifies: $bc = m b^2 = 4mg^2/i_0^2$, and $a(L_0 - L_1) = \dfrac{2g}{x_0}\cdot\dfrac{2k}{x_0} = \dfrac{4mg^2}{i_0^2}$. Therefore $bc = a(L_0 - L_1)$, and the denominator becomes

$$
L_0 s^3 + R s^2 - a L_1 s - aR = 0.
$$

With the numbers inserted:

$$
0.324761\,s^3 + 15\,s^2 - 364.364\,s - 18218.21 = 0.
$$

**Numerical solve**

- Evaluating at $s = 34$ gives $f(34) \approx -502.2$, with $f'(34) \approx 1781.9$.
- One Newton step gives $s \approx 34.28$.
- Then $f(34.28) \approx 0.539$ and $f'(34.28) \approx 1808.9$, so $s \approx 34.2797$.

**Other poles**

The roots sum to $-R/L_0 = -46.19$ and their product is $aR/L_0 = 56097$. The remaining two poles therefore satisfy $s^2 + 80.47 s + 1636.4 = 0$. This is a complex pair with real part $\approx -40.2$, so exactly one pole lies in the right half-plane.

For comparison, ignoring the back-EMF would give $\sqrt{a} = 34.85$, which is not the answer.

**Final answer:** the unstable open-loop pole is $s \approx 34.28\ \text{s}^{-1}$.

**Topic:**
Maglev linearization with back-EMF coupling

### R3-004

**Question:**
An ideal operational amplifier has its non-inverting input connected to ground. Treat the op-amp as ideal: infinite open-loop gain, infinite input impedance, zero output impedance, and no saturation. The circuit is wired as follows.

- **Input branch.** The input voltage source is connected to the inverting input through a resistor $R_1$ in series with a capacitor $C_1$. In order, the path runs: source terminal $\to R_1 \to C_1 \to$ inverting input.
- **Feedback branch.** A resistor $R_2$ in parallel with a capacitor $C_2$ is connected between the op-amp output and the inverting input.

The component values are $R_1 = 10\ \text{k}\Omega$, $C_1 = 10\ \mu\text{F}$, $R_2 = 100\ \text{k}\Omega$ and $C_2 = 0.5\ \mu\text{F}$.

Sign conventions:
- $v_i(t)$ is the potential of the source terminal (the free end of $R_1$) relative to ground.
- $v_o(t)$ is the potential of the op-amp output relative to ground.
- All initial conditions are zero.
- $s$ is the Laplace variable, with time in seconds.

Derive the transfer function $G(s) = V_o(s)/V_i(s)$. Keep its sign exactly as determined by the conventions above. Give it as an exact ratio of polynomials in $s$ with a **monic** denominator (leading coefficient of the denominator equal to 1) and exact numerical coefficients.

**Correct Answer:**
**Virtual ground.** The op-amp is ideal, so the inverting input sits at virtual ground ($V_- = 0$) and no current enters the op-amp input.

**Input-branch impedance.** $R_1$ and $C_1$ are in series:
$Z_1(s) = R_1 + \dfrac{1}{sC_1} = \dfrac{R_1C_1 s + 1}{sC_1}.$

**Feedback-branch impedance.** $R_2$ and $C_2$ are in parallel:
$Z_2(s) = \dfrac{R_2}{R_2C_2 s + 1}.$

**Current balance.** The same current $I = V_i/Z_1$ flows from the source toward the inverting node. It continues through $Z_2$, so $0 - V_o = I Z_2$. This gives
$G(s) = \dfrac{V_o}{V_i} = -\dfrac{Z_2}{Z_1} = -\dfrac{R_2C_1\, s}{(R_1C_1 s + 1)(R_2C_2 s + 1)}.$

**Numbers.**
- $R_1C_1 = 10^4 \cdot 10^{-5} = 0.1$ s
- $R_2C_2 = 10^5 \cdot 5\times10^{-7} = 0.05$ s
- $R_2C_1 = 10^5 \cdot 10^{-5} = 1$ s

Substituting these:
$G(s) = -\dfrac{s}{(0.1s+1)(0.05s+1)} = -\dfrac{s}{0.005s^2 + 0.15s + 1}.$

Multiplying numerator and denominator by 200 to make the denominator monic gives

Final result:
$G(s) = \dfrac{-200\,s}{s^2 + 30s + 200} = \dfrac{-200\,s}{(s+10)(s+20)}.$

**Topic:**
Inverting op-amp with RC impedances

### R3-005

**Question:**
A small heated block exchanges heat with surroundings at a fixed ambient temperature $T_a = 300$ K. Use absolute temperature $T(t)$ in kelvin for all model equations. The block's dynamics are

$$
C\,\frac{dT}{dt} = P(t) - hA\,(T - T_a) - \varepsilon\sigma A\,(T^4 - T_a^4),
$$

where $P(t)$ is the heater power in W, positive into the block. The parameters are:

```
heat capacity            C       = 60 J/K
convection coefficient   h       = 10 W/(m^2 K)
surface area             A       = 0.01 m^2
emissivity               eps     = 0.8
radiation constant       sigma   = 5.67e-8 W/(m^2 K^4)
ambient temperature      T_a     = 300 K
```

Report temperatures in degrees Celsius, using $T[^\circ\mathrm{C}] = T[\mathrm{K}] - 273.15$.

(a) With constant heater power $P_0 = 20$ W, the model has exactly one equilibrium temperature $T^\* > T_a$. Find $T^\*$ in $^\circ$C to 4 significant figures.

(b) Linearize the model about the equilibrium of part (a), writing $T = T^\* + \delta T$ and $P = P_0 + \delta P$. The result has the form $\tau\,\frac{d\,\delta T}{dt} = -\delta T + K\,\delta P$. Find the time constant $\tau$ in seconds to 4 significant figures.

(c) The block rests at the equilibrium of part (a). At $t = 0$ the heater power steps from 20 W to 22 W and is then held constant. Using the linearized model of part (b), find the block temperature at $t = 200$ s in $^\circ$C to 4 significant figures.

**Correct Answer:**
**(a) Equilibrium temperature.**

First compute the lumped constants:
- $\varepsilon\sigma A = 0.8 \cdot 5.67\times10^{-8} \cdot 0.01 = 4.536\times10^{-10}$ W/K$^4$
- $hA = 0.1$ W/K
- $\varepsilon\sigma A\,T_a^4 = 4.536\times10^{-10} \cdot 8.1\times10^{9} = 3.67416$ W

Setting $dT/dt = 0$ with $P_0 = 20$ gives

$$
g(T) = 0.1\,T + 4.536\times10^{-10}\,T^4 - (20 + 30 + 3.67416) = 0.1\,T + 4.536\times10^{-10}\,T^4 - 53.67416 = 0.
$$

The function $g$ is strictly increasing for $T > 0$, so there is a single root above $T_a$.

Solve by Newton's method starting from $T = 409$:
- $g(409) = -0.08110$
- $g'(409) = 0.1 + 1.8144\times10^{-9} \cdot 409^3 = 0.22414$
- After a second-order correction, $T^\* \approx 409.3616$ K.

In Celsius, $T^\* = 409.3616 - 273.15 = 136.2116\ ^\circ$C, so $T^\* \approx 136.2\ ^\circ$C.

**(b) Linearization.**

The partial derivative of the right-hand side with respect to $T$ is $-(hA + 4\varepsilon\sigma A\,T^{\*3})$. Define the loss conductance

$$
k = hA + 4\varepsilon\sigma A\,T^{\*3} = 0.1 + 1.8144\times10^{-9} \cdot (409.3616)^3 = 0.1 + 0.124467 = 0.224467\ \text{W/K}.
$$

The linearized model is $C\,\dot{\delta T} = -k\,\delta T + \delta P$. Dividing by $k$:

- $\tau = C/k = 60/0.224467 = 267.30$ s
- $K = 1/k = 4.4550$ K/W

So $\tau \approx 267.3$ s.

**(c) Linearized step response.**

With $\delta T(0) = 0$ and $\delta P = 2$ W, the first-order step response is

$$
\delta T(t) = K\,\delta P\,\big(1 - e^{-t/\tau}\big).
$$

At $t = 200$ s:
- $t/\tau = 200/267.30 = 0.748224$
- $e^{-0.748224} = 0.473206$
- $\delta T(200) = 8.90999 \cdot (1 - 0.473206) = 4.6937$ K

The block temperature is $T(200) = 136.2116 + 4.6937 = 140.9053\ ^\circ$C.

Final results:
- (a) $T^\* = 136.2\ ^\circ$C (409.4 K)
- (b) $\tau = 267.3$ s
- (c) $T(200\text{ s}) = 140.9\ ^\circ$C

**Topic:**
Radiative thermal body linearization and step

### R3-006

**Question:**
A block of mass $m_1 = 2$ kg rests on a fixed, frictionless plane inclined at $\theta = 30^\circ$ to the horizontal. A massless, frictionless pulley is mounted at the top of the incline. A linear spring of stiffness $k = 50$ N/m is attached to the block and lies parallel to the incline. Its other end connects to a massless, inextensible rope. The rope runs up the incline, passes over the pulley, and hangs vertically. A mass $m_2 = 1$ kg is attached to the free end of the rope. The hanging mass moves through a fluid that exerts a viscous force of magnitude $c\,|\dot{x}_2|$ opposing its velocity, with $c = 3$ N·s/m. There is no other friction or damping. Gravity is $g = 9.81$ m/s$^2$. Assume the rope stays taut and the masses never reach the pulley.

A control force $u(t)$ (in N) acts on the block, parallel to the incline. Positive $u$ pushes the block **up** the incline, toward the pulley.

With $u = 0$, the system can rest in a static equilibrium. Measure all coordinates from that configuration:
- $x_1$ (m) is the displacement of the block along the incline, positive **down** the incline (away from the pulley).
- $x_2$ (m) is the displacement of the hanging mass, positive **upward**.

Use the state vector $x = \begin{bmatrix} x_1 & \dot{x}_1 & x_2 & \dot{x}_2 \end{bmatrix}^T$ and write the model as $\dot{x} = A x + B u$.

Give the exact matrices $A$ (4×4) and $B$ (4×1), with every entry as an exact number.

**Correct Answer:**
**Spring elongation.** Let $\delta_0$ be the spring elongation at equilibrium.

- When the block moves down the incline by $x_1$, the spring stretches by $x_1$.
- When the hanging mass rises by $x_2$, the rope on the incline side lengthens by $x_2$. The spring's rope end therefore moves down the incline by $x_2$, which shortens the spring by $x_2$.

The elongation is therefore $\delta_0 + x_1 - x_2$, and the rope tension is $T = k(\delta_0 + x_1 - x_2)$. The pulley is massless and frictionless and the rope is massless, so this tension is the same at both ends. It pulls the block up the incline and pulls the hanging mass upward.

**Newton's law, block** (positive down the incline):
$m_1\ddot{x}_1 = m_1 g\sin\theta - T - u$

**Newton's law, hanging mass** (positive up):
$m_2\ddot{x}_2 = T - m_2 g - c\dot{x}_2$

**Equilibrium.** With $u = 0$ and both masses at rest, the two equations require $k\delta_0 = m_1 g\sin\theta$ and $k\delta_0 = m_2 g$. These are consistent because $m_1\sin 30^\circ = 2 \cdot \tfrac12 = 1 = m_2$. So $\delta_0 = m_2 g/k$.

**Deviation equations.** Substituting $k\delta_0$ cancels the gravity terms exactly. No linearization is needed:
$\ddot{x}_1 = -\frac{k}{m_1}(x_1 - x_2) - \frac{1}{m_1}u = -25x_1 + 25x_2 - \tfrac12 u$
$\ddot{x}_2 = \frac{k}{m_2}(x_1 - x_2) - \frac{c}{m_2}\dot{x}_2 = 50x_1 - 50x_2 - 3\dot{x}_2$

Final result:
$A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ -25 & 0 & 25 & 0 \\ 0 & 0 & 0 & 1 \\ 50 & 0 & -50 & -3 \end{bmatrix}, \quad B = \begin{bmatrix} 0 \\ -\tfrac12 \\ 0 \\ 0 \end{bmatrix}$

**Topic:**
Incline-spring-pulley state-space derivation

### R3-007

**Question:**
A solid sphere of mass $m = 0.5$ kg rolls without slipping on a hill. Its rolling kinetic energy is $\tfrac{1}{2}\cdot\tfrac{7}{5}\,m\,\dot s^2$, where $s$ is the arc length travelled by its center. The center of the sphere moves along the curve $y = -c\,x^2$ with $c = 0.25\ \text{m}^{-1}$. Here $y$ is the vertical coordinate, positive **upward**, and $x$ is the horizontal coordinate, positive **east**, both in meters. Gravity is $g = 9.8\ \text{m/s}^2$ and acts in the $-y$ direction.

Two other forces act on the sphere's center:
- a viscous drag force of magnitude $b\,|\dot s|$, with $b = 0.35$ N·s/m, directed opposite to the velocity;
- a horizontal control force of magnitude $|u|$ (in newtons). A **positive** $u$ pushes the sphere toward the **west**.

The state vector is ordered as $z = \begin{pmatrix} z_1 \\ z_2 \end{pmatrix} = \begin{pmatrix} \dot x \\ x \end{pmatrix}$. Velocity comes first.

Linearize the dynamics about the equilibrium at the hilltop, $z = 0$, $u = 0$, to obtain $\dot z = A z + B u$. Give the matrices $A$ ($2\times 2$) and $B$ ($2\times 1$) with every entry as an exact number (integer or fraction).

**Correct Answer:**
**Equation of motion.** Use $x$ as the generalized coordinate. Then $\dot y = -2cx\,\dot x$ and $\dot s^2 = \dot x^2(1+4c^2x^2)$.

- Kinetic energy: $T = \tfrac{7}{10} m \dot x^2 (1+4c^2x^2)$.
- Potential energy: $V = m g y = -m g c x^2$.

The generalized force along $x$ comes from two sources:
- The control force is $-u$ in the $x$ direction, because positive $u$ points west.
- The drag force, projected onto $x$, gives $-b\dot x(1+4c^2x^2)$.

Lagrange's equation, keeping only first-order terms about $x = 0$, gives
$$
\tfrac{7}{5} m\,\ddot x = 2 m g c\,x - b\,\dot x - u.
$$

**Numbers.**
- $\tfrac{7}{5}m = 0.7$
- $2mgc = 2(0.5)(9.8)(0.25) = 2.45$

So the equation becomes
$$
\ddot x = \frac{2.45}{0.7}x - \frac{0.35}{0.7}\dot x - \frac{1}{0.7}u = \frac{7}{2}x - \frac{1}{2}\dot x - \frac{10}{7}u.
$$

**State form.** With $z_1 = \dot x$ and $z_2 = x$:
- $\dot z_1 = -\tfrac12 z_1 + \tfrac72 z_2 - \tfrac{10}{7}u$
- $\dot z_2 = z_1$

Final result:
$$
A = \begin{pmatrix} -\tfrac{1}{2} & \tfrac{7}{2} \\ 1 & 0 \end{pmatrix},\qquad B = \begin{pmatrix} -\tfrac{10}{7} \\ 0 \end{pmatrix}.
$$

**Topic:**
Linearized rolling ball on hilltop

### R3-008

**Question:**
A quarter-car vehicle model has no damping. It consists of a sprung mass $m_s = 280$ kg (the body), connected by a linear suspension spring of stiffness $k_s = 38\,000$ N/m to an unsprung mass $m_u = 30$ kg (wheel and axle). The unsprung mass is connected to the ground by a linear tire spring of stiffness $k_t = 300\,000$ N/m. The ground is fixed (no road input). Both masses move only vertically. Let $x_s$ and $x_u$ be their displacements from static equilibrium, positive upward. Gravity only sets the static equilibrium and can be ignored.

Derive the equations of free motion. Find all natural frequencies of the system, in rad/s. This two-degree-of-freedom system has exactly two. Give each one to 4 significant figures.

**Correct Answer:**
**Equations of motion.** Apply Newton's law to each mass:

$m_s \ddot x_s = -k_s (x_s - x_u)$

$m_u \ddot x_u = k_s (x_s - x_u) - k_t x_u$

In matrix form this is $M\ddot{x} + Kx = 0$, with
$M = \begin{pmatrix} 280 & 0 \\ 0 & 30 \end{pmatrix}$ and $K = \begin{pmatrix} k_s & -k_s \\ -k_s & k_s + k_t \end{pmatrix} = \begin{pmatrix} 38000 & -38000 \\ -38000 & 338000 \end{pmatrix}$.

**Characteristic equation.** Substitute $x = v\,e^{j\omega t}$ and require $\det(K - \omega^2 M) = 0$. Let $\lambda = \omega^2$. This gives

$m_s m_u \lambda^2 - \big(m_s(k_s + k_t) + m_u k_s\big)\lambda + k_s k_t = 0.$

**Numbers.**
- $a = m_s m_u = 8400$
- $b = 280 \cdot 338000 + 30 \cdot 38000 = 94\,640\,000 + 1\,140\,000 = 95\,780\,000$
- $c = k_s k_t = 1.14 \times 10^{10}$

The discriminant is $b^2 - 4ac = 9.1738084\times 10^{15} - 3.8304 \times 10^{14} = 8.7907684 \times 10^{15}$. Its square root is $\sqrt{b^2-4ac} \approx 9.3759098 \times 10^{7}$.

The two roots in $\lambda$ are:

$\lambda_1 = \dfrac{95.78\times10^6 - 93.759098\times10^6}{16800} \approx 120.292\ \text{s}^{-2}$

$\lambda_2 = \dfrac{95.78\times10^6 + 93.759098\times10^6}{16800} \approx 11282.09\ \text{s}^{-2}$

Check: $\lambda_1\lambda_2 \approx 1.3571\times10^6$, which equals $c/a$.

**Natural frequencies.**
- $\omega_1 = \sqrt{\lambda_1} \approx 10.96776$ rad/s. This is the body (sprung-mass) mode.
- $\omega_2 = \sqrt{\lambda_2} \approx 106.2172$ rad/s. This is the wheel-hop mode.

**Final result:** The two natural frequencies are $\omega_1 \approx 10.97$ rad/s and $\omega_2 \approx 106.2$ rad/s.

**Topic:**
Undamped quarter-car natural frequencies

### R3-009

**Question:**
Two open tanks are connected in series, and both tanks are coupled through their levels. All variables are deviations from a steady operating point, and all flow laws are linear.

- Tank 1 has a constant cross-sectional area $A_1 = 2\ \text{m}^2$ and level $h_1(t)$ in m. Tank 2 has a constant cross-sectional area $A_2 = 1\ \text{m}^2$ and level $h_2(t)$ in m.
- An inflow $q_{in}(t)$ in m$^3$/s enters tank 1 only. This is the input.
- A connecting pipe between the tank bottoms carries the flow $q_{12}(t) = \dfrac{h_1(t) - h_2(t)}{R_1}$ from tank 1 to tank 2, with $R_1 = 0.5\ \text{s/m}^2$. A negative $q_{12}$ means the flow goes from tank 2 to tank 1.
- Tank 2 drains through a valve to the atmosphere. Its outflow is $q_{out}(t) = \dfrac{h_2(t)}{R_2}$, with $R_2 = 2\ \text{s/m}^2$.
- There is no other inflow or outflow.

The output is the **volumetric outflow rate** $q_{out}(t)$ of tank 2, in m$^3$/s. It is **not** the level $h_2(t)$.

Find the exact transfer function $G(s) = \dfrac{Q_{out}(s)}{Q_{in}(s)}$ with zero initial conditions. Give it in the form $G(s) = \dfrac{b_0}{s^2 + a_1 s + a_0}$, where the denominator is monic, and state the exact values of $b_0$, $a_1$ and $a_0$.

**Correct Answer:**
**Mass balances.**

$A_1\dot h_1 = q_{in} - \dfrac{h_1-h_2}{R_1}$, which gives $2\dot h_1 = q_{in} - 2(h_1 - h_2)$, so $\dot h_1 = \tfrac12 q_{in} - h_1 + h_2$.

$A_2\dot h_2 = \dfrac{h_1-h_2}{R_1} - \dfrac{h_2}{R_2}$, which gives $\dot h_2 = 2h_1 - 2h_2 - \tfrac12 h_2 = 2h_1 - 2.5h_2$.

**Laplace transform with zero initial conditions.**

From the second equation, $(s+2.5)H_2 = 2H_1$, so $H_1 = \tfrac12(s+2.5)H_2$.

From the first equation, $(s+1)H_1 = \tfrac12 Q_{in} + H_2$.

Substituting $H_1$ into the first equation:
$\tfrac12(s+1)(s+2.5)H_2 - H_2 = \tfrac12 Q_{in}$.

Multiplying by 2 gives $\left[(s+1)(s+2.5) - 2\right]H_2 = Q_{in}$, so
$\dfrac{H_2}{Q_{in}} = \dfrac{1}{s^2 + 3.5s + 0.5}$.

**Output equation.**

$Q_{out} = H_2/R_2 = \tfrac12 H_2$. Therefore
$$
G(s) = \frac{Q_{out}(s)}{Q_{in}(s)} = \frac{0.5}{s^2 + 3.5s + 0.5} = \frac{1}{2s^2 + 7s + 1}.
$$

**Sanity check.** The DC gain is $G(0) = 1$. This is expected, because at steady state all of the inflow must leave through the outlet. The level transfer function $H_2/Q_{in}$ is a different quantity. It has a DC gain of $R_2 = 2$, which makes it a factor of 2 larger.

Final result:
$G(s) = \dfrac{1/2}{s^2 + \tfrac72 s + \tfrac12}$, so $b_0 = \tfrac12$, $a_1 = \tfrac72$ and $a_0 = \tfrac12$.

**Topic:**
Interacting tanks: outflow-rate transfer function

### R3-010

**Question:**
Two identical planar pendulums hang from fixed pivots $O_1$ (left) and $O_2$ (right). The pivots are at the same height and a horizontal distance $d = 0.6$ m apart. Each pendulum is a point mass $m = 0.5$ kg on a massless rigid rod of length $L = 1$ m.

A linear spring with stiffness $k = 20$ N/m connects the two rods. On each rod it is attached at a distance $a = 0.4$ m below the pivot. Its natural length equals $d$, so the spring is unstretched when both pendulums hang straight down.

Each pivot has viscous friction that produces a torque $-c\,\dot\theta_i$, with $c = 0.1$ N·m·s/rad. Use $g = 9.8$ m/s².

Conventions:
- $\theta_1$ and $\theta_2$ are the angles of the left and right rods from the downward vertical.
- Both angles are positive counterclockwise as seen by the viewer, so a positive angle moves that bob to the right.
- A control torque $u$ (N·m) acts on the left pendulum about $O_1$ only, positive counterclockwise.

Linearize the equations of motion about $\theta_1=\theta_2=0$, $\dot\theta_1=\dot\theta_2=0$, $u=0$ for small angles. Write the result as $\dot x = A x + B u$ with state $x = [\theta_1,\ \dot\theta_1,\ \theta_2,\ \dot\theta_2]^T$.

Give the matrices $A$ ($4\times 4$) and $B$ ($4\times 1$) with every entry as an exact number (terminating decimals are acceptable).

**Correct Answer:**
**Geometry.** Rotating a downward rod counterclockwise by $\theta$ moves a point at distance $r$ below the pivot to $(r\sin\theta,\,-r\cos\theta)$ relative to the pivot.

The spring attachment points are therefore:
- left: $(a\sin\theta_1,\,-a\cos\theta_1)$
- right: $(d + a\sin\theta_2,\,-a\cos\theta_2)$

To first order, the spring stays horizontal and its extension is $a(\theta_2-\theta_1)$.

**Spring forces.** When $\theta_2>\theta_1$ the spring is stretched.
- It pulls the left rod to the right with $F_x = k a(\theta_2-\theta_1)$.
- It pulls the right rod with the opposite force.

A horizontal force $F_x$ applied at $(a\sin\theta,\,-a\cos\theta)$ gives a torque about the pivot of $a\cos\theta\,F_x \approx aF_x$.

The spring torques are therefore:
- on pendulum 1: $k a^2(\theta_2-\theta_1)$
- on pendulum 2: $-k a^2(\theta_2-\theta_1)$

**Equations of motion.** The moment of inertia is $J = mL^2 = 0.5$ kg·m², and gravity gives a torque $-mgL\theta_i$. So:

$$
mL^2\ddot\theta_1 = -mgL\,\theta_1 - c\dot\theta_1 - ka^2(\theta_1-\theta_2) + u
$$

$$
mL^2\ddot\theta_2 = -mgL\,\theta_2 - c\dot\theta_2 - ka^2(\theta_2-\theta_1)
$$

**Coefficients.**
- $g/L = 9.8$
- $ka^2/(mL^2) = 20\cdot 0.16/0.5 = 6.4$
- $c/(mL^2) = 0.2$
- $1/(mL^2) = 2$

Thus:

$$
\ddot\theta_1 = -16.2\,\theta_1 - 0.2\,\dot\theta_1 + 6.4\,\theta_2 + 2u
$$

$$
\ddot\theta_2 = 6.4\,\theta_1 - 16.2\,\theta_2 - 0.2\,\dot\theta_2
$$

Final result:

$$
A=\begin{bmatrix}0&1&0&0\\-16.2&-0.2&6.4&0\\0&0&0&1\\6.4&0&-16.2&-0.2\end{bmatrix},\qquad B=\begin{bmatrix}0\\2\\0\\0\end{bmatrix}
$$

**Topic:**
Coupled pendulums linearized state-space model

### R3-011

**Question:**
A prey population $x(t)$ and a predator population $y(t)$ evolve according to a Lotka–Volterra model in which the prey is harvested at a constant rate $u$, which acts as the input:

$$
\dot{x} = a\,x - b\,x\,y - u, \qquad \dot{y} = -c\,y + d\,x\,y,
$$

with parameters $a = 2$, $b = 1$, $c = 3$, $d = 1$. The harvesting rate is held constant at $u = 2$.

Work through the following three stages. Each stage uses the result of the one before it.

1. Find the interior equilibrium $(x^*, y^*)$, meaning the equilibrium with $x^* > 0$ and $y^* > 0$. Show that there is exactly one such equilibrium.
2. Linearize the system about $(x^*, y^*)$ with $u$ held fixed. Give the $2\times 2$ Jacobian matrix $A = \partial f/\partial (x,y)$ evaluated at that equilibrium, where the state is ordered as $(x, y)$.
3. Find all eigenvalues of $A$.

Give your final answer as the set of all eigenvalues of $A$, written as exact expressions in the form $p \pm i\,q$, where $p$ and $q$ are exact real numbers that may include radicals.

**Correct Answer:**
**Stage 1: equilibrium.**

Set $\dot{y} = 0$. This gives $y(-c + d x) = 0$. Because we need $y^* > 0$, it follows that $x^* = c/d = 3$. This value is unique.

Set $\dot{x} = 0$. This gives $a x^* - b x^* y^* - u = 0$, so

$$
y^* = \frac{a x^* - u}{b x^*} = \frac{6 - 2}{3} = \frac{4}{3} > 0.
$$

The interior equilibrium is therefore unique: $(x^*, y^*) = (3, 4/3)$.

**Stage 2: Jacobian.**

In general,

$$
A = \begin{pmatrix} a - b y & -b x \\ d y & -c + d x \end{pmatrix}.
$$

At $(3, 4/3)$:

$$
A = \begin{pmatrix} 2 - 4/3 & -3 \\ 4/3 & 0 \end{pmatrix} = \begin{pmatrix} 2/3 & -3 \\ 4/3 & 0 \end{pmatrix}.
$$

As a consistency check, $a - b y^* = u/x^*$, so the trace equals $u/x^* = 2/3$.

**Stage 3: eigenvalues.**

The trace and determinant are

$$
\operatorname{tr}A = \tfrac{2}{3}, \qquad \det A = 0 - (-3)\cdot\tfrac{4}{3} = 4.
$$

The characteristic polynomial is $\lambda^2 - \tfrac{2}{3}\lambda + 4 = 0$. Solving it gives

$$
\lambda = \tfrac{1}{3} \pm \sqrt{\tfrac{1}{9} - 4} = \tfrac{1}{3} \pm i\,\sqrt{\tfrac{35}{9}} = \tfrac{1}{3} \pm i\,\tfrac{\sqrt{35}}{3}.
$$

The real part is positive, so harvesting turns the equilibrium into an unstable focus.

**Final answer:** the eigenvalues are $\left\{\tfrac{1}{3} + i\,\tfrac{\sqrt{35}}{3},\ \tfrac{1}{3} - i\,\tfrac{\sqrt{35}}{3}\right\}$, which are approximately $0.3333 \pm 1.972\,i$.

**Topic:**
Harvested Lotka-Volterra equilibrium linearization

### R3-012

**Question:**
A permanent-magnet DC motor drives an inertial load. Let $v(t)$ be the armature voltage in V, $i(t)$ the armature current in A, $\omega(t)$ the shaft angular speed in rad/s, and $\tau_\ell(t)$ an external load torque in N·m. The parameters are:

armature resistance $R = 2\ \Omega$
armature inductance $L = 0.5$ H
torque constant $K_t = 0.1$ N·m/A
back-emf constant $K_b = 0.1$ V·s/rad
rotor plus load inertia $J = 0.02$ kg·m²
viscous friction coefficient $b = 0.004$ N·m·s/rad

Sign conventions:
- Positive $v$ drives positive $i$ through the armature.
- Positive $i$ produces a motor torque $K_t i$ in the direction of positive $\omega$.
- The back emf $K_b\,\omega$ opposes the applied voltage.
- Viscous friction torque is $b\,\omega$ and opposes positive $\omega$.
- **The external torque $\tau_\ell$ is defined positive when it acts in the same direction as positive $\omega$, so a positive $\tau_\ell$ aids the rotation.**

All initial conditions are zero. Write the output as
$$
\Omega(s) = \begin{bmatrix} G_v(s) & G_\ell(s) \end{bmatrix} \begin{bmatrix} V(s) \\ T_\ell(s) \end{bmatrix}.
$$

Find the exact $1\times 2$ transfer matrix $\begin{bmatrix} G_v(s) & G_\ell(s) \end{bmatrix}$. Give each entry as a ratio of polynomials in $s$ with a monic denominator and exact rational or integer coefficients. Pay attention to the sign of each numerator.

**Correct Answer:**
**Governing equations under the stated conventions.**

Electrical (KVL): $L\,\dfrac{di}{dt} + R\,i = v - K_b\,\omega$

Mechanical: $J\,\dfrac{d\omega}{dt} + b\,\omega = K_t\,i + \tau_\ell$

The load torque enters with a plus sign because it is defined positive in the direction of positive $\omega$.

**Laplace transform with zero initial conditions.**

$I(s) = \dfrac{V(s) - K_b\,\Omega(s)}{Ls + R}$

$(Js + b)\,\Omega(s) = K_t\,I(s) + T_\ell(s)$

Substitute $I(s)$ and multiply through by $(Ls+R)$:

$$
\big[(Js+b)(Ls+R) + K_t K_b\big]\,\Omega(s) = K_t\,V(s) + (Ls+R)\,T_\ell(s).
$$

**Substitute the numbers.**

The denominator is
$(0.02s + 0.004)(0.5s + 2) + 0.01 = 0.01s^2 + 0.042s + 0.018$.

Multiplying numerator and denominator by 100 gives the monic denominator $s^2 + 4.2s + 1.8$.

The voltage numerator is $100\,K_t = 10$.

The load numerator is $100\,(0.5s + 2) = 50s + 200$.

**Result.**

$$
G_v(s) = \frac{10}{s^2 + 4.2\,s + 1.8}, \qquad G_\ell(s) = \frac{50\,s + 200}{s^2 + 4.2\,s + 1.8}.
$$

With exact rational coefficients, the denominator is $s^2 + \tfrac{21}{5}s + \tfrac{9}{5}$.

Both numerators are positive. If the load torque had been taken as opposing rotation, $G_\ell$ would have the opposite sign.

Final answer:
$$
\begin{bmatrix} G_v(s) & G_\ell(s)\end{bmatrix} = \begin{bmatrix} \dfrac{10}{s^2+4.2s+1.8} & \dfrac{50s+200}{s^2+4.2s+1.8}\end{bmatrix}.
$$

**Topic:**
DC motor transfer matrix with load torque

### R3-013

**Question:**
A linear system is described by a signal-flow graph with nodes $u, x_1, x_2, x_3, x_4, y$. Each node's signal equals the sum, over all branches entering that node, of (branch gain) $\times$ (signal at the branch's source node). The input $u$ is a source node, so it has no incoming branches. The branches are:

| From | To | Gain |
|---|---|---|
| $u$ | $x_1$ | $1$ |
| $x_1$ | $x_2$ | $\dfrac{2}{s}$ |
| $x_2$ | $x_3$ | $3$ |
| $x_3$ | $x_4$ | $\dfrac{1}{s+1}$ |
| $x_4$ | $y$ | $1$ |
| $x_2$ | $x_1$ | $-1$ |
| $x_4$ | $x_3$ | $-4$ |
| $x_4$ | $x_1$ | $-1$ |
| $u$ | $x_3$ | $5$ |

No other branches exist. All signs are already included in the branch gains, so there is no additional sign at summing points.

(a) List all loops in the graph with their loop gains. List all pairs of non-touching loops. List all forward paths from $u$ to $y$, each with its path gain and its cofactor $\Delta_k$.

(b) Using Mason's gain rule, find the exact transfer function $T(s) = Y(s)/U(s)$. Give it as a ratio of polynomials in $s$ with no common factors and a monic denominator.

**Correct Answer:**
**Loops.** A loop is a closed path that visits no node twice.
- $L_1$: $x_1 \to x_2 \to x_1$, with gain $\frac{2}{s}(-1) = -\frac{2}{s}$.
- $L_2$: $x_3 \to x_4 \to x_3$, with gain $\frac{1}{s+1}(-4) = -\frac{4}{s+1}$.
- $L_3$: $x_1 \to x_2 \to x_3 \to x_4 \to x_1$, with gain $\frac{2}{s}\cdot 3\cdot\frac{1}{s+1}\cdot(-1) = -\frac{6}{s(s+1)}$.

There are no other loops, so there are 3 loops in total.

**Non-touching pairs.** $L_1$ uses nodes $\{x_1, x_2\}$ and $L_2$ uses nodes $\{x_3, x_4\}$, so they do not touch. $L_3$ shares nodes with both $L_1$ and $L_2$. The only non-touching pair is therefore $(L_1, L_2)$, with product $L_1 L_2 = \frac{8}{s(s+1)}$. No three loops are mutually non-touching.

**Graph determinant.**
$$
\Delta = 1 - (L_1 + L_2 + L_3) + L_1 L_2 = 1 + \frac{2}{s} + \frac{4}{s+1} + \frac{6}{s(s+1)} + \frac{8}{s(s+1)}.
$$
Multiplying by $s(s+1)$:
$$
s(s+1)\Delta = s^2 + s + 2s + 2 + 4s + 14 = s^2 + 7s + 16.
$$

**Forward paths.**
- $P_1$: $u \to x_1 \to x_2 \to x_3 \to x_4 \to y$, with gain $\frac{6}{s(s+1)}$. This path touches all three loops, so $\Delta_1 = 1$.
- $P_2$: $u \to x_3 \to x_4 \to y$, with gain $\frac{5}{s+1}$. This path touches $L_2$ and $L_3$ but not $L_1$, so $\Delta_2 = 1 - L_1 = \frac{s+2}{s}$.

**Mason's rule numerator.**
$$
P_1\Delta_1 + P_2\Delta_2 = \frac{6}{s(s+1)} + \frac{5(s+2)}{s(s+1)} = \frac{5s+16}{s(s+1)}.
$$

**Result.**
$$
T(s) = \frac{5s+16}{s^2+7s+16}
$$

The numerator root $s = -3.2$ is not a root of the denominator, since $10.24 - 22.4 + 16 \neq 0$. The fraction is therefore already in lowest terms.

**Final answer:** $T(s) = \dfrac{5s+16}{s^2+7s+16}$

**Topic:**
Mason's rule with non-touching loops

### R3-014

**Question:**
Consider the rational function

$$
F(s) = \frac{3s^3 + 2s^2 - s + 4}{(s+2)^3\,(s+5)}.
$$

It has the unique partial-fraction expansion

$$
F(s) = \frac{A}{s+2} + \frac{B}{(s+2)^2} + \frac{C}{(s+2)^3} + \frac{D}{s+5},
$$

where $A$, $B$, $C$ and $D$ are real constants.

Find all four constants $A$, $B$, $C$ and $D$. Give each one as an exact fraction in lowest terms, not as a decimal.

**Correct Answer:**
Let $N(s) = 3s^3 + 2s^2 - s + 4$.

**Simple pole at $s=-5$.**
$D = \left.(s+5)F(s)\right|_{s=-5} = \dfrac{N(-5)}{(-5+2)^3}$.

$N(-5) = -375 + 50 + 5 + 4 = -316$, and $(-3)^3 = -27$.

So $D = \dfrac{-316}{-27} = \dfrac{316}{27}$.

**Triple pole at $s=-2$.**
Define $G(s) = (s+2)^3 F(s) = \dfrac{N(s)}{s+5}$. Then
$C = G(-2)$, $B = G'(-2)$ and $A = \tfrac12 G''(-2)$.

To make the derivatives easy, divide $N$ by $(s+5)$ using synthetic division with root $-5$:
- Coefficients $3, 2, -1, 4$ give $3,\ -13,\ 64$ with remainder $-316$.
- So $G(s) = 3s^2 - 13s + 64 - \dfrac{316}{s+5}$.

The three derivatives are:
- $G(-2) = 12 + 26 + 64 - \dfrac{316}{3} = 102 - \dfrac{316}{3} = -\dfrac{10}{3}$, so $C = -\dfrac{10}{3}$.
- $G'(s) = 6s - 13 + \dfrac{316}{(s+5)^2}$, so $G'(-2) = -25 + \dfrac{316}{9} = \dfrac{91}{9}$. Hence $B = \dfrac{91}{9}$.
- $G''(s) = 6 - \dfrac{632}{(s+5)^3}$, so $G''(-2) = 6 - \dfrac{632}{27} = -\dfrac{470}{27}$. Hence $A = -\dfrac{235}{27}$.

**Consistency check.**
As $s\to\infty$, $sF(s)\to 3$, and this limit also equals $A + D$.
Here $A + D = \dfrac{-235 + 316}{27} = \dfrac{81}{27} = 3$, which agrees.

Final result:
$$
A = -\frac{235}{27},\quad B = \frac{91}{9},\quad C = -\frac{10}{3},\quad D = \frac{316}{27}.
$$

**Topic:**
Partial fractions with a triple pole

### R3-015

**Question:**
Consider a unity negative-feedback loop with plant and controller

$$
P(s)=\frac{(s-2)(s+5)}{(s+1)^2\,(s+4)\,(s^2+4s+13)},\qquad C(s)=\frac{3\,(s+1)(s+4)^2}{s\,(s+5)(s+10)}.
$$

Form the loop transfer function $L(s)=C(s)P(s)$. Then cancel every common factor between the numerator and denominator exactly. Count multiplicities, so a repeated factor cancels only as many times as it appears on both sides. Call the result the reduced $L(s)$.

Use these definitions for the reduced $L(s)=N(s)/D(s)$, where $N$ and $D$ are coprime polynomials:

- The **relative degree** is $\deg D-\deg N$.
- The **finite zeros** are the roots of $N(s)$, listed with multiplicity.
- The **number of zeros at infinity**, counted with multiplicity, is the integer $m\geq 0$ for which $\lim_{s\to\infty} s^{m}L(s)$ is finite and nonzero.

Note that the finite zeros of the reduced $L(s)$ are not the same as the list of all numerator roots of $C(s)$ and $P(s)$ before cancellation.

Give the following:

(a) the relative degree of the reduced $L(s)$, as an integer;

(b) all finite zeros of the reduced $L(s)$, as a set with multiplicities stated;

(c) the number of zeros at infinity of the reduced $L(s)$, as an integer.

**Correct Answer:**
**Unreduced product.**

$$
L(s)=\frac{3\,(s-2)(s+5)(s+1)(s+4)^2}{s\,(s+5)(s+10)(s+1)^2(s+4)(s^2+4s+13)}.
$$

The numerator has degree 5. The denominator has degree 8.

**Cancellations.** Each cancellation uses the multiplicities on both sides.

- $(s+5)$: it appears once in the numerator (from $P$) and once in the denominator (from $C$). It cancels completely.
- $(s+1)$: it appears once in the numerator and twice in the denominator. One factor of $(s+1)$ is left in the denominator.
- $(s+4)$: it appears twice in the numerator and once in the denominator. One factor of $(s+4)$ is left in the numerator.
- $(s-2)$, $s$, $(s+10)$ and $s^2+4s+13$ (roots $-2\pm 3j$) have no partner, so they stay.

**Reduced loop transfer function.**

$$
L(s)=\frac{3\,(s-2)(s+4)}{s\,(s+1)(s+10)(s^2+4s+13)}.
$$

Here $\deg N=2$ and $\deg D=5$, and $N$ and $D$ are coprime.

**(a) Relative degree.** $5-2=3$. Each exact cancellation removes one degree from the numerator and one from the denominator, so this also equals the unreduced value $8-5=3$.

**(b) Finite zeros.** The roots of $N(s)$ are $\{2,\,-4\}$, each simple (multiplicity 1).

- $-5$ is not a zero, because it was cancelled.
- $-4$ is a zero only once, not twice.
- $-1$ is not a zero; it is a remaining pole.

**(c) Zeros at infinity.** For large $s$, $L(s)\approx 3s^2/s^5=3/s^3$. So $s^3L(s)\to 3$, which is finite and nonzero. That gives $m=3$.

**Final result:** (a) relative degree $=3$; (b) finite zeros $=\{2,\,-4\}$, each of multiplicity 1; (c) number of zeros at infinity $=3$.

**Topic:**
Zeros and relative degree after cancellation

### R3-016

**Question:**
Consider the transfer function

$$
G(s) = \frac{N(s)}{D(s)} = \frac{s^3 + a\,s^2 + (a+3)\,s + a^2 - 4}{(s+1)(s+2)(s+5)},
$$

where $a$ is a real parameter. In this question, a "zero of $G$" means any root of the numerator polynomial $N(s)$, including repeated roots. A zero "on the imaginary axis" means a root of the form $s = j\omega$ with $\omega$ real, and this includes $s = 0$.

Find **all** real values of $a$ for which $G(s)$ has at least one zero on the imaginary axis. For each such value of $a$, list **all** of the zeros of $G$ that lie on the imaginary axis.

Give every value of $a$ and every zero location as an exact expression, such as a rational number or a surd. Do not give decimals.

**Correct Answer:**
**Method.** Put $s = j\omega$, with $\omega$ real, into $N(s)$:

$$
N(j\omega) = -j\omega^3 - a\omega^2 + j(a+3)\omega + a^2 - 4.
$$

$N(j\omega) = 0$ only if the real part and the imaginary part are both zero:

- Real part: $a^2 - 4 - a\omega^2 = 0$
- Imaginary part: $\omega\,(a + 3 - \omega^2) = 0$

**Case 1: $\omega = 0$, a zero at the origin.** The real-part equation becomes $a^2 - 4 = 0$, so $a = \pm 2$.
- $a = 2$: $N(s) = s^3 + 2s^2 + 5s = s(s^2 + 2s + 5)$. The roots are $0$ and $-1 \pm 2j$. The only imaginary-axis zero is $s = 0$.
- $a = -2$: $N(s) = s^3 - 2s^2 + s = s(s-1)^2$. The roots are $0$ and $1$ (double). The only imaginary-axis zero is $s = 0$.

**Case 2: $\omega \neq 0$.** The imaginary-part equation gives $\omega^2 = a + 3$, which needs $a > -3$. Substitute into the real-part equation:

$$
a^2 - 4 - a(a+3) = 0 \;\Rightarrow\; -3a - 4 = 0 \;\Rightarrow\; a = -\tfrac{4}{3}.
$$

This gives $\omega^2 = \tfrac{5}{3} > 0$, so the case is valid. Check by factoring:

$$
N(s) = s^3 - \tfrac{4}{3}s^2 + \tfrac{5}{3}s - \tfrac{20}{9} = \left(s^2 + \tfrac{5}{3}\right)\left(s - \tfrac{4}{3}\right).
$$

The imaginary-axis zeros are $s = \pm j\sqrt{5/3} = \pm j\,\tfrac{\sqrt{15}}{3}$. The third zero, $s = 4/3$, is real.

The two cases cover every possibility, so there are no other values of $a$.

**Final result.** There are exactly three values of $a$:
- $a = -2$: one imaginary-axis zero, at $s = 0$.
- $a = -\tfrac{4}{3}$: two imaginary-axis zeros, at $s = \pm j\,\tfrac{\sqrt{15}}{3}$ (that is, $\pm j\sqrt{5/3}$).
- $a = 2$: one imaginary-axis zero, at $s = 0$.

**Topic:**
Imaginary-axis zeros of parametrized transfer function

### R3-018

**Question:**
A unity-feedback loop has the following blocks and signals (all signals are Laplace transforms; zero initial conditions):

- Outer summing junction: $E(s) = R(s) - Y(s)$ (negative feedback of the measured output, sensor gain 1).
- Controller: $V(s) = C(s)E(s)$ with $C(s) = \dfrac{4(s+1)}{s}$.
- Inner summing junction, placed between the controller and the plant: the disturbance $D(s)$ enters on the **minus** input. The junction output is $U(s) = V(s) - D(s)$.
- Plant: $Y(s) = P(s)U(s)$ with $P(s) = \dfrac{3}{(s+2)(s+5)}$.

Set $R(s) = 0$. Find the exact closed-loop transfer function $G_{yd}(s) = Y(s)/D(s)$. Write it as a single ratio of polynomials in $s$, with the denominator monic and both numerator and denominator fully expanded. Include the overall sign.

**Correct Answer:**
With $R = 0$, the outer junction gives $E = -Y$, so $V = -C\,Y$.

The inner junction gives $U = V - D = -C\,Y - D$.

The plant gives $Y = P\,U = -P C\,Y - P\,D$. Rearranging, $Y(1 + PC) = -P\,D$, so
$$
G_{yd} = \frac{-P}{1 + PC}.
$$

Substitute the blocks. $PC = \dfrac{12(s+1)}{s(s+2)(s+5)}$, so
$$
G_{yd} = \frac{-3/((s+2)(s+5))}{1 + \dfrac{12(s+1)}{s(s+2)(s+5)}} = \frac{-3s}{s(s+2)(s+5) + 12(s+1)}.
$$

Expand the denominator: $s(s^2 + 7s + 10) + 12s + 12 = s^3 + 7s^2 + 22s + 12$.

The minus sign comes from the disturbance entering the minus input of the inner junction. If it entered a plus input, the sign would be the opposite.

Final result:
$$
G_{yd}(s) = \frac{Y(s)}{D(s)} = \frac{-3s}{s^3 + 7s^2 + 22s + 12}
$$

**Topic:**
Disturbance-to-output transfer with signed junction

### R3-019

**Question:**
A first-order system is described by the ODE

$$
2\,\frac{dy}{dt} + y(t) = 3\,u(t), \qquad y(0) = 0.
$$

The input is a finite ramp pulse:

$$
u(t) = \begin{cases} 0.5\,t, & 0 \leq t < 4 \\ 0, & t \geq 4 \end{cases}
$$

with $u(t) = 0$ for $t < 0$. Time is in seconds.

(a) Find the exact closed-form expression for $y(t)$ valid for all $t \geq 4$. Simplify it to the form $y(t) = C\,e^{-t/2}$ and give $C$ exactly in terms of $e$.

(b) Using your result, give $y(6)$ as a decimal to 4 significant figures.

**Correct Answer:**
**Model.** The time constant is $\tau = 2$ and the static gain is $K = 3$, so $G(s) = \dfrac{3}{2s+1}$.

**Phase 1: $0 \leq t \leq 4$.** The input is $u = 0.5t$, so $Ku = 1.5\,t$. The equation becomes $2\dot y + y = 1.5t$.

- Try a particular solution $y_p = \alpha t + \beta$. Substituting gives $2\alpha + \alpha t + \beta = 1.5t$. So $\alpha = 1.5$ and $\beta = -3$.
- The homogeneous solution is $A e^{-t/2}$.
- The initial condition $y(0) = 0$ gives $A = 3$.

Therefore

$$
y(t) = 1.5t - 3 + 3e^{-t/2}, \qquad 0 \leq t \leq 4.
$$

At $t = 4$:

$$
y(4) = 6 - 3 + 3e^{-2} = 3 + 3e^{-2}.
$$

The state $y$ is continuous at $t = 4$, because the input jump is finite and the system is first order.

**Phase 2: $t \geq 4$.** Now $u = 0$, so $2\dot y + y = 0$ and the output decays freely:

$$
y(t) = y(4)\,e^{-(t-4)/2} = (3 + 3e^{-2})\,e^{2}\,e^{-t/2} = 3(e^{2} + 1)\,e^{-t/2}.
$$

**(b)**

$$
y(6) = 3(e^{2} + 1)e^{-3} = 3(e^{-1} + e^{-3}) = 3(0.3678794 + 0.0497871) = 1.2529995\ldots
$$

Final result:

(a) For $t \geq 4$, $y(t) = 3(e^{2} + 1)\,e^{-t/2}$, so $C = 3(e^{2} + 1) = 3e^{2} + 3$.

(b) $y(6) \approx 1.253$.

**Topic:**
First-order response to finite ramp pulse

### R3-020

**Question:**
A linear time-invariant, causal, single-input single-output system with input $u(t)$ and output $y(t)$ has zero initial conditions. Its unit impulse response (the output when $u(t)=\delta(t)$) is, for $t \geq 0$,
$$
g(t) = 2e^{-t} + e^{-2t}\left(3\cos(2t) - \sin(2t)\right),
$$
and $g(t)=0$ for $t<0$. The transfer function is $G(s)=Y(s)/U(s)$, where $Y(s)$ and $U(s)$ are the one-sided Laplace transforms $F(s)=\int_{0}^{\infty} f(t)e^{-st}\,dt$.

Answer the following three parts in order. Each part builds on the one before it.

(a) Find $G(s)$ as a single ratio of polynomials $N(s)/D(s)$ with no common factors, where $D(s)$ is monic (leading coefficient 1). Give $N(s)$ and $D(s)$ exactly, with expanded integer coefficients.

(b) Using your result from (a), list all poles and all zeros of $G(s)$ (finite ones only) as exact complex numbers. Give each as a set.

(c) Using your result from (a) or (b), find the DC (steady-state) gain of the system, meaning $\lim_{t\to\infty} y(t)$ when $u(t)$ is a unit step. Give it as an exact number. Briefly explain why this limit exists.

**Correct Answer:**
**(a)** Transform each term with the standard Laplace pairs:
- $\mathcal{L}\{2e^{-t}\} = \dfrac{2}{s+1}$
- $\mathcal{L}\{e^{-2t}\cos 2t\} = \dfrac{s+2}{(s+2)^2+4}$
- $\mathcal{L}\{e^{-2t}\sin 2t\} = \dfrac{2}{(s+2)^2+4}$

Here $(s+2)^2+4 = s^2+4s+8$. The damped-sinusoid part is
$$
\frac{3(s+2)-2}{s^2+4s+8} = \frac{3s+4}{s^2+4s+8}.
$$
Put everything over the common denominator $(s+1)(s^2+4s+8) = s^3+5s^2+12s+8$. The numerator is
$$
2(s^2+4s+8) + (3s+4)(s+1) = 2s^2+8s+16 + 3s^2+7s+4 = 5s^2+15s+20.
$$
So
$$
G(s) = \frac{5s^2+15s+20}{s^3+5s^2+12s+8}.
$$
To confirm there are no common factors, note that $N(s)=5(s^2+3s+4)$ is not zero at $s=-1$ (it equals $10$) or at $s=-2\pm 2j$ (it equals $-10\mp 10j$). As a further check, the initial value theorem gives $g(0^+)=\lim_{s\to\infty} sG(s)=5$, which agrees with $g(0)=2+3=5$.

**(b)**
- Poles are the roots of $(s+1)(s^2+4s+8)$: $s=-1$ and $s=-2\pm 2j$.
- Zeros are the roots of $s^2+3s+4$: $s = \dfrac{-3\pm\sqrt{9-16}}{2} = -\dfrac{3}{2} \pm j\dfrac{\sqrt{7}}{2}$.

Poles: $\{-1,\ -2+2j,\ -2-2j\}$. Zeros: $\{-\tfrac{3}{2}+j\tfrac{\sqrt7}{2},\ -\tfrac{3}{2}-j\tfrac{\sqrt7}{2}\}$.

**(c)** All poles have negative real part, so the system is asymptotically stable. Because of this, the final value theorem applies to the step response: $\lim_{t\to\infty}y(t)=\lim_{s\to 0} s\cdot G(s)\cdot\frac{1}{s} = G(0) = \frac{20}{8} = \frac{5}{2}$.

The factored form gives the same result: $G(0)=\dfrac{5\cdot(\tfrac{3}{2})^2+5\cdot\tfrac{7}{4}}{1\cdot 8} = \dfrac{5\cdot 4}{8} = \dfrac{5}{2}$. A third check is $\int_0^\infty g\,dt = 2 + \dfrac{3\cdot 2 - 2}{8} = 2+\dfrac12 = \dfrac52$.

Final result:
- $G(s)=\dfrac{5s^2+15s+20}{s^3+5s^2+12s+8}$
- Poles $\{-1,\,-2\pm 2j\}$
- Zeros $\{-\tfrac32\pm j\tfrac{\sqrt7}{2}\}$
- DC gain $=\tfrac{5}{2}$

**Topic:**
Transfer function from impulse response

### R3-021

**Question:**
A linear time-invariant system with two inputs $u = (u_1, u_2)$, two outputs $y = (y_1, y_2)$ and state $x \in \mathbb{R}^2$ is given by

$$
\dot x = A x + B u, \qquad y = C x + D u,
$$

with

$$
A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix},\quad B = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix},\quad C = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix},\quad D = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}.
$$

Let $G(s) = C(sI - A)^{-1}B + D$ be the $2\times 2$ transfer matrix from $u$ to $y$. Here $G_{ij}(s)$ is the transfer function from $u_j$ to $y_i$.

(a) Give all four entries $G_{ij}(s)$ as rational functions in lowest terms.

(b) In this question, a **transmission zero** is defined as a complex number $s_0$ that satisfies both conditions below:
- $s_0$ is not an eigenvalue of $A$, so $G(s_0)$ is defined.
- $\det G(s_0) = 0$.

Find all transmission zeros of this system. Give them as exact expressions in the form $a + bi$. Note that these are not the same as the zeros of the individual entries $G_{ij}(s)$. They are also not the roots of the numerator of $\det G(s)$ before common factors are cancelled.

**Correct Answer:**
**(a)** The characteristic polynomial is $\Delta(s) = \det(sI - A) = s^2 + 3s + 2 = (s+1)(s+2)$. So the eigenvalues of $A$ (the poles) are $-1$ and $-2$.

The resolvent is

$$
(sI-A)^{-1} = \frac{1}{\Delta}\begin{pmatrix} s+3 & 1 \\ -2 & s\end{pmatrix}.
$$

Since $B = I$:

$$
C(sI-A)^{-1} = \frac{1}{\Delta}\begin{pmatrix} s+3 & 1 \\ s+1 & s+1\end{pmatrix}.
$$

Adding $D = I$ gives the entries:

- $G_{11}(s) = \dfrac{s^2+4s+5}{(s+1)(s+2)}$
- $G_{12}(s) = \dfrac{1}{(s+1)(s+2)}$
- $G_{21}(s) = \dfrac{s+1}{(s+1)(s+2)} = \dfrac{1}{s+2}$
- $G_{22}(s) = \dfrac{s^2+4s+3}{(s+1)(s+2)} = \dfrac{s+3}{s+2}$

**(b)** Compute the determinant directly:

$$
\det G(s) = \frac{(s^2+4s+5)(s^2+4s+3) - (s+1)}{\Delta^2} = \frac{s^4 + 8s^3 + 24s^2 + 31s + 14}{\Delta^2}.
$$

Polynomial division shows that the numerator factors as

$$
s^4 + 8s^3 + 24s^2 + 31s + 14 = (s^2+5s+7)(s^2+3s+2).
$$

One factor $\Delta$ therefore cancels:

$$
\det G(s) = \frac{s^2+5s+7}{(s+1)(s+2)}.
$$

The uncancelled numerator vanishes at $-1$ and $-2$. Those points are excluded, because they are eigenvalues of $A$ and $G$ is undefined there. In lowest terms, $\det G$ is nonzero and finite near them.

**Cross-check.** Because $D$ is invertible, $\det G(s) = \det D \cdot \det\big(sI - (A - BD^{-1}C)\big)/\det(sI-A)$. Here

$$
A - BD^{-1}C = \begin{pmatrix} -1 & 1 \\ -3 & -4 \end{pmatrix},
$$

which has trace $-5$ and determinant $7$. Its characteristic polynomial is $s^2+5s+7$, which agrees with the result above. The realization is minimal ($B$ and $C$ are invertible) and $s^2+5s+7$ shares no root with $\Delta$, so no further cancellation occurs.

The equation $s^2 + 5s + 7 = 0$ gives $s = \frac{-5 \pm \sqrt{25-28}}{2}$.

Common wrong answers:
- The zeros of the individual entries: $-2\pm i$ from $G_{11}$ and $-3$ from $G_{22}$.
- The four roots of the uncancelled numerator, which wrongly include $-1$ and $-2$.

**Final answer:** the transmission zeros are exactly two numbers:

$$
s = -\tfrac{5}{2} + \tfrac{\sqrt{3}}{2}\,i \quad\text{and}\quad s = -\tfrac{5}{2} - \tfrac{\sqrt{3}}{2}\,i.
$$

**Topic:**
MIMO transfer matrix transmission zeros

### R3-022

**Question:**
A stable linear time-invariant system has the transfer function

$$
G(s)=\frac{Y(s)}{U(s)}=\frac{6.375}{(s+1.5)\,(s^2+s+4.25)},
$$

with time $t$ in seconds. It is open loop, with no feedback. The system starts from rest (all initial conditions zero), and at $t=0$ a unit step $u(t)=1$ for $t\geq 0$ is applied. Let $y(t)$ be the resulting step response.

Define the peak time $t_p$ as the time $t_p>0$ at which $y(t)$ reaches its maximum over all $t\geq 0$. This maximum is attained at exactly one instant. Define the peak value as $y_{\max}=y(t_p)$.

Find $t_p$ (in seconds) and $y_{\max}$, each to 4 significant figures.

**Correct Answer:**
**Poles and DC gain.** The poles are $-p=-1.5$ and $-\sigma\pm j\omega=-0.5\pm 2j$, since $s^2+s+4.25=(s+0.5)^2+4$. The DC gain is $G(0)=6.375/(1.5\cdot 4.25)=1$, so $y(\infty)=1$.

**Impulse response.** The relative degree is 3, so $h(0)=h'(0)=0$ and $y(0)=y'(0)=y''(0)=0$. Let $r$ be the residue of $G$ at $s=-1.5$. Then

$$
h(t)=r e^{-pt}+e^{-\sigma t}(D\cos\omega t+E\sin\omega t).
$$

- The condition $h(0)=0$ gives $D=-r$.
- The condition $h'(0)=0$ gives $-pr-\sigma D+\omega E=0$, so $E=r(p-\sigma)/\omega$.

Therefore

$$
h(t)=r\left[e^{-pt}-e^{-\sigma t}\big(\cos\omega t-k\sin\omega t\big)\right],\qquad k=\frac{p-\sigma}{\omega}=0.5 .
$$

**Peak-time equation.** The peak occurs where $y'(t)=h(t)=0$. This gives

$$
\cos 2t-0.5\sin 2t=e^{-t}\;\Longleftrightarrow\;\sqrt{1.25}\,\cos(2t+\varphi)=e^{-t},\qquad \varphi=\arctan 0.5=0.4636476 .
$$

For small $t$, $\cos 2t-0.5\sin 2t-e^{-t}\approx-2.5t^2<0$, so $h>0$ and $y$ rises. The left side stays below $e^{-t}$ until $\cos(2t+\varphi)$ becomes positive again with $2t+\varphi\in(3\pi/2,2\pi)$. So the first stationary point satisfies

$$
t=\tfrac12\left[2\pi-\varphi-\arccos\!\left(\frac{e^{-t}}{\sqrt{1.25}}\right)\right].
$$

**Solving by fixed-point iteration.** This map contracts with factor $\approx 0.05$. Starting from $t=2.2$, the iterates are $2.17400,\ 2.17532,\dots$, and they converge to

$$
t_p=2.175253\ \text{s}.
$$

At this point $e^{-t_p}/\sqrt{1.25}=0.1015886$, $\arccos(\cdot)=1.4690322$, and the right side of the iteration returns $t_p$ again.

**Peak value.** Write the step response as

$$
y=1-\frac{r}{p}e^{-pt}+e^{-\sigma t}(B\cos\omega t+C\sin\omega t).
$$

- The condition $y(0)=0$ gives $B=r/p-1$.
- The condition $y'(0)=0$ gives $C=(\sigma B-r)/\omega$.

At $t_p$, substitute $e^{-\sigma t}\cos\omega t=e^{-pt}+k\,e^{-\sigma t}\sin\omega t$. This gives

$$
y(t_p)=1-e^{-p t_p}-\frac{p}{\omega}e^{-\sigma t_p}\sin\omega t_p=1-e^{-1.5t_p}-0.75\,e^{-0.5t_p}\sin 2t_p .
$$

With $2t_p=4.350506$, the values are:

- $\sin 2t_p=-0.9352316$
- $e^{-0.5t_p}=0.3370154$
- $e^{-1.5t_p}=0.0382780$

So

$$
y_{\max}=1-0.0382780+0.75(0.3370154)(0.9352316)=1.198113 .
$$

**This is the global maximum.** Later local maxima are about one damped period ($\pi$ s) later. Their overshoot is scaled down by roughly $e^{-0.5\pi}\approx0.21$, so they are smaller.

**Final result:** $t_p\approx 2.175$ s and $y_{\max}\approx 1.198$ (about 19.8 % overshoot).

**Topic:**
Third-order step response peak time/value

### R3-023

**Question:**
A unit-feedback control loop has plant $P(s) = \dfrac{K}{s(s+a)}$ with unknown constants $K > 0$ and $a > 0$, and controller $C(s) = 1$. The loop uses negative feedback: $u = r - y$, and $Y(s) = P(s)U(s)$. The system starts at rest. A unit step $r(t) = 1$ for $t \geq 0$ is applied.

The measured closed-loop step response has these properties:
- Its largest value is $1.10$. The percent overshoot is defined as $(y_{\max} - y_\infty)/y_\infty$, so it is $10\%$, since $y_\infty = 1$.
- The peak time is $t_p = 1.000$ s. This is the time at which $y_{\max}$ occurs.

Work in three stages:

1. Find the closed-loop damping ratio $\zeta$ and natural frequency $\omega_n$.
2. From these, find the plant constants $K$ and $a$.
3. The loop gain is now multiplied by 4. The plant becomes $4K/(s(s+a))$ with the same $a$, and everything else is unchanged. For the new closed loop's unit-step response, call the local maxima of $y(t)$ for $t > 0$ that exceed $1$ the overshoot peaks, numbered in time order. Find the time $t_2$ of the **second** overshoot peak and its height $y(t_2)$.

Give $t_2$ (in seconds) and $y(t_2)$, each as a decimal to 4 significant figures.

**Correct Answer:**
**Stage 1.** The closed loop is $T(s) = \dfrac{K}{s^2 + a s + K}$. This is the standard form $\omega_n^2/(s^2 + 2\zeta\omega_n s + \omega_n^2)$ with unit DC gain.

The overshoot satisfies $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}} = 0.1$. Let $L = \ln 10$. Then
$$
\zeta = \frac{L}{\sqrt{\pi^2 + L^2}} \approx 0.5912.
$$

The peak time is $t_p = \pi/\omega_d$, so $\omega_d = \pi$ rad/s. This gives
$$
\omega_n = \frac{\omega_d}{\sqrt{1-\zeta^2}} = \sqrt{\pi^2 + L^2} \approx 3.895 \text{ rad/s}.
$$

**Stage 2.** Matching coefficients gives:
- $K = \omega_n^2 = \pi^2 + L^2 \approx 15.17$
- $a = 2\zeta\omega_n = 2L \approx 4.605$

**Stage 3.** The new characteristic polynomial is $s^2 + a s + 4K$. Its poles are $-\sigma \pm j\omega_d'$ with:
- $\sigma = a/2 = L$
- $\omega_d'^2 = 4K - a^2/4 = 4\pi^2 + 3L^2$, so $\omega_d' = \sqrt{4\pi^2 + 3L^2} \approx 7.44205$ rad/s

The new damping ratio is $\zeta' = \zeta/2 \approx 0.2956$, which is underdamped.

The step response is
$$
y(t) = 1 - e^{-\sigma t}\left(\cos\omega_d' t + \frac{\sigma}{\omega_d'}\sin\omega_d' t\right).
$$
Its derivative is $\dot y = \dfrac{\omega_n'^2}{\omega_d'} e^{-\sigma t}\sin\omega_d' t$. So the extrema are at $t = k\pi/\omega_d'$, and $y(k\pi/\omega_d') = 1 - (-1)^k e^{-\sigma k\pi/\omega_d'}$.

The maxima above 1 occur at odd $k$. The second overshoot peak is therefore at $k = 3$:
$$
t_2 = \frac{3\pi}{\sqrt{4\pi^2 + 3(\ln 10)^2}} \approx 1.26642 \text{ s}
$$
$$
y(t_2) = 1 + e^{-\ln(10)\,t_2} \approx 1 + 0.054143 = 1.054143
$$

**Final result:** $t_2 = 1.266$ s and $y(t_2) = 1.054$, each to 4 significant figures.

**Topic:**
Second-order overshoot identification and prediction

### R3-024

**Question:**
A unity-sign negative feedback loop has these elements:

- Plant: $P(s) = \dfrac{1}{s(s+4)}$, with input $u$ and output $y$.
- Proportional controller: $u(t) = 10\,e(t)$.
- Sensor: $H(s) = \dfrac{40}{s+20}$. Its input is $y$, its output is the measured signal $y_m$, and its DC gain is $H(0)=2$.
- Constant prefilter: $F = 2$, applied to the reference $r$.
- Actuating signal fed to the controller: $e(t) = F\,r(t) - y_m(t)$. In Laplace terms, $E(s) = F\,R(s) - H(s)Y(s)$.

All initial conditions are zero. The reference is a unit ramp, $r(t) = t$ for $t \geq 0$.

Define the **tracking error** as $\varepsilon(t) = r(t) - y(t)$. This is the difference between the reference and the true plant output. It is **not** the actuating signal $e(t)$ that the controller sees.

The closed loop is asymptotically stable, and $\varepsilon(t)$ tends to a finite limit. Find $\displaystyle\lim_{t\to\infty} \varepsilon(t)$, given as an exact rational number.

**Correct Answer:**
**Closed-loop transfer function.** Let $CP = \dfrac{10}{s(s+4)}$. Then

$$
\frac{Y}{R} = \frac{F\,CP}{1 + CPH} = \frac{20(s+20)}{s(s+4)(s+20) + 400} = \frac{20s + 400}{s^3 + 24s^2 + 80s + 400}.
$$

**Stability.** The characteristic polynomial is $s^3 + 24s^2 + 80s + 400$. By the Routh test for a cubic, it is stable because all coefficients are positive and $24 \cdot 80 = 1920 > 400$.

**Tracking error transfer function.**

$$
\frac{\mathcal{E}}{R} = 1 - \frac{Y}{R} = \frac{1 + CP(H - F)}{1 + CPH}.
$$

The difference between sensor and prefilter is

$$
H - F = \frac{40}{s+20} - 2 = \frac{-2s}{s+20}.
$$

The factor $s$ cancels the integrator in $CP$:

$$
CP(H - F) = -\frac{20}{(s+4)(s+20)}.
$$

Therefore

$$
\frac{\mathcal{E}}{R} = \frac{s^3 + 24s^2 + 80s + 400 - 20s - \ldots}{\ldots}
$$

can be written more simply by expanding $1 - Y/R$ directly:

$$
\frac{\mathcal{E}}{R} = \frac{s^3 + 24s^2 + 80s + 400 - 20s - 400}{s^3 + 24s^2 + 80s + 400} = \frac{s(s^2 + 24s + 60)}{s^3 + 24s^2 + 80s + 400}.
$$

**Final value theorem.** With $R(s) = 1/s^2$, and using closed-loop stability:

$$
\lim_{t\to\infty} \varepsilon(t) = \lim_{s\to 0} s \cdot \frac{1}{s^2} \cdot \frac{s(s^2 + 24s + 60)}{s^3 + 24s^2 + 80s + 400} = \frac{60}{400} = \frac{3}{20}.
$$

**Cross-check by a general formula.** For a loop gain of the form $\dfrac{K}{s(s+a)}$, a sensor $\dfrac{2}{\tau s + 1}$, and $F = 2$, the limit is $\dfrac{a}{2K} - \tau$. Here $a = 4$, $K = 10$ and $\tau = 0.05$, so the limit is $0.2 - 0.05 = 0.15$. This agrees with the result above.

**Values that can be confused with the answer.**
- $1/K_v = 1/5$, where $K_v = \lim_{s\to0} s\,CPH = 5$ comes from the loop gain alone.
- The steady-state value of the actuating signal $e$, which is $F/K_v = 2/5$.

Neither of these is the requested tracking error.

**Final result:** $\displaystyle\lim_{t\to\infty}\big(r(t) - y(t)\big) = \frac{3}{20}$

**Topic:**
Ramp tracking error with non-unity sensor

### R3-027

**Question:**
Consider the stable, linear time-invariant system with transfer function

$$
G(s) = \frac{(s-1)(s-2)}{(s+1)(s+2)(s+3)}.
$$

It has two real right-half-plane zeros, at $s=1$ and $s=2$. Let $y(t)$ be its unit-step response: the input is $u(t)=1$ for $t \geq 0$ and all initial conditions are zero. There is no feedback; $G$ is the open-loop system.

A *sign change* of $y$ is a time $t^\ast > 0$ such that $y(t^\ast)=0$ and, for all sufficiently small $\varepsilon>0$, $y(t^\ast-\varepsilon)$ and $y(t^\ast+\varepsilon)$ are nonzero with opposite signs. The instant $t=0$ is not counted.

(a) How many sign changes does $y(t)$ have on $t>0$? Give an integer.

(b) Give the time $t_1$ of the first sign change. State it as an exact closed-form expression and also as a decimal to 4 significant figures.

**Correct Answer:**
**Partial fractions.** Write $Y(s)=G(s)/s = \frac{A}{s}+\frac{B}{s+1}+\frac{C}{s+2}+\frac{D}{s+3}$. Computing each residue separately:

- $A = G(0) = \frac{(-1)(-2)}{1\cdot 2\cdot 3} = \frac{1}{3}$
- $B = \left.\frac{(s-1)(s-2)}{s(s+2)(s+3)}\right|_{s=-1} = \frac{(-2)(-3)}{(-1)(1)(2)} = -3$
- $C = \left.\frac{(s-1)(s-2)}{s(s+1)(s+3)}\right|_{s=-2} = \frac{(-3)(-4)}{(-2)(-1)(1)} = 6$
- $D = \left.\frac{(s-1)(s-2)}{s(s+1)(s+2)}\right|_{s=-3} = \frac{(-4)(-5)}{(-3)(-2)(-1)} = -\frac{10}{3}$

As a check, $A+B+C+D=0=y(0)$, which is correct because the relative degree is 1. So

$$
y(t)=\tfrac13 - 3e^{-t} + 6e^{-2t} - \tfrac{10}{3}e^{-3t}.
$$

**Reduce to a polynomial.** Substitute $x=e^{-t}$. The map is strictly decreasing, and $t\in(0,\infty)$ corresponds to $x\in(0,1)$. Then

$$
3y = 1 - 9x + 18x^2 - 10x^3 = (x-1)(-10x^2+8x-1) = (1-x)(10x^2-8x+1).
$$

The factor $(1-x)$ is positive on $(0,1)$. It accounts only for $y(0)=0$, which is not counted.

**Count the roots in (0,1).** Solving $10x^2-8x+1=0$ gives $x=\frac{4\pm\sqrt6}{10}$, that is, $x\approx 0.6449$ and $x\approx 0.1551$. Both are simple roots lying in $(0,1)$, so the quadratic changes sign at each of them.

- Near $x=1$ (small $t$) the quadratic equals $3>0$, so $y>0$. This matches $y'(0)=1>0$.
- Between the two roots, $y<0$. For example, at $x=0.4$ the quadratic equals $-0.6$.
- As $x\to 0$, $y\to 1/3>0$.

So the response rises, dips below zero, and then settles to $1/3$. There are exactly 2 sign changes.

This agrees with the general argument. Each real right-half-plane zero $z$ gives $\int_0^\infty e^{-zt}y(t)\,dt=G(z)/z=0$, and two such orthogonality conditions force at least 2 sign changes. A cubic in $x$ with one root already at $x=1$ allows at most 2.

**First crossing.** The first crossing in time corresponds to the larger root $x=\frac{4+\sqrt6}{10}$. Since $(4+\sqrt6)(4-\sqrt6)=10$,

$$
t_1=\ln\frac{10}{4+\sqrt6}=\ln\!\left(4-\sqrt6\right)\approx 0.438584.
$$

The second crossing is at $t_2=\ln(4+\sqrt6)\approx 1.8639$.

**Final result:** (a) 2 sign changes. (b) $t_1=\ln(4-\sqrt6)\approx 0.4386$.

**Topic:**
Step-response sign changes with RHP zeros

### R3-028

**Question:**
A system is described by the linear ordinary differential equation

$$
\ddot{y}(t) + 4\,\dot{y}(t) + 13\,y(t) = 26\,u(t), \qquad t \geq 0,
$$

where $u(t)$ is the unit step ($u(t)=0$ for $t<0$ and $u(t)=1$ for $t \geq 0$). The input enters without derivatives, so $y$ and $\dot{y}$ are continuous at $t=0$. The initial conditions are $y(0) = -1$ and $\dot{y}(0) = 3$.

(a) Find the complete solution $y(t)$ for $t \geq 0$ as an exact closed-form expression in real functions only (exponentials, sines and cosines, with no complex numbers).

(b) Give the exact value of $y(\pi/6)$.

**Correct Answer:**
**Characteristic equation.** $s^2 + 4s + 13 = 0$ gives $s = -2 \pm 3i$. The homogeneous solution is therefore $e^{-2t}(A\cos 3t + B\sin 3t)$.

**Particular solution.** For a constant input of 26, try a constant $y_p$. Then $13\,y_p = 26$, so $y_p = 2$.

**General solution.**
$$
y(t) = 2 + e^{-2t}(A\cos 3t + B\sin 3t).
$$

**Apply the initial conditions.**
- $y(0) = 2 + A = -1$, so $A = -3$.
- $\dot{y}(t) = e^{-2t}\big[(-2A + 3B)\cos 3t + (-2B - 3A)\sin 3t\big]$, so $\dot{y}(0) = -2A + 3B = 6 + 3B = 3$, which gives $B = -1$.

**Verification.** $y(0) = 2 - 3 = -1$. $\dot{y}(0) = 2\cdot 3 - (3\cdot 1 + 0) = 3$. Both conditions hold.

As a cross-check by Laplace transform:
$$
Y(s) = \frac{26/s + s\,y(0) + \dot{y}(0) + 4y(0)}{s^2+4s+13} = \frac{-s^2 - s + 26}{s(s^2+4s+13)}.
$$
The residue at $s=0$ is $26/13 = 2$. The remaining term is $\frac{-3s-9}{(s+2)^2+9} = \frac{-3(s+2) - 3}{(s+2)^2+9}$, whose inverse transform is $-e^{-2t}(3\cos 3t + \sin 3t)$. This agrees with the result above.

**(a)**
$$
y(t) = 2 - e^{-2t}\big(3\cos 3t + \sin 3t\big), \quad t \geq 0.
$$

**(b)** At $t=\pi/6$ we have $3t = \pi/2$, so $\cos 3t = 0$ and $\sin 3t = 1$:
$$
y(\pi/6) = 2 - e^{-\pi/3} \approx 1.6489.
$$

**Final result:** $y(t) = 2 - e^{-2t}(3\cos 3t + \sin 3t)$ for $t \geq 0$, and $y(\pi/6) = 2 - e^{-\pi/3}$.

**Topic:**
Complete step response with initial conditions

### R3-029

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{2}{s(s+1)(s+2)}.
$$

The reference is a unit step, $r(t) = 1$ for $t \geq 0$, with all initial conditions zero. The tracking error is $e(t) = r(t) - y(t)$, where $y$ is the closed-loop output. The closed-loop characteristic polynomial is $s^3 + 3s^2 + 2s + 2$, which is stable, and $e(t) \to 0$ as $t \to \infty$.

Compute the integral of the squared error

$$
J = \int_0^{\infty} e(t)^2 \, dt.
$$

Give $J$ as an exact rational number.

**Correct Answer:**
**1. Error transform.** For unity negative feedback, $E(s) = \dfrac{R(s)}{1+L(s)}$ with $R(s) = 1/s$:

$$
E(s) = \frac{1}{s}\cdot\frac{s(s+1)(s+2)}{s(s+1)(s+2)+2} = \frac{s^2+3s+2}{s^3+3s^2+2s+2}.
$$

**2. Time-domain representation.** Let $z(t)$ be the impulse response of $1/(s^3+3s^2+2s+2)$. Then $z$ satisfies

$$
z''' + 3z'' + 2z' + 2z = 0, \qquad z(0) = z'(0) = 0, \quad z''(0) = 1,
$$

and $e = z'' + 3z' + 2z$. All of $z, z', z''$ decay exponentially.

**3. Expand $J$.** Define $J_0 = \int z^2$, $J_1 = \int z'^2$ and $J_2 = \int z''^2$, all over $[0,\infty)$. Integration by parts with the boundary values gives:

- $\int z z' = [z^2/2]_0^\infty = 0$
- $\int z' z'' = [z'^2/2]_0^\infty = 0$
- $\int z z'' = [z z']_0^\infty - J_1 = -J_1$

Therefore

$$
J = J_2 + 9J_1 + 4J_0 + 2\cdot 2\int z z'' = J_2 + 5J_1 + 4J_0.
$$

**4. Moment equations from the ODE.**

- Multiply the ODE by $z''$ and integrate. Since $\int z''' z'' = [z''^2/2]_0^\infty = -\tfrac12$, we get $-\tfrac12 + 3J_2 - 2J_1 = 0$.
- Multiply by $z'$. Since $\int z''' z' = [z'' z']_0^\infty - J_2 = -J_2$, we get $-J_2 + 2J_1 = 0$.
- Multiply by $z$. Since $\int z''' z = [z'' z]_0^\infty - \int z'' z' = 0$, we get $-3J_1 + 2J_0 = 0$.

**5. Solve.** From the second equation, $J_2 = 2J_1$. Substituting into the first gives $4J_1 = \tfrac12$. Hence

$$
J_1 = \tfrac18, \qquad J_2 = \tfrac14, \qquad J_0 = \tfrac{3}{16}.
$$

**6. Result.**

$$
J = \tfrac14 + \tfrac58 + \tfrac{12}{16} = \tfrac{13}{8}.
$$

**Final answer:** $J = \dfrac{13}{8} = 1.625$.

**Topic:**
ISE of step error, third-order loop

### R3-030

**Question:**
A plant with transfer function $P(s) = \dfrac{1}{s(s+2)}$ is controlled by a proportional controller $C(s) = K$ with $K = 5$. The loop uses unity negative feedback: the error is $e = r - y$, the control signal is $u = K e$, and $Y(s) = P(s)U(s)$. The system is at rest at $t = 0$, so $y(0) = \dot y(0) = 0$. The reference is $r(t) = \sin t$ for $t \geq 0$.

Work through the following three stages. Each stage uses the result of the previous one.

(a) Find the closed-loop transfer function $G_{yr}(s)$ from $r$ to $y$, and all of its poles.

(b) Use $G_{yr}(j\omega)$ at $\omega = 1$ to find the steady-state response $y_{ss}(t)$. Write it in the form $a\sin t + b\cos t$ with exact constants $a$ and $b$.

(c) Add the transient that is generated by the closed-loop poles, and choose its coefficients so that $y(0) = \dot y(0) = 0$. Give the complete response $y(t)$ for $t \geq 0$ as an exact closed-form expression. Then give the numerical value of $y(2)$ to 4 significant figures.

**Correct Answer:**
**(a) Closed-loop transfer function.**
$G_{yr}(s) = \dfrac{KP}{1+KP} = \dfrac{5}{s^2+2s+5}$.
Its poles are $s = -1 \pm 2j$.
Equivalently, the closed loop satisfies $\ddot y + 2\dot y + 5y = 5\sin t$.

**(b) Steady-state response.**
$G_{yr}(j) = \dfrac{5}{-1+2j+5} = \dfrac{5}{4+2j} = \dfrac{5(4-2j)}{20} = 1 - \tfrac{1}{2}j$.

The steady-state output is
$y_{ss}(t) = \operatorname{Im}\{G_{yr}(j)e^{jt}\} = \sin t - \tfrac12\cos t$,
so $a = 1$ and $b = -\tfrac12$.

**(c) Full response.**
The transient has the form $y_{tr}(t) = e^{-t}(c_1\cos 2t + c_2\sin 2t)$.

- From $y(0) = 0$: $c_1 - \tfrac12 = 0$, so $c_1 = \tfrac12$.
- From $\dot y(0) = 0$: $-c_1 + 2c_2 + 1 = 0$, so $c_2 = -\tfrac14$.

Partial fractions confirm this:
$Y(s) = \dfrac{5}{(s^2+2s+5)(s^2+1)} = \dfrac{1-\frac12 s}{s^2+1} + \dfrac{\frac12 s}{(s+1)^2+4}$.

The complete response is
$$
y(t) = \sin t - \tfrac12\cos t + e^{-t}\left(\tfrac12\cos 2t - \tfrac14\sin 2t\right), \quad t \geq 0.
$$

Evaluating at $t = 2$:

- Steady-state part: $\sin 2 - \tfrac12\cos 2 = 0.909297 + 0.208073 = 1.117371$.
- Transient part: $e^{-2}\left(\tfrac12\cos 4 - \tfrac14\sin 4\right) = 0.135335 \times (-0.326822 + 0.189201) = -0.018625$.

So $y(2) = 1.0987458\ldots$

Final result:
$y(t) = \sin t - \tfrac12\cos t + e^{-t}\left(\tfrac12\cos 2t - \tfrac14\sin 2t\right)$, and $y(2) \approx 1.099$.

**Topic:**
Closed-loop sinusoidal response from rest

### R3-031

**Question:**
A unity-DC-normalisation is **not** assumed. The plant is

$$
G(s)=\frac{8}{s^2+2s+5}.
$$

It is driven open-loop (no feedback) by a unit step input $u(t)=1$ for $t\geq 0$, starting from zero initial conditions. Let $y(t)$ be the output and $y_\infty=\lim_{t\to\infty}y(t)$.

Define the 5 percent settling time as

$$
T_s=\min\{\,T\geq 0:\ |y(t)-y_\infty|\leq 0.05\,|y_\infty|\ \text{for all } t\geq T\,\}.
$$

The band is closed, so touching its edge counts as being inside. $T_s$ must be the exact time defined above. Do **not** use the exponential-envelope approximation.

Find $T_s$ in seconds, as a decimal to 4 significant figures.

**Correct Answer:**
**Final value.** $y_\infty=G(0)=8/5=1.6$. The band half-width is $0.05\cdot 1.6=0.08$.

**Step response.** The poles are $s=-1\pm 2j$, so $\sigma=1$ and $\omega_d=2$. With zero initial conditions,

$$
y(t)=1.6\left[1-e^{-t}\left(\cos 2t+\tfrac12\sin 2t\right)\right].
$$

The normalised error is

$$
\varepsilon(t)=\frac{y(t)-y_\infty}{y_\infty}=-e^{-t}\left(\cos 2t+\tfrac12\sin 2t\right).
$$

The condition is $|\varepsilon(t)|\leq 0.05$.

**Extrema of the error.** $\dot\varepsilon(t)=\tfrac52 e^{-t}\sin 2t$. This vanishes at $t=k\pi/2$, where $|\varepsilon|=e^{-k\pi/2}$:

- $k=1$ ($t=\pi/2$): $|\varepsilon|=0.2079>0.05$, so this peak lies outside the band.
- $k=2$ ($t=\pi$): $|\varepsilon|=e^{-\pi}=0.0432<0.05$. This peak and all later ones lie strictly inside, so no edge-touching case arises.

So the last exit from the band happens after the overshoot peak at $t=\pi/2$. It also happens before the next zero of $\varepsilon$, which is at $2t=2\pi-\arctan 2$, i.e. $t\approx 2.588$. On this interval $|\varepsilon|$ decreases monotonically. Hence $T_s$ is the unique root there of

$$
e^{-t}\,\tfrac{\sqrt5}{2}\,\bigl|\cos(2t-\varphi)\bigr|=0.05,\qquad \varphi=\arctan\tfrac12 .
$$

Since $\cos(2t-\varphi)<0$ on this interval, the equation becomes

$$
-\cos(2t-0.46365)=0.0447214\,e^{t}.
$$

**Numerical solution.**

| $t$ | LHS | RHS | position |
|---|---|---|---|
| 2.340 | 0.47594 | 0.46426 | outside |
| 2.345 | 0.46712 | 0.46659 | outside |
| 2.346 | 0.46536 | 0.46706 | inside |

Interpolating linearly gives $t\approx 2.34524$.

For comparison, the envelope estimate $\ln(\sqrt5/2/0.05)=3.107$ s would be wrong here.

**Result:** $T_s\approx 2.345$ s (4 significant figures).

**Topic:**
Exact 5% settling time, second order

### R3-032

**Question:**
A plant $P(s) = \dfrac{1}{s(s+1)}$ is controlled by a lead-type controller $C(s) = k\,(s+a)$ with $k = 5$ and $a = 2$. The loop is closed with **unity negative feedback**: $u = C(s)\,(r - y)$, where $r$ is the reference and $y$ the plant output. So the closed-loop transfer function from $r$ to $y$ is $T(s) = \dfrac{L(s)}{1 + L(s)}$ with $L(s) = C(s)P(s)$.

Define percent overshoot for a unit step in $r$ (zero initial conditions) as $PO = 100\,\dfrac{\max_{t \geq 0} y(t) - y_\infty}{y_\infty}$, where $y_\infty = \lim_{t\to\infty} y(t)$.

(a) Compute the percent overshoot of $T(s)$ to 4 significant figures. Note that $T(s)$ has a left-half-plane zero at $s = -a$.

(b) Consider the "no-zero" reference system $T_0(s) = \dfrac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$. It has the same denominator as $T(s)$ and unit DC gain. Does the percent overshoot of $T(s)$ exceed that of $T_0(s)$? Answer yes or no, and give the percent overshoot of $T_0(s)$ to 4 significant figures.

**Correct Answer:**
**Closed loop.** With negative feedback, $L(s) = \dfrac{5(s+2)}{s(s+1)}$, so
$$
T(s) = \frac{5(s+2)}{s^2 + s + 5s + 10} = \frac{5(s+2)}{s^2 + 6s + 10} = \frac{5(s+2)}{(s+3)^2 + 1}.
$$
This gives $\omega_n^2 = 10$, $\zeta = 3/\sqrt{10} \approx 0.9487$, $\sigma = 3$ and $\omega_d = 1$. The closed loop is stable, and $T(0) = 1$, so $y_\infty = 1$.

The feedback sign matters here. With positive feedback the denominator would be $s^2 - 4s - 10$, which is unstable and has no overshoot.

**Step response of $T$.** We have $Y(s) = \dfrac{5(s+2)}{s\,[(s+3)^2+1]} = \dfrac{1}{s} + \dfrac{As + B}{(s+3)^2+1}$.

Matching coefficients in $5(s+2) = (s^2 + 6s + 10) + s(As + B)$ gives $A = -1$ and $B = -1$. Therefore
$$
Y(s) = \frac{1}{s} - \frac{(s+3) - 2}{(s+3)^2 + 1}
\quad\Rightarrow\quad y(t) = 1 - e^{-3t}(\cos t - 2\sin t).
$$

**Peak.** Differentiating:
$$
\dot y = e^{-3t}\big[3(\cos t - 2\sin t) + (\sin t + 2\cos t)\big] = 5e^{-3t}(\cos t - \sin t).
$$
The first zero for $t > 0$ is at $t_p = \pi/4$. This is a maximum, since $\dot y$ changes sign from $+$ to $-$. Later maxima at $\pi/4 + 2\pi n$ are scaled down by $e^{-6\pi n}$, so the global maximum is at $t_p = \pi/4$:
$$
y(\pi/4) = 1 - e^{-3\pi/4}\left(\tfrac{\sqrt2}{2} - \sqrt2\right) = 1 + \tfrac{\sqrt2}{2}e^{-3\pi/4}.
$$
$$
PO = 50\sqrt2\, e^{-3\pi/4}\ \% \approx 6.70196\ \% \approx 6.702\ \%.
$$

**No-zero system.** $T_0(s) = \dfrac{10}{s^2 + 6s + 10}$ has the standard overshoot
$$
PO_0 = 100\,e^{-\zeta\pi/\sqrt{1-\zeta^2}} = 100\,e^{-\sigma\pi/\omega_d} = 100\,e^{-3\pi} \approx 0.008070\ \%.
$$

The left-half-plane zero at $-2$ lies close to the poles ($\sigma = 3$). It adds a term $\tfrac{1}{a}\dot y_0$ to the step response, which greatly increases the overshoot.

**Final result:** (a) $PO = 50\sqrt2\,e^{-3\pi/4}\,\% \approx \mathbf{6.702\%}$. (b) **Yes**, it exceeds the no-zero value $PO_0 = 100e^{-3\pi}\% \approx \mathbf{0.008070\%}$.

**Topic:**
Zero effect on second-order overshoot

### R3-034

**Question:**
Consider the real polynomial

$$
p(s) = s^6 + 5s^5 + 9s^4 + 9s^3 - 2s^2 - 10s - 12.
$$

Roots are counted with multiplicity. Use the substitution $s = z - 1$, which gives the shifted polynomial $q(z) = p(z-1)$, and build a Routh table for $q(z)$. Determine:

- $N_{+}$, the number of roots of $p$ with $\mathrm{Re}(s) > -1$;
- $N_{0}$, the number of roots of $p$ with $\mathrm{Re}(s) = -1$;
- $N_{-}$, the number of roots of $p$ with $\mathrm{Re}(s) < -1$.

The Routh table will produce an entire row of zeros. Handle it with the auxiliary-polynomial method and explain how each part of the table contributes to the three counts.

Give your answer as the ordered triple of integers $(N_{+}, N_{0}, N_{-})$.

**Correct Answer:**
**Shifted polynomial.** Substitute $s = z-1$ into $p$ and expand with the binomial theorem:

$$
q(z) = p(z-1) = z^6 - z^5 - z^4 + 3z^3 - 10z^2 + 4z - 8.
$$

Two spot checks confirm the expansion:
- $q(0) = p(-1) = 1-5+9-9-2+10-12 = -8$.
- $q(1) = p(0) = -12$.

A root of $p$ with $\mathrm{Re}(s) > -1$, $=-1$, or $<-1$ is a root of $q$ with $\mathrm{Re}(z) > 0$, $=0$, or $<0$ respectively.

**Routh table for $q$.**

```
z^6 :   1     -1    -10   -8
z^5 :  -1      3      4
z^4 :   2     -6     -8
z^3 :   0      0             <- row of zeros
```

The row of zeros means the $z^4$ row defines the auxiliary polynomial:

$$
A(z) = 2z^4 - 6z^2 - 8 = 2(z^4 - 3z^2 - 4).
$$

Its derivative is $A'(z) = 8z^3 - 12z$. Replace the zero row with the coefficients of $A'(z)$ and continue:

```
z^3 :   8    -12
z^2 :  -3     -8        [ (8(-6) - 2(-12))/8 = -3 ,  8(-8)/8 = -8 ]
z^1 : -100/3            [ ((-3)(-12) - 8(-8))/(-3) = -100/3 ]
z^0 :  -8
```

The first column reads $1, -1, 2 \mid 8, -3, -100/3, -8$.

**Bookkeeping.**

1. **Rows $z^6$ to $z^4$** (the factor $q(z)/A(z)$, degree 2). The signs are $1 \to -1 \to 2$, which is 2 sign changes. So 2 roots have $\mathrm{Re}(z) > 0$ and none lie on the axis.

2. **Rows $z^4$ to $z^0$** (the auxiliary polynomial $A$, degree 4). The signs are $2 \to 8 \to -3 \to -100/3 \to -8$, which is 1 sign change.
   - So $A$ has 1 root in the open right half plane.
   - The roots of $A$ are symmetric about the origin, so it also has exactly 1 root in the open left half plane.
   - The remaining $4 - 1 - 1 = 2$ roots of $A$ lie on the imaginary axis.
   - Directly: $z^4 - 3z^2 - 4 = (z^2-4)(z^2+1)$, giving roots $z = \pm 2$ and $z = \pm j$.

3. **Totals for $q$.**
   - $\mathrm{Re}(z) > 0$: $2 + 1 = 3$.
   - $\mathrm{Re}(z) = 0$: $2$.
   - $\mathrm{Re}(z) < 0$: $0 + 1 = 1$.
   - These sum to $6$, as they should.

As a cross-check, the full factorization is

$$
p(s) = (s-1)(s+3)(s^2+2s+2)(s^2+s+2).
$$

The roots are therefore $1$, $-3$, $-1 \pm j$, and $-\tfrac12 \pm j\tfrac{\sqrt7}{2}$.

**Final result:** $(N_{+}, N_{0}, N_{-}) = (3, 2, 1)$.

**Topic:**
Shifted Routh test with zero row

### R3-035

**Question:**
A linear time-delay system has the characteristic equation

$$
s + a + b\,e^{-s\tau} = 0, \qquad a = 1,\; b = 2,
$$

where $\tau \geq 0$ is a constant time delay. For $\tau = 0$ the equation is $s + a + b = 0$. Asymptotic stability means that every root $s$ of the characteristic equation satisfies $\operatorname{Re}(s) < 0$. A delay with roots on the imaginary axis, and no roots in the open right half-plane, does **not** count as asymptotically stable.

Find the set of all delays $\tau \geq 0$ for which the system is asymptotically stable. Give the answer as an interval with exact endpoints, for example in terms of $\pi$ and square roots. State explicitly whether each endpoint is included.

**Correct Answer:**
**Delay-free case.** At $\tau = 0$ the single root is $s = -(a+b) = -3 < 0$. The system is asymptotically stable, so $\tau = 0$ is included.

**Continuity of the roots.** This is a retarded delay equation. Its roots vary continuously with $\tau$, and no roots enter from infinity in the right half-plane. Stability can therefore only change when a root crosses the imaginary axis.

**Root at $s = 0$.** Substituting gives $a + b = 3 \neq 0$, so there is never a root at the origin.

**Roots at $s = j\omega$ with $\omega > 0$.** Roots come in conjugate pairs, so only $\omega > 0$ needs checking. The equation becomes
$$
j\omega + a + b(\cos\omega\tau - j\sin\omega\tau) = 0.
$$
Separating real and imaginary parts:
$$
\cos\omega\tau = -\frac{a}{b} = -\frac12, \qquad \sin\omega\tau = \frac{\omega}{b} = \frac{\omega}{2}.
$$
Squaring and adding gives $\omega^2 = b^2 - a^2 = 3$, so $\omega = \sqrt3$. This is real because $|b| > a$. Then $\sin\omega\tau = \sqrt3/2 > 0$ and $\cos\omega\tau = -1/2$. Hence
$$
\omega\tau = \frac{2\pi}{3} + 2\pi k, \qquad k = 0, 1, 2, \ldots
$$

**Direction of crossing.** Write the equation as $F(s,\tau) = s + a + b e^{-s\tau} = 0$. Then
$$
\frac{ds}{d\tau} = \frac{b s e^{-s\tau}}{1 - b\tau e^{-s\tau}}.
$$
Using $b e^{-s\tau} = -(s+a)$ gives
$$
\left(\frac{ds}{d\tau}\right)^{-1} = -\frac{1}{s(s+a)} - \frac{\tau}{s}.
$$
At $s = j\omega$, the term $-\tau/s$ is purely imaginary. Therefore
$$
\operatorname{sign}\operatorname{Re}\frac{ds}{d\tau} = \operatorname{sign}\operatorname{Re}\frac{-1}{j\omega(a + j\omega)} = \operatorname{sign}\frac{1}{\omega^2 + a^2} > 0.
$$
Every crossing goes from left to right, so once a root crosses, stability is never regained.

**The stable set.** The first crossing occurs at
$$
\tau^* = \frac{2\pi/3}{\sqrt3} = \frac{2\pi}{3\sqrt3} = \frac{2\sqrt3\,\pi}{9} \approx 1.2092.
$$
At $\tau = \tau^*$ there are roots at $\pm j\sqrt3$, so the system is not asymptotically stable and $\tau^*$ is excluded. For $\tau > \tau^*$ at least one root lies in the right half-plane.

Final result:
$$
\tau \in \left[\,0,\ \frac{2\pi}{3\sqrt3}\right) = \left[\,0,\ \frac{2\sqrt3\,\pi}{9}\right),
$$
with $0$ included and $\dfrac{2\pi}{3\sqrt3} \approx 1.2092$ excluded.

**Topic:**
Exact delay margin of first-order delay system

### R3-036

**Question:**
Consider the unity negative-feedback loop below, with a real gain parameter $k$:

- plant: $P(s) = \dfrac{s+2}{(s-1)(s^2+4)}$
- controller: $C(s) = \dfrac{k\,(s^2+4)}{(s+4)^3}$
- signals: reference $r$, error $e = r - y$, controller output $v = C(s)\,e$, input disturbance $d$, plant input $u = v + d$, plant output $y = P(s)\,u$.

Definitions used in this question:

- A rational transfer function is **BIBO stable** if, after all common factors of its numerator and denominator have been cancelled, all of its poles lie in the open left half-plane $\mathrm{Re}(s) < 0$.
- $G_{yr}(s)$ is the closed-loop transfer function from $r$ to $y$ with $d = 0$, written in reduced form. Reduced form means every common numerator/denominator factor is cancelled, including the factor $(s^2+4)$ wherever it appears in both.
- The loop is **internally stable** if all four closed-loop transfer functions from $(r, d)$ to $(y, v)$ are BIBO stable.

Find:

(a) the set $\mathcal{K}_{\mathrm{BIBO}}$ of all real $k$ for which $G_{yr}(s)$ is BIBO stable;

(b) the set $\mathcal{K}_{\mathrm{int}}$ of all real $k$ for which the loop is internally stable.

Give both sets exactly in interval notation, using surds where needed. Write $\emptyset$ for an empty set.

**Correct Answer:**
**Loop gain after cancellation.** The factor $(s^2+4)$ in the controller numerator cancels the plant poles at $\pm 2j$:

$$
L(s) = P(s)C(s) = \frac{k(s+2)(s^2+4)}{(s-1)(s^2+4)(s+4)^3} = \frac{k(s+2)}{(s-1)(s+4)^3}.
$$

**(a) The map $r \to y$.**

$$
G_{yr} = \frac{PC}{1+PC} = \frac{n_p n_c}{d_p d_c + n_p n_c} = \frac{k(s+2)(s^2+4)}{(s^2+4)\big[(s-1)(s+4)^3 + k(s+2)\big]}.
$$

The factor $(s^2+4)$ cancels, which gives

$$
G_{yr} = \frac{k(s+2)}{(s-1)(s+4)^3 + k(s+2)}.
$$

There is no further cancellation, for two reasons. At $s=-2$ the denominator equals $(-3)(8) = -24 \neq 0$. At $s = 2j$ the denominator equals $(2k-192) + j(2k-56)$, which is never zero.

Expanding the denominator gives

$$
s^4 + 11s^3 + 36s^2 + (16+k)s + (2k-64).
$$

Routh array:

| row | entries |
|---|---|
| $s^4$ | $1,\ 36,\ 2k-64$ |
| $s^3$ | $11,\ 16+k$ |
| $s^2$ | $\dfrac{380-k}{11},\ 2k-64$ |
| $s^1$ | $\dfrac{(380-k)(16+k) - 121(2k-64)}{380-k}$ |
| $s^0$ | $2k-64$ |

Conditions for all first-column entries to be positive:

- From the $s^0$ row: $k > 32$.
- From the $s^2$ row: $k < 380$.
- From the $s^1$ row: $(380-k)(16+k) - 121(2k-64) = -k^2 + 122k + 13824 > 0$.

The last condition is $k^2 - 122k - 13824 < 0$, which means

$$
61 - \sqrt{17545} < k < 61 + \sqrt{17545} \approx 193.46.
$$

Intersecting all three conditions gives $32 < k < 61 + \sqrt{17545}$. At either endpoint a pole lies on the imaginary axis: $s=0$ at $k=32$, and a pair $\pm j\omega$ at the upper end. So both endpoints are excluded.

**(b) Internal stability.** The map $d \to y$ is

$$
G_{yd} = \frac{P}{1+PC} = \frac{n_p d_c}{d_p d_c + n_p n_c} = \frac{(s+2)(s+4)^3}{(s^2+4)\big[(s-1)(s+4)^3 + k(s+2)\big]}.
$$

The numerator $(s+2)(s+4)^3$ does not vanish at $\pm 2j$. So the poles at $\pm 2j$ remain after reduction for every $k$. $G_{yd}$ is therefore never BIBO stable, and the loop is never internally stable. The imaginary-axis cancellation hides the plant's undamped mode from the $r \to y$ map, but not from $d \to y$.

Final result:

$$
\mathcal{K}_{\mathrm{BIBO}} = \left(32,\ 61 + \sqrt{17545}\right) \approx (32,\ 193.46), \qquad \mathcal{K}_{\mathrm{int}} = \emptyset.
$$

**Topic:**
Imaginary-axis cancellation: BIBO versus internal stability

### R3-037

**Question:**
Consider the polynomial

$$
P(s) = s^6 + 3s^5 + 7s^4 + 9s^3 + 2s^2 - 30s - 40.
$$

(a) Build the Routh array for $P(s)$. Show that an entire row of zeros appears at the $s^3$ row. Form the auxiliary polynomial from the $s^4$ row and use it to complete the array.

(b) Use the auxiliary polynomial to find all roots of $P(s)$ that lie on the imaginary axis. Give them as exact expressions.

(c) Give the complete root distribution of $P(s)$: the number of roots in the open left half-plane $\mathrm{Re}(s) < 0$, on the imaginary axis $\mathrm{Re}(s) = 0$, and in the open right half-plane $\mathrm{Re}(s) > 0$. Count roots with multiplicity, and give the answer as three integers.

**Correct Answer:**
**Routh array.** The first two rows come straight from the coefficients:

- $s^6$: $1,\ 7,\ 2,\ -40$
- $s^5$: $3,\ 9,\ -30$

The $s^4$ row is computed as follows:
- $(3\cdot 7 - 1\cdot 9)/3 = 4$
- $(3\cdot 2 - 1\cdot(-30))/3 = 12$
- $(3\cdot(-40) - 0)/3 = -40$

So the $s^4$ row is $4,\ 12,\ -40$. Divide it by 4 to get $1,\ 3,\ -10$.

The $s^3$ row, using $s^5$ and the scaled $s^4$ row:
- $(1\cdot 9 - 3\cdot 3)/1 = 0$
- $(1\cdot(-30) - 3\cdot(-10))/1 = 0$

So the whole $s^3$ row is zero.

**Auxiliary polynomial.** From the $s^4$ row, $A(s) = s^4 + 3s^2 - 10$. Its derivative is $A'(s) = 4s^3 + 6s$. Replace the zero row with $s^3$: $4,\ 6$.

Then continue the array:
- $s^2$: $(4\cdot 3 - 1\cdot 6)/4 = 1.5$ and $(4\cdot(-10) - 0)/4 = -10$
- $s^1$: $(1.5\cdot 6 - 4\cdot(-10))/1.5 = 49/1.5 = 98/3$
- $s^0$: $-10$

The first column is $1, 3, 1, 4, 1.5, 98/3, -10$. It has exactly one sign change.

**Imaginary-axis roots.** Factor the auxiliary polynomial:

$$
A(s) = (s^2+5)(s^2-2).
$$

Its roots are $\pm j\sqrt5$ and $\pm\sqrt2$. All of these are roots of $P$, because $A$ divides $P$:

$$
P(s) = (s^4+3s^2-10)(s^2+3s+4).
$$

The quadratic factor $s^2+3s+4$ has roots $-\tfrac32 \pm j\tfrac{\sqrt7}{2}$. These lie in the left half-plane.

**Distribution.** The sign change in the first column after the zero row gives one root in the open RHP, namely $s=\sqrt2$. The auxiliary polynomial's root $-\sqrt2$ lies in the LHP. The pair $\pm j\sqrt5$ lies on the imaginary axis.

Final result:
- (b) The imaginary-axis roots are $s = \pm j\sqrt5$. There are exactly two.
- (c) Open LHP: 3 roots ($-\sqrt2$ and $-\tfrac32 \pm j\tfrac{\sqrt7}{2}$). Imaginary axis: 2 roots. Open RHP: 1 root.

**Topic:**
Routh zero row and auxiliary polynomial

### R3-038

**Question:**
A discrete-time unity negative-feedback loop has loop transfer function

$$
L(z) = \frac{K\,(z+0.5)}{z\,(z-1)\,(z-0.5)},
$$

where $K$ is a real gain (it may be positive, zero or negative). The closed-loop characteristic polynomial is the numerator of $1+L(z)$:

$$
P(z) = z(z-1)(z-0.5) + K(z+0.5).
$$

The closed loop is called asymptotically stable if every root of $P(z)$ satisfies $|z|<1$, strictly.

(a) Use the Jury stability test, or the equivalent necessary and sufficient conditions for a real monic cubic, to find the exact set of all real $K$ for which the closed loop is asymptotically stable. Give it as an interval with exact endpoints, and state explicitly whether each endpoint is included or excluded.

(b) For each finite endpoint of the interval, give all closed-loop poles that lie on the unit circle $|z|=1$, in exact form. For a complex pair $e^{\pm j\theta}$, give the exact value of $\cos\theta$. Also give the exact location of the remaining closed-loop pole(s).

**Correct Answer:**
**Expanding the polynomial.**
$P(z) = z^3 - 1.5z^2 + (0.5+K)z + 0.5K$. In the form $z^3 + a_2 z^2 + a_1 z + a_0$, the coefficients are $a_2=-1.5$, $a_1 = 0.5+K$ and $a_0 = 0.5K$.

**Jury conditions for a monic real cubic.**
All roots satisfy $|z|<1$ if and only if all of the following hold:
1. $P(1)>0$
2. $P(-1)<0$
3. $|a_0|<1$
4. $1-a_0^2 > |a_1 - a_0 a_2|$

**Checking each condition.**
1. $P(1) = 0 + K(1.5) = 1.5K > 0$, so $K>0$.
2. $P(-1) = (-1)(-2)(-1.5) + K(-0.5) = -3 - 0.5K < 0$, so $K>-6$.
3. $|0.5K|<1$, so $-2<K<2$.
4. $a_1 - a_0a_2 = 0.5 + K + 0.75K = 0.5 + 1.75K$. For $K>0$ this is positive, so the condition becomes $1 - K^2/4 > 0.5 + 1.75K$. Multiplying by 4 gives $K^2 + 7K - 2 < 0$. The positive root of $K^2+7K-2$ is $K^* = \frac{\sqrt{57}-7}{2} \approx 0.27492$, so the condition holds for $0<K<K^*$. The other half of the absolute value, $1-K^2/4 > -(0.5+1.75K)$, holds automatically for $0<K<2$.

**(a) Stability set.**
Intersecting the four conditions gives

$$
\boxed{\;0 < K < \frac{\sqrt{57}-7}{2}\approx 0.2749\;}
$$

Both endpoints are **excluded**.
- At $K=0$, $P(1)=0$, so there is a pole exactly at $z=1$.
- At $K=K^*$, condition 4 holds with equality, so there are poles on the unit circle.

In both cases $|z|<1$ fails. For $K<0$, $P(1)<0$ while $P(z)\to+\infty$ as $z\to\infty$, so there is a real root greater than 1.

**(b) Endpoint classification.**
- **$K=0$.** $P(z) = z(z-1)(z-0.5)$. The single unit-circle pole is $z=1$. The remaining poles are $z=0$ and $z=0.5$.
- **$K=K^*$.** Equality in condition 4 means $P(z) = (z^2 - 2\cos\theta\, z + 1)(z + a_0)$.
  - Expanding and matching the $z^2$ coefficient gives $a_0 - 2\cos\theta = -1.5$. Hence $\cos\theta = \frac{0.5K^*+1.5}{2} = \frac{\sqrt{57}-1}{8}\approx 0.8187$. This is less than 1, so the unit-circle poles are a genuine complex pair $z=e^{\pm j\theta}$.
  - The remaining real pole is $z=-a_0 = -K^*/2 = \frac{7-\sqrt{57}}{4}\approx -0.1375$.

**Final result.**
- Asymptotic stability holds exactly for $K\in\left(0,\ \frac{\sqrt{57}-7}{2}\right)$, an open interval with both endpoints excluded.
- At $K=0$: a pole at $z=1$, with the other poles at $0$ and $0.5$.
- At $K=\frac{\sqrt{57}-7}{2}$: poles $e^{\pm j\theta}$ with $\cos\theta=\frac{\sqrt{57}-1}{8}$, and the third pole at $z=\frac{7-\sqrt{57}}{4}$.

**Topic:**
Jury test for cubic gain range

### R3-039

**Question:**
A closed-loop system has the characteristic polynomial

$$
p(s) = 2s^3 + 13s^2 + 29s + 28.
$$

Define the stability margin $\sigma^*$ as the largest real number $\sigma$ such that every root $s_i$ of $p(s)$ (counted with multiplicity, including complex roots) satisfies $\operatorname{Re}(s_i) \leq -\sigma$.

Find $\sigma^*$ as an exact rational number. Use a standard method such as the shift $s = z - \sigma$ followed by the Routh–Hurwitz criterion, or exact factorization. Show which root or roots determine $\sigma^*$.

**Correct Answer:**
**Shift the variable.** Substitute $s = z - \sigma$. The condition "all roots of $p$ have $\operatorname{Re}(s) \leq -\sigma$" is the same as "all roots of $q(z) = p(z-\sigma)$ have $\operatorname{Re}(z) \leq 0$".

Expanding gives

$$
q(z) = 2z^3 + (13 - 6\sigma)z^2 + (6\sigma^2 - 26\sigma + 29)z + (-2\sigma^3 + 13\sigma^2 - 29\sigma + 28).
$$

Write the coefficients as $a_3 = 2$, $a_2 = 13 - 6\sigma$, $a_1 = 6\sigma^2 - 26\sigma + 29$ and $a_0 = -2\sigma^3 + 13\sigma^2 - 29\sigma + 28$.

**Routh–Hurwitz conditions for the cubic.** All roots of $q$ lie strictly in the open left half-plane if and only if $a_2 > 0$, $a_1 > 0$, $a_0 > 0$ and $a_2 a_1 > a_3 a_0$.

1. $a_2 > 0$ holds if and only if $\sigma < 13/6$.
2. $a_1 = 6\sigma^2 - 26\sigma + 29$ has discriminant $676 - 696 = -20 < 0$. So $a_1 > 0$ for every $\sigma$.
3. $a_0$ factors as $-(2\sigma - 7)(\sigma^2 - 3\sigma + 4)$. The quadratic factor has discriminant $9 - 16 < 0$, so it is always positive. Hence $a_0 > 0$ if and only if $\sigma < 7/2$.
4. The Hurwitz product condition is
$$
a_2 a_1 - a_3 a_0 = (13-6\sigma)(6\sigma^2-26\sigma+29) - 2(-2\sigma^3+13\sigma^2-29\sigma+28).
$$
   - The first product expands to $-36\sigma^3 + 234\sigma^2 - 512\sigma + 377$.
   - Subtracting $2a_0$ adds $4\sigma^3 - 26\sigma^2 + 58\sigma - 56$.
   - The total is $-32\sigma^3 + 208\sigma^2 - 454\sigma + 321 = -(2\sigma - 3)(16\sigma^2 - 80\sigma + 107)$.
   - The quadratic $16\sigma^2 - 80\sigma + 107$ has discriminant $6400 - 6848 = -448 < 0$, so it is always positive.
   - Hence this condition holds if and only if $\sigma < 3/2$.

The most restrictive of the four conditions is $\sigma < 3/2$. So all roots satisfy $\operatorname{Re}(s) < -\sigma$ for every $\sigma < 3/2$.

**At the boundary $\sigma = 3/2$.** The Hurwitz product vanishes while $a_0, a_1, a_2 > 0$. This means $q$ has a pair of roots on the imaginary axis and no roots in the right half-plane. Therefore $\operatorname{Re}(s_i) \leq -3/2$ still holds, so the supremum is attained. For any $\sigma > 3/2$ the condition fails.

**Cross-check by factoring.** Factoring gives $p(s) = (2s + 7)(s^2 + 3s + 4)$.

- The roots are $s = -7/2$ and $s = -\tfrac{3}{2} \pm j\tfrac{\sqrt{7}}{2}$.
- The complex pair, with real part $-3/2$, determines the margin.
- The real root at $-7/2$ is further left.

**Final result:** $\sigma^* = \dfrac{3}{2}$, set by the complex pair $-\tfrac{3}{2} \pm j\tfrac{\sqrt{7}}{2}$.

**Topic:**
Relative stability margin of a cubic

### R3-040

**Question:**
A plant has transfer function

$$
P(s)=\frac{s^2+s+6}{s^3-s^2+14s-24}.
$$

It is controlled by a proportional controller $C(s)=K$, where $K$ is a real gain that may be negative. The loop uses unity negative feedback, $u=K(r-y)$. The closed-loop poles are therefore the roots of

$$
s^3-s^2+14s-24+K\,(s^2+s+6)=0.
$$

A closed-loop pole counts as a right-half-plane (RHP) pole only if its real part is strictly positive. Poles on the imaginary axis, including $s=0$, are not RHP poles. Poles are counted with multiplicity.

Find all integers $K$ with $-7 \leq K \leq 7$ for which the closed loop has exactly one RHP pole. Give your answer as an explicit set of integers.

**Correct Answer:**
**Characteristic polynomial.** Write it as $s^3+A s^2+B s+D$ with

$A=K-1,\quad B=K+14,\quad D=6K-24.$

**Routh array.** The rows are:

- $s^3$: $1,\ B$
- $s^2$: $A,\ D$
- $s^1$: $E/A$, where $E=AB-D$
- $s^0$: $D$

Expanding gives $E=(K-1)(K+14)-(6K-24)=K^2+7K+10=(K+2)(K+5)$.

So the first column is $1,\ A,\ E/A,\ D$. The critical gains are:

- $A=0$ at $K=1$
- $E=0$ at $K=-5$ and $K=-2$
- $D=0$ at $K=4$

**Generic intervals.** Count the sign changes in the first column.

| Interval | Sign of $A$ | Sign of $E$ | Sign of $D$ | Column signs | RHP poles |
|---|---|---|---|---|---|
| $K<-5$ | $-$ | $+$ | $-$ | $+,-,-,-$ | 1 |
| $-5<K<-2$ | $-$ | $-$ | $-$ | $+,-,+,-$ | 3 |
| $-2<K<1$ | $-$ | $+$ | $-$ | $+,-,-,-$ | 1 |
| $1<K<4$ | $+$ | $+$ | $-$ | $+,+,+,-$ | 1 |
| $K>4$ | $+$ | $+$ | $+$ | $+,+,+,+$ | 0 |

**Special integer gains.** Each boundary gain needs its own check.

- **$K=-5$.** The polynomial is $s^3-6s^2+9s-54=(s^2+9)(s-6)$. Its roots are $\pm 3j$ and $6$. There is one RHP pole, so $K=-5$ is included.
- **$K=-2$.** The polynomial is $s^3-3s^2+12s-36=(s^2+12)(s-3)$. Its roots are $\pm j\sqrt{12}$ and $3$. There is one RHP pole, so $K=-2$ is included.
- **$K=1$.** The polynomial is $s^3+15s-18$.
  - Its derivative $3s^2+15$ is always positive, so there is exactly one real root $r$.
  - $f(0)=-18<0$ and $f(1)=-2<0$, while $f(2)=20>0$, so $r>0$.
  - The roots sum to zero, so the complex pair has real part $-r/2<0$.
  - There is one RHP pole, so $K=1$ is included.
- **$K=4$.** The polynomial is $s(s^2+3s+18)$. The root at the origin is not an RHP pole, and the quadratic is stable. There are 0 RHP poles, so $K=4$ is excluded.

Integers in $[-7,7]$ with exactly one RHP pole:

- From $K<-5$: $-7,-6$
- From $K=-5$: $-5$
- From $K=-2$: $-2$
- From $-2<K<1$: $-1,0$
- From $K=1$: $1$
- From $1<K<4$: $2,3$

The gains $K=-4$ and $K=-3$ give 3 RHP poles. The gains $K=4,\dots,7$ give 0 RHP poles.

**Final answer:** $\{-7,-6,-5,-2,-1,0,1,2,3\}$

**Topic:**
Routh count of RHP closed-loop poles

### R3-041

**Question:**
A plant has transfer function

$$
P(s) = \frac{1}{(s+1)(s+2)(s+3)}.
$$

It is controlled by an ideal PID controller, with no derivative filter,

$$
C(s) = k_p + \frac{k_i}{s} + k_d s,
$$

in a unity negative-feedback loop. The control signal is $u = C(s)\,e$, the error is $e = r - y$, and $y = P(s)\,u$. The integral and derivative gains are fixed at $k_i = 20$ and $k_d = 1$. The proportional gain $k_p$ is a real number that may be positive, zero or negative. "Closed-loop stable" means that every root of the closed-loop characteristic polynomial has strictly negative real part.

Answer the following three parts. Each part builds on the previous one.

(a) Write the closed-loop characteristic polynomial as a monic polynomial in $s$, with coefficients that depend on $k_p$.

(b) Find the exact set of all real $k_p$ for which the closed loop is stable. Give it as an interval with exact endpoints.

(c) At each finite endpoint of the set from (b), the closed loop has a pair of purely imaginary poles $\pm j\omega$ with $\omega > 0$. For each endpoint, find all such $\omega$ in rad/s, as exact expressions.

**Correct Answer:**
**(a) Characteristic polynomial.**
The open loop is $L(s) = C(s)P(s)$. Clearing denominators in $1 + L(s) = 0$ gives

$$
s(s+1)(s+2)(s+3) + k_d s^2 + k_p s + k_i = 0.
$$

Since $(s+1)(s+2)(s+3) = s^3 + 6s^2 + 11s + 6$, substituting $k_d = 1$ and $k_i = 20$ gives

$$
p(s) = s^4 + 6s^3 + 12s^2 + (6+k_p)s + 20.
$$

**(b) Stability interval.**
Write $p(s) = a_4 s^4 + a_3 s^3 + a_2 s^2 + a_1 s + a_0$ with $a_4 = 1$, $a_3 = 6$, $a_2 = 12$, $a_1 = 6 + k_p$ and $a_0 = 20$.

The Routh array is:

| Row | Entries |
|---|---|
| $s^4$ | $1,\ 12,\ 20$ |
| $s^3$ | $6,\ a_1$ |
| $s^2$ | $b_1 = (72 - a_1)/6,\ 20$ |
| $s^1$ | $c_1 = a_1 - 120/b_1$ |
| $s^0$ | $20$ |

The first column must be all positive:

- $b_1 > 0$ requires $a_1 < 72$.
- $c_1 > 0$ requires $(72 - a_1)a_1 - 720 > 0$, which is $a_1^2 - 72a_1 + 720 < 0$.

The roots of $a_1^2 - 72a_1 + 720$ are $a_1 = 36 \pm \sqrt{1296 - 720} = 36 \pm 24$, that is, $12$ and $60$. So the second condition is $12 < a_1 < 60$.

This also implies $a_1 > 0$ and $a_1 < 72$, so the other conditions add nothing. Using $a_1 = 6 + k_p$:

$$
6 < k_p < 54.
$$

**(c) Frequencies at the endpoints.**
At a Routh boundary where $c_1 = 0$, the auxiliary polynomial comes from the $s^2$ row: $b_1 s^2 + 20 = 0$. Equivalently, setting the imaginary part of $p(j\omega)$ to zero gives $-6\omega^3 + a_1\omega = 0$, so $\omega^2 = a_1/6$.

- At $k_p = 6$: $a_1 = 12$ and $\omega^2 = 2$. Check by factoring: $p(s) = (s^2+2)(s^2+6s+10)$. The remaining poles are $-3 \pm j$, both stable, so there is exactly one positive $\omega$, which is $\omega = \sqrt{2}$.
- At $k_p = 54$: $a_1 = 60$ and $\omega^2 = 10$. Check by factoring: $p(s) = (s^2+10)(s^2+6s+2)$. The remaining poles are $-3 \pm \sqrt{7}$, both real and negative, so there is exactly one positive $\omega$, which is $\omega = \sqrt{10}$.

Final result:
- (a) $p(s) = s^4 + 6s^3 + 12s^2 + (6+k_p)s + 20$.
- (b) The closed loop is stable exactly for $k_p \in (6, 54)$.
- (c) At $k_p = 6$, $\omega = \sqrt{2}$ rad/s. At $k_p = 54$, $\omega = \sqrt{10}$ rad/s.

**Topic:**
PID gain interval and crossover frequencies

### R3-042

**Question:**
Consider the autonomous linear system $\dot{x} = A(k)\,x$, $x \in \mathbb{R}^3$, where $k$ is a real parameter and

$$
A(k) = \begin{bmatrix} -2k & k & 0 \\ -k^2-3k & k^2+k & 0 \\ -k^2-k-1 & k^2+2 & -2 \end{bmatrix}.
$$

Definition used in this question: the equilibrium $x=0$ is *stable in the sense of Lyapunov* if for every $\varepsilon > 0$ there exists $\delta > 0$ such that $\|x(0)\| < \delta$ implies $\|x(t)\| < \varepsilon$ for all $t \geq 0$. Under this definition, convergence of $x(t)$ to $0$ is not required. An asymptotically stable equilibrium also satisfies it.

Find the set of all real values of $k$ for which the equilibrium $x = 0$ is stable in the sense of Lyapunov. Give your answer as an exact set of real numbers, in interval and/or point notation. Justify the treatment of every value of $k$ at which $A(k)$ has an eigenvalue on the imaginary axis.

**Correct Answer:**
**1. Characteristic polynomial.** The third column of $A(k)$ is $(0,0,-2)^T$, so $A$ is block lower-triangular. One eigenvalue is $-2$. The others are the eigenvalues of the upper-left block

$$
B(k) = \begin{bmatrix} -2k & k \\ -k^2-3k & k^2+k \end{bmatrix}.
$$

- $\operatorname{tr} B = k^2 - k$
- $\det B = -2k(k^2+k) + k(k^2+3k) = -k^3 + k^2 = k^2(1-k)$

Therefore

$$
\det(sI - A) = (s+2)\,\big(s^2 + k(1-k)\,s + k^2(1-k)\big).
$$

**2. Asymptotic stability.** The quadratic factor is Hurwitz if and only if both of its coefficients are positive: $k(1-k) > 0$ and $k^2(1-k) > 0$. This gives $0 < k < 1$. On this interval the origin is asymptotically stable, and therefore Lyapunov stable.

**3. Clearly unstable values.**
- If $k < 0$: $k(1-k) < 0$ and $k^2(1-k) > 0$. Both roots of the quadratic have positive real part, so the system is unstable.
- If $k > 1$: $k^2(1-k) < 0$. There is a positive real root, so the system is unstable.

**4. Boundary values with eigenvalues on the imaginary axis.** The quadratic has a root on the imaginary axis only when its constant term is zero, at $k=0$ or $k=1$. A purely imaginary pair would require the $s$-coefficient to be zero while the constant term is positive, and that never happens. At both $k=0$ and $k=1$ the eigenvalues are $\{0, 0, -2\}$. Stability then depends on whether the double eigenvalue $0$ is semisimple, that is, whether $\operatorname{rank} A = 3 - 2 = 1$.

- **$k = 0$:** $A(0) = \begin{bmatrix} 0&0&0\\0&0&0\\-1&2&-2\end{bmatrix}$, which has rank 1. The geometric multiplicity of $0$ is 2, equal to its algebraic multiplicity, so there is no Jordan block. Every solution is a constant plus a term in $e^{-2t}$. Solutions are bounded, so the origin is Lyapunov stable but not asymptotically stable.
- **$k = 1$:** $A(1) = \begin{bmatrix} -2&1&0\\-4&2&0\\-3&3&-2\end{bmatrix}$. Rows 1 and 2 are proportional and row 3 is independent, so the rank is 2. The geometric multiplicity of $0$ is 1, which means there is a $2\times 2$ Jordan block. $e^{At}$ then contains terms growing like $t$, so the origin is unstable.

Note that the set where all eigenvalues satisfy $\operatorname{Re}\lambda \leq 0$ is $[0,1]$. That set is not the answer, because $k=1$ fails. The asymptotically stable set $(0,1)$ is also not the answer, because $k=0$ qualifies.

**Final result:** the origin is stable in the sense of Lyapunov exactly for $k \in [0, 1)$.

**Topic:**
Lyapunov stability with repeated zero eigenvalue

### R3-043

**Question:**
A unity negative-feedback loop has the open-loop transfer function

$$
L(s) = K\,\frac{s^2 + 2s + 10}{s\,(s+1.5)\,(s+4)\,(s+6)},
$$

where the gain satisfies $K \geq 0$. The closed-loop poles are the roots of $1 + L(s) = 0$. Consider the ordinary (positive-gain, $180^\circ$) root locus as $K$ goes from $0$ to $+\infty$.

One branch of the locus ends at the open-loop zero $z_1 = -1 + 3j$ as $K \to +\infty$. The angle of arrival at $z_1$ is defined as follows. Write points on that branch near $z_1$ as $s = z_1 + \varepsilon e^{j\theta}$ with $\varepsilon > 0$ small. The angle of arrival is the limiting angle $\theta$ as $\varepsilon \to 0^+$. All angles are measured counterclockwise from the positive real axis.

Give this angle of arrival in degrees, expressed in the interval $(-180^\circ, 180^\circ]$, to 4 significant figures.

**Correct Answer:**
**Angle condition.** For $K > 0$, a point $s$ lies on the locus when

$$
\sum_i \angle(s - z_i) - \sum_k \angle(s - p_k) = 180^\circ \pmod{360^\circ}.
$$

**Singularities.**
- Poles: $p = 0,\ -1.5,\ -4,\ -6$.
- Zeros: $z_{1,2} = -1 \pm 3j$.

**Angle of arrival.** Let $s \to z_1$. The angle contributed by $z_1$ itself is the arrival angle $\theta$. Applying the angle condition gives

$$
\theta = 180^\circ + \sum_k \angle(z_1 - p_k) - \angle(z_1 - z_2).
$$

**Individual angles.**
- From $p = 0$: $z_1 - 0 = -1 + 3j$, angle $= 180^\circ - \arctan 3 = 108.434949^\circ$.
- From $p = -1.5$: $z_1 + 1.5 = 0.5 + 3j$, angle $= \arctan 6 = 80.537678^\circ$.
- From $p = -4$: $z_1 + 4 = 3 + 3j$, angle $= 45^\circ$.
- From $p = -6$: $z_1 + 6 = 5 + 3j$, angle $= \arctan 0.6 = 30.963757^\circ$.
- From $z_2$: $z_1 - z_2 = 6j$, angle $= 90^\circ$.

**Combination.** The pole angles sum to $264.936383^\circ$. Therefore

$$
\theta = 180^\circ + 264.936383^\circ - 90^\circ = 354.936383^\circ \equiv -5.063617^\circ.
$$

**Final answer:** the angle of arrival at $-1 + 3j$ is $\theta \approx -5.064^\circ$. The branch comes into the zero from its right and slightly above it, travelling almost horizontally to the left, so the direction from the zero out to the branch points at about $-5.064^\circ$.

**Topic:**
Root locus angle of arrival at complex zero

### R3-044

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K}{s\,(s+0.5)\,(s+1)\,(s+2)}, \qquad K > 0,
$$

so the closed-loop characteristic equation is $s(s+0.5)(s+1)(s+2) + K = 0$. For a complex pole $s = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$ (with $\omega_n > 0$), the damping ratio is $\zeta = -\mathrm{Re}(s)/|s|$.

Over all $K > 0$, exactly one value of $K$ places a pair of closed-loop poles on the rays $\zeta = 0.5$, that is, at $s = \omega_n e^{\pm j 2\pi/3}$.

(a) Find the natural frequency $\omega_n$ of that closed-loop pole pair.

(b) Using your result from (a), find that gain $K$.

(c) Using your results from (a) and (b), find both of the other two closed-loop poles at that gain.

Give every answer as a decimal to 4 significant figures.

**Correct Answer:**
Expand the open-loop denominator: $D(s) = s(s+0.5)(s+1)(s+2) = s^4 + 3.5s^3 + 3.5s^2 + s$.

**(a)** Substitute $s = w e^{j2\pi/3}$ with $w = \omega_n > 0$. Then $s^2 = w^2 e^{j4\pi/3}$, $s^3 = w^3$ and $s^4 = w^4 e^{j2\pi/3}$. The condition $D(s) = -K$ requires $\mathrm{Im}\,D(s) = 0$:

$$
\tfrac{\sqrt3}{2}\left(w^4 - 3.5w^2 + w\right) = 0 \;\Rightarrow\; w^3 - 3.5w + 1 = 0 \;\Rightarrow\; (w+2)(w^2 - 2w + 0.5) = 0.
$$

The roots are $w = -2$, $w = 1 \pm \tfrac{\sqrt2}{2}$. The root $w = -2$ is rejected because $w > 0$ is required.

**(b)** From $K = -\mathrm{Re}\,D(s)$:

$$
K = \tfrac{w^4}{2} - 3.5w^3 + 1.75w^2 + 0.5w.
$$

Reducing with $w^3 = 3.5w - 1$ gives $K = 3.5w^2 - 12.25w + 3.5$.

- For $w = 1 + \tfrac{\sqrt2}{2} \approx 1.707$: $K \approx -7.21 < 0$, so this root is rejected.
- For $w = 1 - \tfrac{\sqrt2}{2}$: $w^2 = 1.5 - \sqrt2$, and $K = \tfrac{21\sqrt2 - 28}{8}$.

So the unique solution has $\omega_n = 1 - \tfrac{\sqrt2}{2} \approx 0.29289$ and $K \approx 0.212311$.

**(c)** Factor the closed-loop polynomial as $(s^2 + \omega_n s + \omega_n^2)(s^2 + ps + q)$. Matching the $s^3$ coefficient gives $p = 3.5 - \omega_n = 2.5 + \tfrac{\sqrt2}{2}$. Matching the constant term gives $q = K/\omega_n^2 = \tfrac{7\sqrt2}{4}$.

The discriminant is $p^2 - 4q = 6.75 - 4.5\sqrt2 = \left(\tfrac{3\sqrt2 - 3}{2}\right)^2$. The roots are therefore

$$
s = -2 + \tfrac{\sqrt2}{2} \approx -1.29289, \qquad s = -0.5 - \sqrt2 \approx -1.91421.
$$

Both are real, so no other complex pair exists at this gain.

Two checks:
- Sum of all four poles: $-\omega_n - 1.29289 - 1.91421 = -3.5$, which matches the $s^3$ coefficient.
- Product of all four poles: $\omega_n^2 \cdot 1.29289 \cdot 1.91421 = 0.21231 = K$.

Final result (4 significant figures):
(a) $\omega_n = 0.2929$
(b) $K = 0.2123$
(c) other closed-loop poles: $s = -1.293$ and $s = -1.914$

**Topic:**
Root locus gain for damping ratio 0.5

### R3-045

**Question:**
A unity negative-feedback loop has loop transfer function $L(s) = K\,G(s)$, where

$$
G(s) = \frac{s^2 + 10s + 34}{(s+1)(s+9)(s^2 + 10s + 30)},
$$

and the gain $K$ is a real parameter with $K > 0$. The closed-loop poles are the roots of $1 + K\,G(s) = 0$. As $K$ increases from $0$ to $+\infty$, these roots trace the root locus.

Use these definitions:
- A **breakaway point** is a point $s_0$ on the real axis where two closed-loop poles that were travelling along the real axis meet. For a slightly larger $K$, they leave the real axis as a complex-conjugate pair.
- A **break-in point** is a point $s_0$ on the real axis where a complex-conjugate pair of closed-loop poles arrives on the real axis. For a slightly larger $K$, it splits into two real poles.

Find **all** breakaway points and **all** break-in points of this root locus on the real axis, for $K > 0$ only. For each point, give:
1. its location $s_0$,
2. its type (breakaway or break-in), and
3. the gain $K > 0$ at which the closed-loop poles meet there.

Give all locations and gains as exact numbers (integers or fractions). Include every point.

**Correct Answer:**
**Setting up the condition.** On the locus, $K = -D(s)/N(s)$, where $N(s) = s^2+10s+34$ and $D(s) = (s+1)(s+9)(s^2+10s+30)$. Real-axis meeting points are real solutions of $dK/ds = 0$ that also give $K > 0$.

**Exploiting the symmetry.** All poles and zeros are symmetric about $s=-5$. Let $x = s+5$ and $u = x^2$. Then:
- $N = x^2 + 9 = u + 9$
- $(s+1)(s+9) = x^2 - 16 = u - 16$
- $s^2 + 10s + 30 = x^2 + 5 = u + 5$

So
$$
K = -\frac{(u-16)(u+5)}{u+9}, \qquad \frac{dK}{ds} = \frac{dK}{du}\cdot 2x .
$$

The condition $dK/ds = 0$ therefore splits into two cases.

- **Case $x = 0$**, i.e. $s = -5$.
- **Case $dK/du = 0$.** This requires $(2u - 11)(u+9) - (u-16)(u+5) = 0$. Expanding gives $u^2 + 18u - 19 = 0$, which factors as $(u-1)(u+19) = 0$.
  - $u = 1$ gives $x = \pm 1$, i.e. $s = -4$ and $s = -6$.
  - $u = -19$ gives $s = -5 \pm j\sqrt{19}$. These are not on the real axis, so they are discarded.

**Real-axis locus.** The only real poles are $-1$ and $-9$, and there are no real zeros. So the real-axis locus is the segment $[-9, -1]$. All three candidates lie in this segment.

**Gains at the candidates.**
- At $s=-5$ ($u=0$): $K = 16\cdot 5/9 = 80/9 > 0$.
- At $s=-4$ and $s=-6$ ($u=1$): $K = 15\cdot 6/10 = 9 > 0$.

**Classifying the points.** The closed-loop equation in $u$ is
$$
(u-16)(u+5) + K(u+9) = 0 \quad\Longleftrightarrow\quad u^2 + (K-11)u + (9K - 80) = 0 .
$$
Its discriminant is $(K-9)(K-49)$.

- **$0 < K < 80/9$.** The product of the $u$-roots is negative. One root $u>0$ gives two real poles moving inward from $-1$ and $-9$. The other root $u<0$ gives a complex pair on the line $\mathrm{Re}\,s=-5$, coming from $-5 \pm j\sqrt5$.
- **$K = 80/9$.** One root is $u = 0$, so the complex pair arrives on the real axis at $s=-5$. This is a **break-in** point.
- **$80/9 < K < 9$.** Both $u$-roots are positive, giving four real poles.
- **$K = 9$.** There is a double root $u = 1$. Pairs of real poles meet at $s=-4$ and at $s=-6$ and leave the axis. These are **breakaway** points.
- **$K = 49$.** The double root $u=-19$ is the off-axis meeting point $-5 \pm j\sqrt{19}$, not a real-axis point.

**Final result.**
- Break-in point: $s_0 = -5$ at $K = 80/9$.
- Breakaway points: $s_0 = -4$ and $s_0 = -6$, both at $K = 9$.

There are no other real-axis breakaway or break-in points.

**Topic:**
Root-locus breakaway and break-in points

### R3-046

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = K\,\frac{2 - s}{(s+1)(s+2)(s+3)},
$$

where the gain $K$ is a real constant that may be positive, zero, or negative. The closed-loop characteristic equation is $1 + L(s) = 0$. "Asymptotically stable" means every closed-loop pole has a strictly negative real part. A pole on the imaginary axis, including $s = 0$, does not count as asymptotically stable.

(a) Find the set of all real $K$ for which the closed loop is asymptotically stable. Give it as an interval with exact endpoints, and state explicitly whether each endpoint is included.

(b) Find all pairs $(K, \omega)$ with $K$ real and $\omega \geq 0$ such that $s = j\omega$ is a closed-loop pole. These are all the points where the root locus, taken over all real $K$, meets the imaginary axis. Give each $K$ and $\omega$ as an exact expression, and state how many such pairs there are.

**Correct Answer:**
**Characteristic polynomial**

$(s+1)(s+2)(s+3) + K(2-s) = s^3 + 6s^2 + (11-K)s + (6+2K)$.

**Routh array**

- Row $s^3$: $1,\ 11-K$
- Row $s^2$: $6,\ 6+2K$
- Row $s^1$: $\dfrac{6(11-K) - (6+2K)}{6} = \dfrac{60 - 8K}{6}$
- Row $s^0$: $6+2K$

All poles lie strictly in the open left half-plane exactly when the first column is strictly positive:

- From the $s^1$ row: $60 - 8K > 0$, so $K < 15/2$.
- From the $s^0$ row: $6 + 2K > 0$, so $K > -3$.

The condition $11 - K > 0$ is already implied by $K < 15/2$.

**Endpoints**

- At $K = -3$ the constant term is zero. The polynomial becomes $s(s^2 + 6s + 14)$, which has a pole at $s = 0$, so this endpoint is not asymptotically stable and is excluded.
- At $K = 15/2$ the polynomial becomes $s^3 + 6s^2 + \tfrac{7}{2}s + 21 = (s+6)\left(s^2 + \tfrac{7}{2}\right)$. This has poles at $\pm j\sqrt{7/2}$, so this endpoint is also excluded.

**(a)** The closed loop is asymptotically stable exactly for $-3 < K < \tfrac{15}{2}$, the open interval $(-3,\ 15/2)$. Both endpoints are excluded.

**(b)** Substitute $s = j\omega$ and set the real and imaginary parts to zero:

- Real part: $-6\omega^2 + 6 + 2K = 0$
- Imaginary part: $\omega\left(11 - K - \omega^2\right) = 0$

Case $\omega = 0$: the real-part equation gives $K = -3$.

Case $\omega \neq 0$: the imaginary-part equation gives $\omega^2 = 11 - K$. Substituting into the real-part equation gives $-66 + 6K + 6 + 2K = 0$, so $K = 15/2$. Then $\omega^2 = 7/2$, so $\omega = \sqrt{14}/2$.

There are exactly two pairs:

$$
(K, \omega) = (-3,\ 0) \quad\text{and}\quad \left(\tfrac{15}{2},\ \tfrac{\sqrt{14}}{2}\right), \qquad \tfrac{\sqrt{14}}{2} \approx 1.871.
$$

For $K > 0$, the locus crosses the imaginary axis only at $K_{\max} = 15/2$, with crossing frequency $\omega = \sqrt{14}/2$ rad/s.

**Final result**

- (a) $K \in (-3,\ 15/2)$, with both endpoints excluded.
- (b) Two pairs: $(-3,\ 0)$ and $(15/2,\ \sqrt{14}/2)$.

**Topic:**
RHP-zero root locus stability range

### R3-047

**Question:**
A unity-reference feedback loop is built as follows. The plant is $P(s) = \dfrac{5}{s(s+a)}$. The controller is a pure proportional gain $C(s) = 3$ in the forward path. The sensor in the feedback path is a static gain $H(s) = 0.8$. Feedback is negative, so the loop transfer function is $L(s) = C(s)P(s)H(s)$ and the closed-loop poles are the roots of $1 + L(s) = 0$. All gains are fixed. The only free parameter is the plant pole parameter $a$, which ranges over $a > 0$.

(a) Rewrite the closed-loop characteristic equation in the root-locus form $1 + a\,G_{\text{eq}}(s) = 0$. Give $G_{\text{eq}}(s)$ explicitly. Describe the shape of the root locus with respect to $a$ for $a > 0$.

(b) Define $a^\star$ as the smallest value of $a > 0$ such that both closed-loop poles are real for all $a \geq a^\star$. Give $a^\star$ as an exact expression.

$a^\star$ is a value of the parameter $a$. It is not the breakaway point $s$ on the real axis. Your answer must also account for every gain in the loop.

**Correct Answer:**
**Loop gain.** $L(s) = \dfrac{3\cdot 5\cdot 0.8}{s(s+a)} = \dfrac{12}{s(s+a)}$.

**Characteristic equation.** $s(s+a) + 12 = 0$, which is $s^2 + a s + 12 = 0$.

**(a) Equivalent locus.** Divide by $s^2 + 12$:
$$
1 + a\,\frac{s}{s^2+12} = 0, \qquad G_{\text{eq}}(s) = \frac{s}{s^2+12}.
$$
- The locus starts at $a = 0$ at the open-loop poles of $G_{\text{eq}}$, which are $s = \pm j\sqrt{12} = \pm j\,2\sqrt{3}$.
- It ends at the zero $s = 0$ and at $s \to -\infty$.
- For $a^2 < 48$ the poles are $s = -a/2 \pm j\sqrt{12 - a^2/4}$, so $|s|^2 = 12$. The complex branch is therefore the left half of the circle $|s| = 2\sqrt{3}$.
- That branch reaches the real axis at the break-in point $s = -2\sqrt{3}$.
- After that, one pole moves right toward $0$ and the other moves left toward $-\infty$.
- The real-axis segment $(-\infty, 0]$ belongs to the locus, since there is one real zero at the origin.

**(b) Value of $a$ at which the poles become real.** Find the break-in point from $a(s) = -(s^2+12)/s$. Setting $da/ds = -(s^2 - 12)/s^2 = 0$ gives $s = -2\sqrt{3}$. There,
$$
a = -\frac{12 + 12}{-2\sqrt{3}} = \frac{24}{2\sqrt3} = 4\sqrt{3}.
$$
The discriminant gives the same result: $a^2 - 48 \geq 0 \iff a \geq 4\sqrt3$ for $a > 0$. For $a < 4\sqrt3$ the poles are complex, and for every $a \geq 4\sqrt3$ they are real.

Common confusions:
- The break-in location is $s = -2\sqrt3 \approx -3.464$, which is not the requested quantity.
- Using only the forward gain $15$ gives the wrong value $2\sqrt{15}$.

**Final result:** $a^\star = 4\sqrt{3} \approx 6.928$.

**Topic:**
Root locus in plant pole parameter

### R3-048

**Question:**
A unity negative-feedback loop has a proportional controller $C(s)=K$, where $K$ is a nonzero real constant that may be positive or negative. The plant is

$$
P(s)=\frac{2-s}{(s-1)(s+4)(s^2+6s+18)}.
$$

The plant has one right-half-plane pole at $s=1$ and one right-half-plane zero at $s=2$. The closed-loop poles are the roots of the characteristic equation $1+K\,P(s)=0$. The root locus is the set of these roots as $|K|$ varies from $0$ to $\infty$, with the sign of $K$ held fixed.

Measure asymptote angles counterclockwise from the positive real axis, in degrees, in the interval $[0^\circ,360^\circ)$.

Find each of the following.

(a) The real-axis intersection (centroid) of the root-locus asymptotes, as an exact fraction. Use the same centroid for both signs of $K$.

(b) The set of all asymptote angles for $K>0$.

(c) The set of all asymptote angles for $K<0$.

Note: the numerator is written as $(2-s)$, not $(s-2)$. Account for its sign when you apply the angle condition.

**Correct Answer:**
**Poles and zeros.** The poles are $1,\,-4,\,-3\pm 3j$, so $n=4$. Their sum is $1-4-6=-9$. The only zero is $2$, so $m=1$. That leaves $n-m=3$ asymptotes.

**(a) Centroid.**
$$
\sigma_a=\frac{\sum p_i-\sum z_j}{n-m}=\frac{-9-2}{3}=-\frac{11}{3}.
$$
This depends only on pole and zero locations, so it is the same for both signs of $K$.

**Rewrite in monic form.** Since $2-s=-(s-2)$,
$$
1+KP(s)=0 \iff 1+(-K)\frac{s-2}{(s-1)(s+4)(s^2+6s+18)}=0.
$$
The effective gain multiplying the monic ratio is $\tilde K=-K$.

**Angle rules.** For $n-m=3$:
- If $\tilde K>0$, the angle condition is $180^\circ$ and the asymptote angles are $(2\ell+1)180^\circ/3$, which gives $60^\circ, 180^\circ, 300^\circ$.
- If $\tilde K<0$, the angle condition is $0^\circ$ and the asymptote angles are $\ell\cdot 360^\circ/3$, which gives $0^\circ, 120^\circ, 240^\circ$.

**(b)** For $K>0$, $\tilde K<0$, so the angles are $\{0^\circ,120^\circ,240^\circ\}$.

**(c)** For $K<0$, $\tilde K>0$, so the angles are $\{60^\circ,180^\circ,300^\circ\}$.

Final result:
- Centroid: $\sigma_a=-11/3$.
- $K>0$: $\{0^\circ,120^\circ,240^\circ\}$.
- $K<0$: $\{60^\circ,180^\circ,300^\circ\}$.

**Topic:**
Root-locus asymptotes with RHP pole and zero

### R3-049

**Question:**
A unity negative-feedback loop has the controller $C(s)=K$, with real gain $K>0$, in series with the plant

$$
G(s)=\frac{s+1}{s^{2}(s+10)} .
$$

The closed-loop poles are the roots of $1+K\,G(s)=0$. As $K$ increases from $0$ to $+\infty$, the root locus has branches that meet at a point on the real axis, where the closed-loop characteristic polynomial has a repeated real root. Exclude $K=0$.

Find all values of $K>0$ at which two branches of the root locus meet on the real axis. For each value, give the real location $s$ of the meeting point. Give every $K$ and $s$ as an exact rational number, and present the answer as a set of pairs $(K,\,s)$.

**Correct Answer:**
The closed-loop characteristic equation is $s^2(s+10)+K(s+1)=0$. On the real axis this gives

$$
K(s)=-\frac{s^2(s+10)}{s+1}.
$$

**Real-axis segments.** A real point lies on the locus when an odd number of real poles and zeros lie to its right. With $K>0$, the only segment is $-10\leq s\leq -1$. The interval $(-1,0)$ has two poles to its right, and the region $s<-10$ has four poles and zeros to its right, so neither is on the locus.

**Meeting points.** Branches meet where $dK/ds=0$, which requires

$$
\frac{d}{ds}\big[s^2(s+10)\big](s+1)-s^2(s+10)=0.
$$

Expanding the first term:

$$
(3s^2+20s)(s+1)=3s^3+23s^2+20s.
$$

Subtracting $s^3+10s^2$ gives

$$
2s^3+13s^2+20s=s\,(2s^2+13s+20)=0.
$$

The root $s=0$ corresponds to $K=0$ and is excluded. The quadratic factor gives

$$
s=\frac{-13\pm\sqrt{169-160}}{4}=\frac{-13\pm 3}{4},
$$

so $s=-\tfrac{5}{2}$ or $s=-4$. Both lie in the segment $[-10,-1]$.

**Gains.**

- At $s=-\tfrac52$: $K=-\dfrac{(25/4)(15/2)}{-3/2}=\dfrac{125}{4}$.
- At $s=-4$: $K=-\dfrac{16\cdot 6}{-3}=32$.

**Interpretation.** On the segment, $K(s)$ rises from $0$ at $s=-10$ to a local maximum of $32$ at $s=-4$. It then falls to a local minimum of $125/4$ at $s=-5/2$, and rises to $+\infty$ as $s\to-1$.

- At $K=125/4$, the complex pair that left the origin breaks in to the real axis at $s=-5/2$.
- For $125/4<K<32$, all three closed-loop poles are real.
- At $K=32$, two real poles meet at $s=-4$ and break away into the complex plane.

As a cross-check, the discriminant of $s^3+10s^2+Ks+K$ is $-K(4K^2-253K+4000)$. Its positive roots are $K=(253\pm3)/8$, which are $32$ and $125/4$.

**Final answer:** $\{(K,s)\}=\{(125/4,\,-5/2),\ (32,\,-4)\}$

**Topic:**
Root locus break-in and breakaway gains

### R3-050

**Question:**
A plant has the transfer function

$$
P(s) = \frac{(2-s)(s+3)(s^2-2s+10)}{(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5)}.
$$

It is controlled by a proportional controller $C(s)=K$ with $K>0$ in a standard negative-feedback loop. The closed-loop poles are therefore the roots of $1 + K P(s) = 0$, which is equivalent to

$$
(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5) + K\,(2-s)(s+3)(s^2-2s+10) = 0.
$$

The loop transfer function $KP(s)$ is non-minimum-phase and has relative degree 3.

Define $N_{\infty}$ as the number of closed-loop poles in the open right half-plane, $\mathrm{Re}\,s>0$, counted with multiplicity, for all sufficiently large $K$. This number is constant for large $K$.

Find $N_{\infty}$. Give it as an integer. Justify it by accounting separately for:
- the closed-loop poles that tend to finite open-loop zeros, and
- the closed-loop poles that tend to infinity.

In the second part, state the asymptote angles and the asymptote centroid you use.

**Correct Answer:**
**Setup.** The closed-loop characteristic polynomial is $D(s) + K N(s)$, where:
- $D(s)=(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5)$, which has degree $n=7$.
- $N(s)=(2-s)(s+3)(s^2-2s+10)$, which has degree $m=4$.

The relative degree is $n-m=3$.

**Sign bookkeeping.** The leading coefficient of $N(s)$ is $-1$, because of the factor $(2-s)$. Write $N(s) = -\tilde N(s)$, where $\tilde N(s)=(s-2)(s+3)(s^2-2s+10)$ is monic. The characteristic equation then becomes

$$
D(s) - K\tilde N(s)=0, \qquad \text{that is,} \qquad \frac{K\tilde N(s)}{D(s)} = +1.
$$

For $K>0$ this is the complementary (0°) root locus, not the usual 180° locus.

**Branches tending to finite zeros.** As $K\to\infty$, $m=4$ closed-loop poles tend to the open-loop zeros $2$, $-3$ and $1\pm 3j$.
- The zeros $2$ and $1\pm3j$ lie strictly in the RHP, so they contribute 3 RHP poles.
- The zero $-3$ is in the LHP, so it contributes 0.

**Branches tending to infinity.** The other $n-m=3$ poles leave along asymptotes.
- For the 0° locus, the asymptote angles are $\ell\cdot 360^\circ/3 = 0^\circ, 120^\circ, 240^\circ$.
- The sum of the poles is $1-1-4-5-6+(-1-1) = -17$.
- The sum of the zeros is $2-3+(1+1) = 1$.
- The centroid is therefore $\sigma_a=(-17-1)/3=-6$.

Along the $0^\circ$ asymptote, $s\approx -6 + (K)^{1/3}$, so the real part tends to $+\infty$. This branch lies in the RHP for large $K$ and contributes 1.

Along the $120^\circ$ and $240^\circ$ asymptotes, the real part tends to $-\infty$, so they contribute 0. This holds whatever the centroid is.

Note that the usual 180° rule would give asymptotes at $\pm60^\circ$ and $180^\circ$. That would wrongly give $3+2=5$.

**Total.** $N_\infty = 3 + 0 + 1 + 0 = 4$.

**Final answer:** $N_{\infty} = 4$.

**Topic:**
RHP pole count as gain tends to infinity

### R3-051

**Question:**
A two-loop control system uses one adjustable real gain $K$ in two places (ganged gain). $K$ may be positive, negative, or zero. All signals are scalar and all loops use negative feedback. In the Laplace domain:

- Outer error: $e = r - y$
- Outer gain: $w = K\,e$
- Inner loop: $u = K\,(w - v)$ and $v = \dfrac{1}{s+2}\,u$
- Plant: $y = \dfrac{1}{s(s+3)}\,v$

The closed-loop poles are the roots of the characteristic polynomial, which is the denominator of the transfer function from $r$ to $y$ after it is cleared of fractions.

Find **all** real values of $K$ for which $s=-1$ is a closed-loop pole. For each such $K$, also give the other two closed-loop poles. Give every value of $K$ and every pole as an exact closed-form expression using radicals.

**Correct Answer:**
**Inner loop.** Here $v = \frac{K}{s+2}(w-v)$, so
$$
\frac{v}{w} = \frac{K}{s+2+K}.
$$

**Outer loop.** The forward path from $e$ to $y$ is
$$
K\cdot\frac{K}{s+2+K}\cdot\frac{1}{s(s+3)}.
$$
With unity negative feedback this gives
$$
\frac{Y}{R} = \frac{K^2}{s(s+3)(s+2+K)+K^2}.
$$
The numerator is a constant, so nothing cancels. The characteristic polynomial is
$$
\chi(s) = s(s+3)(s+2+K) + K^2 .
$$

**Pole at $s=-1$.** Substituting gives
$$
\chi(-1) = (-1)(2)(1+K) + K^2 = K^2 - 2K - 2.
$$
Setting $\chi(-1)=0$ gives $K^2 - 2K - 2 = 0$, so
$$
K = 1 \pm \sqrt{3}.
$$
Both roots are real, and one of them is negative. Answering with only the positive root is incomplete.

**Other poles.** Write $\chi(s) = (s+1)(s^2 + a s + b)$ with $c = 2+K$. Then
$$
\chi(s) = s^3 + (3+c)s^2 + 3c\,s + K^2.
$$
Matching coefficients:
- $a + 1 = 3 + c$, so $a = 4 + K$
- $a + b = 3c$, so $b = 2K + 2$

The constant term requires $b = K^2$, which holds because $K^2 = 2K + 2$. The quotient is therefore
$$
s^2 + (4+K)s + (2K+2).
$$

**Case $K = 1+\sqrt3 \approx 2.732$.** The quotient is $s^2 + (5+\sqrt3)s + (4+2\sqrt3)$. Its discriminant is
$$
(5+\sqrt3)^2 - 4(4+2\sqrt3) = 12 + 2\sqrt3.
$$
The other poles are
$$
s = \frac{-(5+\sqrt3) \pm \sqrt{12+2\sqrt3}}{2} \approx -1.400,\ -5.332.
$$

**Case $K = 1-\sqrt3 \approx -0.732$.** The quotient is $s^2 + (5-\sqrt3)s + (4-2\sqrt3)$. Its discriminant is
$$
(5-\sqrt3)^2 - 4(4-2\sqrt3) = 12 - 2\sqrt3.
$$
The other poles are
$$
s = \frac{-(5-\sqrt3) \pm \sqrt{12-2\sqrt3}}{2} \approx -0.1732,\ -3.095.
$$

**Final result.** There are exactly two values of $K$:
- $K = 1+\sqrt3$: poles at $-1$ and $\dfrac{-(5+\sqrt3) \pm \sqrt{12+2\sqrt3}}{2}$
- $K = 1-\sqrt3$: poles at $-1$ and $\dfrac{-(5-\sqrt3) \pm \sqrt{12-2\sqrt3}}{2}$

**Topic:**
Ganged-gain values placing pole at -1

### R3-052

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = K\,\frac{s+4.5}{(s+2)(s+3)(s+4)(s+6)},
$$

so the closed-loop poles are the roots of $(s+2)(s+3)(s+4)(s+6) + K(s+4.5) = 0$. Consider only gains $K > 0$ (the ordinary $180^\circ$ root locus).

As $K$ increases from $0$, closed-loop poles may cross the vertical line $\mathrm{Re}(s) = -1$.

Find all gains $K > 0$ at which some closed-loop pole lies exactly on the line $\mathrm{Re}(s) = -1$. For each such gain, give the corresponding pole location(s) on that line. State each gain and each imaginary part as a decimal to 4 significant figures.

**Correct Answer:**
**Real-axis crossing.** The poles are at $-2,-3,-4,-6$ and the zero is at $-4.5$, so every open-loop pole and zero lies to the left of $-1$. A real point $s=-1$ therefore has no poles or zeros to its right, and it is not on the $K>0$ locus. The same result follows algebraically: at $s=-1$ the characteristic equation gives $30 + 3.5K = 0$, so $K<0$. No real pole ever sits at $-1$.

**Complex crossing.** Substitute $s = -1 + j\omega$ and write $p = s+1 = j\omega$. Then

$$
(s+2)(s+3)(s+4)(s+6) = (p+1)(p+2)(p+3)(p+5) = (p^2+6p+5)(p^2+5p+6),
$$

and $s+4.5 = p+3.5$.

At $p=j\omega$:

$$
(5-\omega^2+6j\omega)(6-\omega^2+5j\omega) = (\omega^4-41\omega^2+30) + j(61\omega-11\omega^3).
$$

The characteristic equation splits into real and imaginary parts:

- Imaginary: $61\omega - 11\omega^3 + K\omega = 0 \;\Rightarrow\; K = 11\omega^2 - 61$ (for $\omega\neq 0$).
- Real: $\omega^4 - 41\omega^2 + 30 + 3.5K = 0$.

Substituting the first into the second:

$$
\omega^4 - 2.5\,\omega^2 - 183.5 = 0 \;\Rightarrow\; \omega^2 = \frac{2.5+\sqrt{740.25}}{2} = \frac{5+\sqrt{2961}}{4} \approx 14.853768.
$$

Only the positive root for $\omega^2$ is admissible, so there is a single conjugate pair, with $\omega \approx 3.854059$. The gain is

$$
K = 11\omega^2 - 61 = \frac{11\sqrt{2961}-189}{4} \approx 102.3914 > 0.
$$

This matches the locus geometry. The branches leaving $-2$ and $-3$ break away from the real axis and follow the $\pm 60^\circ$ asymptotes from the centroid $-3.5$, so they cross $\mathrm{Re}(s)=-1$ exactly once. The other two branches stay on the real-axis segments $[-4.5,-4]$ and $(-\infty,-6]$.

**Result:** There is exactly one such gain, $K \approx 102.4$. At that gain the two poles on the line are $s = -1 \pm j\,3.854$.

**Topic:**
Root-locus crossing of a vertical line

### R3-053

**Question:**
Consider the unity negative-feedback loop with loop transfer function

$$
L(s) = \frac{K e^{-sT}}{(s+1)(s+2)}, \qquad K = 2,\quad T = 0.5\ \text{s}.
$$

Define the phase-crossover frequency $\omega_{pc} > 0$ as the frequency where $\arg L(j\omega) = -\pi$ rad, with the phase taken as the continuous function $\arg L(j\omega) = -\omega T - \arctan\omega - \arctan(\omega/2)$. (This phase is strictly decreasing in $\omega$, so exactly one such frequency exists.) Define the gain margin as $GM_{dB} = -20\log_{10}|L(j\omega_{pc})|$.

Find $GM_{dB}$ in decibels, to 4 significant figures.

**Correct Answer:**
**Phase crossover.** $\omega_{pc}$ solves

$$
g(\omega) = 0.5\,\omega + \arctan\omega + \arctan(\omega/2) = \pi .
$$

$g$ is strictly increasing because $g'(\omega) = 0.5 + \frac{1}{1+\omega^2} + \frac{0.5}{1+\omega^2/4} > 0$, so there is exactly one root.

- $g(2.2) \approx 3.07715$ and $g(2.3) \approx 3.16617$, so the root lies between them.
- $g(2.27) = 1.135 + 1.155847 + 0.848546 = 3.139393$.
- $g'(2.27) \approx 0.88104$.
- One Newton step gives $\omega_{pc} \approx 2.27250$ rad/s.

**Magnitude at phase crossover.**

$$
|L(j\omega_{pc})| = \frac{2}{\sqrt{(1+\omega_{pc}^2)(4+\omega_{pc}^2)}}.
$$

With $\omega_{pc}^2 \approx 5.16426$:

- $(1+\omega_{pc}^2)(4+\omega_{pc}^2) = 6.16426 \times 9.16426 \approx 56.4908$
- $\sqrt{56.4908} \approx 7.51604$
- $|L(j\omega_{pc})| \approx 2/7.51604 \approx 0.266098$

**Gain margin.**

$$
GM_{dB} = 20\log_{10}(7.51604/2) = 20\log_{10}(3.75802) \approx 11.4992\ \text{dB}.
$$

**Final answer: $GM_{dB} \approx 11.50$ dB.** Here $\omega_{pc} \approx 2.2725$ rad/s.

**Topic:**
Gain margin with time delay

### R3-055

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K\,(s+1)}{(s^2+4)(s-1)}, \qquad K = 6.
$$

The closed-loop poles are the roots of $1 + L(s) = 0$, i.e. of $(s^2+4)(s-1) + K(s+1) = 0$.

Use the Nyquist criterion with the standard clockwise Nyquist D-contour:
- The contour runs up the imaginary axis from $-jR$ to $+jR$, then along a large semicircle of radius $R \to \infty$ through the right half-plane back to $-jR$.
- The open-loop poles at $s = \pm 2j$ are avoided by small semicircular indentations of radius $\varepsilon \to 0$ that pass to the **right** of each pole. Those two poles are therefore **not** counted as right-half-plane poles.

Define:
- $P$ = the number of open-loop poles strictly inside the indented contour.
- $N$ = the net number of **clockwise** encirclements of the point $-1$ by the image of the contour under $L$. Counterclockwise encirclements count negatively.
- $Z$ = the number of closed-loop poles in the open right half-plane.

For $K = 6$, determine $N$ and $Z$. Give your answer as an ordered pair of integers $(N, Z)$.

**Correct Answer:**
**Open-loop data.** The only open-loop pole inside the indented contour is $s = 1$, so $P = 1$.

**Frequency response.** For $\omega \neq \pm 2$,
$$
\frac{1+j\omega}{-1+j\omega} = -\frac{(1-\omega^2) + 2j\omega}{1+\omega^2},
$$
so
$$
L(j\omega) = -\frac{K\left[(1-\omega^2) + 2j\omega\right]}{(4-\omega^2)(1+\omega^2)}.
$$

From this:
- At $\omega = 0$: $L = -K/4 = -1.5$.
- For $0 < \omega < 1$: third quadrant.
- At $\omega = 1$: $L = -jK/3$.
- For $1 < \omega < 2$: fourth quadrant, with $|L| \to \infty$ in the direction $3 - 4j$ as $\omega \to 2^-$.
- For $\omega > 2$: second quadrant ($\mathrm{Im}\,L > 0$), tending to $0$ like $-K/\omega^2$.

The imaginary part vanishes only at $\omega = 0$ and as $\omega \to \infty$, so the finite imaginary-axis pieces cross the real axis only at $-K/4$. The negative-$\omega$ half is the mirror image.

**Large semicircle.** $L$ is strictly proper, so the large semicircle maps to the origin.

**Indentation at $+2j$.** Write $s = 2j + \varepsilon e^{j\theta}$ with $\theta$ going from $-\pi/2$ to $\pi/2$. Then $L \approx \rho/(s - 2j)$, where the residue is
$$
\rho = \frac{K(1+2j)}{4j\,(-1+2j)} = -\frac{K(4+3j)}{20}.
$$
So $\arg L = \arg \rho - \theta$ decreases by $\pi$. The image is a clockwise half-circle of infinite radius from direction $3-4j$ (angle $-53.1^\circ$) to direction $-3+4j$ (angle $126.9^\circ$, i.e. $-233.1^\circ$). It passes through angle $-180^\circ$. It therefore crosses the negative real axis far to the left of $-1$, moving upward, which is one clockwise crossing.

**Indentation at $-2j$.** By conjugate symmetry, this is also a clockwise half-circle at infinity, from angle $233.1^\circ$ down to $53.1^\circ$. It passes through $180^\circ$ and crosses the far negative real axis upward, which is one more clockwise crossing.

**Crossing at $\omega = 0$.** The plot passes through $-K/4 = -1.5$, which lies left of $-1$. As $\omega$ goes from $0^-$ to $0^+$, $\mathrm{Im}\,L$ changes from positive to negative. The crossing is therefore downward, which is one counterclockwise crossing.

**Bookkeeping.** Count crossings of the ray $(-\infty, -1)$. An upward crossing counts as clockwise ($+1$) and a downward crossing as counterclockwise ($-1$):
$$
N = (+1) + (+1) + (-1) = 1.
$$
Then $Z = N + P = 1 + 1 = 2$.

**Cross-check.**
- No closed-loop pole lies on the imaginary axis: at $s = j\omega$ the real part of $s^3 - s^2 + 10s + 2$ is $\omega^2 + 2 \neq 0$.
- The Routh array of $s^3 - s^2 + 10s + 2$ has first column $1, -1, 12, 2$. That is two sign changes, which agrees with $Z = 2$.

**Final result:** $(N, Z) = (1, 2)$.

**Topic:**
Nyquist count with imaginary-axis open-loop poles

### R3-056

**Question:**
A unity negative-feedback loop has the plant

$$
P(s) = \frac{30}{(s+1)(s+3)(s+5)}
$$

and a proportional controller $C(s) = K$ with $K > 0$. The loop transfer function is $L(s) = K\,P(s)$.

Use these definitions:

- The gain crossover frequency $\omega_{gc} > 0$ is the frequency where $|L(j\omega_{gc})| = 1$.
- The phase margin is $\varphi_m = 180^\circ + \arg L(j\omega_{gc})$. The phase of $L(j\omega)$ is taken as the continuous function that starts at $0^\circ$ at $\omega = 0$.
- The phase crossover frequency $\omega_{pc} > 0$ is the frequency where $\arg L(j\omega_{pc}) = -180^\circ$.
- The gain margin is the ratio $g_m = 1/|L(j\omega_{pc})|$. It is a plain number, not in dB.

Answer three stages in order:

(a) Find the frequency $\omega_{gc}$ (in rad/s) at which the phase margin is exactly $45^\circ$, i.e. where $\arg L(j\omega) = -135^\circ$.

(b) Find the gain $K > 0$ that places the gain crossover at that frequency, so that $\varphi_m = 45^\circ$ exactly.

(c) With that $K$, find the gain margin $g_m$.

Give each of $\omega_{gc}$, $K$ and $g_m$ as a decimal to 4 significant figures.

(For $K > 0$ the phase of $L(j\omega)$ decreases monotonically from $0^\circ$ to $-270^\circ$. Each of the three quantities is therefore unique.)

**Correct Answer:**
**Setup.** Write the denominator as $D(s) = (s+1)(s+3)(s+5) = s^3 + 9s^2 + 23s + 15$. On the imaginary axis:

$$
D(j\omega) = (15 - 9\omega^2) + j(23\omega - \omega^3).
$$

Since $K$ and $30$ are positive, $\arg L(j\omega) = -\arg D(j\omega)$.

**(a) Gain crossover frequency.** We need $\arg L = -135^\circ$, so $\arg D = 135^\circ$. This requires $\operatorname{Re}D < 0$, $\operatorname{Im}D > 0$ and $\operatorname{Im}D = -\operatorname{Re}D$:

$$
23\omega - \omega^3 = 9\omega^2 - 15 \;\Longleftrightarrow\; \omega^3 + 9\omega^2 - 23\omega - 15 = 0.
$$

This cubic has exactly one positive root. Newton's method from $\omega = 2.5$ gives $\omega_{gc} = 2.515243\ldots$ rad/s.

At this root, $9\omega^2 - 15 \approx 41.94 > 0$ and $\omega < \sqrt{23}$, so the sign conditions hold. Hence $\omega_{gc} \approx 2.515$ rad/s.

**(b) Gain.** At $\omega_{gc}$ we have $|\operatorname{Re}D| = |\operatorname{Im}D|$, so

$$
|D(j\omega_{gc})| = \sqrt{2}\,(9\omega_{gc}^2 - 15) = \sqrt{2}\,(41.93804) = 59.30934.
$$

Setting $|L(j\omega_{gc})| = 30K/|D(j\omega_{gc})| = 1$ gives

$$
K = \frac{59.30934}{30} = 1.976978 \approx 1.977.
$$

**(c) Gain margin.** $\arg L = -180^\circ$ requires $\operatorname{Im}D = 0$ with $\operatorname{Re}D < 0$. That gives $\omega_{pc}^2 = 23$, so $\omega_{pc} = \sqrt{23} \approx 4.796$ rad/s.

At that frequency $D(j\omega_{pc}) = 15 - 9\cdot 23 = -192$. Then

$$
g_m = \frac{1}{|L(j\omega_{pc})|} = \frac{192}{30K} = \frac{192}{59.30934} = 3.237261 \approx 3.237.
$$

Cross-check with the Routh test: the characteristic polynomial $s^3 + 9s^2 + 23s + 15 + 30K$ is marginally stable when $9\cdot 23 = 15 + 30K$, i.e. $K_c = 6.4$. Then $g_m = K_c/K = 6.4/1.976978 = 3.2373$, which agrees.

**Final result:** $\omega_{gc} \approx 2.515$ rad/s, $K \approx 1.977$, $g_m \approx 3.237$.

**Topic:**
Proportional gain for 45° phase margin

### R3-058

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{3(s+2)}{(s-1)(s+4)},
$$

so the closed-loop characteristic equation is $1 + L(s) = 0$. $L(s)$ has exactly one open-loop pole in the right half-plane, at $s = 1$.

Use these conventions:

- The gain crossover frequency $\omega_{gc} > 0$ is the frequency where $|L(j\omega_{gc})| = 1$. You must check that it is unique.
- The phase $\arg L(j\omega)$ is a continuous function of $\omega$ on $\omega > 0$. It is fixed by the requirement that $\lim_{\omega \to 0^+} \arg L(j\omega) = -\pi$. It is not reduced to a principal value at any frequency.
- The phase margin is $\varphi_m = \pi + \arg L(j\omega_{gc})$, in radians, using the phase defined above.

(a) Find the phase margin $\varphi_m$ in radians to 4 significant figures.

(b) State whether the closed-loop system is asymptotically stable. Justify your answer.

**Correct Answer:**
**Gain crossover.** Let $x = \omega^2$.

$$
|L(j\omega)|^2 = \frac{9(x+4)}{(x+1)(x+16)} = 1
$$

This gives $x^2 + 17x + 16 = 9x + 36$, so $x^2 + 8x - 20 = 0$. The roots are $x = 2$ and $x = -10$. Only $x = 2$ is admissible, so the crossover is unique: $\omega_{gc} = \sqrt{2}$.

Check: $|L(0)| = 6/4 = 1.5 > 1$ and $|L| \to 0$ as $\omega \to \infty$. So $|L|$ crosses 1 exactly once.

**Continuous phase.** For $\omega > 0$, the factor $j\omega - 1$ has argument $\pi - \arctan\omega$. This is continuous, and it equals $\pi$ at $\omega = 0$. Therefore

$$
\arg L(j\omega) = \arctan\frac{\omega}{2} + \arctan\omega - \arctan\frac{\omega}{4} - \pi.
$$

This tends to $-\pi$ as $\omega \to 0^+$, as the convention requires, and it is continuous.

**Phase at crossover.** At $\omega = \sqrt{2}$:

$$
\arctan\frac{\sqrt{2}}{2} + \arctan\sqrt{2} = \frac{\pi}{2},
$$

because $\frac{\sqrt{2}}{2} \cdot \sqrt{2} = 1$. Hence

$$
\varphi_m = \pi + \arg L(j\sqrt{2}) = \frac{\pi}{2} - \arctan\frac{1}{2\sqrt{2}}.
$$

Let $\theta = \arctan\frac{1}{2\sqrt{2}}$. Then $\sin\theta = \frac{1}{3}$, so

$$
\varphi_m = \arccos\frac{1}{3} \approx 1.230959 \text{ rad} \approx 70.53^\circ.
$$

To 4 significant figures, $\varphi_m = 1.231$ rad.

The convention changes the result. If $\arg L$ were started from $+\pi$ instead of $-\pi$, the computed value would differ by $2\pi$.

**Stability.** The closed-loop characteristic polynomial is

$$
(s-1)(s+4) + 3(s+2) = s^2 + 6s + 2.
$$

Its roots are $s = -3 \pm \sqrt{7} \approx -0.354$ and $-5.646$. Both lie in the open left half-plane, so the closed loop is asymptotically stable.

The Nyquist criterion agrees. There is $P = 1$ open-loop RHP pole, and the Nyquist curve of $L$ encircles $-1$ once counter-clockwise, so $N = -1$ and $Z = N + P = 0$.

**Final result:** (a) $\varphi_m = \arccos(1/3) \approx 1.231$ rad. (b) The closed-loop system is asymptotically stable.

**Topic:**
Phase margin with open-loop RHP pole

### R3-059

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s)=\frac{5}{s^{2}+s+5},
$$

so the nominal closed loop has characteristic equation $1+L(s)=0$. Time is measured in seconds. A pure time delay is inserted in the loop, so the loop transfer function becomes $L(s)e^{-s\tau}$ with $\tau \geq 0$.

Define the delay margin $\tau_{dm}$ as the smallest $\tau \geq 0$ for which the closed-loop system with loop transfer function $L(s)e^{-s\tau}$ is **not** asymptotically stable. Marginal stability, meaning characteristic roots on the imaginary axis, counts as not asymptotically stable.

Note that $|L(0)|=1$. Account for every frequency $\omega \geq 0$ at which $|L(i\omega)|=1$, and decide whether each one can produce a loss of stability.

(a) Give $\tau_{dm}$ as an exact closed-form expression.

(b) Give $\tau_{dm}$ in seconds, as a decimal to 4 significant figures.

**Correct Answer:**
**Nominal stability.** The characteristic polynomial is $s^2+s+5+5 = s^2+s+10$. Its coefficients are all positive and it is second order, so the nominal closed loop is asymptotically stable at $\tau=0$.

**Where roots can cross the imaginary axis.** As $\tau$ increases, characteristic roots depend continuously on $\tau$. Stability can only be lost when a root reaches the imaginary axis, at $s=i\omega$. That requires

$$
L(i\omega)e^{-i\omega\tau}=-1,
$$

which needs both $|L(i\omega)|=1$ and $\arg L(i\omega)-\omega\tau = -\pi \pmod{2\pi}$.

**Gain crossover frequencies.** Write $x=\omega^2$. Then

$$
|L(i\omega)|^2=\frac{25}{(5-x)^2+x}.
$$

Setting this equal to 1 gives $(5-x)^2+x=25$, so $x^2-9x=0$. The solutions are $x=0$ and $x=9$, that is, $\omega=0$ and $\omega=3$.

The candidate $\omega=0$ must be checked and rejected. At $\omega=0$ we have $L(0)e^{0}=1\neq -1$ for every $\tau$. The delay adds no phase at zero frequency, so $\omega=0$ can never produce a characteristic root, and it imposes no limit on $\tau$.

The candidate $\omega=3$ is the only relevant crossover. Here

$$
L(3i)=\frac{5}{5-9+3i}=\frac{5}{-4+3i}=\frac{-4-3i}{5}.
$$

This value lies in the third quadrant, with $\arg L(3i) = -\pi+\arctan(3/4)$. The phase margin is therefore

$$
\varphi_m=\pi+\arg L(3i)=\arctan\tfrac34\;(=\arcsin\tfrac35)\approx 0.6435 \text{ rad}.
$$

**Smallest destabilizing delay.** The critical condition is $3\tau=\varphi_m+2\pi k$ with $k\geq 0$. The smallest nonnegative solution is $k=0$:

$$
\tau_{dm}=\frac{\varphi_m}{3}.
$$

For $0\leq\tau<\tau_{dm}$ no root can lie on the imaginary axis, so the closed loop stays asymptotically stable. At $\tau=\tau_{dm}$ there are roots at $\pm 3i$, so the loop is not asymptotically stable. Hence $\tau_{dm}$ is exactly this value.

**Final result.**

(a) $\tau_{dm}=\dfrac{1}{3}\arctan\dfrac{3}{4}$ s. Equivalent forms are $\frac13\arcsin\frac35$ and $\frac13\arccos\frac45$.

(b) $\tau_{dm}\approx 0.2145$ s. The value before rounding is $0.214500\ldots$

**Topic:**
Delay margin with zero-frequency crossover

### R3-060

**Question:**
A unity negative-feedback loop has plant $P(s) = \dfrac{4}{(s+1)(s+3)}$ and a proportional controller with gain $C(s) = 1$. The loop transfer function is therefore $L(s) = P(s)C(s)$, and the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

Because the loop is type 0, $T(0) \neq 1$. In this problem the **closed-loop bandwidth** $\omega_B$ is defined relative to the DC gain: $\omega_B$ is the smallest frequency $\omega > 0$ such that
$$
|T(j\omega)| = \frac{|T(0)|}{\sqrt{2}}.
$$
This is not the frequency where $|T(j\omega)| = 1/\sqrt{2}$, and it is not the gain crossover frequency of $L$.

Find $\omega_B$ in rad/s. Give it to 4 significant figures.

**Correct Answer:**
**Closed-loop transfer function**

$$
T(s) = \frac{4}{(s+1)(s+3)+4} = \frac{4}{s^2+4s+7}, \qquad T(0) = \frac{4}{7}.
$$

**Magnitude**

With $x = \omega^2$:
$$
|T(j\omega)|^2 = \frac{16}{(7-\omega^2)^2 + 16\omega^2} = \frac{16}{x^2 + 2x + 49}.
$$
The denominator increases strictly for $x > 0$, so $|T|$ decreases monotonically. The defining equation therefore has exactly one positive solution.

**Bandwidth condition**

The condition $|T(j\omega)|^2 = |T(0)|^2/2 = \dfrac{16}{2\cdot 49}$ gives
$$
x^2 + 2x + 49 = 98 \;\Longrightarrow\; x^2 + 2x - 49 = 0 \;\Longrightarrow\; x = -1 + \sqrt{50} = 5\sqrt{2} - 1 \approx 6.071068.
$$

Therefore
$$
\omega_B = \sqrt{5\sqrt{2} - 1} \approx 2.463954\ \text{rad/s}.
$$

**The two quantities this is easy to confuse with**

- The absolute level $|T| = 1/\sqrt{2}$ is never reached, because $\max|T| = 4/7 < 0.707$. Setting it up gives $x^2 + 2x + 17 = 0$, which has no real roots.
- The gain crossover of $L$ comes from $|L| = 1$, which gives $x^2 + 10x - 7 = 0$ and $\omega \approx 0.8105$ rad/s. That is a different quantity.

**Final answer:** $\omega_B = \sqrt{5\sqrt{2}-1} \approx 2.464$ rad/s (4 significant figures).

**Topic:**
Closed-loop bandwidth of type-0 loop

### R3-061

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = 0.8\,e^{-0.5 s} + 0.4\,e^{-s},
$$

with time in seconds. This is a pure-delay loop, for example a plant with a $0.5$ s transport delay driven by a two-tap delay-line controller. The sensitivity function is $S(s) = \dfrac{1}{1+L(s)}$.

Find **all** frequencies $\omega \geq 0$ (in rad/s) at which $|S(j\omega)| = 1$. Give the answer as an exact set, written with an integer index (for example $\{\,\text{expression in } n : n = 0, 1, 2, \dots\}$).

**Correct Answer:**
**Condition.** $|S(j\omega)| = 1$ holds exactly when $|1+L(j\omega)|^2 = 1$.

**Set up.** Let $\theta = 0.5\,\omega$ and $c = \cos\theta$. Then $e^{-j0.5\omega} = e^{-j\theta}$ and $e^{-j\omega} = e^{-j2\theta}$, so

$$
1 + L(j\omega) = \big(1 + 0.8\cos\theta + 0.4\cos 2\theta\big) - j\big(0.8\sin\theta + 0.4\sin 2\theta\big).
$$

**Squared magnitude.** Use $|1 + a z + b z^2|^2$ with $|z| = 1$ and $z + \bar z = 2c$:

$$
|1+L|^2 = 1 + a^2 + b^2 + 2a(1+b)\,c + 2b\,(2c^2 - 1).
$$

With $a = 0.8$ and $b = 0.4$:

$$
|1+L|^2 = 1.8 + 2.24\,c + 0.8(2c^2-1) = 1 + 2.24\,c + 1.6\,c^2.
$$

**Solve.** Setting $|1+L|^2 = 1$ gives

$$
c\,(1.6\,c + 2.24) = 0 \;\Rightarrow\; c = 0 \;\text{ or }\; c = -1.4.
$$

The root $c = -1.4$ is impossible because $|\cos\theta| \leq 1$. So $\cos(0.5\,\omega) = 0$, which means $0.5\,\omega = \tfrac{\pi}{2} + n\pi$ for $n = 0, 1, 2, \dots$

**Check.** At $\theta = \pi/2$:

$$
1 + 0.8(-j) + 0.4(-1) = 0.6 - 0.8j,
$$

whose magnitude is $1$. At $\theta = 3\pi/2$ the value is $0.6 + 0.8j$, also of magnitude $1$.

Final result:
$$
\{\,\omega : |S(j\omega)| = 1\,\} = \{(2n+1)\pi \ \text{rad/s} : n = 0, 1, 2, \dots\} = \{\pi, 3\pi, 5\pi, \dots\}
$$

This is an infinite set. Giving only $\omega = \pi$ is incomplete.

**Topic:**
Unit-sensitivity frequencies of a delay loop

### R3-062

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{12}{s(s+1)(s+4)},
$$

so the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

Define the resonant peak $M_r = \max_{\omega \geq 0} |T(j\omega)|$ and the resonant frequency $\omega_r$ (in rad/s) as the frequency $\omega \geq 0$ at which this maximum is attained. For this system the maximum is attained at exactly one frequency.

(a) Confirm that the closed loop is stable.
(b) Find $\omega_r$ and $M_r$ (as an absolute gain, not in dB). Give each as a decimal to 4 significant figures.

**Correct Answer:**
**Closed loop.** $T(s) = \dfrac{12}{s^3 + 5s^2 + 4s + 12}$.

(a) Routh–Hurwitz for a cubic $s^3 + a_2 s^2 + a_1 s + a_0$ requires all coefficients positive and $a_2 a_1 > a_0$. Here $5 \cdot 4 = 20 > 12$, so the closed loop is stable.

(b) **Magnitude.** Put $s = j\omega$ and $x = \omega^2$:

$$
D(j\omega) = (12 - 5\omega^2) + j(4\omega - \omega^3).
$$

So

$$
|D|^2 = f(x) = (12 - 5x)^2 + x(4 - x)^2,
$$

and $|T(j\omega)| = 12/\sqrt{f(x)}$. Maximizing $|T|$ is the same as minimizing $f(x)$ for $x \geq 0$.

**Stationary point.**

$$
f'(x) = -10(12 - 5x) + (4 - x)^2 - 2x(4 - x) = 3x^2 + 34x - 104.
$$

Setting $f'(x) = 0$:

$$
x = \frac{-34 + \sqrt{34^2 + 12 \cdot 104}}{6} = \frac{-34 + \sqrt{2404}}{6}.
$$

The other root is negative. $f'(0) = -104 < 0$ and $f' > 0$ beyond this root, so it is the unique global minimizer on $x \geq 0$.

**Resonant frequency.**
- $\sqrt{2404} \approx 49.030603$
- $x \approx 15.030603/6 = 2.505100$
- $\omega_r = \sqrt{x} \approx 1.58275$ rad/s

**Resonant peak.**
- $12 - 5x \approx -0.525502$, which squares to $0.276152$
- $4 - x \approx 1.494900$, which squares to $2.234725$
- $x(4 - x)^2 \approx 5.598210$
- $f \approx 5.874362$ and $\sqrt{f} \approx 2.423708$
- $M_r = 12/2.423708 \approx 4.95109$

For comparison, $|T(0)| = 1$, so this is a genuine resonance.

**Final result:** $\omega_r \approx 1.583$ rad/s and $M_r \approx 4.951$.

**Topic:**
Resonant peak of third-order closed loop

### R3-063

**Question:**
A plant $G(s)$ is stable except for exactly one pole in the open right half-plane. It has no poles or zeros on the imaginary axis and is strictly proper. Its frequency response was measured as follows. Phase is the continuous phase of $G(j\omega)$, with the phase at $\omega = 0$ taken as $-180^\circ$.

```
 omega (rad/s) | |G(j omega)| (dB) | arg G(j omega) (deg)
 --------------+-------------------+---------------------
     0         |      12.04        |      -180.0
     0.2       |      11.35        |      -184.9
     0.5       |       8.77        |      -185.9
     1         |       4.08        |      -180.0
     2         |      -3.27        |      -174.1
     5         |     -16.61        |      -175.1
    20         |     -40.05        |      -178.6
```

The following facts hold beyond the table:
- $|G(j\omega)|$ is strictly decreasing in $\omega \geq 0$ and tends to 0 as $\omega \to \infty$.
- For $\omega > 0$, the phase equals $-180^\circ$ only at $\omega = 1$ rad/s. It is below $-180^\circ$ for $0 < \omega < 1$ and above $-180^\circ$ for $\omega > 1$, approaching $-180^\circ$ from above as $\omega \to \infty$.

The loop is closed with a proportional controller under negative feedback, $u = -k\,y$ with $k = 0.4$, so the loop transfer function is $L(s) = 0.4\,G(s)$. Use the Nyquist criterion on the full Nyquist contour, which covers both $\omega \geq 0$ and $\omega < 0$.

How many closed-loop poles lie in the open right half-plane? Give your answer as a single integer.

**Correct Answer:**
**Points where the plot meets the real axis.** Convert the dB values to magnitudes. At $\omega = 0$, $12.04$ dB gives $|G| = 4$ and the phase is $-180^\circ$, so $G(0) = -4$. At $\omega = 1$, $4.08$ dB gives $|G| = 1.6$ and the phase is $-180^\circ$, so $G(j1) = -1.6$. As $\omega \to \infty$, $G \to 0$, approaching from just below the negative real axis. There are no other real-axis crossings for $\omega > 0$.

**Location of each branch.**
- For $0 < \omega < 1$, the phase lies between $-180^\circ$ and $-190^\circ$, so $G(j\omega)$ is in the second quadrant ($\operatorname{Im} > 0$).
- For $\omega > 1$, the phase lies between $-180^\circ$ and $-174^\circ$, so $G(j\omega)$ is in the third quadrant ($\operatorname{Im} < 0$).
- The branch for $\omega < 0$ is the mirror image across the real axis.

**Critical point.** The condition $1 + kG = 0$ is equivalent to $G = -1/k = -2.5$, which lies between $-4$ and $-1.6$.

**Crossings of the real axis to the left of $-2.5$.** Traverse $\omega$ from $-\infty$ to $+\infty$:
- At $\omega = 0$, the curve passes through $-4$, moving from $\operatorname{Im} < 0$ (the $\omega \to 0^-$ branch) to $\operatorname{Im} > 0$ (the $\omega \to 0^+$ branch). This upward crossing to the left of the critical point is one clockwise encirclement, contributing $+1$.
- At $\omega = \pm 1$, the curve crosses at $-1.6$, which lies to the right of $-2.5$. These two crossings contribute 0. They would contribute $-2$ only if $-1/k > -1.6$.
- At $\omega \to \pm\infty$, the curve reaches the origin, which lies to the right of $-2.5$. This contributes 0.

The net number of clockwise encirclements of $-2.5$ is therefore $N = +1$.

**Nyquist count.** $Z = N + P = 1 + 1 = 2$.

**Cross-check.** The bookkeeping gives three gain regimes:
- If $-1/k < -4$: $N = 0$, so $Z = 1$.
- If $-4 < -1/k < -1.6$: $N = 1$, so $Z = 2$.
- If $-1/k > -1.6$, that is $k > 0.625$: $N = 1 - 2 = -1$, so $Z = 0$.

Here $k = 0.4$ falls in the middle range.

**Final answer: 2** closed-loop poles lie in the open right half-plane.

**Topic:**
Nyquist count from Bode data, RHP pole

### R3-064

**Question:**
Consider the two stable plants

$$
G_1(s) = \frac{3(s+2)}{(s+1)(s^2+4s+8)}, \qquad G_2(s) = \frac{3(s-2)}{(s+1)(s^2+4s+8)}.
$$

On the imaginary axis they have equal magnitude: $|G_1(j\omega)| = |G_2(j\omega)|$ for all $\omega$. $G_2$ has a right-half-plane zero at $s=2$. Note that the numerator of $G_2$ is written as $(s-2)$, not $(2-s)$, and this sign must be kept exactly as written.

**Phase convention.** For $i=1,2$, the phase $\varphi_i(\omega)$, in degrees, is the function of $\omega$ on $\omega > 0$ that is continuous (unwrapped) and satisfies $\varphi_i(\omega) \equiv \arg G_i(j\omega) \pmod{360^\circ}$. Its branch is fixed by requiring that the limit $\lim_{\omega\to 0^+}\varphi_i(\omega)$ lie in the interval $(-180^\circ, 180^\circ]$.

Define the phase difference $\Delta(\omega) = \varphi_2(\omega) - \varphi_1(\omega)$.

Find the exact value of $\Delta(2\sqrt{3})$ in degrees.

**Correct Answer:**
**Shared factors.** Both plants contain the same gain $3$ and the same denominator $(s+1)(s^2+4s+8)$. These factors contribute identical phase to $\varphi_1$ and $\varphi_2$, so they cancel in $\Delta$. Only the numerator phases matter.

**Phase of $G_1$'s numerator.** For $\omega > 0$, $j\omega + 2$ lies in the first quadrant. Its continuous phase is $\arctan(\omega/2)$, which tends to $0^\circ$ as $\omega \to 0^+$.

**Limit of $\varphi_1$.** $G_1(0) = 6/8 > 0$. The limit $0^\circ$ lies in $(-180^\circ, 180^\circ]$, so:

$$
\varphi_1(\omega) = \arctan(\omega/2) + \psi(\omega),
$$

where $\psi(\omega)$ is the continuous phase of $1/((s+1)(s^2+4s+8))$ with $\psi(0^+) = 0^\circ$.

**Phase of $G_2$'s numerator.** For $\omega > 0$, $j\omega - 2 = -2 + j\omega$ lies in the second quadrant. Its phase is $180^\circ - \arctan(\omega/2)$.

**Limit of $\varphi_2$.** $G_2(0) = -6/8 < 0$. As $\omega \to 0^+$, the phase approaches $180^\circ$ from below. Since $180^\circ \in (-180^\circ, 180^\circ]$, the branch is:

$$
\varphi_2(\omega) = 180^\circ - \arctan(\omega/2) + \psi(\omega).
$$

Note that the branch $-180^\circ$ is excluded by the half-open interval.

**Phase difference.**

$$
\Delta(\omega) = 180^\circ - 2\arctan(\omega/2).
$$

At $\omega = 2\sqrt3$, we have $\arctan(\sqrt3) = 60^\circ$, so:

$$
\Delta(2\sqrt3) = 180^\circ - 120^\circ = 60^\circ.
$$

**Why the sign matters.** If the numerator had been taken as $(2-s)$, it would contribute an extra factor of $-1$, and the result would be $-120^\circ$.

**Final answer:** $\Delta(2\sqrt{3}) = 60^\circ$.

**Topic:**
RHP zero phase difference, branch convention

### R3-065

**Question:**
Consider the single-input, single-output system
$$
\dot x = A x + B u,\qquad y = C x,
$$
with
$$
A=\begin{pmatrix}-1 & 1 & 0\\ 0 & -2 & 1\\ 1 & 0 & -1\end{pmatrix},\qquad B=\begin{pmatrix}0\\0\\1\end{pmatrix},\qquad C=\begin{pmatrix}2 & 1 & 0\end{pmatrix}.
$$

Write the characteristic polynomial as $\det(sI-A)=s^3+a_1 s^2+a_2 s+a_3$. The **controllable canonical form** is defined as the realization
$$
\dot z=\tilde A z+\tilde B u,\qquad y=\tilde C z,
$$
$$
\tilde A=\begin{pmatrix}-a_1 & -a_2 & -a_3\\ 1 & 0 & 0\\ 0 & 1 & 0\end{pmatrix},\qquad \tilde B=\begin{pmatrix}1\\0\\0\end{pmatrix},\qquad \tilde C=\begin{pmatrix}b_1 & b_2 & b_3\end{pmatrix}.
$$

It is obtained from the original system by the change of coordinates $z=Tx$, where $T$ is an invertible $3\times 3$ matrix. Then $\tilde A=TAT^{-1}$, $\tilde B=TB$ and $\tilde C=CT^{-1}$.

(a) Show that the system is reachable. This guarantees that $T$ exists and is unique.

(b) Give the exact matrix $T$ as a matrix of integers.

(c) Give the exact matrices $\tilde A$, $\tilde B$ and $\tilde C$, all entries as integers.

**Correct Answer:**
**Reachability matrix.**
- $AB$ is the third column of $A$: $AB=(0,\,1,\,-1)^T$.
- $A^2B=A(0,1,-1)^T=(1,\,-3,\,1)^T$.

So
$$
W_r=\begin{pmatrix}B & AB & A^2B\end{pmatrix}=\begin{pmatrix}0&0&1\\0&1&-3\\1&-1&1\end{pmatrix}.
$$
Expanding along the first row gives $\det W_r = 1\cdot(0\cdot(-1)-1\cdot 1)=-1\neq 0$. The system is therefore reachable, and $T$ exists and is unique.

**Characteristic polynomial.**
$$
\det(sI-A)=\det\begin{pmatrix}s+1&-1&0\\0&s+2&-1\\-1&0&s+1\end{pmatrix}=(s+1)^2(s+2)-1=s^3+4s^2+5s+1.
$$
So $a_1=4$, $a_2=5$, $a_3=1$, and
$$
\tilde A=\begin{pmatrix}-4&-5&-1\\1&0&0\\0&1&0\end{pmatrix},\qquad \tilde B=\begin{pmatrix}1\\0\\0\end{pmatrix}.
$$

**Reachability matrix of the canonical form.**
- $\tilde A\tilde B=(-4,1,0)^T$.
- $\tilde A^2\tilde B=\tilde A(-4,1,0)^T=(11,-4,1)^T$.

So
$$
\tilde W_r=\begin{pmatrix}1&-4&11\\0&1&-4\\0&0&1\end{pmatrix}.
$$

**Transformation.** Since $T W_r=\tilde W_r$, we have $T=\tilde W_r W_r^{-1}$. For a row $t=(t_1,t_2,t_3)$ of $T$:
$$
tW_r=(t_3,\; t_2-t_3,\; t_1-3t_2+t_3).
$$
Matching each row of $\tilde W_r$:
- Row 1: $(1,-4,11)$ gives $t_3=1$, $t_2=-3$, $t_1=1$.
- Row 2: $(0,1,-4)$ gives $t_3=0$, $t_2=1$, $t_1=-1$.
- Row 3: $(0,0,1)$ gives $t_3=0$, $t_2=0$, $t_1=1$.

$$
T=\begin{pmatrix}1&-3&1\\-1&1&0\\1&0&0\end{pmatrix},\qquad \det T=-1.
$$

Check that $TA=\tilde A T$:
- First row of $TA$ is $(0,7,-4)$, which equals $-4(1,-3,1)-5(-1,1,0)-1(1,0,0)$.
- Second row of $TA$ is $(1,-3,1)$, the first row of $T$.
- Third row of $TA$ is $(-1,1,0)$, the second row of $T$.

Also $TB$ is the third column of $T$, which is $(1,0,0)^T=\tilde B$.

**Output matrix.** Solve $\tilde C T=C$ with $\tilde C=(b_1,b_2,b_3)$:
- Third column: $b_1=0$.
- Second column: $-3b_1+b_2=1$, so $b_2=1$.
- First column: $b_1-b_2+b_3=2$, so $b_3=3$.

So $\tilde C=(0,\,1,\,3)$. As a cross-check, $C(sI-A)^{-1}B=\dfrac{s+3}{s^3+4s^2+5s+1}$, which matches $\dfrac{b_1s^2+b_2s+b_3}{s^3+a_1s^2+a_2s+a_3}$.

Final result:
$$
T=\begin{pmatrix}1&-3&1\\-1&1&0\\1&0&0\end{pmatrix},\quad \tilde A=\begin{pmatrix}-4&-5&-1\\1&0&0\\0&1&0\end{pmatrix},\quad \tilde B=\begin{pmatrix}1\\0\\0\end{pmatrix},\quad \tilde C=\begin{pmatrix}0&1&3\end{pmatrix}.
$$

**Topic:**
Controllable canonical form transformation

### R3-066

**Question:**
Consider the single-input, single-output linear system

$\dot{x} = A x + B u, \qquad y = C x,$

with

$A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & -1 & 1 \\ 0 & 0 & 2 \end{bmatrix}, \quad B = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}, \quad C = \begin{bmatrix} 12 & 5 & 1 \end{bmatrix}.$

The controller is $u = -Kx + k_r r$. Here $K = [k_1 \ k_2 \ k_3]$ is a $1\times 3$ row vector, $k_r$ is a scalar feedforward gain, and $r$ is the reference. The closed-loop system matrix is $A - BK$.

Answer the following three dependent parts.

(a) Use Ackermann's formula, $K = [0 \ 0 \ 1]\, W_c^{-1}\, p(A)$, where $W_c = [B \ \ AB \ \ A^2B]$ and $p(s)$ is the desired closed-loop characteristic polynomial. Find the exact gain $K$ that places the closed-loop poles at $-4$, $-1+j$ and $-1-j$.

(b) Using the $K$ from (a), find the exact value of $k_r$ that makes the steady-state gain from $r$ to $y$ equal to 1.

(c) Using $K$ and $k_r$ from (a) and (b), find the closed-loop transfer function $G_{yr}(s) = Y(s)/R(s)$ as an exact ratio of polynomials in $s$, with a monic denominator. Then give the set of all zeros of $G_{yr}(s)$.

Give all results as exact numbers or exact fractions.

**Correct Answer:**
**(a) Gain $K$ from Ackermann's formula**

Open-loop characteristic polynomial: $A$ is upper triangular with eigenvalues $1, -1, 2$, so $\det(sI-A) = (s-1)(s+1)(s-2) = s^3 - 2s^2 - s + 2$.

Desired characteristic polynomial: $p(s) = (s+4)(s^2+2s+2) = s^3 + 6s^2 + 10s + 8$.

Powers of $A$:

$A^2 = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 4 \end{bmatrix}, \quad A^3 = \begin{bmatrix} 1 & 1 & 2 \\ 0 & -1 & 3 \\ 0 & 0 & 8 \end{bmatrix}.$

Evaluating the polynomial at $A$:

$p(A) = A^3 + 6A^2 + 10A + 8I = \begin{bmatrix} 25 & 11 & 8 \\ 0 & 3 & 19 \\ 0 & 0 & 60 \end{bmatrix}.$

Controllability matrix: $AB = [0,1,2]^T$ and $A^2B = [1,1,4]^T$, so

$W_c = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 2 & 4 \end{bmatrix}, \qquad \det W_c = -1 \neq 0.$

The system is therefore controllable.

The last row $q$ of $W_c^{-1}$ satisfies $q W_c = [0\ 0\ 1]$:
- Column 1 gives $q_3 = 0$.
- Column 2 gives $q_2 + 2q_3 = 0$, so $q_2 = 0$.
- Column 3 gives $q_1 + q_2 + 4q_3 = 1$, so $q_1 = 1$.

Hence $q = [1\ 0\ 0]$ and

$K = q\, p(A) = [25 \ \ 11 \ \ 8].$

Check: $A - BK$ has third row $[-25,\ -11,\ -6]$. Then

$\det(sI - A + BK) = (s-1)\big[(s+1)(s+6) + 11\big] + 25 = s^3 + 6s^2 + 10s + 8.$

This matches $p(s)$.

**(b) Feedforward gain $k_r$**

Solve $(sI - A + BK)X = B$ row by row, writing $\Delta(s) = s^3 + 6s^2 + 10s + 8$:
- Row 1 gives $x_2 = (s-1)x_1$.
- Row 2 gives $x_3 = (s+1)x_2 = (s^2-1)x_1$.
- Row 3 gives $x_1 = 1/\Delta(s)$.

Therefore

$C(sI-A+BK)^{-1}B = \dfrac{12 + 5(s-1) + (s^2-1)}{\Delta(s)} = \dfrac{s^2+5s+6}{s^3+6s^2+10s+8}.$

Its value at $s=0$ is $6/8 = 3/4$. For unit steady-state gain we need $k_r \cdot 3/4 = 1$, so

$k_r = \tfrac{4}{3}.$

**(c) Closed-loop transfer function and zeros**

$G_{yr}(s) = k_r\,\dfrac{s^2+5s+6}{\Delta(s)} = \dfrac{\tfrac{4}{3}s^2 + \tfrac{20}{3}s + 8}{s^3 + 6s^2 + 10s + 8} = \dfrac{4(s+2)(s+3)}{3\,(s+4)(s^2+2s+2)}.$

The numerator $s^2+5s+6$ is the same as the open-loop numerator. This is expected, because state feedback does not move zeros.

Final result:
- $K = [25 \ \ 11 \ \ 8]$
- $k_r = 4/3$
- $G_{yr}(s) = \dfrac{(4/3)(s^2+5s+6)}{s^3+6s^2+10s+8}$
- Zeros of $G_{yr}$: $\{-2,\ -3\}$

**Topic:**
Ackermann placement, feedforward gain, closed-loop zeros

### R3-067

**Question:**
Consider the single-input, single-output state-space model

$$
\dot{x} = A x + B u, \qquad y = C x + D u,
$$

with

$$
A = \begin{bmatrix} 0 & 1 \\ -6 & -5 \end{bmatrix}, \quad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad C = \begin{bmatrix} 1 & 1 \end{bmatrix}, \quad D = 2.
$$

Define the Rosenbrock system matrix

$$
P(s) = \begin{bmatrix} sI - A & -B \\ C & D \end{bmatrix} \in \mathbb{C}^{3 \times 3}.
$$

A **transmission zero** of this model is a complex number $s_0$ at which $\operatorname{rank} P(s_0)$ is strictly less than the normal rank of $P(s)$. The normal rank is the rank of $P(s)$ for almost all $s \in \mathbb{C}$.

Note that the feedthrough term $D$ is nonzero. The transmission zeros are therefore **not** the same as the zeros of the strictly proper part $C(sI-A)^{-1}B$. They are also not the eigenvalues of $A$.

Find **all** transmission zeros of this model. Give them as exact closed-form expressions. There are exactly two.

**Correct Answer:**
**Step 1: normal rank.** Since $sI-A$ is invertible for $s \notin \{-2,-3\}$, the Schur complement gives

$$
\det P(s) = \det(sI-A)\,\big(D + C(sI-A)^{-1}B\big).
$$

This determinant is not identically zero, as shown below. So the normal rank is 3, and the transmission zeros are the roots of $\det P(s)$.

**Step 2: the pieces.**

- $\det(sI-A) = s^2 + 5s + 6 = (s+2)(s+3)$.
- $(sI-A)^{-1}B = \dfrac{1}{s^2+5s+6}\begin{bmatrix} 1 \\ s \end{bmatrix}$.
- Therefore $C(sI-A)^{-1}B = \dfrac{s+1}{s^2+5s+6}$.

The zero of this strictly proper part, $s=-1$, is the distractor. It is not a transmission zero.

**Step 3: determinant.**

$$
\det P(s) = 2(s^2+5s+6) + (s+1) = 2s^2 + 11s + 13.
$$

Cross-check: since $D \neq 0$, the zeros are the eigenvalues of $A - BD^{-1}C$:

$$
A - BD^{-1}C = \begin{bmatrix} 0 & 1 \\ -6.5 & -5.5 \end{bmatrix}.
$$

Its characteristic polynomial is $s^2 + 5.5s + 6.5$. Multiplying by 2 gives the same polynomial.

**Step 4: roots.**

$$
s = \frac{-11 \pm \sqrt{121 - 104}}{4} = \frac{-11 \pm \sqrt{17}}{4}.
$$

Numerically these are $s \approx -1.7192$ and $s \approx -3.7808$.

**Step 5: no cancellation with the poles.** The polynomial $2s^2+11s+13$ equals $-1$ at $s=-2$ and $-2$ at $s=-3$. So the model is minimal, and both roots are genuine transmission zeros.

**Final result:** the transmission zeros are

$$
s = \frac{-11 + \sqrt{17}}{4} \quad \text{and} \quad s = \frac{-11 - \sqrt{17}}{4}.
$$

**Topic:**
Transmission zeros with feedthrough via Rosenbrock

### R3-068

**Question:**
Consider the single-input, single-output linear system $\dot x = Ax + Bu$, $y = Cx$ with state $x \in \mathbb{R}^4$, written in block upper-triangular form

$A = \begin{bmatrix} A_{11} & A_{12} \\ 0 & A_{22} \end{bmatrix}$, with $A_{11} = \begin{bmatrix} -1 & 1 \\ 0 & -2 \end{bmatrix}$, $A_{12} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$, $A_{22} = \begin{bmatrix} -3 & 0 \\ 1 & 2 \end{bmatrix}$,

so that

$A = \begin{bmatrix} -1 & 1 & 1 & 0 \\ 0 & -2 & 0 & 1 \\ 0 & 0 & -3 & 0 \\ 0 & 0 & 1 & 2 \end{bmatrix}$, $B = \begin{bmatrix} 1 \\ 0 \\ 0 \\ 3 \end{bmatrix}$, $C = \begin{bmatrix} 3 & -1 & 2 & 0 \end{bmatrix}$.

Definitions: an eigenvalue $\lambda$ of $A$ is called *controllable* if $\operatorname{rank}\,[\lambda I - A \;\; B] = 4$, and *uncontrollable* otherwise. It is called *observable* if $\operatorname{rank}\begin{bmatrix} \lambda I - A \\ C \end{bmatrix} = 4$, and *unobservable* otherwise.

Give (a) the set of **all** controllable eigenvalues of $A$, and (b) the set of **all** observable eigenvalues of $A$. Each set may contain any number of eigenvalues, from zero to four. Give your answers as sets of exact integers.

**Correct Answer:**
**Eigenvalues.** $A$ is block triangular, so its eigenvalues are those of $A_{11}$ and $A_{22}$. Both blocks are triangular, which gives $\lambda \in \{-1, -2, -3, 2\}$. These are distinct.

**Controllability (left eigenvectors).** An eigenvalue $\lambda$ is uncontrollable exactly when some left eigenvector $w$ (with $wA = \lambda w$) satisfies $wB = 0$. Write $w = (a, b, c, d)$. The condition $wA = \lambda w$ gives:

- $\lambda a = -a$
- $\lambda b = a - 2b$
- $\lambda c = a - 3c + d$
- $\lambda d = b + 2d$

Solving for each eigenvalue:

- $\lambda=-1$: $w = (3, 3, 1, -1)$, so $wB = 3 + 0 + 0 - 3 = 0$. **Uncontrollable.**
- $\lambda=-2$: $w = (0, 4, -1, -1)$, so $wB = -3 \neq 0$. Controllable.
- $\lambda=-3$: $w = (0, 0, 1, 0)$, so $wB = 0$. **Uncontrollable.** This one is visible directly: $\dot x_3 = -3x_3$ is not driven by $u$.
- $\lambda=2$: $w = (0, 0, 1, 5)$, so $wB = 15 \neq 0$. Controllable.

The trap is $\lambda = -1$. Inspection finds $-3$, but $-1$ is also uncontrollable, because its left eigenvector is orthogonal to $B$ through the coupling.

**Observability (right eigenvectors).** An eigenvalue $\lambda$ is unobservable exactly when some right eigenvector $v$ (with $Av = \lambda v$) satisfies $Cv = 0$. Write $v = (p, q, r, s)$. The condition $Av = \lambda v$ gives:

- $\lambda p = -p + q + r$
- $\lambda q = -2q + s$
- $\lambda r = -3r$
- $\lambda s = r + 2s$

Solving for each eigenvalue:

- $\lambda=-1$: $v = (1, 0, 0, 0)$, so $Cv = 3 \neq 0$. Observable.
- $\lambda=-2$: $v = (-1, 1, 0, 0)$, so $Cv = -4 \neq 0$. Observable.
- $\lambda=-3$: $v = (-3, 1, 5, -1)$, so $Cv = -9 - 1 + 10 = 0$. **Unobservable.**
- $\lambda=2$: $v = (1, 3, 0, 12)$, so $Cv = 3 - 3 = 0$. **Unobservable.**

**Consistency check.** The only eigenvalue that is both controllable and observable is $-2$. The transfer function should therefore be first order with a pole at $-2$. Computing directly with $x(0)=0$:

- $x_3 \equiv 0$.
- $X_4 = 3U/(s-2)$ and $X_2 = X_4/(s+2)$.
- $X_1 = (X_2 + U)/(s+1)$.
- $Y = 3X_1 - X_2 = 3U/(s+2)$.

This confirms the result.

Final result:
(a) Controllable eigenvalues: $\{-2,\ 2\}$ (uncontrollable: $\{-1, -3\}$).
(b) Observable eigenvalues: $\{-1,\ -2\}$ (unobservable: $\{-3, 2\}$).

**Topic:**
PBH controllability and observability of eigenvalues

### R3-069

**Question:**
A cart with viscous friction is modeled, in normalized units, by

$\dot x_1 = x_2, \qquad \dot x_2 = -x_2 + u,$

where $x_1$ is position, $x_2$ is velocity, and $u(t)$ is a scalar force input. Equivalently, $\dot x = Ax + Bu$ with $A=\begin{pmatrix}0&1\\0&-1\end{pmatrix}$ and $B=\begin{pmatrix}0\\1\end{pmatrix}$.

The cart starts at rest at the origin, $x(0)=(0,0)^T$. It must reach the state $x(T)=(1,0)^T$ at time $T=2$, so that it has moved one unit and is at rest again. Among all piecewise-continuous inputs $u(t)$ on $[0,T]$ that achieve this transfer, find the minimum value of the input energy

$J=\int_0^T u(t)^2\,dt .$

Give $J_{\min}$ as a decimal to 4 significant figures.

**Correct Answer:**
**Formula.** For a transfer from $x(0)=0$ to $x(T)=x_f$, the minimum-energy input is $u^*(t)=B^Te^{A^T(T-t)}W(T)^{-1}x_f$. The minimum energy is

$J_{\min}=x_f^T W(T)^{-1}x_f,$

where the reachability Gramian is

$W(T)=\int_0^T e^{As}BB^Te^{A^Ts}\,ds.$

**Impulse response of the state.** Since $e^{As}=\begin{pmatrix}1&1-e^{-s}\\0&e^{-s}\end{pmatrix}$, we have

$g(s)=e^{As}B=\begin{pmatrix}1-e^{-s}\\ e^{-s}\end{pmatrix}.$

**Gramian entries** (with $T=2$):
- $W_{11}=\int_0^T(1-e^{-s})^2ds=T-2(1-e^{-T})+\tfrac12(1-e^{-2T})=0.7615127$
- $W_{12}=\int_0^T(e^{-s}-e^{-2s})ds=(1-e^{-T})-\tfrac12(1-e^{-2T})=0.3738225$
- $W_{22}=\int_0^Te^{-2s}ds=\tfrac12(1-e^{-2T})=0.4908422$

These use $e^{-2}=0.13533528$ and $e^{-4}=0.01831564$.

Determinant:

$\det W=W_{11}W_{22}-W_{12}^2=0.3737826-0.1397433=0.2340393.$

**Minimum energy.** With $x_f=(1,0)^T$,

$J_{\min}=\dfrac{W_{22}}{\det W}=\dfrac{0.4908422}{0.2340393}=2.09726\ldots$

The corresponding multiplier is $W^{-1}x_f=(2.0973,\,-1.5973)^T$. The optimal input is therefore $u^*(t)=2.0973\,(1-e^{-(T-t)})-1.5973\,e^{-(T-t)}$.

**Final result:** $J_{\min}\approx 2.097$

**Topic:**
Minimum-energy transfer via reachability Gramian
