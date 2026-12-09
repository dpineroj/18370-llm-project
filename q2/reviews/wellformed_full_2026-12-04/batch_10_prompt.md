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

=== Q2-361 ===
QUESTION:
A discrete-time observer error satisfies $e[k+1]=(A-LC)e[k]$ with $A=\operatorname{diag}(5,7)$, $C=(1,1)$ and $L=(\ell,-2\ell)^T$ for real $\ell$. Find all real $\ell$ for which the causal estimation error tends to zero for every initial error.

GRADED ANSWER:
**Answer: −12 < ℓ < −34/3**

**Error matrix.** With L = (ℓ, −2ℓ)ᵀ and C = (1, 1),

A − LC = diag(5, 7) − [[ℓ, ℓ], [−2ℓ, −2ℓ]] = [[5−ℓ, −ℓ], [2ℓ, 7+2ℓ]].

Its trace is T = 12 + ℓ. Its determinant is D = (5−ℓ)(7+2ℓ) + 2ℓ² = 35 + 3ℓ.

**Stability condition.** The error tends to zero for every initial error exactly when both eigenvalues of A − LC lie strictly inside the unit circle. For the characteristic polynomial z² − Tz + D, the Jury conditions are:

- |D| < 1, so |35 + 3ℓ| < 1, which gives −12 < ℓ < −34/3.
- 1 − T + D > 0, so 24 + 2ℓ > 0, which gives ℓ > −12.
- 1 + T + D > 0, so 48 + 4ℓ > 0, which gives ℓ > −12.

The first condition already implies the other two, so the set of stabilizing gains is

**ℓ ∈ (−12, −34/3)**, i.e. about −12 < ℓ < −11.33.

=== Q2-362 ===
QUESTION:
In normalized units $\dot h=u^2-h$. At $h=36$ the nominal actuator alternates between $+6$ for the first half of each 2 s period and $-6$ for the other half. During both halves the perturbation law is $\delta u=-2\delta h$, with continuous level and fixed switching times. Give the exact one-period multiplier $\delta h(2)/\delta h(0)$ of the linearization for a nonzero initial perturbation.

GRADED ANSWER:
The one-period multiplier is **e⁻²** (about 0.135).

**Nominal trajectory.** With u = ±6, u² = 36, so ḣ = 36 − h = 0 at h = 36. The nominal state stays at h = 36 in both halves, and only the sign of u changes.

**Linearization.** The perturbation obeys

δḣ = 2u δu − δh.

Substituting δu = −2δh gives

δḣ = (−4u − 1) δh.

- First half (u = +6, 1 s): the rate is −24 − 1 = −25, so the factor is e⁻²⁵.
- Second half (u = −6, 1 s): the rate is +24 − 1 = +23, so the factor is e²³.

**Multiplier.** The level is continuous and the switching times are fixed, so there is no jump term. The two factors multiply:

δh(2)/δh(0) = e⁻²⁵ · e²³ = **e⁻²**

=== Q2-363 ===
QUESTION:
Two disks obey $\ddot\theta_1=-12(\theta_1-\theta_2)+u$ and $3\ddot\theta_2=12(\theta_1-\theta_2)-u$. An internal actuator applies $u=-3(\dot\theta_1-\dot\theta_2)$. With both angles measured relative to an inertial frame, is the origin of the full four-state autonomous system Lyapunov stable? Answer yes or no.

GRADED ANSWER:
**No.**

Let δ = θ₁ − θ₂. Substituting u = −3δ̇ into the two equations gives:

- **Relative motion:** δ̈ = −16δ − 4δ̇. Its characteristic equation is s² + 4s + 16 = 0, so s = −2 ± j2√3. This mode is asymptotically stable.
- **Center-of-mass motion:** adding the two equations gives θ̈₁ + 3θ̈₂ = 0. So θ₁ + 3θ₂ has constant velocity, and the system has a double eigenvalue at s = 0 with a Jordan block.

The double zero eigenvalue means a small initial velocity, such as θ̇₁ = θ̇₂ = ε, produces a drift θ₁ = θ₂ = εt that grows without bound. The system has a whole line of equilibria (θ₁ = θ₂ = c with zero velocities), and the origin is not stable in the sense of Lyapunov.

=== Q2-364 ===
QUESTION:
A spring of stiffness 6 joins a wall to a massless junction at displacement $z$. A spring of stiffness 3 joins the junction to a mass of 0.5 at displacement $x$. An actuator exerts force $k x$ on the junction relative to ground, positive in the same direction as $x$ and $z$. A ground damper exerts $-\dot x$ on the mass. Give all real $k$ for which the zero equilibrium is asymptotically stable.

GRADED ANSWER:
**Answer: all real k < 6.**

**Junction (massless).** The net force on it must be zero:

−6z + 3(x − z) + kx = 0, so z = (3 + k)x / 9.

**Mass.** The spring force on the mass is −3(x − z), and the damper gives −ẋ:

0.5 ẍ + ẋ + 3(x − z) = 0.

Substituting the junction result gives x − z = (6 − k)x / 9, so

0.5 ẍ + ẋ + ((6 − k)/3) x = 0, or ẍ + 2ẋ + (2(6 − k)/3) x = 0.

