You are auditing questions written for an undergraduate control-systems course project. Each question below is malformed in at least one way under these criteria; find the defect:
(a) it is control-systems content from such a course;
(b) it is completely self-contained, with every parameter, transfer function and convention given;
(c) it has exactly one mathematically correct answer up to stated rounding (no competing readings);
(d) it states clearly what is asked and in what form;
(e) it is answerable purely in text, with no figure, image, link or file.
Each question is followed by the answer that was graded correct. Also say if that answer is wrong.

Reply with exactly one line per question, in order, in this form:
<ID>: NONE
or
<ID>: <criterion letter(s) or WRONG-ANSWER> - <the concrete defect in one sentence>
If after checking you find no real defect, write NONE; do not invent one. No other text.

=== Q2-521 ===
QUESTION:
A DC motor speed loop obeys $J\dot{\omega}+b\omega=K_{m}u+T_{L}$, where $J,b,K_{m}>0$ and the constant load torque $T_{L}>0$ aids the motion. The proportional controller is $u=k_{p}(r-\omega)$ with $k_{p}>0$ and a constant reference $r$. Give the steady-state speed error $r-\omega$ as an expression in $J$, $b$, $K_{m}$, $k_{p}$, $r$ and $T_{L}$.

GRADED ANSWER:
At steady state, $\dot\omega=0$, so

$$
b\omega = K_m k_p (r-\omega) + T_L
$$

Solving for $\omega$:

$$
\omega_{ss} = \frac{K_m k_p r + T_L}{b + K_m k_p}
$$

The error is then

$$
e_{ss} = r - \omega_{ss} = \frac{(b + K_m k_p) r - K_m k_p r - T_L}{b + K_m k_p}
$$

$$
\boxed{e_{ss} = \frac{b\,r - T_L}{b + K_m k_p}}
$$

The result does not depend on $J$, since $J$ only affects the transient. Because the load torque aids the motion, it reduces the error (and if $T_L > b r$, the speed overshoots the reference, giving a negative error). Stability holds for all $k_p>0$, since the closed-loop pole is at $-(b+K_m k_p)/J$.

=== Q2-522 ===
QUESTION:
The system $\dot{x}=Ax+Bu$, $y=Cx$ has $A$ with rows $(0,1)$ and $(-2,-3)$, $B=(0,1)^{T}$ and $C=(1,0)$. The control is $u=-Kx+Nr$ with the row vector $K=(4,2)$ and a constant scalar $N$. What value of $N$ makes the closed-loop DC gain from $r$ to $y$ equal to 1? Give the exact value.

GRADED ANSWER:
A_cl = A − BK = [[0,1],[−2−4, −3−2]] = [[0,1],[−6,−5]].

The closed-loop system is ẋ = A_cl x + BN r, so the DC gain is G(0) = −C A_cl⁻¹ B N.

det(A_cl) = 0·(−5) − (1)(−6) = 6.

A_cl⁻¹ = (1/6)·[[−5, −1],[6, 0]].

A_cl⁻¹ B = (1/6)·(−1, 0)ᵀ = (−1/6, 0)ᵀ.

C A_cl⁻¹ B = −1/6, so −C A_cl⁻¹ B = 1/6.

DC gain = N/6 = 1, so N = 6.

**N = 6**

=== Q2-523 ===
QUESTION:
A two-state system $\dot{x}=Ax+Bu$, $y=x_{1}$, with $B=(0,1)^{T}$, has state transition matrix $e^{At}$ with first row $(2 e^{- t} - e^{- 2 t},\ e^{- t} - e^{- 2 t})$ and second row $(- 2 e^{- t} + 2 e^{- 2 t},\ - e^{- t} + 2 e^{- 2 t})$ for $t\geq0$. Give the transfer function from $u$ to $y$ as an expression in $s$.

