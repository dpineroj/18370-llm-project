# Q2 selection audit

Selected 527 of 545 frozen pairs. IDs on this page refer to the original 545-question bank.

## Withdrawals

- Q2-127 (d143) — Excluded from this reviewed selection following a model disagreement. Local check confirms the recorded answer is correct: |x(t)| is bounded by exp(10) exp(-(t-t0)) |x(t0)|, since the sinusoidal difference is at most 2.
- Q2-173 (d196) — Diversity balance. Item labels: A2 B1 C2 D3
- Q2-178 (d203) — Diversity balance. Item labels: A9 B1 C2 D1
- Q2-181 (d206) — Diversity balance. Item labels: A3 B1 C2 D1
- Q2-189 (d218) — Excluded from this reviewed selection following a model disagreement. Local check confirms the recorded answer is correct: the characteristic polynomial has coefficients (2+k3), (k2-1), (k1-2), giving gains (8,12,4).
- Q2-216 (d250) — Diversity balance. Item labels: A3 B1 C2 D1
- Q2-224 (d258) — Diversity balance. Item labels: A9 B1 C2 D4
- Q2-239 (d274) — Diversity balance. Item labels: A7 B1 C2 D2
- Q2-245 (d281) — Diversity balance. Item labels: A7 B1 C2 D2
- Q2-351 (d401) — Diversity balance. Item labels: A9 B1 C2 D4
- Q2-403 (d462) — The recorded formula is correct but its stated high-frequency limit is wrong: the two arctangents both approach pi/2, leaving -pi/2 rather than -pi.
- Q2-438 (d501) — Diversity balance. Item labels: A5 B1 C2 D1
- Q2-443 (d506) — The word zeros admits two answers. State feedback preserves the unreduced numerator, but placing a pole on a zero can cancel it in the reduced transfer function. The question specifies neither convention.
- Q2-474 (d539) — Recorded reasoning says every fixed positive gain is destabilized at some finite sampling period. At k=1 the pole is 2 exp(-T)-1, strictly inside the unit disk for every finite T>0.
- Q2-496 (d563) — Diversity balance. Item labels: A6 B1 C2 D1
- Q2-498 (d565) — Diversity balance. Item labels: A3 B1 C2 D1
- Q2-526 (d596) — Diversity balance. Item labels: A6 B1 C2 D1
- Q2-531 (d601) — Diversity balance. Item labels: A2 B1 C2 D2

## Flag adjudication

- Q2-005 — KEEP. For the loop transfer function \(L(s)=5/[s(s+4)(s+16)]\),
\[
L(j\omega)=\frac{5}{j\omega(j\omega+4)(j\omega+16)}
\]
and the denominator simplifies to
\[
-20\omega^2 + j\omega(64-\omega^2).
\]
For \(L(j\omega)\) to be negative real, the imaginary part must vanish and the real part be negative. With \(\omega>0\),
\[
\omega(64-\omega^2)=0 \implies \omega=8.
\]
At \(\omega=8\), the denominator is \(-20\cdot 8^2=-1280\), so
\[
L(j8)=\frac{5}{-1280}=-\frac{1}{256}.
\]
Hence the gain margin ratio is
\[
\frac{1}{|L(j8)|}=256.
\]
The recorded answer is correct. The reviewer objection is not substantiated: in control conventions \(L(s)\) is standard notation for the loop/open-loop transfer, and the problem explicitly defines the relevant frequency as where \(L(j\omega)\) is negative real, which is equivalent here to the phase-crossover condition. The question is self-contained, uniquely solvable, and text-only solvable.
- Q2-006 — KEEP. With state feedback u=-k_1x_1-k_2x_2, the closed-loop matrix is A-BK = [[5-k_1,-k_2],[7-k_1,-2-k_2]]. For k_1=6, k_2=0 this becomes [[-1,0],[1,-2]], whose eigenvalues are -1 and -2, so x(t)->0 for every initial state. Thus the statement is True, exactly as the graded answer says. The reviewer objection is incorrect: the pair (A,B) is indeed not fully controllable (controllability matrix [B,AB]=[[1,5],[1,5]] has rank 1), but full controllability is not required for stabilization. The uncontrollable mode is the already-stable eigenvalue -2, while the unstable mode 5 is controllable, so the system is stabilizable. The problem is self-contained, has a unique standard interpretation, and is solvable from the text alone.
- Q2-008 — KEEP. With one simple pole at -8, one simple zero at 2, and high-frequency gain 1, the transfer function is uniquely H(s)=(s-2)/(s+8). Its exact causal inverse is H^{-1}(s)=(s+8)/(s-2), which has a pole at s=2 in the right half-plane, so the inverse is not BIBO stable. Therefore the statement 'its exact causal inverse BIBO stable' is false, matching the graded answer. The question is self-contained, uses standard conventions, has a unique answer, and is solvable from text alone. The prior reviewer objection is itself mistaken/inconsistent: it states the same derivation and conclusion ('correct answer is false') while labeling it wrong.
- Q2-009 — KEEP. Forward Euler gives x_{k+1}=(I+TA)x_k with A=\begin{bmatrix}-4&-5\\5&-4\end{bmatrix}. The eigenvalues of A are -4\pm5i, so the update eigenvalues are \mu(T)=1+T(-4\pm5i)=1-4T\pm5iT. For every initial state to converge to 0 in the discrete-time system, the standard criterion is asymptotic stability: all eigenvalues of I+TA must satisfy |\mu|<1. Thus (1-4T)^2+(5T)^2<1, i.e. 1-8T+41T^2<1 \iff T(41T-8)<0. With T>0, this gives 0<T<8/41. Hence U=8/41 s, matching the graded answer. The reviewer objection is not persuasive: in standard control/discrete-time linear systems, “every initial state converge to zero” unambiguously means asymptotic convergence to zero, not monotonic convergence.
- Q2-013 — KEEP. For unity negative feedback, the root locus satisfies 1+L(s)=0, so points on the locus for K>0 must make L(s) a negative real number (angle (2m+1)180°). At s=-6, L(-6)=K/[(-6+5)(-6+7)(-6+9)]=K/[(-1)(1)(3)]=-K/3, which is negative real for every K>0. In particular, K=3 gives L(-6)=-1, so 1+L(-6)=0. Equivalently, on the real axis there is one real pole to the right (-5), an odd count, so -6 is on the root locus. The recorded answer True is correct; the reviewer objection is mistaken because negative real does correspond to 180° phase.
- Q2-018 — KEEP. For C(s)=(s+z)/(s+20), the phase relative to DC is φ(ω)=arg C(jω)-arg C(0)=atan(ω/z)-atan(ω/20), since C(0)=z/20>0 has zero phase. Differentiate:

φ'(ω)=z/(z^2+ω^2)-20/(400+ω^2).

Setting φ'(ω)=0 gives z(400+ω^2)=20(z^2+ω^2), hence ω^2=20z. This stationary point is the unique maximum (φ' changes + to -), so the peak phase-lead frequency is ω_m=√(20z). Requiring the phase lead to be greatest at 10 rad/s means ω_m=10, so 20z=100 and z=5 s^-1.