**Stability.** For a second-order system, the zero equilibrium is asymptotically stable exactly when all coefficients are positive. The damping coefficient 2 is already positive. The stiffness term requires (6 − k)/3 > 0, so k < 6.

At k = 6 there is a zero eigenvalue, so the equilibrium is not asymptotically stable. For k > 6 the stiffness term is negative, giving a positive real root.

**k < 6**

=== Q2-365 ===
QUESTION:
For $P(s)=1/(s+2)$, define $y=P(d+u)$ and $u=-ky$. Let $d$ be a unit impulse from initial rest. Among real gains giving internal asymptotic stability, choose the unique $k$ minimizing $\int_0^\infty(y(t)^2+u(t)^2)\,dt$. Give the exact gain.

GRADED ANSWER:
**k = √5 − 2 ≈ 0.236**

With u = −ky, the plant gives y′ = −2y + d + u = −(2+k)y + d.

A unit impulse from rest sets y(0⁺) = 1, so y(t) = e^{−(2+k)t} and u(t) = −k e^{−(2+k)t}.

Internal asymptotic stability requires 2 + k > 0, that is k > −2.

The cost is

∫₀^∞ (y² + u²) dt = (1 + k²) ∫₀^∞ e^{−2(2+k)t} dt = (1 + k²) / (2(k+2)).

Setting the derivative with respect to k to zero gives 2k(k+2) − (1 + k²) = 0, which simplifies to k² + 4k − 1 = 0. The roots are k = −2 ± √5.

The root −2 − √5 violates k > −2, so the only admissible root is k = √5 − 2. The cost tends to infinity as k → −2⁺ and as k → ∞, so this stationary point is the minimizer.

=== Q2-366 ===
QUESTION:
In causal discrete time let $H(z)=(z+1)/(z^2-z/2)$ and close unity negative feedback with forward transfer $H$. From initial rest, does the ordinary series $\sum_{k=0}^\infty t[k]$ converge, where $t[k]$ is the closed-loop reference-to-output impulse response? Answer yes or no; ordinary convergence is meant even if an Abel limit exists.

GRADED ANSWER:
**No.** The series does not converge in the ordinary sense.

The closed-loop transfer function is

T(z) = H/(1+H) = (z+1)/(z² − z/2 + z + 1) = (z+1)/(z² + z/2 + 1).

The denominator's roots have product 1 and are complex conjugates, so they lie on the unit circle at z = e^{±jθ} with cos θ = −1/4. The numerator's zero at z = −1 does not cancel either pole, since the denominator there is 1.5.

The impulse response is therefore a sinusoid of constant amplitude, t[k] ≈ A·cos(θk + φ) with A ≠ 0. Since t[k] does not tend to 0, the series Σt[k] cannot converge. An Abel limit exists, T(1) = 2/2.5 = 0.8, but it does not give ordinary convergence.

=== Q2-367 ===
QUESTION:
The straight-line (asymptotic) Bode magnitude plot of a loop transfer function, in dB versus $\log_{10}\omega$ with $\omega$ in rad/s, is flat at $40$ dB for $\omega\leq 1$; then has slope $-20$ dB/decade from $1$ to $5$ rad/s; then slope $-40$ dB/decade from $5$ to $50$ rad/s; then slope $-60$ dB/decade above $50$ rad/s. At what frequency does this straight-line plot cross $0$ dB? Give $\omega$ in rad/s to 4 significant figures.

GRADED ANSWER:
Starting at 40 dB for ω ≤ 1 rad/s:

- From ω = 1 to 5: slope −20 dB/dec, so the drop is 20·log₁₀(5) = 20(0.69897) = 13.979 dB. The level at ω = 5 is 26.021 dB.
- From ω = 5 to 50: slope −40 dB/dec over one decade, so the drop is 40 dB. The level at ω = 50 would be −13.979 dB, which is below 0 dB. The crossing therefore occurs within this segment.

Within the segment from 5 rad/s, the level reaches 0 dB after dropping 26.021 dB:

log₁₀(ω/5) = 26.021/40 = 0.650515

ω = 5 · 10^0.650515

10^0.650515 = 10^0.65 · 10^0.000515 ≈ 4.46684 · 1.001187 ≈ 4.47214

(Check: 10^0.65 = 4.466836; times 1.001187 gives 4.472138.)

So ω = 5 · 4.47214 = 22.3607

This equals 10√5 = 22.36. Check: 26.021/40 = 0.65052, and log₁₀(√5·... ) is consistent, since ω² = 25·10^(1.30103) = 25·20 = 500, so ω = √500 = 22.36.

**ω ≈ 22.36 rad/s**

=== Q2-368 ===
QUESTION:
For unity negative feedback with $L(s)=\dfrac{2(s+3)}{s(s-1)}$, consider the full Nyquist plot of $L$ over the standard Nyquist contour: up the imaginary axis, indented around the pole at $s=0$ by a small half-circle into the right half-plane, and closed by a large half-circle in the right half-plane. Count encirclements of the point $-1$ with clockwise positive and counterclockwise negative. Give the signed net number of clockwise encirclements as one integer.