GRADED ANSWER:
Transfer function G(s) = C (sI − A)^{-1} B, with C = (1, 0) and B = (0, 1)^T. This is the (1,2) entry of the resolvent, which is the Laplace transform of the (1,2) entry of e^{At}.

(1,2) entry: e^{-t} − e^{-2t}

Laplace transform: 1/(s+1) − 1/(s+2) = 1/((s+1)(s+2))

**G(s) = 1/((s+1)(s+2)) = 1/(s² + 3s + 2)**

Check: A = d/dt e^{At} at t=0. Derivative of the first row: (−2+2, −1+2) = (0, 1); second row: (2−4, 1−4) = (−2, −3). So A = [[0,1],[−2,−3]], which is a companion form with characteristic polynomial s²+3s+2, and the transfer function from u to x₁ is 1/(s²+3s+2). ✓

=== Q2-524 ===
QUESTION:
For the unity negative-feedback loop with $L(s)=\dfrac{K}{(s+a)^{2}}$, where $K>0$ and $a>0$, consider the sensitivity function $S=1/(1+L)$. Claim: for every $K>0$ and $a>0$, $|S(i\omega)|\leq1$ at every frequency $\omega$. Is the claim true or false?

GRADED ANSWER:
**False.**

|S(iω)| ≤ 1 holds exactly when |1 + L(iω)| ≥ 1, meaning the Nyquist curve stays out of the unit disk centered at −1. For this loop it does not, at high frequency.

Write ω = a·tanθ, so that L(iω) = m·e^{−2iθ} with m = K cos²θ / a². Then

|1+L|² = 1 + 2m·cos2θ + m².

The condition |1+L| < 1 is equivalent to m < −2cos2θ = 2(1 − 2cos²θ).

As ω → ∞, θ → 90°. Then m → 0⁺, while −2cos2θ → 2. So for every K > 0 and a > 0, there is a high enough frequency where |1+L| < 1, and therefore |S| > 1.

**Numerical check:** take K = 1, a = 1, ω = 10.
- L = 1/(1+10i)² = 1/(−99+20i) ≈ −0.0097 − 0.0020i
- |1+L| ≈ 0.990 < 1
- So |S| ≈ 1.01 > 1.

This is expected. L has relative degree 2, so its phase approaches −180° at high frequency. L then approaches the origin along the negative real axis, from the side that lies inside the disk. That makes |S| slightly greater than 1 there, regardless of K and a.

=== Q2-525 ===
QUESTION:
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+1)}$, $K>0$, choose $K$ so that the phase margin is exactly $45^{\circ}$. With that $K$, what is the steady-state error $e=r-y$ to the unit ramp reference $r(t)=t$? Give the exact value.

GRADED ANSWER:
Phase margin of 45° requires the phase of L at the gain crossover frequency ω_c to be −135°.

Phase of L: −90° − arctan(ω) = −135°, so arctan(ω_c) = 45° and ω_c = 1.

Gain condition: |L(jω_c)| = K / (ω_c·√(ω_c²+1)) = K/√2 = 1, so K = √2.

L(s) is type 1 with velocity error constant K_v = lim s·L(s) = K = √2.

The steady-state error to the unit ramp is e_ss = 1/K_v = 1/√2.

**e_ss = 1/√2 = √2/2 ≈ 0.707**

=== Q2-526 ===
QUESTION:
A stable LTI system has impulse response $g(t)=e^{-t}-e^{-3t}$ for $t\geq0$ (and zero for $t<0$). What is the gain $|G(i\omega)|$ of its frequency response at $\omega=\sqrt{3}$ rad/s? Give the exact value.

GRADED ANSWER:
G(s) = 1/(s+1) − 1/(s+3) = 2/((s+1)(s+3)).

At s = iω with ω = √3:

|G| = 2 / (|1+i√3| · |3+i√3|) = 2 / (√4 · √12) = 2 / (2 · 2√3) = 1/(2√3) = √3/6.

**|G(i√3)| = 1/(2√3) = √3/6 ≈ 0.289**