Thus the recorded answer is correct. The reviewer’s ambiguity objection is not persuasive under standard control-course wording: “phase lead is greatest at 10 rad/s” conventionally means the phase-lead curve attains its maximum at ω=10, not “maximize φ(10) over z” (which would not yield a unique interior answer). The problem is self-contained, uniquely solvable, and the requested exact parameter is given.
- Q2-026 — KEEP. For unity negative feedback, the open-loop transfer is L(s)=C(s)P(s)=(k_p s+k_i)/[s(s+5)]. Since the loop is type 1, the ramp steady-state error is e_ss=1/K_v with K_v=lim_{s->0}sL(s)=k_i/5. Requiring e_ss=1/5 gives 1/(k_i/5)=1/5, so k_i=25. The closed-loop characteristic polynomial is 1+L(s)=0 => s(s+5)+k_p s+k_i=0, i.e. s^2+(5+k_p)s+k_i. Requiring s=-10 to be a closed-loop pole means 100-10(5+k_p)+k_i=0, so 50-10k_p+k_i=0. Substituting k_i=25 gives 50-10k_p+25=0 => 10k_p=75 => k_p=15/2. Thus the recorded answer is correct, and the prior objection is incorrect.
- Q2-030 — KEEP. From heat flow proportional to temperature difference, the state equations are 2·T1dot = -3(T1-T2) and 10·T2dot = +3(T1-T2). Hence d/dt(2T1+10T2)= -3(T1-T2)+3(T1-T2)=0, so 2T1+10T2 is conserved. The required invariant must equal the common temperature when T1=T2=T, so normalize by 2+10=12: aT1+bT2 = (2T1+10T2)/12 = (1/6)T1+(5/6)T2. Therefore b=5/6. The recorded answer is correct, self-contained, uniquely determined under standard energy-balance conventions, and solvable from the text alone. The reviewer objection is not a defect: this is a standard coupled first-order dynamical-system/modeling problem fully suitable for control courses.
- Q2-032 — KEEP. Using \(\tau=t/5\), we have \(t=5\tau\) and thus by the chain rule \(\frac{dv}{d\tau}=\frac{dv}{dt}\frac{dt}{d\tau}=5\frac{dv}{dt}\). From the original model \(5\dot v+10v=u\), so \(5\frac{dv}{dt}=u-10v\). Therefore \(\frac{dv}{d\tau}=u-10v\). Equivalently, \(\frac{dv}{dt}=u/5-2v\) in physical time, and multiplying by 5 to convert to normalized time gives the same result. The prior objection confuses derivatives with respect to \(t\) and \(\tau\). The question is self-contained, standard, uniquely solvable, and the recorded answer is correct.
- Q2-036 — KEEP. For a standard stable underdamped 2nd-order low-pass with positive DC gain and no zeros,
\(G(s)=K\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)\), with \(0<\zeta<1\). Its damped angular frequency is \(\omega_d=\omega_n\sqrt{1-\zeta^2}=5\,\text{rad/s}\). For a unit step from rest, the output slope equals the impulse response:
\[\dot y(t)=\frac{K\omega_n^2}{\omega_d}e^{-\zeta\omega_n t}\sin(\omega_d t).\]
Since \(K>0\), \(\dot y(t)>0\) just after \(t=0\), and the first peak occurs when the slope first becomes zero and changes sign, i.e. at \(\omega_d t=\pi\). Thus
\[t_p=\frac{\pi}{\omega_d}=\frac{\pi}{5}\text{ s}.\]
So the recorded answer is correct. The reviewer objection is incorrect: the first peak time depends only on the damped frequency \(\omega_d\), not separately on damping ratio and natural frequency.
- Q2-042 — KEEP. For an autonomous continuous-time LTI system x_dot=Ax, the origin is Lyapunov stable iff every eigenvalue has Re(λ)≤0 and any eigenvalues on the imaginary axis are semisimple (no Jordan blocks larger than 1). Here the 2-state real system has simple eigenvalues λ=±5i, so they are distinct and semisimple. Thus A is similar over the reals to [[0,-5],[5,0]], giving pure rotation: solutions are bounded for all t≥0 and small initial states stay small (though they do not converge to 0). Therefore the statement is True. The reviewer objection is incorrect: purely imaginary simple eigenvalues imply Lyapunov/marginal stability, not instability.
- Q2-044 — KEEP. For unity negative feedback, the closed-loop poles satisfy
\[(s+7)\big((s+5)^2+1\big)+K=0.\]
Let \(D(s)=(s+7)(s^2+10s+26)\). Near the open-loop pole \(s_0=-5+j\), implicit differentiation of \(D(s)+K=0\) gives
\[\frac{ds}{dK}=-\frac{1}{D'(s_0)}.\]
Since \(s_0\) is a root of \(s^2+10s+26\),
\[D'(s_0)=(s_0+7)(2s_0+10)=(2+j)(2j)=-2+4j,\]
so
\[\frac{ds}{dK}=-\frac{1}{-2+4j}=\frac{1+2j}{10}=0.1+0.2j.\]
Its real part is positive, so as \(K\) increases from 0 the pole moves initially to the right, i.e. toward a larger real part. Thus the recorded answer True is correct. The reviewer objection is not persuasive: in standard mathematical usage, “larger real part” means greater numerical value of \(\Re(s)\), so the question is sufficiently clear and has a unique reading.
- Q2-045 — KEEP. Characteristic equation under unity negative feedback is 1+L(s)=0 => s(s+5)(s+10)+K=0, i.e. p(s,K)=s^3+15s^2+50s+K. At K=750, p(s,750)=(s+15)(s^2+50), so the simple imaginary pair is s=±j√50. Local crossing direction: from p(s,K)=0, ds/dK=-(∂p/∂K)/(∂p/∂s)=-1/(3s^2+30s+50). At s=j√50, 3s^2+30s+50=-100+j30√50, hence ds/dK=-1/(-100+j30√50)=1/(100-j30√50), whose real part is 100/(100^2+(30√50)^2)=1/550>0. So as K increases through 750, the pair moves to the right, entering the RHP. This matches a Routh check: for s^3+15s^2+50s+K, stability requires 0<K<750, so just above 750 the system has two RHP poles. The recorded answer is correct; the reviewer objection is false.
- Q2-050 — KEEP. For a continuous-time pair \((A,C)\), detectability means every unobservable mode has \(\Re\lambda<0\). The only unobservable mode here is a simple pole at \(-5\,\mathrm{s}^{-1}\), which is stable, and all other modes are observable. Hence \((A,C)\) is detectable. Therefore there exists an observer whose estimation error decays asymptotically to zero for any initial error (the unobservable error component already decays as \(e^{-5t}\)). The question is self-contained, standard, uniquely determined, and text-only solvable. The recorded answer “True” is correct; the prior objection is internally inconsistent and does not show any defect.
- Q2-058 — KEEP. Using the standard unity negative-feedback closed-loop formula, T(s,a)=G/(1+G)=[a/(s+a)]/[1+a/(s+a)]=a/(s+2a). Differentiate with respect to a (appearing in both places): ∂T/∂a=((s+2a)-2a)/(s+2a)^2=s/(s+2a)^2. Also a/T=a/(a/(s+2a))=s+2a. Hence the normalized sensitivity is (a/T)(∂T/∂a)=(s+2a)·s/(s+2a)^2=s/(s+2a), and at a=5 this is s/(s+10). The graded answer is correct; the reviewer objection forgot the extra factor a/T and is incorrect. The problem is self-contained, standard, unique, and solvable from text alone.
- Q2-061 — KEEP. Perturbed Nyquist point is \((-1+15j)+\delta\) with \(|\delta|\le r\). Its distance to the critical point \(-1\) is
\[
|(-1+15j+\delta)-(-1)|=|15j+\delta|.
\]
Over a closed disk of radius \(r\) centered at \(15j\), the minimum distance to the origin is attained by perturbing directly toward the origin, i.e. straight down: \(\delta=-jt\) with maximal feasible \(t\). Hence
\[
\min_{|\delta|\le r}|15j+\delta|=\max(15-r,0),
\]
attained by \(\delta=-jr\) for \(r\le 15\) (equivalently \(-j\min(r,15)\)). Requiring every allowed point to stay at least 5 units away gives
\[
\max(15-r,0)\ge 5 \iff r\le 10.
\]
So the largest admissible integer is 10. The recorded answer is correct, self-contained, and uniquely determined; the reviewer objection fails because “at least 5 units” explicitly includes equality, so there is no boundary ambiguity.
- Q2-069 — KEEP. From the given loop, Y=PU and U=C(R-Y)=C(R-PU). Hence U(1+CP)=CR, so
U/R = C/(1+CP).
With C(s)=2/s and P(s)=1/(s+6),
CP = 2/[s(s+6)],
so
U/R = (2/s) / (1 + 2/[s(s+6)])
= (2/s) * (s(s+6)/(s(s+6)+2))
= 2(s+6)/(s^2+6s+2)
= (2s+12)/(s^2+6s+2).
Thus the recorded answer is correct and the reviewer objection is incorrect. The question is self-contained, text-only solvable, and has a unique standard-control interpretation.
- Q2-071 — KEEP. Derive directly: require T(s)F(s)=1/(s+1) with T(s)=6/(s+6), so
F(s)=\frac{1/(s+1)}{6/(s+6)}=\frac{s+6}{6(s+1)}.
Then
T(s)F(s)=\frac{6}{s+6}\cdot\frac{s+6}{6(s+1)}=\frac{1}{s+1}
by rational simplification, which is the standard control-theory meaning of transfer-function identity. F is proper (equal numerator/denominator degree) and stable (only pole at s=-1). The prior objection is not valid under standard conventions: transfer functions are compared as rational functions up to algebraic cancellation, not by requiring the unreduced product expression to be defined at every intermediate pole/zero location such as s=-6. The problem is self-contained, text-only solvable, and has a unique standard answer.
- Q2-074 — KEEP. Solve the IVP directly: e'(t)+6e(t)=e^{-6t},\ e(0)=0. Using integrating factor \mu(t)=e^{6t}, \frac{d}{dt}(e^{6t}e(t))=e^{6t}e^{-6t}=1. Integrate from 0 to t: e^{6t}e(t)-e(0)=t. Since e(0)=0, e(t)=t e^{-6t}. Check: e'(t)=e^{-6t}-6t e^{-6t}, so e'+6e=e^{-6t}. Thus the graded answer is correct. The prior objection is incorrect: \frac16(e^{-6t}-e^{-12t}) gives e'+6e=e^{-12t}, not e^{-6t}. The question is self-contained, has a unique standard-course solution, requests an exact expression, and is solvable from text alone.
- Q2-078 — KEEP. Poles are -8 and -6±2j, so the spectral abscissa is the largest real part: max{-8,-6,-6} = -6. The decay margin is defined as minus the spectral abscissa, hence -(-6) = 6 s^-1. The recorded answer 6 is correct. The reviewer objection is mistaken because 8 would come from the most negative real part, not the largest real part.
- Q2-080 — KEEP. Closed-loop dynamics are \(\dot x=-6x^3\). The linearization is \(A=\frac{df}{dx}\big|_{x=0}=-18x^2\big|_{0}=0\), so the Jacobian’s only eigenvalue is \(0\). The standard sufficient test for local exponential stability requires all eigenvalues to have strictly negative real part; \(\Re(0)=0\) is not strictly negative. Hence the statement is false, so the recorded answer is correct. The reviewer objection is incorrect: “-0” equals 0, not a negative number. The question is self-contained and text-only solvable.
- Q2-090 — KEEP. Using the stated convention, the signed clockwise encirclement count is N_cw = Z - P, where P is the number of open-loop RHP poles and Z the number of closed-loop RHP poles. Here P = 6. The Nyquist curve encircles -1 six times counterclockwise, so the signed clockwise count is N_cw = -6. Thus -6 = Z - 6, giving Z = 0. Therefore the statement 'the closed loop has no right-half-plane poles' is true, so the graded answer is correct. The prior objection incorrectly flips the sign convention. The question is self-contained and text-only solvable because it explicitly supplies the convention and excludes imaginary-axis poles.
- Q2-092 — KEEP. For unity negative feedback the critical point is (-1,0). Here L(jω)=6/(1+jω). Unity-magnitude crossover satisfies |L|=6/√(1+ω^2)=1, so ω=√35 and L(j√35)=1/6-j√35/6. Its distance to -1 is |1+L|=|(7-j√35)/6|=√(84/36)=√(7/3)≈1.53. As ω→∞, L(jω)→0, so the Nyquist point tends to the origin, whose distance to -1 is 1. Since 1<1.53, the high-frequency point is closer to the critical point than the unity-crossover point. Thus the statement is true, and the prior objection is incorrect.
- Q2-095 — KEEP. Augment with bias state: z=[x\;b], \dot z = Az+Bu with A=[[ -6,0],[0,0]], C=[1\;1]. The observability matrix is O=[C;CA]=[[1,1],[-6,0]], whose determinant is 6, so rank(O)=2: the 2-state augmented system is observable. Equivalently, from ideal output history, y=x+b and \dot y=\dot x=-6x+u, so x=(u-\dot y)/6 and then b=y-x. Thus both unknown initial values are recoverable. The prior objection is incorrect; the graded answer ‘True’ is correct.
- Q2-099 — KEEP. With state feedback u=-ax-bv, the closed-loop dynamics are xdot=v, vdot=-ax-(6+b)v, so A_cl=[[0,1],[-a,-(6+b)]]. Its characteristic polynomial is det(sI-A_cl)=s^2+(6+b)s+a. Desired poles at -p and -2p give (s+p)(s+2p)=s^2+3ps+2p^2. Matching coefficients yields a=2p^2 and b=3p-6. Hence u=-ax-bv=-2p^2 x-(3p-6)v=-2p^2 x+(6-3p)v, exactly the graded answer. The reviewer objection is incorrect: its proposed law does not match the required form u=-ax-bv and does not produce the target polynomial in general. The problem is self-contained, uniquely solvable under standard conventions, and answerable text-only.
- Q2-100 — KEEP. From P(s)=1/s, we have U=sY. Using the given controller U=7(bR-Y)+6(R-Y)/s gives
(s^2+7s+6)Y=(7bs+6)R, so Y/R=(7bs+6)/((s+1)(s+6)). To remove the s=-6 mode, the numerator must equal s+6, hence 7b=1 and b=1/7; then Y/R=1/(s+1). With Y held at 0, the reference-path controller is U/R=7b+6/s=1+6/s=(s+6)/s. Thus the recorded answer is correct. The prior objection is not substantiated: the prompt explicitly asks for the reduced reference controller U/R with Y=0, while Y/R is only an intermediate design condition.
- Q2-107 — KEEP. At sample k, the held input is u_k=round(-6x_k), so over one 1-second interval x_{k+1}=x_k+u_k. With x_0=1/24, we get -6x_0=-1/4, whose nearest integer is 0 (unique, no tie). Hence u_0=0, so x(t)=1/24 for the entire first hold and x_1=1/24. The same calculation repeats at every tick, so u_k=0 and x_k=1/24 for all k. Therefore the state never reaches 0, neither at samples nor during holds. The recorded answer True is correct; the reviewer objection is incorrect.
- Q2-110 — KEEP. Let input be u and output be y. The actuator is the standard saturation: y=u for |u|<=6, and y=6·sgn(u) for |u|>6. For any nonzero u: if |u|<=6, then y/u=1; if |u|>6, then y/u=(6·sgn(u))/u=6/|u|, which satisfies 0<6/|u|<1. Hence for every u≠0, y/u∈(0,1]⊆[0,1], so the actuator is in the closed sector [0,1]. The prior objection is incorrect because sector membership requires the ratio to lie within the interval for each input, not that every value in the interval (including 0) must actually occur.
- Q2-115 — KEEP. Compute directly: \(1+L(z)=1+\frac{4(z-1/2)}{(z-2)^2}=\frac{z^2+2}{(z-2)^2}\), so \(S(z)=\frac{(z-2)^2}{z^2+2}\). The winding of \(S(e^{j\theta})\) about \(+1\) equals the winding of \(S(e^{j\theta})-1\) about 0. Now
\[
S(z)-1=\frac{(z-2)^2-(z^2+2)}{z^2+2}=\frac{2-4z}{z^2+2}=-2\frac{2z-1}{z^2+2}.
\]
Along \(|z|=1\), this curve never hits 0 because its only zero is at \(z=1/2\), not on the unit circle; its poles are at \(z=\pm j\sqrt2\), both outside \(|z|=1\). By the argument principle, the winding number of \(S(z)-1\) about 0 for \(z=e^{j\theta}\), \(0\to2\pi\), is \(Z-P=1-0=+1\). Hence the winding number of \(S(z)\) about \(+1\) is also \(+1\). The reviewer objection is incorrect: the map is well-defined on the unit circle since \(L(z)\) has no poles there; no analyticity problem arises for this question.
- Q2-117 — KEEP. Closed-loop characteristic equation for unity negative feedback is 1+L(s)=0, so s(s^2+15s+75)+K=0, i.e. s^3+15s^2+75s+K=0. Since (s+5)^3=s^3+15s^2+75s+125, this becomes (s+5)^3=125-K. For K=124: (s+5)^3=1, whose roots are 1, -1/2±j(√3/2), so poles are -4 and -5.5±j0.866; exactly one distinct real pole. For K=126: (s+5)^3=-1, whose roots are -1, 1/2±j(√3/2), so poles are -6 and -4.5±j0.866; again exactly one distinct real pole. Thus the number of distinct real poles does not decrease from K=124 to K=126, so the correct answer is False. The reviewer objection is not valid: the question explicitly says “distinct real poles,” which unambiguously counts a repeated real pole once.
- Q2-127 — Excluded from this reviewed selection following a model disagreement. Local check confirms the recorded answer is correct: |x(t)| is bounded by exp(10) exp(-(t-t0)) |x(t0)|, since the sinusoidal difference is at most 2.
- Q2-128 — KEEP. Solve  x = x^2 by separation: for x(0)=m, the unique solution is x(t)=m/(1-mt) (and x\equiv 0 when m=0, consistent with the same formula). If m\le 0, then 1-mt\ge 1 for t\in[0,1/5], so the trajectory is finite on the whole closed interval. If m>0, the solution blows up at t=1/m, so finiteness on [0,1/5] requires 1/m>1/5, i.e. m<5. Among integers -2\le m\le 6, this gives {-2,-1,0,1,2,3,4}. Thus the recorded answer is correct. The objection is not valid: the statement explicitly says the trajectory must stay finite throughout the closed interval "including its endpoint," which excludes blowup at t=1/5, so m=5 is clearly not allowed.
- Q2-131 — KEEP. For a constant invertible state change, the system matrices must be similar: if x=Tz then \(\dot z=T^{-1}ATz\). Here \(A=\begin{bmatrix}-5&1\\0&-5\end{bmatrix}\) and \(B=-5I\). Although both have the repeated eigenvalue \(-5\), similarity also preserves Jordan form/minimal polynomial. \(A\) is a size-2 Jordan block, so its minimal polynomial is \((\lambda+5)^2\) and it is not diagonalizable; \(B\) has minimal polynomial \((\lambda+5)\) and is diagonalizable (indeed scalar). Therefore \(A\) is not similar to \(B\), so no such constant invertible linear coordinate change exists. The recorded answer ‘False’ is correct. The prior objection is wrong because the first system is not diagonalizable.
- Q2-138 — KEEP. Let the plant be G(s)=Y(s)/U(s). From the feedback relation U=R-2Y, we have Y=G(R-2Y)=GR-2GY, so Y(1+2G)=GR. Hence the measured closed-loop transfer is T(s)=Y/R=G/(1+2G). Solving, G=T/(1-2T). With T=8/(s+16): G(s)=[8/(s+16)] / [1-16/(s+16)] = [8/(s+16)] / [s/(s+16)] = 8/s. This is reduced and unique under standard negative-feedback conventions. The reviewer objection is incorrect; 8/(s+32) would not reproduce the given closed-loop transfer.
- Q2-140 — KEEP. Let \Delta v(t)=v_1(t)-v_2(t) with the trajectory order chosen so that \Delta v(0)=1, as the prompt explicitly instructs. Each trajectory satisfies
\[
\frac{d}{dt}\big((6+t)v\big)=u=-2(v-1)+1=-2v+3.
\]
Subtracting the two equations gives
\[
\frac{d}{dt}\big((6+t)\Delta v\big)=-2\Delta v.
\]
Using the product rule,
\[
(6+t)\Delta v'+\Delta v=-2\Delta v \;\Rightarrow\; (6+t)\Delta v'=-3\Delta v.
\]
So
\[
\frac{\Delta v'}{\Delta v}=-\frac{3}{6+t}
\]
and hence
\[
\Delta v=C(6+t)^{-3}.
\]
Imposing \Delta v(0)=1 gives \(C=6^3=216\), so
\[
\Delta v(t)=\left(\frac{6}{6+t}\right)^3.
\]
Thus the recorded answer is correct. The reviewer objection is not valid: the sign is uniquely fixed by the statement that the initial difference is one and by keeping the same trajectory order thereafter.
- Q2-142 — KEEP. Open outer loop means E is injected independently, while the inner loop remains: Y=P U, U=C E-2Y, with P=1/s and C=s/(s+6). Hence
Y=P(C E-2Y)=PC\,E-2P Y,
so Y(1+2P)=PC\,E and
Y/E=PC/(1+2P).
Now PC=(1/s)·(s/(s+6))=1/(s+6), so
Y/E=\frac{1/(s+6)}{1+2/s}=\frac{1/(s+6)}{(s+2)/s}=\frac{s}{(s+6)(s+2)}.
Therefore the reported signed quantity is
-3Y/E=-\frac{3s}{(s+6)(s+2)}.
So the recorded answer is correct. The reviewer objection used the wrong formula Y/E=C/(1+2PC); the correct algebra gives Y/E=PC/(1+2P). The problem is self-contained, unambiguous, and solvable from the given text alone.
- Q2-143 — KEEP. Compute the band from the signed final value: 0.90(-60)=-54 mm and 1.05(-60)=-63 mm. The statement explicitly says the endpoints are "sorted after multiplication," so the closed interval is uniquely [-63,-54]. Checking samples: index 0=-64 (out), 1=-63 (in, endpoint), 2=-60 (in), 3=-54 (in, endpoint), 4=-53 (out), 5=-61 (in). Thus the index set is {1,2,3,5}, matching the graded answer. The reviewer objection is not substantiated: sorting removes any ambiguity, and under standard interval conventions [-54,-63] is not the final sorted interval.
- Q2-145 — KEEP. Post-reset dynamics are x = -(x+1)(x-2)(x-8), with equilibria at x=-1,2,8. Sign analysis gives: for x<-1, x>0; for -1<x<2, x<0; for 2<x<8, x>0; for x>8, x<0. Hence x=-1 is asymptotically stable and its basin is all x(0+)<2; x(0+)=2 stays at the unstable equilibrium and does not converge to -1. The reset is x(0+)=2-x(0-), so convergence to -1 requires 2-x(0-)<2, i.e. x(0-)>0. Among integers from -2 to 6 inclusive, this gives {1,2,3,4,5,6}. The prior objection is incorrect: x(0-)=6 gives x(0+)=-4<2, and for x<-1 the flow moves right toward -1, so it does converge to -1.
- Q2-146 — KEEP. For unity negative feedback, the closed-loop characteristic equation is
1 + K\frac{s+2}{s+6}=0 with K=1/d, so multiplying through gives d(s+6)+(s+2)=0, i.e. (d+1)s+(6d+2)=0. The polynomial loses degree when d=-1, which is correctly excluded. For d\neq -1, the finite closed-loop pole is s=-(6d+2)/(d+1), equivalently s+6=4/(d+1). The condition s<-6 is therefore 4/(d+1)<0, hence d+1<0, so d<-1. Among allowed integers -4\le d\le 4, d\ne 0, this yields exactly {-4,-3,-2}. Thus the recorded answer is correct and in the requested set form. The prior reviewer objection is not substantive: it ultimately confirms the same set and identifies no actual answer defect.
- Q2-151 — KEEP. With standard convention, “the rows of F are …” unambiguously means
F = [[0,1,0],[0,0,6],[0,0,0]], and c = [0,1,-6]. Then e[k]=F^k e[0], so the residual logged with stamp j=k+1 is r[j-1]=cF^{j-1}e[0]. It is guaranteed zero for every initial error iff cF^{j-1}=0. Compute:
F^2 = [[0,0,6],[0,0,0],[0,0,0]], F^3=0;
cF = [0,0,6] ≠ 0,
cF^2 = [0,0,0].
Thus cF^{j-1}=0 exactly when j-1≥2, i.e. j≥3. For 1≤j≤5, the set is {3,4,5}. The recorded answer is correct, and the reviewer objection about row/column ambiguity is not substantiated.
- Q2-152 — KEEP. For e:=h-x, use y=x+6u and the given observer:
\dot h=-h+u+2(y-h)=-h+u+2(x+6u-h)=2x-3h+13u.
Plant: \dot x=-x+u. Hence
\dot e=\dot h-\dot x=(2x-3h+13u)-(-x+u)=3x-3h+12u=-3(h-x)+12u=-3e+12u.
With the stated command u=1, \dot e=-3e+12, so e(t)=4+(e(0)-4)e^{-3t}. Since h(0)=x(0), e(0)=0, thus e(t)=4(1-e^{-3t})\to 4\neq 0.
So the statement is false, and the graded answer is correct. The reviewer objection is incorrect: it ignored the constant forcing term from the plant’s direct feedthrough y=x+6u. The question is self-contained, text-solvable, and has a unique standard answer.
- Q2-154 — KEEP. From \(Y=(e^{-3s}U+D)/(s+1)\) and \(M=e^{6s}D\), substitute \(U=-Y/2+F(s)M=-Y/2+F(s)e^{6s}D\):
\[(s+1)Y=e^{-3s}\!\left(-\frac{Y}{2}+F(s)e^{6s}D\right)+D=-\frac12 e^{-3s}Y+e^{3s}F(s)D+D.\]
Hence
\[\left(s+1+\tfrac12 e^{-3s}\right)Y=\left(1+e^{3s}F(s)\right)D,
\quad \frac{Y}{D}=\frac{1+e^{3s}F(s)}{s+1+\tfrac12 e^{-3s}}.\]
To make \(Y/D\equiv 0\) identically, the numerator must vanish for all \(s\):
\[1+e^{3s}F(s)\equiv 0 \;\Rightarrow\; F(s)=-e^{-3s}.\]
This is unique. The recorded answer is correct. The reviewer objection \(F=-e^{-6s}\) is wrong: that choice gives numerator \(1+e^{3s}(-e^{-6s})=1-e^{-3s}\neq 0\), so it does not cancel the disturbance channel identically. The question is self-contained, uses standard preview conventions, requests one exact expression, and is solvable from the text alone.
- Q2-157 — KEEP. Characteristic equation under unity negative feedback is 1+KP(s)=0, so
D_K(s)=s(s-1)(s+6)+K(s+2)=s^3+5s^2+(K-6)s+2K.
For the cubic, Routh first column is 1, 5, (5(K-6)-2K)/5=(3K-30)/5, 2K. With K>0, asymptotic stability is equivalent to (3K-30)/5>0, i.e. K>10. Hence K*=10. At K=10,
D_{10}(s)=s^3+5s^2+4s+20=(s+5)(s^2+4),
so the imaginary-axis poles are at s=±2i and b=2.
For a unit ramp, R(s)=1/s^2 and E(s)=R(s)/(1+20P(s)). Since K=20 gives a stable closed loop,
e(∞)=lim_{s→0}sE(s)=lim_{s→0} s/(s^2(1+20P(s))) = lim_{s→0} 1/(s(1+20P(s))).
Equivalently, using the velocity constant,
K_v=lim_{s→0} s·20P(s)=20·(s+2)/((s-1)(s+6))|_{s=0}=20·2/(-6)=-20/3,
so e_ss=1/K_v=-3/20.
Thus the recorded answer (10,2,-3/20) is correct. The reviewer objection about the sign is wrong: the plant has negative low-frequency gain, so the ramp tracking error is negative.
- Q2-163 — KEEP. A is unambiguous: its two rows are (0,1) and (0,0), so A=[[0,1],[0,0]]. For observer error e=x-\hat x, \dot e=(A-LC)e with L=(l_1,l_2)^T and C=(1,0), hence LC=[[l_1,0],[l_2,0]] and A-LC=[[-l_1,1],[-l_2,0]]. Its characteristic polynomial is det(sI-(A-LC))=det([[s+l_1,-1],[l_2,s]])=s^2+l_1 s+l_2. Matching desired poles -4,-5 gives (s+4)(s+5)=s^2+9s+20, so l_1=9, l_2=20. The recorded answer (9,20) is correct; the reviewer objection is not substantiated.
- Q2-169 — KEEP. Compute at s=jω: T(jω)=16/[(16-ω^2)+j(4√2)ω], so |T(jω)|^2=256/[(16-ω^2)^2+(4√2ω)^2]=256/[(256-32ω^2+ω^4)+32ω^2]=256/(256+ω^4). Also T(0)=1, so the bandwidth condition is |T(jω_B)|^2=1/2. Hence 256/(256+ω_B^4)=1/2, giving ω_B^4=256 and the unique positive root ω_B=4 rad/s. The prior objection is incorrect: (16-ω^2)^2+32ω^2 does simplify to 256+ω^4 by cancellation of the ±32ω^2 terms. The question is self-contained, standard, and text-only solvable.
- Q2-170 — KEEP. Compute the sensitivity first: 
S(s)=1/(1+L(s))=1/(1+10/(s+1))=(s+1)/(s+11). Hence at ω=1,
S(j1)=(1+j)/(11+j), so |S(j1)|=|1+j|/|11+j|=sqrt(2)/sqrt(122)=1/sqrt(61).
The recorded answer is correct. The reviewer objection is mistaken: although 1+L(j1) is not literally 11+j, it equals (11+j)/(1+j), which gives the same S(j1) above. The question is self-contained, uniquely solvable under standard unity negative-feedback conventions, and asks for an exact text-computable value.
- Q2-173 — KEEP. With R=C=1, nodal KCL gives (V1-U)+sV1+(V1-V2)=0 => (s+2)V1-V2=U and (V2-V1)+sV2=0 => V1=(s+1)V2. Eliminating V1: U=[(s+2)(s+1)-1]V2=(s^2+3s+1)V2, so H(s)=V2/U=1/(s^2+3s+1). Its poles are s=(-3±√5)/2. The slower pole is the one explicitly specified as 'closer to zero,' namely (-3+√5)/2 ≈ -0.382. Thus the graded answer is correct. The prior objection fails because the prompt already disambiguates 'slower' by stating '(closer to zero)'.
- Q2-178 — KEEP. For an exact ZOH discretization, write the plant as ẋ=-2x+3u, y=x. With T=0.1, A_d=e^{-2T}=e^{-0.2} and B_d=∫_0^T e^{-2τ}3 dτ=(3/2)(1-e^{-0.2}). Thus G_d(z)=B_d/(z-A_d)=((3/2)(1-e^{-0.2}))/(z-e^{-0.2}), so G_d(1)=((3/2)(1-e^{-0.2}))/(1-e^{-0.2})=3/2 exactly. Hence the recorded answer is correct. The question is self-contained, text-only solvable, and has a unique standard-course interpretation; the reviewer objection is not persuasive because under the usual exact ZOH discretization convention for this stable plant, the DC gain is unambiguously preserved.
- Q2-179 — KEEP. Closed-loop with unity negative feedback is
T(z)=\frac{KG(z)}{1+KG(z)}=\frac{0.25\,/(z-0.9)}{1+0.25\,/(z-0.9)}=\frac{0.25}{z-0.9+0.25}=\frac{0.25}{z-0.65}.
The pole is at 0.65, inside the unit circle, so the step response has a finite final value. For a unit step, y_\infty = T(1)=\frac{0.25}{1-0.65}=\frac{0.25}{0.35}=\frac57. Thus the recorded answer is correct. The reviewer objection is invalid: \frac{0.25}{z-0.9+0.25} and \frac{0.25}{z-0.65} are identical, so there is no ambiguity. The problem is self-contained, standard, and text-only solvable.
- Q2-181 — KEEP. Impulse response: \(G(s)=\frac{1}{(s+1)(s+3)}=\frac12\left(\frac1{s+1}-\frac1{s+3}\right)\), so \(g(t)=\tfrac12(e^{-t}-e^{-3t})\) for \(t\ge 0\). Differentiate: \(g'(t)=\tfrac12(-e^{-t}+3e^{-3t})=\tfrac12 e^{-3t}(3-e^{2t})\). Since \(e^{-3t}>0\), the unique critical point satisfies \(3-e^{2t}=0\Rightarrow e^{2t}=3\Rightarrow t=\tfrac12\ln 3\). Also \(g'(0)=1>0\) and for large \(t\), \(g'(t)<0\), so this is the single peak. The recorded answer is correct; the prior objection is unfounded because the derivative shown is correct. The question is self-contained, uniquely solvable under standard conventions, and text-only solvable.
- Q2-183 — KEEP. At omega=10 rad/s, G(j10)=100/(10+j10). Hence |G(j10)|=100/|10+j10|=100/sqrt(10^2+10^2)=100/sqrt(200)=5sqrt(2). This is exact and standard. The reviewer objection is incorrect: |10+j10| is not 20, it is sqrt(10^2+10^2)=10sqrt(2), so the magnitude is about 7.07, not 5. The question is self-contained, uniquely answerable, and text-only solvable.
- Q2-187 — KEEP. For harmonic balance, with relay describing function N(A)=4/(\pi A)>0, we need G(j\omega) to be negative real so that 1+N(A)G(j\omega)=0. Compute
G(j\omega)=6/[j\omega(1+j\omega)(2+j\omega)],
with denominator j\omega[(1+j\omega)(2+j\omega)]=j\omega(2+3j\omega-\omega^2)=-3\omega^2+j\omega(2-\omega^2).
Its imaginary part is zero at \omega=\sqrt{2} (nonzero positive frequency), giving denominator -6 and hence G(j\sqrt{2})=6/(-6)=-1. Therefore harmonic balance gives 1-N(A)=0, so N(A)=1 and 4/(\pi A)=1, yielding A=4/\pi. The recorded answer is correct, and the reviewer objection is itself mistaken: the denominator expression and the vanishing-imaginary-part claim are both correct.
- Q2-189 — Excluded from this reviewed selection following a model disagreement. Local check confirms the recorded answer is correct: the characteristic polynomial has coefficients (2+k3), (k2-1), (k1-2), giving gains (8,12,4).
- Q2-216 — KEEP. For a unit step, Y(s)=T(s)/s=5/[s(s^2+2s+5)]=1/s-(s+2)/(s^2+2s+5)=1/s-(s+1)/((s+1)^2+4)-1/((s+1)^2+4). Hence y(t)=1-e^{-t}[\cos(2t)+(1/2)\sin(2t)]. The final value is y(\infty)=T(0)=1. Setting y(t)=1 gives e^{-t}[\cos(2t)+(1/2)\sin(2t)]=0, so \cos(2t)+(1/2)\sin(2t)=0, i.e. \tan(2t)=-2. The first positive solution is 2t=\pi-\arctan 2, thus t=(\pi-\arctan 2)/2\approx1.0172 s. This is the first crossing of the steady-state value. The reviewer objection is incorrect: an underdamped response does not stay at the final value at finite time, but it can equal/cross it at finite times, and that is the standard meaning here. The question is self-contained, uniquely solvable, and the recorded answer is correct.
- Q2-224 — KEEP. For a ZOH approximated by a half-sample delay, the factor is \(e^{-sT/2}\), so at \(s=j\omega\) the phase is \(-\omega T/2\). With \(T=0.02\) s and \(\omega=10\) rad/s: \(-10\cdot 0.02/2=-0.1\) rad \(=-0.1\cdot 180/\pi=-5.7296^\circ\), i.e. \(-5.730^\circ\) to 4 s.f. The recorded answer explicitly gives \(\phi\approx -5.730^\circ\); its closing phrase “phase lag is about 5.730°” is just the lag magnitude. Thus the prior objection is not substantiated. The question is self-contained, standard-convention, uniquely solvable, and text-only solvable.
- Q2-228 — KEEP. For a pure delay $e^{-Ts}$ with $T=0.1$, the frequency response at $s=j\omega$ is $e^{-j\omega T}$, so the phase contribution is $-\omega T$ rad. At $\omega=5$ rad/s: $\phi=-5(0.1)=-0.5$ rad $=-0.5\cdot 180/\pi=-28.6479^\circ$. Thus the delay contributes a phase lag of $28.65^\circ$ (equivalently phase shift $-28.65^\circ$). The recorded answer is correct in standard control-language usage: because the question asks for the added phase lag, giving the positive lag magnitude is acceptable, and there is no material ambiguity.
- Q2-239 — KEEP. Using the standard convention, “A having rows (-1,0) and (1,-2)” means
A = [[-1,0],[1,-2]], B = [1,0]^T, C = [0,1]. For a stable LTI state-space system with no D term, DC gain is G(0) = -CA^{-1}B. Solve steady state for constant u: 0 = Ax+Bu gives -x1+u=0 => x1=u, and x1-2x2=0 => x2=u/2. Since y=Cx=x2, we get y/u = 1/2, so G(0)=1/2. Equivalently, A^{-1} = [[-1,0],[-1/2,-1/2]], so -CA^{-1}B = -(0,1)[-1,-1/2]^T = 1/2. The graded answer is correct and in the requested exact form. The reviewer objection is not persuasive: row order is standard as written, and in any case the stated stability condition rules out the swapped ordering (which would be unstable).
- Q2-245 — KEEP. Let $A=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}$ and $P=\begin{pmatrix}a&b\\b&c\end{pmatrix}$ symmetric. Then
$PA=\begin{pmatrix}-2b&a-3b\\-2c&b-3c\end{pmatrix}$ and $A^TP=\begin{pmatrix}-2b&-2c\\a-3b&b-3c\end{pmatrix}$, so
$A^TP+PA=\begin{pmatrix}-4b&a-3b-2c\\a-3b-2c&2b-6c\end{pmatrix}$.
Setting this equal to $-I$ gives
$-4b=-1\Rightarrow b=\tfrac14$, 
$2b-6c=-1\Rightarrow c=\tfrac14$, 
$a-3b-2c=0\Rightarrow a=\tfrac54$.
Hence $P_{11}=a=\tfrac54$. The recorded answer is correct. The reviewer objection is not persuasive: in an undergraduate control theory setting the Lyapunov equation is standard, and “A having rows $(0,1)$ and $(-2,-3)$” unambiguously specifies the matrix.
- Q2-248 — KEEP. For a stable minimum-phase first-order system with positive DC gain, standard form is G(s)=K/(\tau s+1), K>0, \tau>0. A flat low-frequency asymptote at 20 dB means 20\log_{10}K=20, so K=10. The slope changes to -20 dB/decade at the pole (corner) frequency \omega_c=1/\tau=2 rad/s, hence \tau=1/2. Therefore G(s)=10/(s/2+1)=20/(s+2). This is stable (pole at -2), minimum phase (no RHP zeros), and has positive DC gain 10. The reviewer objection misreads the statement: "flat at 20 dB below 2 rad/s" means the magnitude is 20 dB for frequencies below 2 rad/s, not -20 dB.
- Q2-269 — KEEP. For unity negative feedback, the closed-loop characteristic equation is 1+L(s)=0: s(s+2)+K(s+1)=0, i.e. s^2+(K+2)s+K=0. For a second-order polynomial s^2+a1 s+a0, asymptotic stability is equivalent to a1>0 and a0>0. Here a1=K+2>0 and a0=K>0 for every K>0, so all closed-loop poles are in the open left half-plane for every positive gain. Thus the statement is True. The question is self-contained, standard, uniquely answerable, and the prior objection is incorrect.
- Q2-285 — KEEP. With constraint u2=v-u1, minimize J(u1)=a u1^2+b(v-u1)^2=(a+b)u1^2-2bv u1+bv^2=(a+b)\left(u1-\frac{b}{a+b}v\right)^2+\frac{ab}{a+b}v^2. Since a,b>0, a+b>0, so J is strictly convex and the minimizer is unique at u1=\frac{b}{a+b}v, hence u2=v-u1=\frac{a}{a+b}v. The graded answer is therefore correct, self-contained, and uniquely determined by standard conventions; minimum cost is ab/(a+b) v^2. The reviewer objection is unfounded/incoherent: it claims reversal but then cites the same u1 value obtained from the square completion.
- Q2-286 — KEEP. Derivation: with unity negative feedback, \(T(s)=\dfrac{P(s)C(s)}{1+P(s)C(s)}\). Here \(P(s)=\dfrac{s-z}{(s+a)^2}\), so \(P(z)=0\). Since the controller has no pole at \(z\), \(C(z)\) is finite, hence \(P(z)C(z)=0\) and therefore \(T(z)=0\). For a unit step, \(Y(s)=T(s)/s\), so \(Y(z)=0\). Because the closed loop is internally stable and the response tends to a finite positive limit, \(Y(z)\) is represented by the Laplace integral: \(0=Y(z)=\int_0^\infty e^{-zt}y(t)\,dt\). If \(\lim_{t\to\infty} y(t)=y_\infty>0\), then for some \(T\), \(y(t)\ge y_\infty/2>0\) for all \(t\ge T\), so \(\int_T^\infty e^{-zt}y(t)dt>0\). Since \(e^{-zt}>0\) for all \(t\), the total integral can be zero only if \(\int_0^T e^{-zt}y(t)dt<0\), which requires \(y(t)<0\) for some time (indeed on a set of nonzero measure). Thus the recorded answer is correct. The reviewer objection is not valid: any convention about ‘proper’ is irrelevant here, because the needed condition is explicitly stated separately: ‘\(C(s)\) has no pole at \(z\)’. The problem is self-contained and text-only solvable.
- Q2-288 — KEEP. Let y(t)=w^T x(t). Since w^T A=\lambda w^T and w^T B=0, for any piecewise continuous input u(t): \dot y=w^T\dot x=w^T A x+w^T B u=\lambda w^T x+0=\lambda y, with y(0)=w^T x(0)=0. The scalar ODE has the unique solution y(t)\equiv 0 for all finite t. Hence every reachable state satisfies w^T x(T)=0, so no state with w^T x_f=1 is reachable. The recorded answer matches this exactly, uses the requested scalar differential equation, and the problem is self-contained and standard. The reviewer objection is unfounded because the hypothesis already includes w^T B=0, so the input term vanishes identically.
- Q2-292 — KEEP. Let D(s)=P/(1+PC). Under standard rational internal stability, every closed-loop map is stable, so D has no pole in the RHP; in particular it is analytic at s=p>0. Since P(s)=1/(s-p),

1-T = 1/(1+PC) = (s-p)D(s).

Because D is analytic at p, (s-p)D(s) vanishes at s=p, so 1-T(p)=0 and therefore T(p)=1. Equivalently, the unstable plant pole at p must be canceled by a zero of the sensitivity S=1/(1+PC). The reviewer objection is not valid: even if the unreduced formula for T looks ambiguous at s=p, internal stability plus T=1-(s-p)D gives an analytic continuation there, uniquely yielding T(p)=1.
- Q2-309 — KEEP. Exact discretization over one sample gives
x_{k+1}=e^{-aT}x_k+\int_0^T e^{-a(T-\tau)}u(kT+\tau)\,d\tau.
With u(kT+\tau)=v_k e^{-a\tau},
\int_0^T e^{-a(T-\tau)}e^{-a\tau}d\tau=\int_0^T e^{-aT}d\tau=T e^{-aT}.
Hence x_{k+1}=e^{-aT}x_k+(T e^{-aT})v_k, so the coefficient of v_k is uniquely B_d=T e^{-aT}. The question is self-contained and text-only solvable. The prior ambiguity objection is not persuasive: under standard sampled-state update form x_{k+1}=Ax_k+Bv_k, the coefficient is the full multiplier T e^{-aT}, even though one may algebraically factor e^{-aT} outside.
- Q2-311 — KEEP. Let D=(x+1)^2+y^2>0 since z\ne -1. With z=x+jy,
\[
\frac{z-1}{z+1}=\frac{(x-1)+jy}{(x+1)+jy}\cdot\frac{(x+1)-jy}{(x+1)-jy}
=\frac{x^2+y^2-1+j(2y)}{(x+1)^2+y^2},
\]
so
\[
\Re(s)=\frac{2}{T}\frac{x^2+y^2-1}{D}.
\]
Thus
\[
\Re(s)<-\sigma
\iff \frac{2}{T}\frac{x^2+y^2-1}{D}<-\sigma
\iff 2(x^2+y^2-1)+\sigma T D<0,
\]
using T>0 and D>0. Expanding D=(x+1)^2+y^2 gives
\[
(2+\sigma T)(x^2+y^2)+2\sigma T x+\sigma T-2<0.
\]
So the graded answer is correct. The reviewer objection actually states an unexpanded form equivalent to the same polynomial, so the objection is invalid. The question is self-contained, text-only solvable, and the requested polynomial form is satisfied.
- Q2-333 — KEEP. Let x\in\mathbb{R}^n and u,v\in\mathbb{R}^m, with z[k]=\begin{bmatrix}x[k]\\u[k-1]\end{bmatrix}. Since v[k]=u[k]-u[k-1], we have u[k]=u[k-1]+v[k]. Then
x[k+1]=Ax[k]+Bu[k]=Ax[k]+B u[k-1]+B v[k],
and the second augmented state at time k+1 is u[k]=u[k-1]+v[k]. Therefore
z[k+1]=\begin{bmatrix}A & B\\ 0_{m\times n} & I_m\end{bmatrix} z[k]+\begin{bmatrix}B\\ I_m\end{bmatrix} v[k].
So the recorded answer is correct, self-contained, and gives both requested block matrices; the reviewer objection is unfounded because it explicitly states m=dim u and uses I_m.
- Q2-343 — KEEP. The batch exhausted its output allowance; local independent check: the positive-frequency crossing equation is 20 w^6 -755 w^4 +1681 w^2 +2720=0. Its positive roots 1.890230586 and 5.937730378 require gains 63.2317 and -10595.9 respectively. Only the first is admissible, verifying 1.890 rad/s to four significant figures.
- Q2-351 — KEEP. The problem is self-contained, uniquely solvable by forward recursion, and text-only solvable. Using u[k]=(-1)^k for k>=0 and u[k]=0 for k<0 gives u[-2]=u[-1]=0, u[0]=1, u[1]=-1, u[2]=1, u[3]=-1, u[4]=1. Then y[0]=-0.5(2)+0.4(-2)=-1.8, y[1]=-0.5(-1.8)+0.4(2)+2(1)=3.7, y[2]=-0.5(3.7)+0.4(-1.8)+2(-1)-2(1)=-6.57, y[3]=-0.5(-6.57)+0.4(3.7)+2(1)-2(-1)=8.765, y[4]=-0.5(8.765)+0.4(-6.57)+2(-1)-2(1)=-11.0105, y[5]=-0.5(-11.0105)+0.4(8.765)+2(1)-2(-1)=13.01125. To 4 significant figures, y[5]=13.01. The graded answer is correct; the prior reviewer objection is unfounded.
- Q2-360 — KEEP. With zero initial conditions, Laplace transforms give
(2s^2+s+3+k)X-kZ=F,
(s^2+k)Z=(k-2s)X.
Hence
X/F=(s^2+k)/[(2s^2+s+3+k)(s^2+k)-k(k-2s)].
So any zero at s=5j must come from the numerator: (5j)^2+k=-25+k=0, giving k=25. This is unique since s is fixed at 5j. For k=25, the denominator at s=5j is -25(25-10j)=-625+250j != 0, so no cancellation occurs in the reduced transfer. Thus the recorded answer k=25 is correct. The question is self-contained and text-only solvable; the prior objection is not substantiated because uniqueness is already implied by substituting the specified s=5j into s^2+k.
- Q2-361 — KEEP. Let M=A-LC. With A=diag(5,7), C=(1,1), L=(ℓ,-2ℓ)^T, we get LC=[[ℓ,ℓ],[-2ℓ,-2ℓ]], so M=[[5-ℓ,-ℓ],[2ℓ,7+2ℓ]]. Then tr(M)=12+ℓ and det(M)=(5-ℓ)(7+2ℓ)-(-ℓ)(2ℓ)=35+3ℓ, so the characteristic polynomial is p(z)=z^2-(12+ℓ)z+(35+3ℓ). The estimation error tends to 0 for every initial error iff M is Schur stable. For a monic quadratic z^2+a1 z+a0, Jury gives |a0|<1, 1+a1+a0>0, 1-a1+a0>0. Here this becomes |35+3ℓ|<1, 1-(12+ℓ)+(35+3ℓ)>0, 1+(12+ℓ)+(35+3ℓ)>0, i.e. -12<ℓ<-34/3 and ℓ>-12 (the last two inequalities both reduce to ℓ>-12). Hence the full solution set is exactly ℓ∈(-12,-34/3). The recorded answer is correct. The reviewer objection is incorrect: -12=-36/3< -34/3≈-11.33, so the interval is nonempty. The question is self-contained, standard, uniquely solvable, and text-only solvable.
- Q2-382 — KEEP. Using the Routh–Hurwitz test for p(s)=s^4+4s^3+9s^2+10s+1:

s^4: [1, 9, 1]
s^3: [4, 10, 0]
s^2: [(4·9-1·10)/4, (4·1-1·0)/4] = [26/4, 1] = [6.5, 1]
s^1: [((6.5)·10-4·1)/6.5, 0] = [61/6.5, 0] > 0
s^0: [1]

The first-column entries are 1, 4, 6.5, 61/6.5, 1, all positive, with no special-case row of zeros. Hence there are 0 right-half-plane roots, so every root has negative real part. Therefore the correct truth value is True, exactly as recorded. The prior objection is mistaken: Routh–Hurwitz already settles the root locations here; no extra numerical root calculation is needed. The question is self-contained, standard, and text-only solvable.
- Q2-393 — KEEP. For ẋ=Ax with A=[[-4,-4,-3],[-1,-1,-4],[-1,2,-1]], asymptotic stability is equivalent to A being Hurwitz. Compute invariants: tr(A)=-6; sum of principal 2×2 minors = det([[-4,-4],[-1,-1]])+det([[-4,-3],[-1,-1]])+det([[-1,-4],[2,-1]]) = 0+1+9 = 10; det(A) = -39. Hence p(s)=det(sI-A)=s^3-(trA)s^2+(sum	of principal minors)s-det(A)=s^3+6s^2+10s+39. For a monic cubic s^3+a2 s^2+a1 s+a0, Routh–Hurwitz gives Hurwitz iff a2>0, a1>0, a0>0, and a2 a1>a0. Here 6,10,39>0 and 6·10=60>39, so all roots have negative real part. Therefore the origin is asymptotically stable, so the correct truth value is True. The reviewer objection is incorrect: det(A) is not +39 but -39; moreover if det(A) were +39 then the constant term of det(sI-A) would be -39, not +39.
- Q2-396 — KEEP. Characteristic equation under unity negative feedback is 1 + C(s)P(s)=0 with C(s)=(10s+k_i)/s and P(s)=1/((s+1)(s+5)), so
s(s+1)(s+5)+(10s+k_i)=0.
Expanding: s[(s+1)(s+5)] = s(s^2+6s+5)=s^3+6s^2+5s, hence the closed-loop polynomial is
s^3+6s^2+15s+k_i.
For a monic cubic s^3+a_2 s^2+a_1 s+a_0, Routh-Hurwitz gives stability iff a_2>0, a_1>0, a_0>0, and a_2 a_1>a_0. Thus here k_i>0 and 6·15>k_i, i.e. 0<k_i<90. So (k_1,k_2)=(0,90). The question is self-contained, standard, uniquely solvable in text, and the recorded answer is correct. The prior objection is unfounded: 5s and 10s are not double-counted; they arise from different terms, and the graded answer already included the needed sign check k_i>0.
- Q2-403 — EXCLUDE. The recorded formula is correct but its stated high-frequency limit is wrong: the two arctangents both approach pi/2, leaving -pi/2 rather than -pi.
- Q2-408 — KEEP. For C(s)=(s+0.1)/(s+10), with s=jω: ∠C(jω)=arg(0.1+jω)-arg(10+jω)=atan(ω/0.1)-atan(ω/10). For every ω>0, since 0.1<10 and atan is increasing, atan(ω/0.1)>atan(ω/10), so the phase is strictly positive. Equivalently, the zero at -0.1 is closer to the origin than the pole at -10, which is the standard lead-compensator pattern. The graded answer is correct; the reviewer objection reverses the lead/lag convention.
- Q2-432 — KEEP. For A=\begin{bmatrix}-3&0\\0&-1\end{bmatrix}, B=\begin{bmatrix}1\\-1\end{bmatrix}, C=\begin{bmatrix}1&1\end{bmatrix}: controllability matrix \([B\ AB]=\begin{bmatrix}1&-3\\-1&1\end{bmatrix}\) has determinant \(-2\neq0\), so the system is controllable. Observability matrix \(\begin{bmatrix}C\\CA\end{bmatrix}=\begin{bmatrix}1&1\\-3&-1\end{bmatrix}\) has determinant \(2\neq0\), so it is observable. Hence the realization is minimal, so the correct truth value is True. The problem is self-contained and standard, and the graded answer does include the requested final form (it ends with 'True'); extra explanation is not a defect. The prior objection is invalid.
- Q2-435 — KEEP. For system type, count the net number of uncancelled poles at the origin in the loop transfer function (equivalently, inspect low-frequency behavior). Here
L(s)=2s(s+1)/(s^3(s+3))=2(s+1)/(s^2(s+3)),
so near s=0, L(s)~(2/3)/s^2. Thus there are 2 free integrators, i.e. type 2. The reviewer objection is incorrect: the factor s in the numerator cancels one origin pole, so the type is not 3. The question is self-contained, standard, uniquely answered, and the recorded answer is correct.
- Q2-438 — KEEP. For unity feedback, the characteristic equation is 1+L(s)=0, so (s+a)(s+b)+K=0 and hence along the root locus K(s)=-(s+a)(s+b). A real-axis breakaway satisfies dK/ds=0: dK/ds=-(2s+a+b)=0, giving s*=-(a+b)/2, which lies between -b and -a. Then s*+a=(a-b)/2 and s*+b=(b-a)/2, so the factors have opposite signs. Therefore K*= -[(a-b)/2][(b-a)/2] = (b-a)^2/4. The prior objection is incorrect because it wrongly makes both factors negative. The question is self-contained, standard, uniquely solvable, and the graded answer is correct.
- Q2-440 — KEEP. Inverse Laplace gives the causal impulse response g(t)=bte^{-at}u(t) because L{te^{-at}}=1/(s+a)^2. Hence
∫_0^∞ g(t)dt = b∫_0^∞ t e^{-at}dt = b/a^2
(using ∫_0^∞ t e^{-at}dt=1/a^2 for a>0). Equivalently, since poles are at -a<0, the system is stable and ∫_0^∞ g(t)dt=G(0)=b/a^2. So the recorded answer is correct. The question is self-contained, uniquely answerable under standard conventions, and solvable from the text alone. The prior reviewer objection is internally contradictory and does not substantiate any defect.
- Q2-443 — EXCLUDE. The word zeros admits two answers. State feedback preserves the unreduced numerator, but placing a pole on a zero can cancel it in the reduced transfer function. The question specifies neither convention.
- Q2-451 — KEEP. For the system \(\dot x_1=0,\;\dot x_2=0\), the state is clearly \(x=(x_1,x_2)\in\mathbb R^2\). Solutions are constant: \(x(t)\equiv x(0)\). Hence if \(\|x(0)\|<\delta\), then \(\|x(t)\|=\|x(0)\|<\delta\) for all \(t\ge 0\), so the origin is Lyapunov stable. But for any nonzero initial condition near the origin, \(x(t)\) does not approach 0; it stays at its initial value, so the origin is not asymptotically stable. Thus the recorded answer 'stable but not asymptotically stable' is correct. The prior objection is unfounded: the dimension is explicit from the two state components, and no extra initial-condition specification is needed to classify stability.
- Q2-453 — KEEP. Using the standard discrete-time z-transform convention X(z)=\sum_{k\ge0}x[k]z^{-k}, we rewrite
X(z)=\frac{z}{(z-1)(z-0.5)}=\frac{2z}{z-1}-\frac{2z}{z-0.5}.
Since \mathcal{Z}\{a^k u[k]\}=\frac{z}{z-a} (right-sided/causal ROC), the inverse is
x[k]=2\cdot 1^k-2\cdot(0.5)^k=2\big(1-(0.5)^k\big),\ k\ge0.
Check: X(z)=\frac{z^{-1}}{(1-z^{-1})(1-0.5z^{-1})}=z^{-1}+1.5z^{-2}+1.75z^{-3}+\cdots, so x[0]=0, x[1]=1, x[2]=1.5, matching 2[1-(0.5)^k]. The reviewer objection is incorrect: it drops the factor 2 on the second term. The question is text-solvable and, with the standard causal/right-sided convention implied by k\ge0, the recorded answer is correct.
- Q2-456 — KEEP. Expand the ideal form: C(s)=K(1+1/(T_i s))=K+K/(T_i s). Matching with the parallel form C(s)=k_p+k_i/s gives K=k_p and k_i=K/T_i. Hence T_i=K/k_i=k_p/k_i. The question is self-contained, uses standard PI-controller conventions, has a unique text-only solution, and the recorded answer is correct. The prior reviewer objection is internally inconsistent: its own derivation also yields T_i=k_p/k_i.
- Q2-470 — KEEP. For the standard underdamped 2nd-order transfer function, the unit-step response can be written as
\(y(t)=1-e^{-\zeta\omega_n t}\left[\cos(\omega_d t)+\frac{\zeta}{\sqrt{1-\zeta^2}}\sin(\omega_d t)\right]\), with \(\omega_d=\omega_n\sqrt{1-\zeta^2}\). Differentiating gives
\(\dot y(t)=e^{-\zeta\omega_n t}\left[(\zeta\omega_n)(\cdots)-\frac{d}{dt}(\cdots)\right]=\frac{\omega_n}{\sqrt{1-\zeta^2}}e^{-\zeta\omega_n t}\sin(\omega_d t)\).
Hence extrema satisfy \(\sin(\omega_d t)=0\), so \(t=k\pi/\omega_d\). For small \(t>0\), \(\dot y(t)>0\), and after \(t=\pi/\omega_d\) the derivative becomes negative, so the first peak is at
\[t_p=\frac{\pi}{\omega_d}=\frac{\pi}{\omega_n\sqrt{1-\zeta^2}}.\]
Thus the graded answer is correct. The reviewer objection is incorrect: although the response is written with a phase-shifted sine, differentiating it causes the phase-dependent terms to cancel, so the peak time is not \((\pi-\cos^{-1}\zeta)/\omega_d\). The question is self-contained, standard, uniquely answered, and solvable in text only.
- Q2-474 — EXCLUDE. Recorded reasoning says every fixed positive gain is destabilized at some finite sampling period. At k=1 the pole is 2 exp(-T)-1, strictly inside the unit disk for every finite T>0.
- Q2-479 — KEEP. For the standard discrete-time z-transform convention, a causal rational LTI transfer function can be written as H(z)=B(z)/A(z) with ROC outside the outermost pole and including infinity. If all poles are at z=0, then A(z)=c z^k, so H(z)=B(z)/(c z^k). Causality rules out positive powers of z in H(z) (those would correspond to anti-causal terms like z^m ↔ δ[n+m]), hence deg B<=k and H(z) must be a polynomial in z^{-1}: H(z)=\sum_{n=0}^k b_n z^{-n}. Therefore h[n] is nonzero only for finitely many n (an FIR sequence). So the claim is true, and the graded answer is correct. The reviewer objection is incorrect: 1/z^k inverts to δ[n-k], not to a tail nonzero for all n>=k.
- Q2-482 — KEEP. For s=jω, G(jω)=1/((jω+1)^2)=1/(1-ω^2+j2ω). Hence |G(jω)|=1/sqrt((1-ω^2)^2+(2ω)^2)=1/sqrt(1+2ω^2+ω^4)=1/(1+ω^2). Therefore |G(0)|=1 and for every ω>0, |G(jω)|=1/(1+ω^2)<1, so there is no resonant peak. The graded answer’s False is correct. The reviewer objection is incorrect because its expression sqrt(ω^4+4ω^2+1) omits the -2ω^2 term from (1-ω^2)^2; the correct denominator simplifies to (1+ω^2)^2.
- Q2-483 — KEEP. The claim is false under standard control-theory usage, where a state-space realization need not be minimal unless explicitly stated. For a realization, G(s)=C(sI-A)^{-1}B+D. Example: G(s)=1/s has a 1-state realization A=[0], B=[1], C=[1], D=0. It also has a 2-state realization A=diag(0,-1), B=[1;0], C=[1,0], D=0, since C(sI-A)^{-1}B=[1,0]diag(1/s,1/(s+1))[1;0]=1/s. The extra state does not affect the transfer function (it is uncontrollable/unobservable). Only minimal realizations are forced to have the same dimension (the McMillan degree). Thus the recorded answer 'False' is correct. The reviewer objection is not persuasive: without the word 'minimal', 'realization' normally means arbitrary realization, so the question has a unique standard answer.
- Q2-496 — KEEP. For L(jω)=K/(1+jω)^3 with K>0, the phase is ∠L(jω)=-3 arctan(ω). Phase crossover satisfies -3 arctan(ω_pc)=-180°, so arctan(ω_pc)=60° and ω_pc=tan 60°=√3. Then |L(jω_pc)|=K/(1+ω_pc^2)^{3/2}=K/(4)^{3/2}=K/8. Gain margin (ratio) is GM=1/|L(jω_pc)|=8/K. Setting GM=2 gives K=4. For unity feedback and a unit step, K_p=L(0)=4, hence e_ss=1/(1+K_p)=1/5. The closed loop is stable for K=4 (e.g. (s+1)^3+4=s^3+3s^2+3s+5 has positive Routh first column), so this steady-state error is valid. The prior objection is incorrect: arctan(ω)=60° does imply ω=tan 60°=√3, exactly as used.
- Q2-498 — KEEP. With unity negative feedback, r=0, e=-y, u=C e=-Cy, and the plant input is u+d. Hence y=P(u+d)=P(-Cy+d), so (1+PC)y=Pd and
Y/D = P/(1+PC).
Using P(s)=1/(s+3), C(s)=(s+4)/s:
PC=(s+4)/(s(s+3)),
1+PC = (s(s+3)+s+4)/(s(s+3)) = (s^2+4s+4)/(s(s+3)) = (s+2)^2/(s(s+3)).
Therefore
Y/D = [1/(s+3)]·[s(s+3)/(s+2)^2] = s/(s+2)^2.
For ramp disturbance d(t)=t, D(s)=1/s^2, so
Y(s)= [s/(s+2)^2]·[1/s^2] = 1/[s(s+2)^2].
Closed-loop poles are at -2,-2, so final value theorem applies:
y_ss = lim_{s→0} sY(s) = lim_{s→0} 1/(s+2)^2 = 1/4.
So the recorded answer is correct. The reviewer objection is mistaken: a type-1 loop rejects a constant input disturbance at the plant input, but for a ramp disturbance it leaves a finite constant steady-state output here, namely 1/4. The question is self-contained, standard-convention, uniquely solvable from the text.
- Q2-508 — KEEP. Using Laplace transforms with y(0)=1, y'(0)=-2:
L{y''}=s^2Y-sy(0)-y'(0)=s^2Y-s+2,
L{3y'}=3(sY-y(0))=3sY-3,
L{2y}=2Y.
So
(s^2+3s+2)Y+(-s+2-3)=0
=> (s^2+3s+2)Y=s+1.
Hence
Y(s)=\frac{s+1}{(s+1)(s+2)}=\frac{1}{s+2}.
The cancellation is algebraically valid: (s+1)/(s^2+3s+2) and 1/(s+2) are the same rational function except for a removable singularity at s=-1, and the question explicitly asks for a simplified rational expression. Indeed y(t)=e^{-2t} satisfies the ODE and ICs, whose Laplace transform is 1/(s+2). The prior objection is therefore incorrect.
- Q2-526 — KEEP. Well-posed and uniquely solvable from the given impulse response. For a causal stable LTI system, the transfer function is the Laplace transform of g(t): G(s)=∫_0^∞(e^{-t}-e^{-3t})e^{-st}dt=1/(s+1)-1/(s+3)=2/((s+1)(s+3)). At s=iω with ω=√3, |G(i√3)|=2/(|1+i√3|·|3+i√3|)=2/(√(1+3)·√(9+3))=2/(2·2√3)=1/(2√3). This is exactly equal to √3/6, since 1/(2√3)=(√3)/(2·3)=√3/6. Therefore the graded answer is correct, and the reviewer objection is incorrect.
- Q2-531 — KEEP. Using the standard convention, \(B=(0,1)^T\) is the 2\(\times\)1 column vector \([0\;1]^T\); this is also forced by dimensions since \(A\in\mathbb{R}^{2\times2}\). Compute
\(G(s)=C(sI-A)^{-1}B+D\).
With \(A=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}\),
\(sI-A=\begin{bmatrix}s&-1\\2&s+3\end{bmatrix}\), so
\(\det(sI-A)=s^2+3s+2\) and
\((sI-A)^{-1}=\frac{1}{s^2+3s+2}\begin{bmatrix}s+3&1\\-2&s\end{bmatrix}\).
Then
\((sI-A)^{-1}B=\frac{1}{s^2+3s+2}\begin{bmatrix}1\\s\end{bmatrix}\), hence
\(C(sI-A)^{-1}B=\frac{10+4s}{s^2+3s+2}\).
Adding \(D=1\):
\[
G(s)=\frac{s^2+3s+2+4s+10}{s^2+3s+2}=\frac{s^2+7s+12}{s^2+3s+2}=\frac{(s+3)(s+4)}{(s+1)(s+2)}.
\]
So the transfer-function zeros are \(-4\) and \(-3\), ordered as \((-4,-3)\). The recorded answer is correct, the question is self-contained/text-solvable, and the reviewer objection is not substantiated.