GRADED ANSWER:
**−1**

The net clockwise count is N = Z − P, where Z is the number of closed-loop poles in the right half-plane and P is the number of open-loop poles in the right half-plane.

- **Open-loop poles:** The poles of L(s) are s = 0 and s = 1. The small indentation into the right half-plane keeps s = 0 outside the contour, so only s = 1 counts, and P = 1.
- **Closed-loop poles:** The characteristic equation is s(s−1) + 2(s+3) = s² + s + 6 = 0. Both roots have real part −1/2, so both are in the left half-plane and Z = 0.

Therefore N = 0 − 1 = −1. The plot makes one net counterclockwise encirclement of −1, which is −1 clockwise encirclements.

=== Q2-369 ===
QUESTION:
A three-state system with scalar input $u$ obeys
$$
\dot x_{1}=2x_{1}-3x_{2}-3x_{3}-2u,\quad \dot x_{2}=2x_{1}-x_{2}-2x_{3}+2u,\quad \dot x_{3}=-2x_{1}-2x_{2}+2x_{3}-2u
$$
Writing it as $\dot x=Ax+Bu$ with $x=(x_{1},x_{2},x_{3})$, is the pair $(A,B)$ controllable? Answer true or false.

GRADED ANSWER:
**True.** The pair (A, B) is controllable.

With A = [[2, −3, −3], [2, −1, −2], [−2, −2, 2]] and B = (−2, 2, −2)ᵀ:

- B = (−2, 2, −2)ᵀ
- AB = (−4, −2, −4)ᵀ
- A²B = (10, 2, 4)ᵀ

The controllability matrix [B AB A²B] is

| −2 | −4 | 10 |
|----|----|----|
| 2 | −2 | 2 |
| −2 | −4 | 4 |

Expanding along the first row:

det = −2(−8 + 8) + 4(8 + 4) + 10(−8 − 4) = 0 + 48 − 120 = −72 ≠ 0.

The matrix has full rank 3, so the system is controllable.

=== Q2-370 ===
QUESTION:
An autonomous two-state system obeys $\dot x_{1}=-3x_{1}-3x_{2}$ and $\dot x_{2}=-3x_{1}-4x_{2}$, and it is measured through the single output $y=x_{1}+c\,x_{2}$, where $c$ is a real constant. Find the positive value of $c$ for which the system is not observable from $y$. Give $c$ exactly.

GRADED ANSWER:
**c = (1 + √37)/6 ≈ 1.18**

The system is unobservable when the observability matrix is singular. Here A = [[−3, −3], [−3, −4]] and C = [1, c].

CA = [−3 − 3c, −3 − 4c]

The observability matrix is

O = [[1, c], [−3 − 3c, −3 − 4c]]

and its determinant is

det O = (−3 − 4c) − c(−3 − 3c) = 3c² − c − 3.

Setting 3c² − c − 3 = 0 gives c = (1 ± √37)/6. The positive root is c = (1 + √37)/6.

=== Q2-371 ===
QUESTION:
A closed loop with gain $K$ has characteristic polynomial
$$
s^{3}+2s^{2}+(5+K)s+(3K-4)
$$
It is called stable when every root has negative real part. The set of real $K$ giving a stable closed loop is an open interval $(K_{1},K_{2})$. Give the exact ordered pair $(K_{1},K_{2})$.

GRADED ANSWER:
Apply the Routh–Hurwitz conditions to s³ + a₂s² + a₁s + a₀ with a₂ = 2, a₁ = 5+K, a₀ = 3K−4.

Conditions for stability:
1. a₀ > 0: 3K − 4 > 0, so K > 4/3.
2. a₁ > 0: K > −5, which is already implied by K > 4/3.
3. a₂a₁ > a₀: 2(5+K) > 3K − 4, so 10 + 2K > 3K − 4, so K < 14.

So the stable range is 4/3 < K < 14.

**(K₁, K₂) = (4/3, 14)**

=== Q2-372 ===
QUESTION:
For the loop transfer function
$$
L(s)=\dfrac{K(s+a)}{s^{2}(s+2a)(s+7a)}
$$
with $K>0$ and a positive constant $a$, find the real-axis point where the root-locus asymptotes intersect (the asymptote centroid). Give it as a simplified expression in $a$.

GRADED ANSWER:
Poles: 0, 0, −2a, −7a (sum = −9a). Zero: −a. 

Number of poles n = 4, zeros m = 1, so n − m = 3 asymptotes.

Centroid = (Σpoles − Σzeros)/(n − m) = (−9a − (−a))/3 = −8a/3.

**Centroid: σ = −8a/3**

=== Q2-373 ===
QUESTION:
A designer wants a closed loop that behaves as a standard second-order system (two complex poles, no zeros, unit DC gain) and whose unit step response overshoots its final value by exactly 3 percent. What damping ratio $\zeta$ must the closed-loop poles have? Give $\zeta$ to 4 significant figures.

GRADED ANSWER:
**ζ ≈ 0.7448**

For a standard second-order system, the percent overshoot is

$$
M_p = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right)
$$

Setting $M_p = 0.03$ gives