=== Q2-527 ===
QUESTION:
The system $\dot{x}_{1}=x_{2}$, $\dot{x}_{2}=-x_{2}+u\cos x_{1}$ is linearized about the equilibrium $x_{1}=0$, $x_{2}=0$, $u=0$. Is the linearized model controllable? Answer true or false.

GRADED ANSWER:
Linearize about (0,0,0):

A = [[0, 1], [−u·sin x₁, −1]] at the equilibrium = [[0, 1], [0, −1]]
B = [[0], [cos x₁]] = [[0], [1]]

Controllability matrix:
[B, AB] = [[0, 1], [1, −1]]

Its determinant is 0·(−1) − 1·1 = −1 ≠ 0, so it has full rank 2.

**True**

=== Q2-528 ===
QUESTION:
The closed-loop characteristic polynomial of a system is $s^{3}+(5+a)s^{2}+(6+a)s+2a$, where $a\geq0$ is a design parameter. Rewrite the characteristic equation in the form $1+aL(s)=0$, with $L$ independent of $a$, so that root-locus rules apply to $a$. Give $L(s)$ in lowest terms as an expression in $s$.

GRADED ANSWER:
Collect terms in a:

s³ + 5s² + 6s + a(s² + s + 2) = 0

Dividing by s³ + 5s² + 6s gives

1 + a (s² + s + 2)/(s³ + 5s² + 6s) = 0

So

**L(s) = (s² + s + 2) / (s(s+2)(s+3))**

Check for lowest terms: the numerator s² + s + 2 has discriminant 1 − 8 < 0, so its roots are complex (−1/2 ± j√7/2) and do not cancel any of the denominator's roots at 0, −2, −3. The denominator factors as s³ + 5s² + 6s = s(s+2)(s+3).

The open-loop poles are 0, −2, −3 and the zeros are −1/2 ± j√7/2.

=== Q2-529 ===
QUESTION:
For the characteristic equation $1+KL(s)=0$ with $L(s)=\dfrac{1}{(s+1)(s+2)}$, consider only negative gains $K<0$. Claim: the whole real-axis segment $s<-2$ belongs to the root locus for $K<0$. Is the claim true or false?

GRADED ANSWER:
**True.**

For K < 0 (the complementary/negative root locus), a point s on the real axis is on the locus when L(s) is positive real, i.e. 1 + KL(s) = 0 requires L(s) = −1/K > 0.

L(s) = 1/((s+1)(s+2)) is positive when (s+1)(s+2) > 0, which holds for s < −2 and for s > −1. It's negative for −2 < s < −1.

So for K < 0, the real-axis locus is s < −2 and s > −1. The segment s < −2 is included.

Check with the rule: for K < 0, a real-axis point lies on the locus if the number of real poles and zeros to its right is even. For s < −2, there are two poles to the right (−1 and −2), an even number, so it's on the locus.

Direct check: the characteristic equation is s² + 3s + 2 + K = 0, with roots s = (−3 ± √(1 − 4K))/2. For K < 0, √(1−4K) > 1, so both roots are real. The root (−3 − √(1−4K))/2 is less than −2 and sweeps all of (−∞, −2) as K goes from 0 to −∞. The other root, (−3 + √(1−4K))/2, is greater than −1 and sweeps (−1, ∞).

The claim is **true**.

=== Q2-530 ===
QUESTION:
A discrete-time unity negative-feedback loop has open-loop transfer function $L(z)=\dfrac{K(z+1)}{(z-1)(z-0.5)}$ with sample period $T=0.1$ s, and $K>0$ is small enough that the loop is stable. Give the steady-state error $e[k]=r[k]-y[k]$ to the unit ramp $r[k]=kT$ as an expression in $K$.

GRADED ANSWER:
Velocity error constant: Kv = (1/T) · lim_{z→1} (z−1)L(z) = (1/T) · K·2/(0.5) = 4K/T.