$$
\frac{\pi\zeta}{\sqrt{1-\zeta^2}} = -\ln(0.03) = 3.5066
$$

Solving for ζ:

$$
\zeta = \frac{|\ln M_p|}{\sqrt{\pi^2 + \ln^2 M_p}} = \frac{3.5066}{\sqrt{9.8696 + 12.2959}} = \frac{3.5066}{4.7080} \approx 0.7448
$$

=== Q2-374 ===
QUESTION:
Consider the loop transfer function $L(s)=\dfrac{K}{s(s+8)}$ used in unity negative feedback, with gain $K>0$. Claim: for every $K>0$ the phase margin of this loop is positive. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

L(jω) = K / (jω(jω+8)), so its phase is −90° − arctan(ω/8). This phase is always strictly greater than −180° for finite ω, approaching −180° only as ω → ∞.

At the gain crossover frequency ω_c, where |L(jω_c)| = 1, ω_c is finite for any K > 0, since |L| decreases monotonically from ∞ to 0. The phase margin is therefore

PM = 180° − 90° − arctan(ω_c/8) = 90° − arctan(ω_c/8) = arctan(8/ω_c),

which is strictly positive for every K > 0. The closed loop is stable for all K > 0.

=== Q2-375 ===
QUESTION:
A sampled-data closed loop has characteristic polynomial $z^{2}-0.2z-0.5$. The discrete closed loop is stable when both roots lie strictly inside the unit circle. Is this closed loop stable? Answer true or false.

GRADED ANSWER:
**True.**

The roots are z = (0.2 ± √(0.04 + 2))/2 = (0.2 ± 1.428)/2, so z ≈ 0.814 and z ≈ −0.614. Both have magnitude less than 1, so they lie strictly inside the unit circle.

The Jury test agrees:
- |a₀| = 0.5 < 1
- p(1) = 1 − 0.2 − 0.5 = 0.3 > 0
- p(−1) = 1 + 0.2 − 0.5 = 0.7 > 0

The closed loop is stable.

=== Q2-376 ===
QUESTION:
A unity-feedback servo has a type-1 loop with velocity error constant $K_{v}=2$ per second. A lag compensator $C(s)=\dfrac{s+z_{c}}{s+p_{c}}$ with its zero at $z_{c}=0.4$ rad/s is inserted in series, and nothing else changes. Choose the pole $p_{c}>0$ so that the new velocity error constant is exactly 3 times the old one. Give $p_{c}$ in rad/s as an exact number.

GRADED ANSWER:
**p_c = 2/15 rad/s ≈ 0.133 rad/s**

Because the loop is type 1, the compensator changes K_v only through its DC gain:

K_v,new = K_v · C(0) = K_v · z_c / p_c

Setting this equal to 3K_v gives z_c / p_c = 3, so

p_c = z_c / 3 = 0.4 / 3 = 2/15 rad/s.

This gives K_v,new = 2 · 3 = 6 s⁻¹. The pole is below the zero (p_c < z_c), as expected for a lag compensator.

=== Q2-377 ===
QUESTION:
A voltage source $v_{s}(t)$ drives a single series loop containing a resistor $R$, an inductor $L$ and a capacitor $C$ (all positive constants). With zero initial conditions, find the transfer function $V_{o}(s)/V_{s}(s)$, where $v_{o}$ is the voltage across the capacitor. Give it as a single simplified rational expression in $s$, $R$, $L$ and $C$.

GRADED ANSWER:
For a series RLC loop, the same current I(s) flows through all three elements, and the output is taken across the capacitor.

**Loop equation (zero initial conditions):**

V_s(s) = (R + sL + 1/(sC)) I(s)

**Output voltage:**

V_o(s) = I(s)/(sC)

**Transfer function:**

V_o(s)/V_s(s) = [1/(sC)] / [R + sL + 1/(sC)]

Multiplying numerator and denominator by sC gives:

**V_o(s)/V_s(s) = 1 / (LC s² + RC s + 1)**

Equivalently, this is (1/(LC)) / (s² + (R/L)s + 1/(LC)).

=== Q2-378 ===
QUESTION:
A plant $G(s)=\dfrac{K}{s+6}$, with $K$ a positive constant, is placed in a negative feedback loop whose sensor has transfer function $H(s)=\dfrac{1}{s+1}$, so the controller input is $r-y_{m}$ with $Y_{m}(s)=H(s)Y(s)$ and $Y(s)=G(s)(R(s)-Y_{m}(s))$. Find the closed-loop transfer function $Y(s)/R(s)$ as a single rational expression in $s$ and $K$, with the denominator expanded as a polynomial in $s$.

GRADED ANSWER:
The loop equations are:

Y = G(R − H·Y), so Y(1 + GH) = G·R

Therefore

Y/R = G / (1 + GH)

Substituting G = K/(s+6) and H = 1/(s+1):

GH = K / [(s+6)(s+1)]

Y/R = [K/(s+6)] / [1 + K/((s+6)(s+1))]

Multiplying numerator and denominator by (s+6)(s+1):

**Y(s)/R(s) = K(s+1) / [(s+6)(s+1) + K] = K(s+1) / (s² + 7s + 6 + K)**

=== Q2-379 ===
QUESTION:
A scalar system with constant input obeys $\dot x=-7x+x^{2}+1$. It has two real equilibria. Consider the smaller of the two. Is it asymptotically stable or unstable? Answer with exactly one of: asymptotically stable, unstable.

GRADED ANSWER:
Setting f(x) = x² − 7x + 1 = 0 gives the equilibria x = (7 ± √45)/2, so the smaller one is x = (7 − √45)/2 ≈ 0.146.

The derivative is f′(x) = 2x − 7. At the smaller equilibrium, f′ = 2(0.146) − 7 = −√45 ≈ −6.71, which is negative.

**asymptotically stable**

=== Q2-380 ===
QUESTION:
A system has transfer function $G(s)=\dfrac{0.25s+1}{0.5s+1}$ with time in seconds. From zero initial conditions it receives a unit step input at $t=0$. Find its output $y(t)$ for $t>0$ as an exact expression in $t$.

GRADED ANSWER:
Y(s) = G(s)/s = (0.25s+1)/(s(0.5s+1)).

Partial fractions: 1/s·(0.25s+1)/(0.5s+1) = A/s + B/(0.5s+1).

- A = G(0) = 1.
- Write (0.25s+1) = A(0.5s+1) + B·s. With A = 1: 0.25s + 1 = 0.5s + 1 + Bs, so B = −0.25.

Y(s) = 1/s − 0.25/(0.5s+1) = 1/s − 0.5/(s+2).

Inverse transform:

**y(t) = 1 − 0.5·e^(−2t), for t > 0**

Check: y(0⁺) = 0.5, which matches the direct feedthrough G(∞) = 0.25/0.5 = 0.5. The final value is 1, which matches G(0) = 1.

=== Q2-381 ===
QUESTION:
The loop transfer function $L(s)=\dfrac{K}{s(s+1)(s+5)}$, with $K>0$, is used in unity negative feedback. Two requirements must both hold: the closed loop must be stable (every closed-loop pole with negative real part), and the steady-state error to a unit ramp reference must be at most 0.5. The gains meeting both requirements are exactly those with $K_{1}\leq K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$.

GRADED ANSWER:
Characteristic equation: s(s+1)(s+5) + K = s³ + 6s² + 5s + K = 0.

**Stability (Routh):** Stability requires K > 0 and 6·5 > K, so 0 < K < 30.

**Ramp error:** The velocity constant is K_v = lim s→0 of sL(s) = K/5. The steady-state error is e_ss = 1/K_v = 5/K. Requiring 5/K ≤ 0.5 gives K ≥ 10.

Both conditions together give 10 ≤ K < 30.

**(K₁, K₂) = (10, 30)**

=== Q2-382 ===
QUESTION:
Does every root of $s^{4}+4s^{3}+9s^{2}+10s+1$ have negative real part? Answer true or false.

GRADED ANSWER:
**True.**

Apply the Routh–Hurwitz test to s⁴ + 4s³ + 9s² + 10s + 1:

| Row | Entries |
|---|---|
| s⁴ | 1, 9, 1 |
| s³ | 4, 10 |
| s² | (4·9 − 1·10)/4 = 6.5, (4·1 − 0)/4 = 1 |
| s¹ | (6.5·10 − 4·1)/6.5 ≈ 9.38 |
| s⁰ | 1 |

The first column (1, 4, 6.5, 9.38, 1) is all positive, so there are no sign changes. That means every root has a negative real part.

=== Q2-383 ===
QUESTION:
For $L(s)=\dfrac{K(s+10)}{s(s+1)}$ with a real constant $K$, find $|L(j\omega)|^{2}$ for $\omega>0$ as a single rational expression in $\omega$ and $K$.

GRADED ANSWER:
For $s=j\omega$:

$$
L(j\omega)=\frac{K(j\omega+10)}{j\omega(j\omega+1)}
$$

Numerator magnitude squared: $K^2(\omega^2+100)$

Denominator magnitude squared: $\omega^2(\omega^2+1)$

$$
|L(j\omega)|^{2}=\frac{K^{2}(\omega^{2}+100)}{\omega^{2}(\omega^{2}+1)}
$$

=== Q2-384 ===
QUESTION:
The plant $P(s)=\dfrac{3}{s}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T$ seconds by a sampler synchronized with the hold. A discrete proportional controller $u[k]=1.5\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the supremum of the sampling periods $T>0$ for which the sampled closed loop is stable. Give it in seconds as an exact number.

GRADED ANSWER:
Discretizing the plant with a zero-order hold gives

P(z) = 3T/(z−1).

With proportional gain K = 1.5, the loop gain is 4.5T/(z−1), so the closed-loop characteristic equation is

z − 1 + 4.5T = 0, which gives z = 1 − 4.5T.

Stability requires |1 − 4.5T| < 1, so 0 < 4.5T < 2, which gives T < 2/4.5 = 4/9.

At T = 4/9 the pole sits at z = −1, which is on the stability boundary, so the loop is not strictly stable there. The supremum is therefore 4/9.

**T_sup = 4/9 s ≈ 0.444 s**