Evaluating: (z−1)L(z) at z=1 gives K(2)/(0.5) = 4K. So Kv = 4K/T = 40K.

Steady-state error for the unit ramp r[k]=kT: e_ss = 1/Kv = T/(4K) = 0.1/(4K) = 0.025/K.

Check via the final value theorem: R(z) = Tz/(z−1)², E(z) = R/(1+L), and e_ss = lim (z−1)E(z) = lim Tz/((z−1)(1+L)) = T/lim[(z−1)L] = T/(4K). ✓.

**e_ss = T/(4K) = 0.025/K**

(Valid for K small enough that the closed loop is stable, as stated.)

=== Q2-531 ===
QUESTION:
The system $\dot{x}=Ax+Bu$, $y=Cx+Du$ has $A$ with rows $(0,1)$ and $(-2,-3)$, $B=(0,1)^{T}$, $C=(10,4)$ and $D=1$. Give the zeros of its transfer function from $u$ to $y$ as an ordered pair $(z_{1},z_{2})$ with $z_{1}<z_{2}$.

GRADED ANSWER:
Transfer function: G(s) = C(sI−A)^{-1}B + D.

sI−A = [[s, −1],[2, s+3]], det = s² + 3s + 2.
(sI−A)^{-1}B = (1/det)·[1, s]^T (the second column of the adjugate: adj = [[s+3, 1],[−2, s]], times B = (1, s)).

C(sI−A)^{-1}B = (10 + 4s)/(s²+3s+2).

G(s) = (s² + 3s + 2 + 4s + 10)/(s²+3s+2) = (s² + 7s + 12)/(s²+3s+2).

Numerator roots: s² + 7s + 12 = (s+3)(s+4), so s = −3 and s = −4.

Poles are at −1 and −2, so there is no cancellation.

**(z₁, z₂) = (−4, −3)**

=== Q2-532 ===
QUESTION:
A stable unity negative-feedback loop has peak sensitivity $M_{s}=\max_{\omega}|1/(1+L(i\omega))|=2$. Using only this value, give the guaranteed lower bounds on the gain margin (as a ratio, not in dB) and on the phase margin (in degrees) as an ordered pair (gain margin bound, phase margin bound). Give exact values.

GRADED ANSWER:
Standard bounds from the peak sensitivity Ms:

- Gain margin: g_m ≥ Ms/(Ms − 1) = 2/(2 − 1) = 2
- Phase margin: φ_m ≥ 2·arcsin(1/(2Ms)) = 2·arcsin(1/4) ≈ 29°

**Derivation:**

Since |1+L(iω)| ≥ 1/Ms for all ω, the Nyquist curve stays outside a circle of radius 1/Ms centered at −1.

- **Gain margin:** The curve crosses the negative real axis at −1/g_m, and its distance from −1 must be at least 1/Ms. So 1 − 1/g_m ≥ 1/Ms, giving g_m ≥ Ms/(Ms−1) = 2.
- **Phase margin:** At the gain crossover, |L| = 1 and L = −e^{−iφ_m}, hence |1+L| = 2 sin(φ_m/2) ≥ 1/Ms. This gives φ_m ≥ 2 arcsin(1/(2Ms)) = 2 arcsin(1/4).

**Answer:** (2, 2·arcsin(1/4)°) ≈ (2, 28.96°)

=== Q2-533 ===
QUESTION:
A motor with rotor inertia $J_{m}=0.005$ kg m$^{2}$ and viscous friction $b_{m}=0.0005$ N m s drives a load with inertia $J_{L}=0.2$ kg m$^{2}$ and viscous friction $b_{L}=0.05$ N m s through an ideal rigid gearbox; the motor turns 5 times for each turn of the load. What is the time constant, in seconds, of the motor speed response to a step in motor torque? Give the exact value.

GRADED ANSWER:
Reflect the load to the motor shaft with gear ratio n = 5 (motor turns per load turn).

**Equivalent inertia at the motor:**
J_eq = J_m + J_L/n² = 0.005 + 0.2/25 = 0.005 + 0.008 = 0.013 kg m²

**Equivalent friction at the motor:**
b_eq = b_m + b_L/n² = 0.0005 + 0.05/25 = 0.0005 + 0.002 = 0.0025 N m s

**Time constant:**
τ = J_eq / b_eq = 0.013 / 0.0025 = 5.2 s

**τ = 5.2 s** (26/5 s)

=== Q2-534 ===
QUESTION:
For $\dot{x}=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, and initial state $x(0)=(1,-2)^{T}$, give $x_{1}(t)$ for $t\geq0$ as an expression in $t$.

GRADED ANSWER:
A = [[0,1],[-2,-3]], so x1' = x2 and x2' = -2x1 - 3x2. Eigenvalues satisfy λ² + 3λ + 2 = 0, so λ = -1, -2.

Then x1 = c1 e^{-t} + c2 e^{-2t}.

Initial conditions: x1(0) = 1 = c1 + c2, and x1'(0) = x2(0) = -2 = -c1 - 2c2.

From the first, c1 = 1 - c2. Substituting: -(1 - c2) - 2c2 = -2, so -1 - c2 = -2, giving c2 = 1 and c1 = 0.

**x₁(t) = e^{-2t}** for t ≥ 0.

Check: x2 = x1' = -2e^{-2t}, so x2(0) = -2 ✓, and x2' = 4e^{-2t} = -2e^{-2t} - 3(-2e^{-2t}) = 4e^{-2t} ✓.

=== Q2-535 ===
QUESTION:
A unity negative-feedback loop has a stable plant with DC gain 99 and a controller with constant gain 1. The plant's DC gain then drops by 10%, and the loop remains stable. By what percentage does the closed-loop DC gain change? Give the exact value, negative for a decrease.

GRADED ANSWER:
Closed-loop DC gain is T = KG/(1+KG), with K = 1.

**Before:** G = 99, so T = 99/100 = 0.99.

**After:** G drops 10%, so G = 89.1, giving T = 89.1/90.1 ≈ 0.988901.

**Percentage change:**

ΔT/T = (89.1/90.1 − 99/100) / (99/100)

Compute 89.1/90.1 = 891/901, and 99/100 as is:

(891/901) / (99/100) = (891·100)/(901·99) = 89100/89199 = 900/901

So the change is 900/901 − 1 = −1/901.

**Change = −1/901 ≈ −0.111%** (exactly −(100/901)%).

=== Q2-536 ===
QUESTION:
A system obeys $e_{1}=r-H_{1}y_{1}$, $y_{1}=G_{1}e_{1}$, $y_{2}=G_{2}y_{1}$, $e_{3}=y_{2}-H_{2}y$ and $y=G_{3}e_{3}$, where $G_{1},G_{2},G_{3},H_{1},H_{2}$ are transfer functions. Give the transfer function $Y/R$ as an expression in $G_{1},G_{2},G_{3},H_{1},H_{2}$.

GRADED ANSWER:
Write the equations in the s-domain and eliminate the internal signals.

**Equations**

- e₁ = R − H₁Y₁, with Y₁ = G₁E₁
- Y₂ = G₂Y₁
- E₃ = Y₂ − H₂Y
- Y = G₃E₃

**Step 1: Inner loop (r → y₁).**
E₁ = R − H₁G₁E₁, so E₁ = R/(1 + G₁H₁).
Then Y₁ = G₁R/(1 + G₁H₁).

**Step 2: Outer loop.**
Y₂ = G₂Y₁ = G₁G₂R/(1 + G₁H₁).

Y = G₃(Y₂ − H₂Y), so Y(1 + G₃H₂) = G₃Y₂.

Substituting Y₂:

Y(1 + G₃H₂) = G₁G₂G₃R/(1 + G₁H₁)

**Result**

$$
\frac{Y}{R}=\frac{G_1G_2G_3}{(1+G_1H_1)(1+G_3H_2)}
$$

The two loops don't interact, because H₂ feeds back only around G₃ and H₁ only around G₁. The overall transfer function is therefore the product of the two loop factors and G₂.

=== Q2-537 ===
QUESTION:
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+3)^{2}}$, one value $K>0$ places two of the closed-loop poles at $s=-\frac{1}{2}\pm i\frac{\sqrt{15}}{2}$. Give the third closed-loop pole and that value of $K$ as an ordered pair (pole, $K$). Give exact values.

GRADED ANSWER:
Characteristic equation: s(s+3)^2 + K = s^3 + 6s^2 + 9s + K = 0.

The complex pair at s = -1/2 ± i√15/2 satisfies s^2 + s + 4 = 0 (sum of roots = -1, product = 1/4 + 15/4 = 4).

Factor: s^3 + 6s^2 + 9s + K = (s^2 + s + 4)(s + a).
Expanding: s^3 + (a+1)s^2 + (a+4)s + 4a.

Matching coefficients:
- a + 1 = 6 → a = 5
- a + 4 = 9 ✓ (consistent)
- K = 4a = 20

The third pole is s = -5.

**(−5, 20)**

=== Q2-538 ===
QUESTION:
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+2)}$, $K>0$, the 2% settling time of the closed-loop step response is estimated by $4/\sigma$, where $-\sigma$ is the real part of the slowest closed-loop pole. Let $a=2$. Claim: for $0<K<a^{2}/4$, increasing $K$ lengthens the estimate. Is the claim true or false?

GRADED ANSWER:
Closed-loop characteristic equation: s² + 2s + K = 0, so the poles are s = −1 ± √(1 − K).

For 0 < K < 1 (which is K < a²/4 with a = 2), both poles are real:
- s₁ = −1 + √(1 − K) (slower, closer to the origin)
- s₂ = −1 − √(1 − K)

The slowest pole has σ = 1 − √(1 − K). As K increases from 0 to 1, √(1 − K) decreases, so σ increases from 0 to 1. The estimate 4/σ therefore decreases.

Check: K = 0.75 gives σ = 0.5 and an estimate of 8. K = 0.96 gives σ = 0.8 and an estimate of 5. A larger K gives a shorter estimate.

**The claim is false.** For 0 < K < 1, increasing K shortens the estimated settling time, from unbounded as K → 0 down to 4 at K = 1 (critical damping). The estimate only stops improving at K = 1, and for K > 1 the real part stays at −1, so the estimate stays at 4.

=== Q2-539 ===
QUESTION:
The impulse response of $G(s)=\dfrac{3s+1}{(s+2)(s+4)}$ is $g(t)$. Give $g(0^{+})$ and $\dot{g}(0^{+})$ as an ordered pair. Give exact values.

GRADED ANSWER:
Partial fractions: G(s) = A/(s+2) + B/(s+4).

A = (3(−2)+1)/(−2+4) = −5/2
B = (3(−4)+1)/(−4+2) = (−11)/(−2) = 11/2

So g(t) = −(5/2)e^{−2t} + (11/2)e^{−4t}.

g(0⁺) = −5/2 + 11/2 = 3
ġ(t) = 5e^{−2t} − 22e^{−4t}, so ġ(0⁺) = 5 − 22 = −17

Check: G(s) is strictly proper with relative degree 1, so g(0⁺) = 3 (the leading coefficient ratio), which matches.

**(3, −17)**

=== Q2-540 ===
QUESTION:
Two state-space realizations of the same single-input, single-output system are related by the similarity transformation $x=Tz$ with $T$ invertible. Claim: the two realizations have the same characteristic polynomial and the same input matrix $B$. Is the claim true or false?

GRADED ANSWER:
**False.**