=== Q2-385 ===
QUESTION:
A body with heat capacity $C$ receives heating power $P$ and loses heat by convection and radiation: $C\dot T=P-h(T-T_{a})-k(T^{4}-T_{a}^{4})$, where $T$ is its absolute temperature, $T_{a}$ the constant ambient temperature, and $C,h,k>0$. Linearize the model for small deviations about an equilibrium temperature $T_{0}$ and give the time constant of the linearized model, as an expression in $C$, $h$, $k$ and $T_{0}$.

GRADED ANSWER:
Let T = T₀ + δ, where T₀ is an equilibrium with P₀ = h(T₀ − Tₐ) + k(T₀⁴ − Tₐ⁴).

Expanding the right-hand side to first order in δ (and allowing a small change in power, δP):

C δ̇ = δP − [h + 4kT₀³] δ

This is a first-order linear system with the form C δ̇ + (h + 4kT₀³) δ = δP.

**Time constant:**

τ = C / (h + 4kT₀³)

The linearized thermal conductance is h + 4kT₀³, where the 4kT₀³ term comes from linearizing the radiative loss. The equilibrium is always stable because C, h, k > 0 and T₀ > 0.

=== Q2-386 ===
QUESTION:
For the system $\dot x_{1}=-x_{1}+3x_{2}$, $\dot x_{2}=-3x_{1}-x_{2}^{3}$, consider $V(x)=x_{1}^{2}+x_{2}^{2}$. Claim: the time derivative $\dot V$ along trajectories is negative definite on a neighborhood of the origin (negative at every nonzero point of that neighborhood). Is the claim true or false? Answer true or false.

GRADED ANSWER:
Compute V̇ = 2x₁ẋ₁ + 2x₂ẋ₂ = 2x₁(−x₁ + 3x₂) + 2x₂(−3x₁ − x₂³) = −2x₁² + 6x₁x₂ − 6x₁x₂ − 2x₂⁴ = −2x₁² − 2x₂⁴.

This is zero only when x₁ = 0 and x₂ = 0, and negative at every other point. So V̇ is negative definite everywhere, including on any neighborhood of the origin.

**True**

=== Q2-387 ===
QUESTION:
A system with transfer function $G(s)=\dfrac{1(s+1)}{(s+3)(s+6)}$ (time in seconds) starts from zero initial conditions and receives a unit impulse at $t=0$. Find its output $g(t)$ for $t>0$ as an exact expression in $t$.

GRADED ANSWER:
Partial fractions of G(s) = (s+1)/((s+3)(s+6)):

- Residue at s = −3: (−3+1)/(−3+6) = −2/3
- Residue at s = −6: (−6+1)/(−6+3) = 5/3

So G(s) = (−2/3)/(s+3) + (5/3)/(s+6).

Check: (−2/3)(s+6) + (5/3)(s+3) = (3s + 3)/3 = s+1 ✓.

The impulse response is the inverse Laplace transform:

**g(t) = −(2/3)e^(−3t) + (5/3)e^(−6t),  t > 0**