With x = Tz, the original system ẋ = Ax + Bu, y = Cx + Du becomes

ż = T⁻¹AT z + T⁻¹B u, y = CT z + Du.

So the new matrices are Ā = T⁻¹AT, B̄ = T⁻¹B, C̄ = CT, D̄ = D.

- **Characteristic polynomial: the same.** det(sI − T⁻¹AT) = det(T⁻¹(sI − A)T) = det(sI − A), since similar matrices have equal characteristic polynomials.
- **Input matrix B: not the same in general.** It becomes B̄ = T⁻¹B, which equals B only for special T (for example T = I, or when T fixes B). The input matrix is therefore not invariant under a similarity transformation.

The claim is half right: the characteristic polynomial (and hence the eigenvalues and transfer function) is preserved, but B changes to T⁻¹B, so the claim as stated is false.

=== Q2-541 ===
QUESTION:
For the unity negative-feedback loop with $L(s)=\dfrac{4}{s(s+2)}$ and a unit step reference, give the integral of the squared error $\int_{0}^{\infty}e(t)^{2}\,dt$, where $e=r-y$. Give the exact value.

GRADED ANSWER:
Closed loop: T = 4/(s²+2s+4). Error E(s) = R·S = (1/s)·s(s+2)/(s²+2s+4) = (s+2)/(s²+2s+4).

We need ∫e² dt = (1/2π)∫|E(jω)|² dω for E(s) = (s+2)/(s²+2s+4).

Use the standard formula for I = ∫e² dt with E(s) = (b1 s + b0)/(a2 s² + a1 s + a0):

I = (b1² a0 + b0² a2) / (2 a0 a1 a2)

Here b1 = 1, b0 = 2, a2 = 1, a1 = 2, a0 = 4:

I = (1·4 + 4·1) / (2·4·2·1) = 8/16 = 1/2

Check by time domain: s²+2s+4 = (s+1)²+3, so E = (s+1)/((s+1)²+3) + 1/((s+1)²+3), giving e(t) = e^{-t}(cos√3 t + (1/√3) sin√3 t).

e² integral: e^{-2t}(cos² + (2/√3) sin cos + (1/3) sin²).
- ∫e^{-2t}cos²(√3 t) = ½(1/2 + Re 1/(2−2√3 j)) = ½(1/2 + 2/(4+12)) = ½(1/2+1/8) = 5/16
- ∫e^{-2t} sin cos = ½∫e^{-2t} sin(2√3 t) = ½·(2√3/(4+12)) = √3/16; times 2/√3 gives 1/8
- ∫e^{-2t}sin² = ½(1/2 − 1/8) = 3/16; times 1/3 gives 1/16

Sum: 5/16 + 2/16 + 1/16 = 8/16 = 1/2 ✓.

**∫₀^∞ e(t)² dt = 1/2**

=== Q2-542 ===
QUESTION:
The system $\dot{x}_{1}=x_{2}$, $\dot{x}_{2}=-x_{1}+u$ is sampled with a zero-order hold and sample period $T=1$ s. Is the resulting discrete-time system controllable? Answer true or false.

GRADED ANSWER:
**True.**

The system is a harmonic oscillator with ω = 1, so

- A = [[0, 1], [−1, 0]], B = [0, 1]ᵀ
- e^{Aτ} = [[cos τ, sin τ], [−sin τ, cos τ]]

Sampling with a zero-order hold at T = 1 gives

- A_d = e^{A}, which is [[cos 1, sin 1], [−sin 1, cos 1]]
- B_d = ∫₀¹ e^{Aτ}B dτ = [1 − cos 1, sin 1]ᵀ

The continuous-time pair (A, B) is controllable. Sampling can destroy controllability only at pathological sample periods, where the imaginary parts of the eigenvalues ±j differ by an integer multiple of 2π/T. Equivalently, this happens when T = kπ for a nonzero integer k.