=== Q2-388 ===
QUESTION:
A closed loop is to behave as a standard second-order system $T(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with damping ratio $\zeta=0.3$, and its $-3$ dB bandwidth (the frequency where $|T(j\omega)|$ first falls to $1/\sqrt{2}$) must be 20 rad/s. Find the required natural frequency $\omega_{n}$ in rad/s. Give it to 4 significant figures.

GRADED ANSWER:
**ωₙ ≈ 13.76 rad/s**

Set |T(jω)|² = 1/2 and solve for the bandwidth in terms of ωₙ. With u = (ω/ωₙ)²:

(1 − u)² + 4ζ²u = 2

This gives the standard result:

ω_BW = ωₙ √(1 − 2ζ² + √(4ζ⁴ − 4ζ² + 2))

For ζ = 0.3:

- 1 − 2ζ² = 0.82
- 4ζ⁴ − 4ζ² + 2 = 1.6724, and its square root is 1.29321
- ω_BW/ωₙ = √(0.82 + 1.29321) = √2.11321 = 1.45369

Then ωₙ = 20 / 1.45369 ≈ 13.758, which rounds to **13.76 rad/s** at 4 significant figures.

=== Q2-389 ===
QUESTION:
A permanent-magnet DC motor has rotor inertia $J$, viscous friction $b$, armature resistance $R$, inductance $L$ and torque constant equal to back-emf constant $K$, all positive. Its equations are $J\dot\omega+b\omega=Ki$ and $L\dot i+Ri=v-K\omega$, with armature voltage $v$, current $i$ and speed $\omega$. With zero initial conditions, find $\Omega(s)/V(s)$ as a single simplified rational expression.

GRADED ANSWER:
Taking the Laplace transform with zero initial conditions:

- (Js + b)Ω(s) = K I(s)
- (Ls + R)I(s) = V(s) − KΩ(s)

From the first equation, I(s) = (Js + b)Ω(s)/K. Substituting into the second:

(Ls + R)(Js + b)Ω(s)/K = V(s) − KΩ(s)

(Ls + R)(Js + b)Ω(s) + K²Ω(s) = K V(s)

**Ω(s)/V(s) = K / [(Ls + R)(Js + b) + K²] = K / (LJ s² + (Lb + RJ) s + Rb + K²)**

All coefficients are positive, so the second-order denominator has both roots in the left half-plane and the system is stable.

=== Q2-390 ===
QUESTION:
A motor with rotor inertia $0.002\,\mathrm{kg\,m^{2}}$ drives a pure inertia load of $0.08\,\mathrm{kg\,m^{2}}$ through an ideal, lossless gear with ratio $n$ (the motor turns $n$ times per load turn). Friction and gear inertia are negligible. For a fixed motor torque, which ratio $n>0$ gives the largest load angular acceleration? Give $n$ exactly.

GRADED ANSWER:
Setup: the motor turns n times per load turn, so θ_m = nθ_L. Let J_m = 0.002 and J_L = 0.08.

Torque balance on the motor shaft: T = J_m·α_m + T_load,motor-side, where the load torque reflected to the motor is T_L/n.

Load side: T_L = J_L·α_L, and α_m = n·α_L.

So T = J_m·n·α_L + J_L·α_L/n, which gives

α_L = T / (n·J_m + J_L/n).

To maximize α_L, minimize the denominator n·J_m + J_L/n. Setting the derivative to zero:

J_m − J_L/n² = 0, so n² = J_L/J_m = 0.08/0.002 = 40.

**n = √40 = 2√10 ≈ 6.32**

This is the inertia-matching condition: the load inertia reflected to the motor shaft, J_L/n², equals the rotor inertia J_m.

=== Q2-391 ===
QUESTION:
A causal continuous-time LTI system has impulse response $h(t)=\dfrac{\sin(1t)}{t+1}$ for $t\geq 0$ and $h(t)=0$ for $t<0$. Is the system bounded-input bounded-output (BIBO) stable? Answer true or false.

GRADED ANSWER:
BIBO stability requires ∫|h(t)|dt < ∞. Here, ∫₀^∞ |sin t|/(t+1) dt.

Since |sin t| has average value 2/π over each period, the integral behaves like (2/π)∫ dt/(t+1), which diverges logarithmically. More rigorously, over each interval [kπ, (k+1)π], ∫|sin t| dt = 2, and 1/(t+1) ≥ 1/((k+1)π+1), so the sum is at least Σ 2/((k+1)π+1), which diverges like the harmonic series.

So h is not absolutely integrable, and the system is not BIBO stable. (Note that the integral of sin t/(t+1) itself converges conditionally, but this is not sufficient for BIBO stability.)

**False**

=== Q2-392 ===
QUESTION:
The loop $L(s)=\dfrac{K}{s(s+8)}$ is closed with unity negative feedback. The unit step response must overshoot its final value by at most 5 percent. The admissible gains form an interval $0<K\leq K_{\max}$. Find $K_{\max}$ to 4 significant figures.

GRADED ANSWER:
**K_max ≈ 33.60**

The closed-loop characteristic equation is s² + 8s + K = 0, so ωₙ² = K and 2ζωₙ = 8, which gives ζ = 4/√K.

For a standard second-order system with no zeros, the percent overshoot is exp(−πζ/√(1−ζ²)). Requiring at most 5% overshoot gives

ζ ≥ −ln(0.05) / √(π² + ln²(0.05)) = 2.9957 / 4.3410 ≈ 0.6901.

Since ζ decreases as K increases, the limit is

K_max = 16/ζ² = 16/0.47626 ≈ 33.60.

=== Q2-393 ===
QUESTION:
Consider the linear system
$$
\dot x_{1}=-4x_{1}-4x_{2}-3x_{3},\quad \dot x_{2}=-x_{1}-x_{2}-4x_{3},\quad \dot x_{3}=-x_{1}+2x_{2}-x_{3}
$$
Is the equilibrium at the origin asymptotically stable? Answer true or false.

GRADED ANSWER:
**True.**

Write the system as ẋ = Ax with

A = [[-4, -4, -3], [-1, -1, -4], [-1, 2, -1]].

- The trace is -6.
- The sum of the principal 2×2 minors is 0 + 1 + 9 = 10.
- The determinant is -39.

The characteristic polynomial is therefore s³ + 6s² + 10s + 39.

For a cubic s³ + a₂s² + a₁s + a₀, the Routh–Hurwitz conditions are that all coefficients are positive and a₂a₁ > a₀. Here all coefficients are positive, and 6·10 = 60 > 39. So all eigenvalues have negative real part, and the origin is asymptotically stable.

=== Q2-394 ===
QUESTION:
The loop $L(s)=\dfrac{K(s+4)}{s(s+3)}$ with $K>0$ is closed with unity negative feedback. The closed-loop poles are a complex-conjugate (non-real) pair exactly when $K_{1}<K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$.

GRADED ANSWER:
Characteristic equation: s(s+3) + K(s+4) = 0, so s² + (3+K)s + 4K = 0.

Discriminant: (3+K)² − 16K = K² + 6K + 9 − 16K = K² − 10K + 9 = (K−1)(K−9).

The poles are complex (non-real) when the discriminant is negative: 1 < K < 9.

**(K₁, K₂) = (1, 9)**

=== Q2-395 ===
QUESTION:
The loop $L(s)=\dfrac{4}{s+3}$ (time in seconds) has a single gain crossover frequency. A pure time delay $e^{-\tau s}$ with $\tau=0.05$ s is inserted in series in the loop. Claim: compared with the loop without delay, $|L(j\omega)|$ decreases at every frequency $\omega>0$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.** A pure time delay has |e^{-jωτ}| = 1 at every frequency, so the magnitude of the loop is unchanged: |L(jω)e^{-jωτ}| = |L(jω)|. The delay only adds phase lag (−ωτ), so |L(jω)| does not decrease at any frequency.

=== Q2-396 ===
QUESTION:
The plant $P(s)=\dfrac{1}{(s+1)(s+5)}$ is controlled by $C(s)=10+\dfrac{k_{i}}{s}$ in unity negative feedback. The closed loop is stable exactly for $k_{i}$ in an open interval $(k_{1},k_{2})$. Give the exact ordered pair $(k_{1},k_{2})$.

GRADED ANSWER:
Characteristic equation: 1 + C·P = 0 → s(s+1)(s+5) + (10s + k_i) = 0

Expanding: s³ + 6s² + 5s + 10s + k_i = s³ + 6s² + 15s + k_i = 0

Routh-Hurwitz conditions for a cubic s³ + a₂s² + a₁s + a₀:
- All coefficients positive: k_i > 0
- a₂·a₁ > a₀: 6·15 = 90 > k_i

So the closed loop is stable exactly for 0 < k_i < 90.

**(k₁, k₂) = (0, 90)**

=== Q2-397 ===
QUESTION:
Two tanks are connected in series without interaction: inflow $q_{in}$ enters tank 1, tank 1 drains through a linear outlet into tank 2, and tank 2 drains through its own linear outlet. Tank $i$ has cross-sectional area $A_{i}$ and outlet flow $q_{i}=h_{i}/R_{i}$, with level $h_{i}$, so $A_{1}\dot h_{1}=q_{in}-q_{1}$ and $A_{2}\dot h_{2}=q_{1}-q_{2}$. With zero initial conditions, find the transfer function from $q_{in}$ to the level $h_{2}$ as a simplified expression in $s$, $A_{1}$, $A_{2}$, $R_{1}$, $R_{2}$.

GRADED ANSWER:
Taking Laplace transforms with zero initial conditions:

**Tank 1:** A₁s H₁(s) = Q_in(s) − H₁(s)/R₁, so

H₁(s) = R₁ Q_in(s) / (A₁R₁s + 1), and Q₁(s) = H₁(s)/R₁ = Q_in(s) / (A₁R₁s + 1).

**Tank 2:** A₂s H₂(s) = Q₁(s) − H₂(s)/R₂, so

H₂(s) = R₂ Q₁(s) / (A₂R₂s + 1).

**Combined (non-interacting, since q₁ depends only on h₁):**

$$
\frac{H_2(s)}{Q_{in}(s)}=\frac{R_2}{(A_1R_1 s+1)(A_2R_2 s+1)}
$$

Expanded form: R₂ / (A₁A₂R₁R₂ s² + (A₁R₁ + A₂R₂) s + 1).

=== Q2-398 ===
QUESTION:
A mass of 0.2 kg rests on a frictionless surface and is attached to a wall by a linear spring. Choose the spring stiffness $k$ (in N/m) so that the free, undamped oscillation has frequency 0.5 hertz (cycles per second). Give $k$ exactly, in terms of $\pi$ if needed.

GRADED ANSWER:
Frequency f = 0.5 Hz, so angular frequency ω = 2πf = π rad/s.

Since ω = √(k/m), k = mω² = 0.2·π².

**k = 0.2π² = π²/5 N/m ≈ 1.97 N/m**

=== Q2-399 ===
QUESTION:
Classify $G(s)=\dfrac{s + 6}{s^{2} + 12 s + 36}$ as strictly proper, proper but not strictly proper, or improper (after cancelling any common factors). Answer with exactly one of: strictly proper, proper but not strictly proper, improper.

GRADED ANSWER:
Cancelling the common factor: s² + 12s + 36 = (s + 6)², so G(s) = (s + 6)/(s + 6)² = 1/(s + 6).

The numerator has degree 0 and the denominator has degree 1, so the relative degree is positive.

**strictly proper**

=== Q2-400 ===
QUESTION:
The plant $G(s)=\dfrac{10(s+3)}{(s+4)(s+7)}$ is placed in negative feedback with a unity sensor $H(s)=1$, so $Y(s)/R(s)=G/(1+GH)$. Claim: the zeros of $Y(s)/R(s)$ are exactly the zeros of $G(s)$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

Write G = N/D with N = 10(s+3) and D = (s+4)(s+7). With H = 1:

Y/R = G/(1+G) = N/(D+N)

The numerator of the closed-loop transfer function is N(s) = 10(s+3), so its only zero is s = −3, the same as the zero of G(s). Feedback moves the poles (the roots of D+N = s² + 21s + 58), but with unity H it leaves the zeros unchanged.

Check for cancellation: D+N at s = −3 is (1)(4) + 0 = 4 ≠ 0, so the zero at −3 is not cancelled by a pole.