Here T = 1 is not a multiple of π, so controllability is preserved.

As a check, B_d is a nonzero vector and not an eigenvector of A_d, because A_d is a rotation by 1 rad, which is not a multiple of π. So [B_d, A_d B_d] has full rank 2, and the discrete-time system is controllable.

=== Q2-543 ===
QUESTION:
An actuator with a dead zone (zero output for inputs between $-0.5$ and $0.5$, and output equal to input minus $0.5$ in magnitude outside that band) drives the stable plant $P(s)=\dfrac{1}{s+1}$ in a unity negative-feedback loop with a PI controller. The reference is the constant $r=2$. Claim: if the closed loop settles to a constant equilibrium, the steady-state error at that equilibrium is nonzero, because the controller output must exceed the dead zone. Is the claim true or false?

GRADED ANSWER:
**The claim is false.**

At a constant equilibrium, every signal is constant. The PI controller is u = Kp·e + Ki∫e dt. For u to be constant, the integrator state must stop changing, which requires e = 0. So the steady-state error is zero, provided an equilibrium exists.

Checking that the equilibrium exists:

- With e = 0, the output is y = r = 2.
- The plant has DC gain P(0) = 1, so the actuator output must be v = 2.
- Outside the dead zone, v = u − 0.5, so the actuator input must be u = 2.5. This is above 0.5, so it is outside the dead zone and consistent.
- The integrator holds u = 2.5 on its own, since Kp·e = 0 and Ki∫e dt = 2.5.

The controller output does have to exceed the dead-zone threshold, but the integral term supplies that value without needing any residual error. A dead zone cannot force a steady-state error in a loop with integral action. It can only cause a delay, because the integrator has to wind up to 2.5, and possibly limit cycles. If the loop settles, it settles at e = 0.

=== Q2-544 ===
QUESTION:
A standard second-order system $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1$ has an impulse response proportional to $e^{-t}\sin(2t)$ for $t\geq0$. Give $(\zeta,\omega_{n})$ as exact values.

GRADED ANSWER:
The impulse response of the standard second-order system is

$$
h(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}}\, e^{-\zeta\omega_n t}\sin\!\left(\omega_n\sqrt{1-\zeta^2}\,t\right), \quad t \ge 0.
$$

Matching this to $e^{-t}\sin(2t)$ requires:

- Decay rate: $\zeta\omega_n = 1$
- Damped frequency: $\omega_n\sqrt{1-\zeta^2} = 2$

Then $\omega_n^2 = (\zeta\omega_n)^2 + (\omega_n\sqrt{1-\zeta^2})^2 = 1 + 4 = 5$, so $\omega_n = \sqrt{5}$.

From $\zeta\omega_n = 1$, we get $\zeta = 1/\sqrt{5}$. This lies in $(0,1)$, as required.

**Answer:** $(\zeta,\omega_n) = \left(\dfrac{1}{\sqrt5},\ \sqrt5\right) = \left(\dfrac{\sqrt5}{5},\ \sqrt5\right)$

=== Q2-545 ===
QUESTION:
A mass-spring-damper system released from a displaced position at rest oscillates freely, and the ratio of each displacement peak to the next peak one period later is $e^{2\pi/\sqrt{3}}$. Assuming a linear second-order model with $0<\zeta<1$, what is its damping ratio $\zeta$? Give the exact value.

GRADED ANSWER:
Successive peaks of a free damped oscillation are separated by one damped period, so the peak ratio is

x₁/x₂ = exp(2πζ/√(1−ζ²)).

This is the logarithmic decrement δ = 2πζ/√(1−ζ²).

Setting it equal to the given ratio:

2πζ/√(1−ζ²) = 2π/√3

ζ/√(1−ζ²) = 1/√3

Squaring both sides:

3ζ² = 1 − ζ²

4ζ² = 1

ζ = 1/2

This satisfies 0 < ζ < 1.

**ζ = 1/2**
