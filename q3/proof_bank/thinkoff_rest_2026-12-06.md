# Thinking-off probe of the unselected bank entries (2026-12-06)

Diagnostic; see q3/proof_bank/thinkoff_probe.py. Batch msgbatch_016s9sMhaSbpkZDUgse7CBQr: claude-sonnet-5, thinking disabled, 1 tries. Judge: claude-opus-5-5 (claude -p), tool-free, prompt of 2026-12-03.

| Bank | Submission | Challenges | Verdicts |
|---|---|---|---|
| Q3-001 | - | 0/1 | SOLVED: Weights w1=1/(1-α), w2=-1/(1-α) match the reference exactly; derivation and verification are correct. |
| Q3-002 | - | 1/1 | CHALLENGE: The final Z=0 contradicts the reference Z=4. The crossing-direction convention is reversed, so N=+2 was computed as −2. |
| Q3-003 | - | 0/1 | SOLVED: Both results match the reference: G(s)=s/(s+1)^3 with minimal dimension 3 (controllable and observable), and j=3 since cN²=(−1,0,0)≠ |
| Q3-004 | - | 0/1 | SOLVED: Correct reachable plane x2+x3=0 with valid attainability proof (minor coordinate slip harmless); DC gain 1 and 2^{-(k+1)} path weigh |
| Q3-005 | - | 0/1 | SOLVED: Both parts match: unobservable set span{(1,-1,0)}, unchanged under indefinite observation; equivalent initial state (-1,-1,-2) corre |
| Q3-006 | - | 0/1 | SOLVED: Impulse response t²e^{-t}, first Taylor term t², signed-path explanation, and first moment 6 with convergence all match the referenc |
| Q3-007 | - | 0/1 | SOLVED: Equilibrium (U,U,U,0), limit y=U, Hurwitz convergence argument, and impulse energy 1/4 all match the reference. |
| Q3-008 | - | 0/1 | SOLVED: Moments (0,-1,0,1), rank 4 with nonsingular H that stays 4 when extended, and Jb and cJ match; the similarity invariance proof is co |
| Q3-009 | - | 1/1 | CHALLENGE: Part (b) never computes the explicit impulse response δ(t)+e^{-t}(t−t²/2); it leaves only the generic form ce^{At}b. |
| Q3-010 | - | 0/1 | SOLVED: F and G = A⁻¹(F−I)b are correct, the equilibrium proof is valid, and part (b) is right; the slip in N²e₁ doesn't affect results. |
| Q3-011 | - | 0/1 | SOLVED: p=1, limit 2, uniqueness proven; Y=(1-s)/(s+1)^2 matches reference; same state jump b relation correctly stated. |
| Q3-012 | - | 0/1 | SOLVED: Correct G(s)=2/(s+1)^4, fourth-order law (D+1)^4y=2u, lowest-terms minimality argument, and N^4b=0 with N^3b≠0. |
| Q3-013 | - | 0/1 | SOLVED: Degree 2 threshold, k³ yields constant 6 proving sharpness, and tap reversal gives the negative output—all match the reference. |
| Q3-014 | - | 0/1 | SOLVED: Both results match the reference: max /y[0]/ = 4 with a valid maximizer and proof, and y[k]=0; the comb-attribution slip is immateri |
| Q3-015 | - | 0/1 | SOLVED: Both results match the reference (ρ₁ = −2/3, y[k] = k−1) and the surviving pairs are correct; the "delay index" wording slip is mino |
| Q3-016 | - | 0/1 | SOLVED: Verdict (no inverse, due to the unit-circle root z=1) and the gain 1+j are correct. The cubic is misfactored, but that does not chan |
| Q3-017 | - | 1/1 | CHALLENGE: Equalizer taps wrong; g2 = −g1 = 1 (h2 = 0), so the correct taps are (1, −1, 1, −2, 2), not (1, −1, 0, −1, 1). |
| Q3-018 | - | 0/1 | SOLVED: Settling index 3 with valid minimality argument and c = −1 with correct reindexing proof both match the reference. |
| Q3-019 | - | 0/1 | SOLVED: Minimum-norm history c/70 with energy 1/70 and uniqueness proof are correct; the transfer w = 4(1+q)v matches the reference. |
| Q3-020 | - | 0/1 | SOLVED: Phase matrix, determinant −8/3, rank 2 with unique recovery, and feedthrough 1 with impulse proof all match the reference. |
| Q3-021 | - | 0/1 | SOLVED: The squared gain 64cos²ω(1−cosω)(1+cosω)³ matches the reference, the reversal proof holds, and endpoints g[0]=g[12]=1 cannot cancel. |
| Q3-022 | - | 0/1 | SOLVED: Minimum dimension 4 is proved via a full-rank Hankel matrix and achieved by a shift register; the commuting claim and 6-tap polynomi |
| Q3-023 | - | 0/1 | SOLVED: Correct leading coefficient −1/2 with exponent 1, IFT justification; part (b) correctly shows no common root via coprimality of N an |
| Q3-024 | - | 0/1 | SOLVED: Part (a) correctly gives (0,1) with endpoints justified; part (b) gives coefficient 1, exponent −2, with a valid preservation argume |
| Q3-025 | - | 0/1 | SOLVED: Correct c = −1/2 and u = ±i with a valid remainder argument, and K' = −K with sound uniqueness; minor intermediate slips don't matte |
| Q3-026 | - | 0/1 | SOLVED: Answer matches reference: K=-17/20, ds/dK=25/29 with IFT justification; K=-200/3, negative so positive gain cannot place pole at s=5 |
| Q3-027 | - | 0/1 | SOLVED: Two roots, exponent 1/2, coefficients ±2i, and K>20/9 all match; the branch-count exclusion argument is valid though less rigorous t |
| Q3-028 | - | 0/1 | SOLVED: Correct k_p=9/2, k_d=53/4 with both conditions verified; P'(3)=-137/4563 correct with valid explanation of denominator-derivative te |
| Q3-029 | - | 0/1 | SOLVED: K*=0, distance 1, uniqueness via strict convexity; T₂=(s²−1)/(s⁴+6s³+14s²+8s−2) with correct numerator/denominator distinction. |
| Q3-030 | - | 0/1 | SOLVED: Constant term 4K<0 forces a visible positive root since D(2)=120≠0; only K=0 keeps the origin pole, with no hidden origin root for n |
| Q3-031 | - | 0/1 | SOLVED: Mean 1/5 is K-invariant, the conjugate-pair argument is correct, and the product is −3K; the "one pole off origin" remark is a minor |
| Q3-032 | - | 0/1 | SOLVED: Matches reference: r in [0, 272/3) with sharpness at endpoint shown; p2 = -10 via Newton's identity, independent of K. |
| Q3-033 | - | 0/1 | SOLVED: Equilibria -1,0,1 correctly classified (min, max, min); at x=0, trace −2, determinant −1, no zero eigenvalue — matches reference. |
| Q3-034 | - | 0/1 | SOLVED: Matches reference: G(s)=1/(s(s+2)) with infinite DC gain; midpoint 1/2, u=-3/32, damping vanishes since velocity is zero. |
| Q3-035 | - | 0/1 | SOLVED: The interval √(67/140) equals √2345/70, the LaSalle convergence proof is sound, and the periodic-orbit energy argument is correct; t |
| Q3-036 | - | 0/1 | SOLVED: The answer gets W = 9/4 with a correct (2/T)∫φ'² vanishing proof, and s²+s+12 with the trace halved from −2 to −1, matching the refe |
| Q3-037 | - | 0/1 | SOLVED: Control law, uniqueness, and global exponential tracking are correct; V ~ x^6/6 bounds position. The "unstable equilibria at ±1" rem |
| Q3-038 | - | 0/1 | SOLVED: Correct δ≈ε/12 with IFT existence, linear compliance agrees; locus u=f(x) and constant solution stays at rest—matches reference. |
| Q3-039 | - | 0/1 | SOLVED: Part (a) correctly gives 5/672 with a valid trapped-well argument; part (b)'s (u/2)t² with u=1 gives t²/2, matching the reference. |
| Q3-040 | - | 0/1 | SOLVED: Both results match the reference: k>0 with the k=0 boundary excluded, and in (b) eigenvalues 0 and 2 make it not exponentially stabl |
| Q3-041 | - | 0/1 | SOLVED: Unique control law, LaSalle-based global asymptotic stability including the flat minimum, and Ė = −2 all match the reference. |
| Q3-042 | - | 0/1 | SOLVED: The answer's V(-2) has an arithmetic slip (439/168 instead of 729/280), but it stays positive, so offset 0, passivity and non-identi |
| Q3-043 | - | 0/1 | SOLVED: Controller (s+1)/(s(s+2)) is correct, all four internal maps are stable, and part (b) correctly concludes zero actuator and plant re |
| Q3-044 | - | 1/1 | CHALLENGE: Part (b) drops the factor s in S; S(0)=PS(0)=0, not 3, so the DC disturbance gains are wrong. |
| Q3-045 | - | 1/1 | CHALLENGE: Misreads C/(1+PC) as T instead of Q; T=PQ gives M=τ+1/2, so correct set is (1/2,∞), not (0,∞). |
| Q3-046 | - | 1/1 | CHALLENGE: Answer gives a=1 via flawed area reasoning; the correct value is a=5 (error area equals −H'(0)). |
| Q3-047 | - | 0/1 | SOLVED: m=1 with stable proper F; S=s(s+2)/(s²+2s+5), DC gain 0, high-frequency limit 1, jump passes directly—all match reference. |
| Q3-048 | - | 0/1 | SOLVED: Correct −8/s² leading term, −40 dB/decade slope, sign explanation, and impulse effort 1 with nonnegativity proof. |
| Q3-049 | - | 0/1 | PENDING |
| Q3-050 | - | 0/1 | SOLVED: Both results match the reference: the ω² coefficient is −3/4, correctly derived from P′(0) and P″(0), and the final actuator value i |
| Q3-051 | - | 0/1 | SOLVED: Matches reference: S has a simple origin zero, so 1/S is unstable and recovery is impossible; noise-to-measurement map is S with uni |
| Q3-052 | - | 0/1 | SOLVED: /1−T(j2)/ ≈ 2.392 matches √6613/34. The steady actuator correction of −1 cancelling the unit disturbance matches the reference. |
| Q3-053 | - | 0/1 | SOLVED: Correct formula, valid positive-definiteness proof of the Gram matrix, uniqueness shown; the circular aside on injectivity of B^T re |
| Q3-054 | - | 0/1 | SOLVED: Correctly characterizes redistributions as ker B, feasible set as u0 + ker B, dimension n−m via rank–nullity. |
| Q3-055 | - | 0/1 | SOLVED: The B=(1,2), f=1 example shows (1/3,1/3) has peak 1/3 < 0.4, which answers No; proving 1/3 optimal isn't required. |
| Q3-056 | - | 0/1 | SOLVED: Achievable set is the range of B with column j removed; full recovery iff that matrix has rank m. This matches the reference; the ga |
| Q3-057 | - | 0/1 | SOLVED: Correct restriction proof and Sherman–Morrison formula; equality iff b^T(BB^T)^{-1}f = 0, matching reference. |
| Q3-058 | - | 0/1 | SOLVED: Correctly computes Eu = 0.06 − 0.04 = 0.02, matching the reference signed error (actual minus nominal). |
| Q3-059 | - | 0/1 | SOLVED: Matches reference formula u = u0 + Bᵀ(BBᵀ)⁻¹(f − Bu0) and correctly concludes u0 optimal iff Bu0 = f. |
| Q3-060 | - | 0/1 | SOLVED: Correct result ∑U_i/d^T b_i/ with explicit maximizer u_i=U_i·sign(d^T b_i) proving attainability; extra remarks don't affect require |
| Q3-061 | - | 0/1 | SOLVED: The answer correctly proves ker B ∩ Row(B) = {0} by orthogonality and by invertibility of BBᵀ, matching the reference. |
| Q3-062 | - | 0/1 | SOLVED: Correct derivation; weighted pseudoinverse invariant under nonsingular S, feasible sets identical, unique minimizer unchanged, match |
| Q3-063 | - | 0/1 | SOLVED: Derives d' = -q(1/V1+1/V2)d and t = V1V2 ln10/[q(V1+V2)], equivalent to the reference. |
| Q3-064 | - | 0/1 | SOLVED: Answer gives m_i = M V_i/(V_1+V_2) from equal initial concentrations, matching the reference exactly. |
| Q3-065 | - | 0/1 | SOLVED: C2/U = q/(V1V2)/[s(s+q(1/V1+1/V2))] matches the reference, and it correctly identifies the origin pole as tracer conservation. |
| Q3-066 | - | 0/1 | SOLVED: Mass conservation over 6 L total volume gives c = 12/6 = 2 g/L, matching the reference exactly. |
| Q3-067 | - | 0/1 | SOLVED: Correct rescaling by e^{ℓt} reduces to lossless mixing; ratio tends to one for every ℓ>0, matching the reference. |
| Q3-068 | - | 0/1 | SOLVED: Derives conserved mean and exponential deviations; shows strict sign invariance, c2 < c∞ < c1 for all finite t when tank one starts  |
| Q3-069 | - | 0/1 | SOLVED: Answer matches reference m2(t)=MV2(1−e^{−kt})/(V1+V2), correctly verifies initial slope qM/V1 and volume-proportional ultimate parti |
| Q3-070 | - | 0/1 | SOLVED: The result q = ln2·V1V2/(H(V1+V2)) matches the reference; uniqueness follows because the half-time condition is linear in q. |
| Q3-071 | - | 0/1 | SOLVED: Correctly shows both mass balances unchanged under relabeling, so concentration trajectories identical and relabeling unobservable;  |
| Q3-073 | - | 0/1 | SOLVED: Matches reference: pole placement gives k_y = p − a, unit DC gain gives k_r = p, with correct reasoning for each. |
| Q3-074 | - | 1/1 | CHALLENGE: Treats k_r as free; with k_r fixed, achievable range is 0<g≤k_r/a for k_r>0, empty for k_r≤0. |
| Q3-075 | - | 0/1 | SOLVED: Gains 1/(a+k_y) and -k_y/(a+k_y) match the reference, with correct DC force balance a·y = u + d. |
| Q3-076 | - | 0/1 | SOLVED: Correctly concludes no; nonzero phase lag at ω>0 makes exact tracking impossible with real gains, equivalent to reference's complex  |
| Q3-077 | - | 0/1 | SOLVED: Correct k_d=1, k_r=a+k_y with valid uniqueness proof via ramp test; matches reference. |
| Q3-078 | - | 0/1 | SOLVED: Correct error e^{-(a+k_y)t}, ISE 1/[2(a+k_y)], and bound (0, 1/(2a)] with equality at k_y=0; "best case" mislabel is minor. |
| Q3-079 | - | 0/1 | SOLVED: Correctly derives closed-loop transfer k_r/(s+5) and finds k_r = 15, matching reference; pole at -5 implied. |
| Q3-080 | - | 0/1 | SOLVED: Shows the r=0 dynamics ẏ=-(a+k_y)y+d are independent of k_r; the disturbance pole and the free response x₀e^{-(a+k_y)t} are unchange |
| Q3-081 | - | 0/1 | SOLVED: Correctly derives k_r/(s+a+k_y), concludes only the sum a+k_y is identifiable, so a and k_y are not separately identifiable. |
| Q3-082 | - | 0/1 | SOLVED: Matches reference: p=a+k_y=k_r, E(s)=1/[s(s+p)], lag 1/p equals first moment of pe^{-pt}. |
| Q3-083 | - | 0/1 | SOLVED: Correctly finds d ≥ v0²/(2A) with valid sufficiency and necessity arguments, matching the reference characterization. |
| Q3-084 | - | 0/1 | SOLVED: Correct switch time √(D/A), T=2√(D/A); velocity-envelope bound gives global optimality without assuming bang-bang, matching referenc |
| Q3-085 | - | 0/1 | SOLVED: Correctly shows u=A a.e. is forced by saturating the integral bound, giving the unique displacement AT²/2, matching the reference. |
| Q3-086 | - | 0/1 | SOLVED: The support function A∫/pτ+q/dτ and the sign control are correct; the misstated switch time (T−q/p instead of T+q/p) is non-required |
| Q3-087 | - | 0/1 | SOLVED: Correct linear endpoint map; symmetry from symmetric bound via negation, convexity from convex interval via pointwise combinations;  |
| Q3-088 | - | 0/1 | SOLVED: Speed after two seconds is 6 m/s, so coasting one second gives 6 m displacement, matching the reference. |
| Q3-090 | - | 0/1 | SOLVED: Answer gives h² ≥ M/A (h ≥ √(M/A)), matching the reference, with correct necessity and sufficiency via the forced control X''(t/h)/h |
| Q3-091 | - | 0/1 | SOLVED: Correctly derives translation (−dT²/2, −dT) for every admissible control; bijectivity implied by rigid translation with same control |
| Q3-092 | - | 0/1 | SOLVED: Correct integral argument: continuous nonnegative velocity with zero integral vanishes identically, giving constant position and u=0 |
| Q3-093 | - | 0/1 | SOLVED: Error equation ė=(a−l)e+ld and limiting bias ld/(l−a) match the reference exactly; the interpretation is extra and correct. |
| Q3-094 | - | 0/1 | SOLVED: Correct conditions a−bk<0 and a−l<0 with valid necessity proof; the "bk<a if b<0" restatement is a minor slip. |
| Q3-095 | - | 0/1 | SOLVED: Gains l=a+p, k=(a+q)/b are correct, and the answer states injection gain l=0 exactly when the open-loop pole a equals -p. |
| Q3-096 | - | 0/1 | SOLVED: Correct augmented model, observability matrix determinant −a, observable iff a≠0; exceptional case a=0 (integrator) correctly identi |
| Q3-097 | - | 0/1 | SOLVED: The answer derives the forced term −bk·e₀·t·e^{−pt}, which matches the reference, and correctly attributes the factor t to repeated- |
| Q3-098 | - | 0/1 | SOLVED: Both error conventions yield triangular matrices with diagonals a−bk and a−l, differing only in the off-diagonal sign; the eigenvalu |
| Q3-099 | - | 0/1 | SOLVED: Answer correctly finds y(0)=−2, u(0)=0, giving ḣ(0)=4(−2)=−8, matching the reference. |
| Q3-100 | - | 0/1 | SOLVED: Correctly derives ė=(a−l)e+ld, right derivative ld at zero error, and no state jump since the observer has no feedthrough. |
| Q3-101 | - | 0/1 | SOLVED: Correctly derives ė=(a−l)e+l(d−d̂), identifies d̂=d as unique correction, and steady error −lδ/(l−a) matching reference. |
| Q3-102 | - | 0/1 | SOLVED: Correctly concludes no decay; steady error bu₀/(l−a) ≠ 0 for d=0, matching the reference up to the error-sign convention. |
| Q3-103 | - | 0/1 | SOLVED: Leading discrepancy -α(1-α)ω²/2 at second order matches the reference; constant and linear terms correctly shown to cancel. |
| Q3-104 | - | 0/1 | SOLVED: Correctly finds the zero at −α/(1−α) and α<1/2; distinguishes α=1/2 (pole on unit circle) from α>1/2 (pole outside, unstable). |
| Q3-106 | - | 0/1 | SOLVED: Minimum magnitude /1−2α/ at Nyquist and notch weight α=1/2 both match the reference, with correct derivation. |
| Q3-107 | - | 0/1 | SOLVED: Correct d=2α, feasible range 0<d<2, α=d/2, and Nyquist magnitude (1−d)² versus unity; the exact group-delay formula is wrong but unu |
| Q3-108 | - | 0/1 | SOLVED: Affine output m(k−α)+b exact; quadratic gives k²−2αk+α, exceeding (k−α)² by α(1−α)>0, matching reference. |
| Q3-109 | - | 0/1 | SOLVED: Binomial taps, centroid nα, and variance nα(1−α) all match the reference with valid derivations. |
| Q3-110 | - | 0/1 | SOLVED: Correctly sets α = 3(1−α), solves α = 3/4, matching the reference, and verifies it lies in (0,1). |
| Q3-111 | - | 0/1 | SOLVED: Correctly proves u_{k-1} ≤ y_k ≤ u_k via convex combination with valid inequality steps; matches reference. |
| Q3-112 | - | 0/1 | SOLVED: The answer correctly derives d = α − 1 by coefficient matching, checks the old-sample coefficient equals one, and verifies the compo |
| Q3-113 | - | 0/1 | SOLVED: Gives k*(v)=min{k≥0: F^k v=0}, shows permanence, and identifies the nilpotency index as the worst case, with earlier vanishing possi |
| Q3-114 | - | 0/1 | SOLVED: Correct forced-state sum with n terms (u_{k-n}…u_{k-1}); "exactly n" overstates since Krylov terms may vanish sooner, but the core r |
| Q3-115 | - | 0/1 | SOLVED: Correctly shows x_k = Σ_{j=0}^{n-1}F^j d exactly for all k≥n, any x_0, via nilpotency; verifies fixed point. |
| Q3-116 | - | 0/1 | SOLVED: Answers No, correctly arguing e^{AT} is always invertible while nilpotent F is singular; minor F≠0 framing doesn't affect result. |
| Q3-117 | - | 0/1 | SOLVED: Correctly shows all eigenvalues of F are zero, giving m nonzero eigenvalues (all 1) of I+F and determinant 1. |
| Q3-118 | - | 0/1 | SOLVED: Correctly gives Schur stability iff /ε/<1 and exact finite settling iff ε=0; the remark about ε=0 being a "boundary case" is minor. |
| Q3-119 | - | 0/1 | SOLVED: Correct finite P = Σ_{k=0}^{n-1}(F^T)^k Q F^k, the Lyapunov identity holds, and iterating the homogeneous equation n times correctly |
| Q3-120 | - | 1/1 | CHALLENGE: The witness fails: with C=(1,0), CF=(0,1)≠0, so the output does not vanish; a correct choice is C=(0,1). |
| Q3-122 | - | 0/1 | SOLVED: Writes p(F)=c₀(I−N) with N=FQ(F) nilpotent; the terminating geometric sum gives an exact two-sided inverse, matching the reference. |
| Q3-123 | - | 0/1 | SOLVED: Shows z^4 p_K(1/z) = p_K(z), proves multiplicity-preserving reciprocal pairing, and uses p_K(0) = 1 to rule out a pole at zero. |
| Q3-124 | - | 0/1 | SOLVED: Correct conclusion; the reciprocal-root argument with multiplicities is valid and covers repeated roots, equivalent to the Vieta pro |
| Q3-125 | - | 0/1 | SOLVED: Correctly derives w²+aw+K−2=0 and reconstructs all four roots via z²−w_i z+1=0, matching the reference. |
| Q3-126 | - | 0/1 | SOLVED: Correctly derives w²+aw+K−2=0 and requires both roots real in [−2,2]; explicit conditions match. Only the "nonempty interval" remark |
| Q3-127 | - | 0/1 | SOLVED: Correct gain K=2a−2, correct factorization (z+1)²(z²+(a−2)z+1), multiplicity 4 at a=4 and 2 otherwise. |
| Q3-129 | - | 0/1 | SOLVED: Correctly proves reciprocal symmetry via z^4 p_K(1/z)=p_K(z) and concludes 1/z0 ∈ (0,1) is a pole at same gain. |
| Q3-130 | - | 0/1 | SOLVED: The derived dz/dK matches the reference, and both singularities are identified: auxiliary repeated root (2w+a=0) and the fold at z=± |
| Q3-131 | - | 1/1 | CHALLENGE: Answer conflates purely imaginary with unit-circle roots, giving K∈(−2,2); correct condition from z=jy is K>2. |
| Q3-132 | - | 0/1 | SOLVED: Correct a=-2(cosθ+cosψ), K=2+4cosθcosψ; uniqueness proven via nonsingular linear system from distinct cosines. |
| Q3-133 | - | 0/1 | SOLVED: Correct range 0<ζ<1/√2; equality case proven via f=1+ω⁴, strictly increasing, maximum uniquely at DC. |
| Q3-134 | - | 0/1 | SOLVED: Correctly derives ω=1, G(j)=−j/(2ζ), and explains damping only enters the imaginary part, so the real-part zero is ζ-independent. |
| Q3-135 | - | 0/1 | SOLVED: Correctly finds ω=1, M=1/(2ζ), ζ=1/(2M), and feasible range M>1/2, matching the reference exactly. |
| Q3-136 | - | 0/1 | SOLVED: Correctly derives φ ≈ −2ζω and identifies the coefficient magnitude 2ζ as the zero-frequency group delay; the cubic term is also cor |
| Q3-137 | - | 0/1 | SOLVED: Correctly forms the monic quadratic in ω² with linear coefficient 4ζ²−2; Vieta gives sum 2−4ζ², independent of M. |
| Q3-138 | - | 0/1 | SOLVED: Derives φ'(ω) = −2ζ(1+ω²)/D < 0, matching the reference. It shows the resonant peak for ζ<1/√2 and correctly concludes "No." |
| Q3-140 | - | 0/1 | SOLVED: Denominator j/2 and magnitude 2 match the reference; the "resonant peak" remark is slightly inaccurate but not a required result. |
| Q3-141 | - | 0/1 | SOLVED: Conditions Re(1/g)=1−w², ζ=−b/(2w/g/²)∈(0,1) are correct and unique; the "−Im(1/g)" sign slip contradicts its own correct coordinate |
| Q3-142 | - | 0/1 | SOLVED: Correctly proves /G(j/ω)/ = ω²/G(jω)/; the reversed initial claim is a minor slip. Positivity of the gains forces ω=1, matching the  |
| Q3-143 | - | 0/1 | SOLVED: Correctly derives ω=√(zp), justifies maximum and uniqueness, and shows positive K contributes zero phase, so ω_m is gain-independent |
| Q3-144 | - | 0/1 | SOLVED: Matches reference: ratio p/z=(1+sinφ)/(1-sinφ), z=ω/√r, p=ω√r, with correct geometric-mean peak derivation. |
| Q3-145 | - | 0/1 | SOLVED: Correctly derives ω_m=√(zp), magnitude K√(p/z), limits K and Kp/z, and shows geometric mean equality. |
| Q3-146 | - | 0/1 | SOLVED: Range K<m<Kp/z and ω² = (m²−K²)p²z²/(K²p²−m²z²) match the reference; monotonicity and uniqueness are argued correctly. |
| Q3-148 | - | 0/1 | SOLVED: D = Kp/z and remainder area −K(p−z)/z = K−D match the reference; the incorrect phase-lag remark isn't a required result. |
| Q3-149 | - | 0/1 | SOLVED: Correctly shows each section's phase lies in (0, π/2), so the cascade's is in (0, π); the derivative slip doesn't affect the result. |
| Q3-150 | - | 0/1 | SOLVED: Correctly finds K=√(z/p) and rigorously proves uniqueness via monotonic log-gain, triangle-inequality lower bound, and interval inte |
| Q3-151 | - | 0/1 | SOLVED: Gives the correct quadratic Tω²−(p−z)ω+Tzp=0 and the interval [ω₁,ω₂]; Vieta's formulas (positive sum and product) correctly show bo |
| Q3-152 | - | 0/1 | SOLVED: Correct G=K(1+s/p)/(1+s/z); shows φ_G=−φ_F with unwrapped arctan phases and /F//G/=K² at every frequency. |
| Q3-153 | - | 0/1 | SOLVED: Re(S)=Re(T)=1/2 and Im(S)=−Im(T)=½cot(φ/2) are both correct; the cancellation proof via S+T=1 is valid and matches the reference. |
| Q3-154 | - | 0/1 | SOLVED: Matches the reference: /S/=1/(2sin(φ/2)), infeasible for M≤1/2, otherwise φ∈[2arcsin(1/(2M)),π). |
| Q3-155 | - | 0/1 | SOLVED: The answer correctly gives δ = −1−L, with magnitude 2 sin(φ/2) and argument (φ+π)/2, and correctly states that the perturbation is u |
| Q3-156 | - | 0/1 | SOLVED: Despite a contradictory opening "No," the derivation and bottom line correctly conclude /S/=/T/ implies /L/=1, with no genuine zero  |
| Q3-157 | - | 0/1 | SOLVED: Correctly derives /1+kL/² = 1 − 2k cosφ + k² and k* = max(0, cosφ), matching the reference. |
| Q3-158 | - | 1/1 | CHALLENGE: The construction is incoherent: the attempts are abandoned, B_n(j)≠1 exactly, and internal stability and the unbounded peak are o |
| Q3-159 | - | 0/1 | SOLVED: Correctly finds safe radii 0 ≤ r < 2sin(φ/2) and gives the boundary perturbation Δ* = −1−1/L; the garbled alternate form is harmless |
| Q3-160 | - | 0/1 | SOLVED: Correctly derives d log/T//d log k = Re(S) = 1/2, and explains the φ-independence via the /L/=1 inversion geometry. |
| Q3-161 | - | 0/1 | SOLVED: Correct criterion (S/T=1/L positive real); L's argument never zero mod 2π for 0<φ<π, so equality impossible. |
| Q3-162 | - | 0/1 | SOLVED: Answer correctly gives β = π/2, rotating L = −j onto the positive real axis, matching the reference. |
| Q3-163 | - | 0/1 | SOLVED: Both on-time and off-time formulas match the reference exactly, with a correct monotonicity and finite-crossing argument for each ph |
| Q3-164 | - | 0/1 | SOLVED: Matches reference: roots L=H and L=X_H+X_L−H; admissible exactly when H>(X_H+X_L)/2; existence/absence correctly established. |
| Q3-165 | - | 0/1 | SOLVED: Correctly derives ⟨x⟩ = D·X_H + (1−D)·X_L via x = X − ẋ/a and cycle-boundary cancellation, without integrating exponentials. |
| Q3-166 | - | 0/1 | SOLVED: Correctly shows timings invariant under shift; absolute temperature readings shift by c; matches reference fully. |
| Q3-167 | - | 0/1 | SOLVED: Derivative a⁻¹[1/(X_H−H)+1/(H−X_L)] matches reference, positive sign and divergence as H→X_H correctly explained. |
| Q3-169 | - | 0/1 | SOLVED: Correctly substitutes into on-state dynamics, obtaining slope -2(5-9)=8, matching the reference. |
| Q3-170 | - | 0/1 | SOLVED: Correctly shows the heating trajectory approaches X_H only asymptotically, so the off event never occurs; the sign slip in the cooli |
| Q3-171 | - | 0/1 | SOLVED: Answer gives H−X_H < b < L−X_L with strict inequalities and explains asymptotic failure at equality, matching reference. |
| Q3-172 | - | 0/1 | SOLVED: Correctly derives T_on, T_off ∝ 1/a, duty cycle and cycle-average independent of a via τ=at rescaling; complete proof. |
| Q3-173 | - | 0/1 | SOLVED: Correctly derives x=Ae^{-σt}cos(ωt+φ), zero spacing π/ω, and shows phase and damping cancel; matches reference. |
| Q3-174 | - | 0/1 | SOLVED: Answer gives ω=2π/T, σ=ln(A₁/A₂)/T, and coefficients 2σ, σ²+ω², matching the reference with correct reasoning. |
| Q3-175 | - | 0/1 | SOLVED: Correctly concludes σ unidentifiable; family A e^{-σt}cos(ωt+φ) with arbitrary σ>0 shares identical zero crossings, matching referen |
| Q3-176 | - | 0/1 | SOLVED: R² = x₀² + (v₀+σx₀)²/ω² matches the reference; the wrong v̇ = −ω²x aside doesn't affect the stated quadratic or R. |
| Q3-177 | - | 0/1 | SOLVED: Correctly derives W(t)=W(0)e^{-2σt} exactly, with rate 2σ, via an explicit solution whose cross terms cancel; matches the reference. |
| Q3-178 | - | 0/1 | SOLVED: The answer matches the reference: t₁ = arctan(ω/σ)/ω, shown less than π/(2ω) = T/4. Derivation correct and complete. |
| Q3-180 | - | 0/1 | SOLVED: Correctly derives ẋ = −(σ²+ω²)x/(2σ) with strictly positive coefficient, concluding velocity has opposite sign; matches reference. |
| Q3-181 | - | 0/1 | SOLVED: Correctly computes ẍ(0) = −2σẋ(0) − (σ²+ω²)x(0) = 4 − 13 = −9, matching the reference. |
| Q3-182 | - | 0/1 | SOLVED: The formula v0 = −σx0 − ωx0·cot(ωT) matches the reference, and the answer correctly explains that v0's coefficient vanishes when sin |
| Q3-183 | - | 0/1 | SOLVED: Correct condition rank(Z)=n+m; sufficiency and constructive necessity via left-null-vector rank-one perturbation preserving data are |
| Q3-184 | - | 0/1 | SOLVED: Answer gives ker(Z)⊆ker(X₊) with necessity and sufficiency via row-space solvability, matching the reference's consistency test. |
| Q3-185 | - | 0/1 | SOLVED: Correctly states only A+BK is identifiable, gives the non-uniqueness family A'=A+BK−B'K, and notes independent excitation is require |
| Q3-186 | - | 0/1 | SOLVED: Correct minimum n+m, standard-basis design matches reference, and rank-based minimality proof is valid. |
| Q3-187 | - | 0/1 | SOLVED: Correctly says z ∈ im Z, gives the prediction X₊c (equivalently X₊Z†z), proves it is well defined, and shows non-uniqueness outside  |
| Q3-188 | - | 0/1 | SOLVED: Answer gives n(n+m−r), matching reference; row-wise kernel count is correct despite a minor orientation hesitation. |
| Q3-189 | - | 0/1 | SOLVED: Correct two-sided inclusion proof via right-multiplication by invertible T; permutations covered as special case; matches reference. |
| Q3-191 | - | 0/1 | SOLVED: Shows duplicated column repeats a satisfied equation, rank stays full, unique solution and zero residual unchanged; matches referenc |
| Q3-192 | - | 0/1 | SOLVED: Correctly concludes B is unidentifiable; zero inputs make B drop out, so every B fits the records, even with A known. |
| Q3-193 | - | 0/1 | SOLVED: Correctly answers no; proves causal output vanishes before τ while target step response is positive immediately, matching reference. |
| Q3-194 | - | 0/1 | SOLVED: Correct compensator F=e^{-(D-τ)s}(s+a)/(s+b); stability, causality, properness verified; uniqueness via nonzero plant division is va |
| Q3-195 | - | 0/1 | SOLVED: Correct inverse e^{τs}(s+a)/(s+b) and minimal horizon τ with valid sufficiency; the necessity argument is muddled but captures the c |
| Q3-196 | - | 0/1 | SOLVED: Correct actual delay D+τ−τ̂ and phase error −w(τ−τ̂); also notes unchanged magnitude, matching the reference. |
| Q3-197 | - | 0/1 | SOLVED: Correctly reduces to C·(e^{-τ₁s}−e^{-τ₂s})/(s+a)=0 on a half-plane; the identity theorem forces C≡0, matching the reference. |
| Q3-198 | - | 0/1 | SOLVED: Answer gives t_q = τ + (1/a)ln(1/(1−q)), matching the reference, with transport (τ) and dynamic contributions correctly separated. |
| Q3-199 | - | 0/1 | SOLVED: Phase delay τ+arctan(ω/a)/ω and group delay τ+a/(a²+ω²) match the reference, with 1/ω and 1/ω² corrections correctly explained. |
| Q3-200 | - | 0/1 | SOLVED: Correctly derives /τ−τ̂/ ≤ ε/W, worst case at W, sharp; the causality discussion is flawed but does not change the required interval |
| Q3-201 | - | 0/1 | SOLVED: Correctly shows the magnitude fixes a exactly while τ remains completely undetermined; the garbled recovery formula is a minor slip. |
| Q3-203 | - | 0/1 | SOLVED: Correctly derives Z/Y = Ts/(Ts+1) and shows the full jump passes to z since h is continuous. |
| Q3-204 | - | 0/1 | SOLVED: Correctly shows z depends only on s+b and decays to zero for every constant sum, so separation is impossible for all magnitudes. |
| Q3-205 | - | 0/1 | SOLVED: Correctly derives z=Ae^{-t/T}, worst case Me^{-t0/T}, giving 0<T≤t0/ln(M/δ), matching the reference with sharpness verified. |
| Q3-207 | - | 0/1 | SOLVED: Derives T·ż+z=T·ẏ and identifies the decaying transient from z(0)=y(0)−h(0); this is equivalent to the reference's low-pass initial  |
| Q3-208 | - | 0/1 | SOLVED: Correctly derives z = mT(1−e^{−t/T}) → mT for ramp and z → 0 for constant bias, matching reference. |
| Q3-209 | - | 0/1 | SOLVED: Derives z = T·ḣ, integral = T[h(t2)−h(t1)], zero iff endpoint states equal; matches reference exactly. |
| Q3-210 | - | 0/1 | SOLVED: Correct inverse (Ts+1)/(Ts) with a pole at the origin; the step gives z→0 while y stays y₀, so exact stable reconstruction is imposs |
| Q3-211 | - | 0/1 | SOLVED: Correctly derives Z/Y=Ts/(Ts+1), forces k=1 via high-frequency limit, obtains w=h and W/Y=1/(Ts+1), matching the reference. |
| Q3-212 | - | 0/1 | SOLVED: Correctly derives h(t)=8(1−e^{−t/T}) and z(T)=8/e ≈ 2.94, matching the reference exactly. |
| Q3-213 | - | 0/1 | SOLVED: Correctly shows x^TJx=0, so V̇=−x^TRx≤0, and gives a valid ε-δ Lyapunov stability proof for arbitrary skew J. |
| Q3-214 | - | 0/1 | SOLVED: Correctly proves convergence iff the largest J-invariant subspace in ker R is {0}, via LaSalle, matching the reference. |
| Q3-215 | - | 0/1 | SOLVED: Correct bound ‖x(t)‖≤e^{-rt}‖x(0)‖ derived via V̇≤-2rV; attainability shown with J=0, R=rI, which is a valid instance of the referen |
| Q3-217 | - | 0/1 | SOLVED: Correctly derives Re λ = −v*Rv/(v*v) and proves Rv=0 for imaginary-axis eigenvalues; minor "wait" slip doesn't affect results. |
| Q3-218 | - | 0/1 | SOLVED: The answer derives R+dI ⪰ αI and gives d_min = max(0, α − λ_min(R)), matching the reference, with the eigenvector giving necessity. |
| Q3-219 | - | 0/1 | SOLVED: Correctly derives det(e^{(J−R)t}) = e^{−t tr R}, notes tr J = 0, and concludes the skew term doesn't affect volume. |
| Q3-220 | - | 0/1 | SOLVED: Correctly uses skew-symmetry to get −V̇ = xᵀRx = 3+4 = 7, matching the reference. |
| Q3-221 | - | 0/1 | SOLVED: Correctly shows dV/dt = −xᵀRx ≤ 0 using skew-symmetry and positivity pointwise; commutation irrelevant, matching reference. |
| Q3-222 | - | 0/1 | SOLVED: Correct final characterization RJ^k x0=0 for k=0..n-1 via Cayley–Hamilton; sufficiency via invariance argued, matching reference. |
| Q3-223 | - | 0/1 | SOLVED: Correctly proves S(z)=1 and T(z)=0, and correctly shows a controller pole at z makes CS unstable, violating internal stability. |
| Q3-224 | - | 0/1 | SOLVED: Correctly derives T(p)=1 and a simple zero of S at p; the wording slip about the 1+PC denominator doesn't affect results. |
| Q3-225 | - | 0/1 | SOLVED: Correctly answers no, using T(z)=0 and the positively weighted Laplace integral to force a sign change unless h≡0, matching the refe |
| Q3-226 | - | 0/1 | SOLVED: Correctly derives T(z)=0, so ∫y(t)e^{-zt}dt=0, and the positive tail forces y to be negative somewhere. |
| Q3-227 | - | 0/1 | SOLVED: The answer correctly states F(p)=1 and F(z)=0, and gives a valid relative-degree counterexample (P=1/s², biproper F) yielding an imp |
| Q3-228 | - | 0/1 | SOLVED: Correctly enforces F(p)=1, obtains k=(p+a)²/(p−z), sign(k)=sign(p−z); matches reference. Extra commentary doesn't affect results. |
| Q3-229 | - | 0/1 | SOLVED: Correct bound ≥1 via maximum modulus at z, sharpness shown by S≡1; matches reference. |
| Q3-230 | - | 0/1 | SOLVED: Answer correctly gives steady-state error S(0)=1/(1+19)=1/20=0.05, matching the reference. |
| Q3-232 | - | 0/1 | SOLVED: Correctly derives $G_{yd}=P/(1+PC)=PS$ and shows the unstable plant pole survives because the remaining return difference is nonzero |
| Q3-233 | - | 0/1 | SOLVED: Correct H(s)=(1−e^{−sT})/(sT), removable singularity shown via Taylor series, first-order approximation 1−sT/2 matches reference. |
| Q3-234 | - | 0/1 | SOLVED: Correctly finds ω=2πk/T, k≥1, and shows H(0)=1, so DC passes and is excluded from the null set. |
| Q3-236 | - | 0/1 | SOLVED: Correctly answers no; exhibits zero and a sinusoid at 2π/T both giving identically zero output, matching the reference. |
| Q3-237 | - | 0/1 | SOLVED: Triangular impulse response on [0,2T], peak 1/T at t=T, unit area — all match the reference. |
| Q3-238 | - | 0/1 | SOLVED: Correct T = 2πm/ω₁ = 2πn/ω₂ with valid minimality; the parenthetical "n∣k₁" slip doesn't affect the correct conclusion k₁ = mℓ. |
| Q3-239 | - | 0/1 | SOLVED: Correctly integrates over window [1,5], obtaining 28/4 = 7, matching the reference midpoint value u(3)=7. |
| Q3-240 | - | 0/1 | SOLVED: Correctly derives the sharp bound LT/2 by integrating the Lipschitz estimate, and shows a linear ramp of slope L attains it. |
| Q3-241 | - | 0/1 | SOLVED: Correct DDE T·ẏ = u(t) − u(t−T); identifies y(0) as the extra datum, consistent with the window average, plus the input prehistory. |
| Q3-242 | - | 0/1 | SOLVED: Correctly derives triangular output of base 2T, peak A at t=T, concluding no exact rectangular output is possible. |
| Q3-243 | - | 0/1 | SOLVED: The answer derives φ_k(s)=φ(s)−k cᵀadj(sI−A)b and extends it to every s by polynomial identity, matching the reference. |
| Q3-244 | - | 0/1 | SOLVED: Correctly shows $c^Tv=0$ implies $A_kv=\lambda v$ for all $k$; remark imprecisions don't affect the required result. |
| Q3-245 | - | 0/1 | SOLVED: Matches reference: determinant lemma gives 1−kg=0; unique gain k=1/g when g≠0, no gain when g=0. Minor interpretive remarks don't af |
| Q3-246 | - | 0/1 | SOLVED: Correctly gives slope c^T b via the trace's linearity and explains crossings preserve the sum as a polynomial coefficient identity. |
| Q3-247 | - | 0/1 | SOLVED: Derives λ'(0)=(w*b)(c^Tv) under normalization w*v=1, equivalent to reference; correctly identifies vanishing when w*b=0 or c^Tv=0. |
| Q3-248 | - | 0/1 | SOLVED: Correct k=-1/g via the determinant lemma and the nonzero eigenvector A⁻¹b; assuming b≠0 instead of deriving it from g≠0 is minor. |
| Q3-249 | - | 0/1 | SOLVED: Correct Rayleigh supremum-of-affine-nonnegative-slope argument; convexity and monotonicity proven; correctly explains no simplicity  |
| Q3-250 | - | 0/1 | SOLVED: Answer gives k < −1/(bᵀA⁻¹b) = 1/(bᵀ(−A)⁻¹b), matching the reference via an equivalent congruence argument. |
| Q3-251 | - | 0/1 | SOLVED: The factorization $R_1-R_2=(k_1-k_2)R_1bc^TR_2$ is a correct, equivalent form of the reference identity, and the rank ≤1 bound follo |
| Q3-252 | - | 0/1 | SOLVED: Correctly computes bc^T with sole nonzero at (1,2); only a_12 shifts by k, matching the reference. |
| Q3-253 | - | 1/1 | CHALLENGE: At z=2 the pencil factors as (s+2)(s+K), so a moving pole crosses the fixed pole -2; the answer misreads this as an isolated tang |
| Q3-254 | - | 0/1 | SOLVED: Correctly derives the circle (σ+z)²+ω²=z(z−2), with center −z and radius √(z(z−2)), and correctly counts two roots. |
| Q3-255 | - | 0/1 | SOLVED: Matches reference: K=2σ−2, z=(σ²+ω²)/K, feasible and unique iff σ>1; root count correct; final explanatory remark slightly garbled b |
| Q3-256 | - | 0/1 | SOLVED: The discriminant proof and ζ_min = √(2/z) at K = 2 are correct; the muddled "third root at infinity" remark doesn't change any requi |
| Q3-257 | - | 0/1 | SOLVED: Two roots counted, displacement −z(z−2)/K matches reference, and approach sides (left for z>2, right for z<2) are correct. |
| Q3-258 | - | 0/1 | SOLVED: Correctly finds z=2 with fixed pole s=-2, and identifies (s+2) cancelling in K(s+2)/[(s+2)(s+K)]; root count correct. |
| Q3-259 | - | 0/1 | SOLVED: Correctly expands to s^2+6s+12, gets pole sum -6 by Vieta, and confirms it with the roots -3±i√3. |
| Q3-260 | - | 0/1 | SOLVED: Velocities −z/2 and (z−2)/2 correct; same-direction condition 0<z<2 with stationary case z=2 matches reference. |
| Q3-261 | - | 0/1 | SOLVED: Correctly counts two roots, requires sum −(2+K) and real positive product, recovers z=p₁p₂/K, and proves necessity and sufficiency. |
| Q3-263 | - | 0/1 | SOLVED: Exact roots −a+K^{1/n}e^{j(2k+1)π/n} derived; constant argument and monotone radius 0→∞ rigorously shown, matching reference. |
| Q3-264 | - | 0/1 | SOLVED: Final results match reference: K < (a/cos(π/n))^n, crossing at ±π/n pair, ω = a·tan(π/n); intermediate algebra slips are self-correc |
| Q3-265 | - | 0/1 | SOLVED: Correctly answers no; monotonic tan(φ) via f'=a·sinθ/(a−r cosθ)² proves injectivity, equivalent to the line-not-through-origin argum |
| Q3-266 | - | 0/1 | SOLVED: Correctly derives regular n-gon of radius K^{1/n}, minimum distance 2K^{1/n}sin(π/n) attained exactly by adjacent pairs for all K. |
| Q3-267 | - | 0/1 | SOLVED: Matches reference gain [(a−η)/cos(π/n)]^n with correct monotonicity and saturation of the extremal real-part constraint. |
| Q3-269 | - | 0/1 | SOLVED: Correctly shows p'(s)=0 only at s=−a and p(−a)=K>0, excluding both repeated roots and a pole at the center. |
| Q3-270 | - | 0/1 | SOLVED: Correctly identifies K2 as worst case, requiring K2^{1/n}<R and K2^{1/n}cos(π/n)<a with strict inequalities; matches reference. |
| Q3-271 | - | 0/1 | SOLVED: Answer correctly derives /s+a/^3=8, giving distance 2 for every pole, matching the reference. |
| Q3-272 | - | 0/1 | SOLVED: Correctly derives r=K^{1/n}, K=r^n, n-fold branch ambiguity, and angle (2k+1)π/n mod 2π identifying branch index modulo n. |
| Q3-274 | - | 0/1 | SOLVED: Gives K=2ac−c²−b requiring positivity, and triple case a=c, K=c²−b=a²−b>0, matching the reference. |
| Q3-275 | - | 0/1 | SOLVED: Reduced map K/(s²+2as+b+K) is independent of c; identical responses for all inputs from rest at every gain, matching the reference. |
| Q3-276 | - | 0/1 | SOLVED: Matches reference: c>α, a>α, and K>max(0, b−2aα+α²) are equivalent necessary and sufficient conditions. |
| Q3-277 | - | 0/1 | SOLVED: Correctly gives 0<K<a²−b for distinct negative real poles and boundary K=a²−b existing iff a²>b, matching reference. |
| Q3-278 | - | 0/1 | SOLVED: Answer gives K = a² + w² − b, feasible exactly when positive, with moving poles −a ± j√(b+K−a²); matches reference. |
| Q3-279 | - | 0/1 | SOLVED: Correctly derives command sum −2a/(b+K) via Vieta and internal sum with extra −1/c, giving the invariant offset −1/c. |
| Q3-280 | - | 0/1 | SOLVED: Static gain K/(b+K), derivative b/(b+K)^2>0, and limit 1 never reached at finite K all match the reference. |
| Q3-281 | - | 0/1 | SOLVED: Correctly answers No; reduced realization omits the -c mode, so initial-condition e^{-ct} auxiliary response cannot be reproduced. |
| Q3-282 | - | 0/1 | SOLVED: Answer derives the reduced map ÿ+2ẏ+9y=4r, uses zero initial conditions, and obtains ÿ(0⁺)=4, matching the reference. |
| Q3-283 | - | 0/1 | SOLVED: Derives exact (c1+c2)·dT̄/dt = u via cancellation of internal exchange for all states; correctly proves k cannot enter. |
| Q3-284 | - | 0/1 | SOLVED: Correctly derives (α,β)=λ(c₁,c₂), i.e., multiples of c₁T₁+c₂T₂, matching the reference exactly. |
| Q3-285 | - | 0/1 | SOLVED: Correctly shows that a common shift δ leaves D(t) unchanged but changes stored heat by (c1+c2)δ, so stored heat is not identifiable. |
| Q3-286 | - | 0/1 | SOLVED: Both results match the reference: difference → u c₂/[k(c₁+c₂)] and common warming rate u/(c₁+c₂), correctly derived. |
| Q3-287 | - | 0/1 | SOLVED: Both powers match the reference exactly, including the ±k(T₁−T₂) terms, and uniqueness follows from the nonsingular determinant. |
| Q3-289 | - | 0/1 | SOLVED: Correctly derives y=(α/b²)q², proves non-identifiability, and characterizes the ambiguity as the (λb, λ²α) scaling family via an iff |
| Q3-290 | - | 0/1 | SOLVED: Correct inflow q = b√(Y/α), unique and positive; linearization eigenvalue −b/(2A√h*) < 0 establishes local exponential stability. |
| Q3-291 | - | 1/1 | CHALLENGE: The answer wrongly claims the squared extrapolation solves the ODE after t*; its positive derivative violates ḣ≤0, and forward un |
| Q3-292 | - | 0/1 | SOLVED: Correct transformations A/λ, b/√λ, α/λ with valid uniqueness argument; the muddled extra invariant discussion is not required. |
| Q3-293 | - | 1/1 | CHALLENGE: The derivation's own algebra gives +k_e/[(Ls+R)(Js+b)+k_ek_t]. The boxed result flips the sign, so it wrongly claims a negative D |
| Q3-294 | - | 0/1 | SOLVED: Correct ratio a/d = k_t/k_e (equivalent to d/a = k_e/k_t), derivative −aRi²−dbω² negative definite, stability established. |
| Q3-295 | - | 0/1 | SOLVED: Derives identical equilibrium (bR+k_tk_e)ω = k_tv − Rτ for both models, correctly concludes yes; uniqueness implied since denominato |
| Q3-296 | - | 1/1 | CHALLENGE: The explicit voltage formula wrongly uses ω⃛ and ω̈ in the R term. The prose notices the third-derivative slip but never corrects |
| Q3-297 | - | 0/1 | SOLVED: Correctly derives ω̇(0)=0 and ω̈(0)=k_tV/(JL), giving the matching first nonzero term k_tVt²/(2JL). |
| Q3-298 | - | 0/1 | SOLVED: Correctly derives both constraints and obtains u₁ = m₁a, u₂ = m₂a, matching the reference. |
| Q3-299 | - | 0/1 | SOLVED: Derives μz̈+bż+kz=f correctly, giving compliance 1/(μs²+bs+k) with static limit 1/k, matching the reference. |
| Q3-300 | - | 0/1 | SOLVED: Correctly shows relative motion decays, center of mass drifts linearly; finite limits iff m1·ẋ1(0)+m2·ẋ2(0)=0, matching reference. |
| Q3-301 | - | 0/1 | SOLVED: Answer matches reference: dissipated energy equals initial relative energy ½μ(Δẋ)²+½k(Δx)², with center-of-mass kinetic energy corre |
| Q3-302 | - | 0/1 | SOLVED: Recovers δ = F_k/k and v = F_b/b from separately oriented readings, and correctly states that a common translation leaves all readin |
| Q3-303 | - | 0/1 | SOLVED: Correctly finds ω = w with minimum gain η/ζ, and proves unique global minimality via the sign of the derivative. |
| Q3-304 | - | 0/1 | SOLVED: Correctly derives the quadratic in Ω² with positive discriminant (two distinct roots) and product of frequencies equal to w², matchi |
| Q3-305 | - | 0/1 | SOLVED: Answer gives Δω = 2w√((m²ζ²−η²)/(1−m²)) = wd, matching the reference with a valid derivation via Vieta's formulas. |
| Q3-306 | - | 0/1 | SOLVED: Derives η=hζ and ζ=(W/2w)√((1−m²)/(m²−h²)) via correct Vieta argument, matching the reference exactly. |
| Q3-307 | - | 0/1 | SOLVED: Correctly shows H(jw)=η/ζ>0, and that the phase is negative below w and positive above, matching the reference sign analysis. |
| Q3-308 | - | 0/1 | SOLVED: Correctly shows the numerator never vanishes for η>0, so there is no exact null, and gives notch depth η/ζ versus η=0 for a true zer |
| Q3-310 | - | 1/1 | CHALLENGE: Peak gain asked is the inverse's, ζ/η at the notch frequency; answer gives H's peak gain 1, missing the required result. |
| Q3-311 | - | 0/1 | SOLVED: The answer correctly gives G = 1/H, swapping the damping ratios at the same w, and verifies stability, unit DC gain and exact cancel |
| Q3-312 | - | 0/1 | SOLVED: Correctly derives /H(jw)/ = η/ζ = 0.2 and converts to 20log10(0.2) ≈ −13.98 dB, matching the reference. |
| Q3-313 | - | 0/1 | SOLVED: Correctly derives J as a sum of simple poles, with residues equal to signed multiplicities. This matches the reference; the extra re |
| Q3-314 | - | 0/1 | SOLVED: Correctly derives limit m−n via expansion and states it identifies only (negative) relative degree, not individual degrees. |
| Q3-316 | - | 1/1 | CHALLENGE: Restricts residues to ±1, but repeated roots give simple poles of J with residue ±m; residues may be any nonzero integer. |
| Q3-317 | - | 0/1 | SOLVED: Correctly derives J = J1 + J2 as a rational identity and shows that the opposite residues at the cancelled root vanish in the sum. |
| Q3-318 | - | 0/1 | SOLVED: The answer's −ω·Im J(jω) equals Re[jωJ(jω)], matching the reference, and it justifies the real part through the branch of the comple |
| Q3-319 | - | 0/1 | SOLVED: Correctly derives ΔG/G = hJ(x)+O(h²) and says the linear term cancels exactly when J(x), the signed reciprocal-distance sum, vanishe |
| Q3-320 | - | 0/1 | SOLVED: Correctly derives J_new(0)=J(0)+1/a, feasibility iff J(0)<0, unique a=-1/J(0); matches reference. |
| Q3-321 | - | 0/1 | SOLVED: Correctly concludes residue −2 forces a double pole in reduced G; cancelled factors contribute net zero to G'/G. |
| Q3-322 | - | 0/1 | SOLVED: Correctly shows the constant cancels, so J is unchanged; matches the reference, with extra correct partial-fraction detail. |
| Q3-323 | - | 0/1 | SOLVED: Correct shift A+αI ≥ 0, power-series nonnegativity of e^{At}, variation of constants with b,u,c ≥ 0; matches reference fully. |
| Q3-324 | - | 0/1 | SOLVED: The bound c^T(-A)^{-1}b follows from the nonnegative impulse response, and the unit step approaches it asymptotically, matching the  |
| Q3-325 | - | 0/1 | SOLVED: Correctly concludes no overshoot; output derivative c^T e^{At} b ≥ 0 gives monotone rise to the final value, matching the reference. |
| Q3-326 | - | 0/1 | SOLVED: Correct M₂ = −2cᵀA⁻³b, and a valid M-matrix proof that it is nonnegative; the flawed general-k aside is extra and unused. |
| Q3-327 | - | 0/1 | SOLVED: Correctly states vanishing iff no directed path (including length zero) from positive b entries to positive c entries; nonnegativity |
| Q3-328 | - | 0/1 | SOLVED: Correct resolvent identity N_δ − N = δN_δE_{ij}N with both inverses nonnegative via Metzler-Hurwitz; the sign slips are self-correct |
| Q3-329 | - | 0/1 | SOLVED: The answer gives the correct condition $-c^TA^{-1}b>0$ and the unique scale $\alpha=1/(-c^TA^{-1}b)$; the extra connectivity remark  |
| Q3-330 | - | 0/1 | SOLVED: Answer gives bound −UA⁻¹b via nonnegative convolution and proves tightness with constant input U approaching it asymptotically, matc |
| Q3-331 | - | 0/1 | SOLVED: Correctly derives ẏ(0⁺)=cᵀb from zero initial state and unit step, computing 2+3=5, matching the reference. |
| Q3-332 | - | 0/1 | SOLVED: Correctly derives A_d=e^{AT}, b_d=∫e^{As}ds b, proves nonnegativity via Metzler shift, and Schur stability via spectral mapping. |
| Q3-333 | - | 0/1 | SOLVED: The answer correctly gives Y = O_m x_0, consistency as Y ∈ Range(O_m), and the residual test (I − O_m O_m^†)Y = 0, matching the refe |
| Q3-334 | - | 0/1 | SOLVED: Answer gives set O_m^+Y + ker O_m and minimum-norm element O_m^+Y with correct orthogonality/Pythagorean argument, matching referenc |
| Q3-335 | - | 0/1 | SOLVED: Matches reference: uniqueness iff l annihilates ker(O_m), i.e., l = vO_m; reconstruction vY independent of chosen v. |
| Q3-336 | - | 0/1 | SOLVED: The proof shows ker O_m is A-invariant and then inducts correctly; the abandoned Step 2 attempt is self-corrected and has no effect. |
| Q3-337 | - | 0/1 | SOLVED: Shows calibrated stack equals invertible block-diagonal times O_m, so kernel and distinguishability are unchanged for every horizon. |
| Q3-338 | - | 1/1 | CHALLENGE: The objective requires R to be the full stacked covariance; the answer wrongly substitutes I⊗R, which is incorrect for general co |
| Q3-339 | - | 0/1 | SOLVED: The 90° rotation counterexample is valid: (C,A) is observable, A²=−I, so even samples never reveal the second state component. |
| Q3-340 | - | 0/1 | SOLVED: Gives correct condition ker O_J ⊆ ker CA^p, equivalently CA^p = L O_J (rank test), with valid necessity and sufficiency arguments. |
| Q3-341 | - | 0/1 | SOLVED: Correctly derives energy x^T O_m^T O_m x, positive definiteness from injectivity, sharp bound λ_min(O_m^T O_m) attained at eigenvect |
| Q3-344 | - | 0/1 | SOLVED: Correctly finds reachable subspace span{e_1,…,e_j} with dimension j, matching reference via valid Krylov/triangular argument. |
| Q3-345 | - | 0/1 | SOLVED: Correctly derives x1(t)=e^{λt}t^{n-1}/(n-1)!, leading coefficient 1/(n-1)!, and explains lower powers vanish via the shift structure |
| Q3-346 | - | 0/1 | SOLVED: Correct "No"; feedback alters only row 1, triangular structure leaves n−1 eigenvalues fixed at λ, matching reference. |
| Q3-347 | - | 0/1 | SOLVED: Correctly derives shifted companion polynomial, obtains K=(c,0,…,0), and proves uniqueness via coefficient comparison; minor sign-ch |
| Q3-348 | - | 0/1 | SOLVED: Correctly shows diagonal similarity gives nonzero superdiagonal ratios d_{i+1}/d_i, independent of λ; Jordan argument is extra corre |
| Q3-349 | - | 0/1 | SOLVED: The answer correctly derives the transfer function and the condition c_n=…=c_{n-r+2}=0, c_{n-r+1}≠0, matching the reference. |
| Q3-350 | - | 0/1 | SOLVED: Correctly builds A, applies x(0)=e3, and computes ẋ₂(0)=1 from row two, matching the reference. |
| Q3-351 | - | 0/1 | SOLVED: Correct "No"; non-normality (AAᵀ−AᵀA≠0) rules out orthogonal diagonalization. Calling symmetric and normal "equivalent" over the rea |
| Q3-352 | - | 0/1 | SOLVED: Correctly derives g_i(t)=e^{λt}t^{n-i}/(n-i)! and ratio t/(n-i), matching the reference; minor algebra-display slip doesn't affect r |
| Q3-353 | - | 0/1 | SOLVED: Both laws W_c'=SW_cS^T and W_o'=S^{-T}W_oS^{-1} correctly derived; correctly concludes individual traces not invariant with valid co |
| Q3-354 | - | 0/1 | SOLVED: Correctly shows W_cW_o similar to symmetric positive definite W_c^{1/2}W_oW_c^{1/2}, and that transformed product equals S W_cW_o S^ |
| Q3-356 | - | 0/1 | SOLVED: Correctly computes E = x(0)^T W_o x(0) = 2 + 20 = 22, matching the reference. |
| Q3-357 | - | 0/1 | SOLVED: Correct S=εI scaling, transfer invariance and preserved full rank; the diag(ε,ε⁻¹) example wrongly claims det→0 but is non-essential |
| Q3-358 | - | 0/1 | SOLVED: The answer correctly shows that SS^T=I means S is orthogonal, and that W_o↦SW_oS^T is an orthogonal similarity, which preserves its  |
| Q3-359 | - | 0/1 | SOLVED: Correctly derives E = tr(W_o W_c) and proves coordinate independence via Gramian transformations and trace similarity invariance. |
| Q3-360 | - | 0/1 | SOLVED: Correctly shows a and 1/a cancel in the transfer function, Gramians scale by a² and a⁻², product exactly preserved, A unchanged. |
| Q3-361 | - | 0/1 | SOLVED: Despite the confusing opening "Yes," the answer concludes it is impossible and correctly identifies observability (W_o ≻ 0) as the f |
| Q3-362 | - | 0/1 | SOLVED: Correctly derives W_c'=W_c/h and W_o'=hW_o via the Lyapunov equations, and shows their product is unchanged, matching the reference. |
| Q3-363 | - | 0/1 | SOLVED: Correct residues A=(z−a)/(b−a), B=(b−z)/(b−a); slow mode A sets the late sign, and when A=0 the positive fast term remains. |
| Q3-364 | - | 1/1 | CHALLENGE: The correct condition is z ≥ a, but the answer gives z ≤ b; it also misclassifies the cases z < a and z > b. |
| Q3-365 | - | 1/1 | CHALLENGE: Residue sign errors (B should be positive, C negative) lead to calling the extremum a minimum; it is actually a maximum. |
| Q3-367 | - | 0/1 | SOLVED: The answer correctly finds z=a+b and g''(0⁺)=−ab≠0, so the response is not flat to second order, matching the reference. |
| Q3-368 | - | 0/1 | SOLVED: The formula 1/a+1/b−1/z and the condition z<ab/(a+b) match the reference; the interpretive remarks are imprecise but not required. |
| Q3-369 | - | 0/1 | SOLVED: Correct partial fractions; ∂y/∂z = φ(t) with φ(0)=0 and φ'(t)=(e^{-at}−e^{-bt})/(b−a)>0, matching the reference. |
| Q3-370 | - | 0/1 | SOLVED: Correctly finds the slow-mode coefficient is proportional to (z−a)(1−e^{−aH}), vanishing only when z=a, matching the reference. |
| Q3-371 | - | 0/1 | SOLVED: Derivatives A and A(z−a−b) match reference; correctly recovers A and z, noting nonzero amplitude is necessary. |
| Q3-372 | - | 0/1 | SOLVED: Correct t = −ln(1−q)/a; explains cancellation gives zero residue for the b-mode. Minor messy residue notation doesn't affect results |
| Q3-373 | - | 0/1 | SOLVED: The flow-then-reset map $X_{k+1}=re^{-aT}X_k+rU(1-e^{-aT})/a+d$ matches the reference, and the reset-then-flow offset is correct. |
| Q3-374 | - | 0/1 | SOLVED: The answer correctly derives the condition /r/e^{-aT}<1 and the unique fixed point; the muddled period-2T remark doesn't affect the  |
| Q3-375 | - | 0/1 | SOLVED: Correctly derives X_{k+1}=X_k+Δ with Δ=U(e^{aT}−1)/a+d, classifies continuum versus drift, and proves no unique cycle. |
| Q3-376 | - | 0/1 | SOLVED: Matches reference with p=e^{-aT}: u=a(Y*−pX*)/(1−p), d=X*−rY*; both parts correct. |
| Q3-377 | - | 0/1 | SOLVED: Average U/a+(X*−U/a)(1−e^{-aT})/(aT) matches reference; correctly explains jump as measure-zero instant. |
| Q3-378 | - | 0/1 | SOLVED: Correctly derives the sampled fixed point, shows intra-cycle variation unless X*=U/a, and characterizes constancy exactly by d=(1-r) |
| Q3-379 | - | 0/1 | SOLVED: Decay exponent a − ln/r//T matches the reference growth rate −a + ln/r//T; flow and reset effects correctly shown to add in log scal |
| Q3-380 | - | 0/1 | SOLVED: Correctly derives R e^{-aT} < 1 with uniform bound (Re^{-aT})^k and necessity via constant r=R, matching the reference. |
| Q3-381 | - | 0/1 | SOLVED: Correctly derives r=0, d=H, matching the reference; reasoning that coefficient on x⁻ must vanish is sound. |
| Q3-382 | - | 0/1 | SOLVED: Answer correctly solves 0.4(5)+d=−1, giving d=−3, matching the reference exactly. |
| Q3-383 | - | 0/1 | SOLVED: Correct M0 and M1 cascade formulas derived; Fubini justified via absolute integrability with moment weights, matching the reference. |
| Q3-384 | - | 0/1 | SOLVED: Correctly derives M2 of convolution with cross term 2μ1μ2, shows variances add, and identifies the missed cross term. |
| Q3-385 | - | 0/1 | SOLVED: The example G(s)=(√2 s+1)/(s+1)², a signed, stable, strictly proper response with unit area and zero variance, matches the reference |
| Q3-386 | - | 0/1 | SOLVED: Correctly derives M1(y)=M0(p)M1(g) given M0(g)=0, concluding M1(g)=0; double-zero restatement is equivalent. |
| Q3-387 | - | 0/1 | SOLVED: Derives M0, M1+DM0, M2+2DM1+D²M0 correctly; at zero area, the second moment detects delay iff M1≠0, matching the reference. |
| Q3-388 | - | 0/1 | SOLVED: Weights a=1+m/D, b=−m/D match the reference; derivation of moment constraints is correct and complete. |
| Q3-389 | - | 0/1 | SOLVED: The output centroid c + 1/a is correct, and the answer rightly concludes that a and c are not individually identifiable from it. |
| Q3-390 | - | 0/1 | SOLVED: Correct Markov bound m/H, with a valid sharpness construction; the rectangular-pulse mean mismatch is a minor, easily fixed slip. |
| Q3-391 | - | 0/1 | SOLVED: Correct dominated-convergence justification and G(s)=M0−sM1+s²M2/2+o(s²); the later O(s³) is an unjustified minor slip. |
| Q3-392 | - | 0/1 | SOLVED: Says no, and gives a valid stable, strictly proper perturbation εs³/((1+s)(1+as)³), which is O(s³) at zero, so M₀, M₁ and M₂ are unc |
| Q3-394 | - | 0/1 | SOLVED: The answer derives the shifted constant α² − αd + k and gets the minimum α² − αd₀ + k₀ − √(α²D² + K²), matching the reference. |
| Q3-395 | - | 0/1 | SOLVED: Both minima and the strict criterion match the reference; the worst-case explanation is right, though the α=0 coincidence remark is  |
| Q3-396 | - | 0/1 | SOLVED: Correct infimum max(0, D−d0) and attainment iff d0>D; "root at s=0" slip (actually ±j√k0) doesn't affect the result. |
| Q3-397 | - | 0/1 | SOLVED: Correctly shows Hurwitz region is the convex open quadrant d>0, k>0, so the convex hull stays Hurwitz; matches reference. |
| Q3-398 | - | 0/1 | SOLVED: Correct supremum min(d0/D, k0/K); correctly states critical closed ellipse fails strict stability due to zero coefficient at axial e |
| Q3-399 | - | 0/1 | SOLVED: Correctly shows ω>0 requires d=0, impossible when the ellipse lies in d>0; origin crossing occurs exactly when the ellipse meets k=0 |
| Q3-400 | - | 0/1 | SOLVED: Correct interval [-d0-D, -d0+D] via Vieta; explicit construction with k=k0 proves every intermediate value is achieved. |
| Q3-401 | - | 0/1 | SOLVED: Answer gives d_max = d_0 + D = 7/2, matching the reference; reasoning is correct and complete. |
| Q3-402 | - | 0/1 | SOLVED: Correctly derives endpoint minimum offset max(K, αD), exact offset √(K²+α²D²), and proves their difference is strictly positive. |
| Q3-403 | - | 0/1 | SOLVED: Correct maximum 1/(/q/-r) and unique worst-case perturbation δ=-rq//q/ via reverse triangle inequality, with valid equality/uniquene |
| Q3-404 | - | 0/1 | SOLVED: The answer states singularity iff q is real and /q/≤r, matching the reference, and correctly explains why the disk-intersection argu |
| Q3-405 | - | 0/1 | SOLVED: Answer gives √(max(/Re q/−r,0)² + (Im q)²), matching the reference, with a correct case-based derivation. |
| Q3-406 | - | 0/1 | SOLVED: Correctly proves singularity on circle iff r=/q/; larger radii miss -q, matching the reference with valid necessity and sufficiency. |
| Q3-407 | - | 0/1 | SOLVED: The answer gives the correct margin (/q+c/−r)^+ and the correct optimal bias c = bq//q/; the uniqueness argument is implicit but ade |
| Q3-408 | - | 0/1 | SOLVED: Center q̄/(/q/²−r²) and radius r/(/q/²−r²) match the reference; it relies on the standard circle-inversion formula, checked against  |
| Q3-410 | - | 0/1 | SOLVED: Final condition matches reference exactly, including equality; derivation via independent coordinate clamping is correct. |
| Q3-411 | - | 0/1 | SOLVED: Minimizer t* = −Re(qe^{−jθ}) and minimum distance /Im(qe^{−jθ})/ both match the reference exactly, with a correct derivation. |
| Q3-412 | - | 0/1 | SOLVED: Answer correctly derives δ = 1 − q = −j, matching the reference, and verifies unit perturbed sensitivity. |
| Q3-413 | - | 0/1 | SOLVED: Correctly derives w* = (b−c)/(a+b−2c) and shows the denominator equals Var(n₁−n₂) > 0, which follows from positive definiteness. |
| Q3-415 | - | 0/1 | SOLVED: Minimum variance (ab−c²)/(a+b−2c), excesses (a−c)²/(a+b−2c) and (b−c)²/(a+b−2c), and equality cases c=a or c=b all match the referen |
| Q3-416 | - | 0/1 | SOLVED: Correctly shows w*=1/2 independent of c (since a−c>0) and minimum variance (a+c)/2 depends on c; one arithmetic slip is self-correct |
| Q3-417 | - | 0/1 | SOLVED: Answer derives exact excess variance (a+b−2c)ε² for all real ε, matching reference, with correct vanishing linear term. |
| Q3-418 | - | 0/1 | SOLVED: The answer correctly derives Cov(e,d) = w(a+b−2c)+c−b, half the variance derivative, and proves uniqueness using Var(d)=a+b−2c>0. |
| Q3-419 | - | 0/1 | SOLVED: Derives w=(b−c)/(a+b−2c+d²) matching the reference, with correct bias-plus-variance MSE and unit-sum constraint preserved. |
| Q3-420 | - | 0/1 | SOLVED: Correctly computes variance (1/4)(4)+(1/4)(9)=3.25=13/4, matching the reference. |
| Q3-421 | - | 0/1 | SOLVED: Shows fused bias equals wβ+(1−w)β=β for every w, so no constant unity-sum fusion eliminates a common bias. |
| Q3-422 | - | 0/1 | SOLVED: Derives the white fused variance, the output spectrum /H/²σ_f²(w), and the same w* minimizer wherever H≠0; the overstated "iff" is n |
| Q3-423 | - | 0/1 | SOLVED: Correct second-order recurrence, exceptional periods ωT=nπ with first-order recurrence y_{k+1}=(-1)^n e^{-aT} y_k matches reference. |
| Q3-424 | - | 0/1 | SOLVED: Matches reference: ωT = π/2 + mπ, m ≥ 0, with correct columns, orthogonality, and nonzero-column conditions. |
| Q3-426 | - | 0/1 | SOLVED: Correctly derives ω' ≡ ω (mod 2π/T), restricted to positive values. Damping is uniquely determined, and the conclusion of no unique  |
| Q3-427 | - | 0/1 | SOLVED: Correct scaled rotation, norm e^{-aT}, determinant e^{-2aT}, and a = -ln(det)/(2T) all match the reference. |
| Q3-428 | - | 0/1 | SOLVED: Correct scaling factor, bound 0<T≤2a/(a²+ω²), and boundary case giving orthogonal (norm-preserving) update all match the reference. |
| Q3-429 | - | 0/1 | SOLVED: Derives B_d = A^{-1}(e^{AT}-I)e_1 with correct explicit form; proves nonvanishing via det A ≠ 0 and /eig(e^{AT})/ = e^{-aT} < 1. |
| Q3-430 | - | 0/1 | SOLVED: Correctly shows rotation preserves norm, e^{-aT}=1/2, giving first-sample norm 3, matching the reference. |
| Q3-431 | - | 0/1 | SOLVED: The core argument is correct: e^{λT}>0 for real λ, so no negative multiplier. The ωT=2kπ parity slip (should be odd π) isn't require |
| Q3-432 | - | 0/1 | SOLVED: Correct optimal sensor c=x(t0)/‖x(t0)‖ with maximum e^{-at0}‖x0‖; explicit rotation form matches reference. |
| Q3-433 | - | 0/1 | SOLVED: Lifted update x₂ = p²x₀ + pg·u₁ + g·u₂ matches the reference; it correctly says the later command dominates because the earlier one  |
| Q3-434 | - | 0/1 | SOLVED: The answer gets u₀=X/[g(p−1)]<0 and u₁=−u₀>0, matching the reference. Its boxed "either ordering" claim is wrong but explicitly corr |
| Q3-435 | - | 0/1 | SOLVED: Correct interval [p²x₀ ± gU(1+p)], with both inclusions proven; equal-command path covers all interior points, matching reference. |
| Q3-436 | - | 0/1 | SOLVED: Answer correctly concludes No, showing g(1+p)=b(1-e^{-2aT})/a and identical multiplier p²=e^{-2aT}, matching the reference. |
| Q3-437 | - | 0/1 | SOLVED: Ratio (1−p)/(aT−1+p) matches reference; hold and tail areas correctly derived. |
| Q3-438 | - | 0/1 | SOLVED: The final orbit x_k* = (-1)^{k+1} gU/(1+p) matches the reference, and uniqueness and geometric attraction via p^k are proven; the co |
| Q3-439 | - | 1/1 | CHALLENGE: The boxed range 0≤K≤p/g wrongly excludes the valid negative gains (p−1)/g<K<0; the correct interval is (p−1)/g<K≤p/g. |
| Q3-440 | - | 0/1 | SOLVED: Correctly applies x_{k+1}=p x_k + g u_k, solving 3=2+2u_k to get u_k=1/2, matching the reference. |
| Q3-441 | - | 0/1 | SOLVED: The answer shows the ZOH gain g/(1−p)=b/a and derives the correct relative excess aT/(1−e^{−aT})−1, matching the reference. |
| Q3-443 | - | 0/1 | SOLVED: Correct h0=1, hk=(r-1)r^(k-1), and the sum vanishes via the geometric series; the abandoned partial-fraction line is a harmless slip |
| Q3-444 | - | 0/1 | SOLVED: Correctly derives E = 2/(1+r) and explains negative r gives larger energy, positive r smaller; minor interpretive slips don't affect |
| Q3-446 | - | 0/1 | SOLVED: Correct gain 2/(1+r), r=2/M−1, and valid proof that −1<r<1 for all M>1; minor commentary slip irrelevant. |
| Q3-447 | - | 0/1 | SOLVED: Correctly shows two-sided constants map to zero (not identifiable) and resting step gives y[0]=A (identifiable), matching reference. |
| Q3-448 | - | 0/1 | SOLVED: Correct output y_k=(1-r^k)/(1-r), y_0=0, limit 1/(1-r), with valid error-recurrence convergence proof matching the reference. |
| Q3-449 | - | 0/1 | SOLVED: Correctly shows any delayed inverse z^{-d}(1-rz^{-1})/(1-z^{-1}) keeps an uncancelled pole at z=1, so no stable causal inverse exist |
| Q3-450 | - | 0/1 | SOLVED: Correct squared gain, constant negative derivative, peak 2/(1+r) (/1+r/=1+r) uniquely at ω=π mod 2π; matches reference. |
| Q3-451 | - | 0/1 | SOLVED: Correct variance 2σ²/(1+r) and proof it exceeds σ² for all /r/<1; only the trivial σ²=0 equality case goes unstated. |
| Q3-452 | - | 0/1 | SOLVED: Derives d=(1−z0)/(z0−r), matching reference; correctly shows G(1)=d≠0, so DC zero is not preserved. |
| Q3-453 | - | 0/1 | SOLVED: Correctly derives a>0, ab>1 (implying b>0) and concludes the region touches neither axis at any finite point. |
| Q3-454 | - | 0/1 | SOLVED: Correct factorization (s+a)(s²+b), crossing frequency 1/√a, and real root −a<0 shown strictly stable; matches reference. |
| Q3-455 | - | 0/1 | SOLVED: Correct unique minimizer a=b=√(1+ε) via AM-GM; Routh-Hurwitz conditions a,b>0, ab>1 verified for strict stability. |
| Q3-457 | - | 0/1 | SOLVED: Correctly computes p(-1) = -1 ≠ 0 and concludes -1 is not a pole; extra Routh–Hurwitz detail is correct. |
| Q3-458 | - | 0/1 | SOLVED: Matches reference: single lower-left corner check A_->0, B_->0, A_-B_->1, with correct necessity and monotonicity-based sufficiency  |
| Q3-459 | - | 0/1 | SOLVED: Matches the reference: a=r+p, b=1/r+rp with p>0. Both inclusions are proved via exact division and the quadratic Hurwitz condition. |
| Q3-460 | - | 0/1 | SOLVED: Correctly shows reversal equals s³p(1/s), roots reciprocate preserving real-part sign, and nonzero constant term excludes zero roots |
| Q3-461 | - | 0/1 | SOLVED: Correctly finds a=b=3 with triple pole at -1, and validly proves realness via conjugate-root argument. |
| Q3-462 | - | 0/1 | SOLVED: Correct Routh column, two sign changes giving two RHP poles, and positive coefficients rule out real RHP roots: a complex-conjugate  |
| Q3-463 | - | 1/1 | CHALLENGE: The answer wrongly calls the symmetric M = e^{A2h}e^{A1h} non-symmetric and boxes M^T M instead of the actual period matrix. |
| Q3-464 | - | 0/1 | SOLVED: The answer gives the correct product e^{-4h} < 1 and correctly concludes both multipliers cannot exceed one simultaneously. |
| Q3-465 | - | 0/1 | SOLVED: Monodromy eigenvalue analysis is correct, and the final condition ch < 2 sinh h matches the reference, though the sinh step is hand- |
| Q3-467 | - | 0/1 | SOLVED: Correctly derives symmetric part with eigenvalues/determinant condition, same for both modes, yielding 0 < c ≤ 2 matching reference. |
| Q3-468 | - | 0/1 | SOLVED: Shows reversed map is M^T with the same spectrum; diagonal entries 1 and 1+(ch)^2 swap, so the maps differ. Matches the reference. |
| Q3-469 | - | 0/1 | SOLVED: Answer gives x₂(h)=e^{-h}, matching the reference, with correct derivation and consistent matrix-exponential verification. |
| Q3-470 | - | 0/1 | SOLVED: Correctly derives the symmetric non-scalar M (off-diagonal e^{-2h}ch) and concludes the gain is non-uniform; the extra sqrt(λ) slip  |
| Q3-471 | - | 0/1 | SOLVED: θ* = π/2 − ½·arctan(2/(ch)) gives the same line as (d, λ−1), which is the top eigenvector; the answer correctly states it is unique  |
| Q3-472 | - | 0/1 | SOLVED: Correctly derives the boundary ch = 2sinh h, shows a unique positive root, and proves instability below it and stability above it. |
| Q3-473 | - | 0/1 | SOLVED: Correct magnitude argument: /s+a/ ≥ a > b ≥ /b e^{-sT}/ for Re(s) ≥ 0, valid for all T ≥ 0. |
| Q3-474 | - | 1/1 | CHALLENGE: Final result correct, but the explanation is wrong: at a=b the magnitude equation forces ω=0, not nonzero ω. The real gap is equa |
| Q3-475 | - | 1/1 | CHALLENGE: The boxed delay uses π−arcsin(a/b), which is not arccos(−a/b); its cosine is −√(b²−a²)/b, so every T_k is wrong. |
| Q3-476 | - | 0/1 | SOLVED: Correctly derives Re[(ds/dT)^{-1}] = 1/(ω²+a²) > 0, giving positive crossing direction (destabilizing); matches reference despite va |
| Q3-477 | - | 0/1 | SOLVED: The answer correctly gives the stability interval 0 ≤ T < arccos(−a/b)/√(b²−a²); the crossing-direction step is only asserted, but i |
| Q3-478 | - | 0/1 | SOLVED: Spacing 2π/√(b²−a²) and asymptotic 2π/√(2a(b−a)) both match the reference; the extra interpretive remarks don't affect any required  |
| Q3-479 | - | 0/1 | SOLVED: Correctly proves no nonnegative real root exists by sign argument; instability must be oscillatory via complex-conjugate crossing, m |
| Q3-480 | - | 0/1 | SOLVED: Answer correctly reduces to s+5=0, giving s=-5 and time constant 1/5, matching the reference. |
| Q3-481 | - | 0/1 | SOLVED: Correctly derives b=(r−a)e^{−rT}, feasible iff r>a, and unique. The dubious dominance discussion goes beyond what the question requi |
| Q3-483 | - | 0/1 | SOLVED: Shows all-pass unit modulus so magnitude is a-independent; unwrapped phase −2arctan(ω₀/a) strictly increasing in a, uniquely recover |
| Q3-484 | - | 0/1 | SOLVED: Correctly derives difference 2a/(a²+ω²) from the all-pass factor and integral π, independent of a, matching the reference. |
| Q3-485 | - | 0/1 | SOLVED: Correctly forces F=(a+s)/(a-s) via rational-function identity; pole at s=a>0 unstable for all a; cancellation argument addressed. |
| Q3-487 | - | 0/1 | SOLVED: Correctly computes H_a(0)=G(0)=2/9 and explains the all-pass factor equals a/a=1 at DC for any a>0. |
| Q3-489 | - | 0/1 | SOLVED: Shows T=N/(D+N), gcd(N,D+N)=gcd(N,D)=1 by subtraction, so no cancellation; zeros and multiplicities preserved, matching reference. |
| Q3-490 | - | 0/1 | SOLVED: Matches reference: unique m = −D(p)/N(p) when N(p)≠0 (no cancellation by coprimeness); no finite m when N(p)=0 since D(p)≠0. |
| Q3-491 | - | 0/1 | SOLVED: Correctly derives T_k = N/(D+kN) and shows (k1−k2)N = 0 with N nonzero, so k1 = k2; the coprimality argument is valid. |
| Q3-492 | - | 0/1 | SOLVED: Derives u/n = −1/(1+PM) = −DB/(DB+NA) and high-frequency limit −1, matching the reference exactly. |
| Q3-493 | - | 0/1 | SOLVED: The weights v = −a/(b−a) and w = b/(b−a) match the reference, and they are derived correctly from the zero-DC and unit-1/s constrain |
| Q3-494 | - | 0/1 | SOLVED: Correct interval 1<k<b/a with valid sign analysis; both endpoints properly excluded (constant numerator at k=1, zero at origin at k= |
| Q3-495 | - | 0/1 | SOLVED: Both limits correctly derived: 1/(s+a)^2 as transfer and t·e^{-at} as impulse response, with valid justification and consistency che |
| Q3-496 | - | 0/1 | SOLVED: Correct peak time ln(b/a)/(b-a); h(0)=0, h→0 at infinity, and h>0 inside, so neither endpoint attains the maximum. |
| Q3-497 | - | 0/1 | SOLVED: Correct proof via differentiation/Wronskian with nonzero determinant a−b; correctly shows a=b allows c₁=−c₂≠0 vanishing identically. |
| Q3-498 | - | 0/1 | SOLVED: Correct answer /γ/<1; the recursion forces coefficients (-γ)^n, whose divergence for /γ/≥1 proves necessity. Support argument is bri |
| Q3-499 | - | 0/1 | SOLVED: Correct squared gain, minimum /1−/γ//, odd multiples of π/T for γ>0 and even multiples for γ<0, matching the reference. |
| Q3-500 | - | 0/1 | SOLVED: Correctly derives P/T − s = −Ts²/2 + O(s³) via Taylor expansion, matching the reference; extra remarks are correct. |
| Q3-501 | - | 1/1 | CHALLENGE: Answers "yes" but correct answer is no; on [0,T) y=u forces zero input, induction gives zero everywhere. |
| Q3-502 | - | 0/1 | SOLVED: Correct coefficients f_k=(-γ)^k from the forced recursion, and the correct residual echo γ(-γ)^m at (m+1)T. |
| Q3-503 | - | 0/1 | SOLVED: Correct τ*=arccos(−1/3)/√8≈0.6756, rightward crossing, stable before it, and infinite delay margin when delays are interchanged; jus |
| Q3-504 | - | 0/1 | SOLVED: Correct unreduced polynomials; the constant terms force k_i>0 and k_i<0, which are contradictory, so the answer "No" matches the ref |
| Q3-505 | - | 0/1 | SOLVED: U=(1−ω²+2jω)/(1−ω²) matches reference (1+jω)²/(1−ω²); correctly identifies ω=1 as the only infeasible frequency via transmission zer |
| Q3-506 | - | 0/1 | SOLVED: Correct formula, boundary and impossibility cases; comparison argument validly proves optimality despite messy self-corrected sign d |
| Q3-507 | - | 0/1 | SOLVED: Matches reference: geometric gap distribution, P=(4^n−1)/3, mean (1−p)/(4p−3) for p>3/4, infinite for p≤3/4 despite a.s. finiteness. |
| Q3-508 | - | 0/1 | SOLVED: Answer matches reference: u1=-3t/4, u2=3/4, x1(1)=-3/8, x2(1)=5/8, energy 3/4; derivation correct. |
| Q3-509 | - | 0/1 | SOLVED: Correct v=±(1,1)/√2, F=v(s+2)/(s+3)², valid necessity argument via left zero direction at s=1; uniqueness follows from inversion. |
| Q3-510 | - | 0/1 | SOLVED: Correct range 0≤L<k; valid storage function with LaSalle, and the admissible linear law φ=Lx correctly shows necessity. |
| Q3-511 | - | 0/1 | SOLVED: Correct K, multiplier, worst case at T+δ, threshold δ<(1/a)ln(2−e^{−aT}), with necessity; omitted inter-sample bound and wrong side  |
| Q3-513 | - | 0/1 | SOLVED: Taps f0=−2cosθ, f1=1 and leading ratio 2 sinθ/ε/ match the reference; extra commentary doesn't affect required results. |
| Q3-514 | - | 0/1 | SOLVED: Results match the reference in both regimes. The claim f'≤c/2 is false, but the earlier correct identity f'/f=c/(2√·)≤1 gives the sa |
| Q3-515 | - | 0/1 | SOLVED: Correctly finds trace-allowed taps (1,2,-3) and (3,-2,-1), shows both give a+b>0, concluding observations are incompatible. |
| Q3-516 | - | 0/1 | SOLVED: Correct u=2, v=-1, w=3, fault at k=3 with error +5; pairwise non-proportional parity columns validly prove unique isolability. |
| Q3-517 | - | 0/1 | SOLVED: Matches reference: bound 1/(2−2^{-N}) via Y(2)=0, unique constant-error shaper u_k=(2^N−2^k)/(2^{N+1}−1), realizability and uniquene |
| Q3-518 | - | 1/1 | CHALLENGE: The boxed A has the wrong sign on b. Its exponential is [[0,1/8],[-2,0]], not M, so the family and the velocity selection are wro |
| Q3-519 | - | 0/1 | SOLVED: Matches reference: C12=(1+5k)/(1+3k), strictly increasing, no sign reversal, range [1,5/3) with lower attained, upper only limit. |
| Q3-520 | - | 0/1 | SOLVED: Log-convexity via Cauchy–Schwarz rules out distinct rates; the forced trace 8·2^{-t} K matches the reference for any finite model or |
| Q3-521 | - | 0/1 | SOLVED: Correctly derives p=q=hr, existence iff 0<h<1, the unique metric up to scale, and the e^{-t} bound under arbitrary switching. |
| Q3-522 | - | 0/1 | SOLVED: Matches reference: H=3+√5, τ=1/ln φ, T(−1)=−(1+√5); negative root correctly rejected with valid derivation. |
| Q3-523 | - | 1/1 | CHALLENGE: Answer claims a unique root (a≈0.60) exists; reference proves f(a)>3log2 for all a>0, so the record is inconsistent with no compa |
| Q3-524 | - | 0/1 | SOLVED: Correct settings (6,4,2)/11 with optimum 2/11; uniqueness argument via opposite-slope crossing is sloppy ("strictly convex" misstate |
| Q3-525 | - | 0/1 | SOLVED: Correct poles 1 and 4, G(s)=6/((s+1)(s+4)); the convexity argument for φ validly proves δ=3 is the unique separation. |
| Q3-526 | - | 1/1 | CHALLENGE: Answer gives α=1, p=2, q=−1, x₋₁=2; correct is p=3, q=−2, α=(1±√17)/2 with two solutions. |
| Q3-527 | - | 0/1 | SOLVED: The result 9(e^{-2}-1) matches the reference, and the nonzero determinant 1-e^{-2} correctly establishes that the periodic cycle is  |
| Q3-528 | - | 0/1 | SOLVED: Correct polynomial (a=1/2, b=11, c=27/2), range 1<k<4, b-consistency noted, and endpoints correctly excluded as marginal imaginary p |
| Q3-530 | - | 0/1 | SOLVED: Finds both reduced transfers, 2/(s+1) at ω=1 and 6/(s+3) at ω=3, and correctly shows the frequency label is not unique. |
| Q3-531 | - | 1/1 | CHALLENGE: Final answer (1/2,−2,3/2,0) with error 4 is wrong; correct unique optimum is (0,−1/2,0,1/2) with worst-case error 1. |
| Q3-532 | - | 1/1 | CHALLENGE: The period formula T=4d+2h is wrong; the correct T=4(h+d) gives h=1, not h=2, and the family h=3−d. |
| Q3-533 | - | 0/1 | SOLVED: Correctly finds g=e^{-t}(t-1)(t-3), gain 1+8e^{-3}, gives the sign-input sharpness argument, and shows no finite time attains it. |
| Q3-534 | - | 0/1 | SOLVED: Correct minimax value 2M/N−1 at n=N, valid matching upper bound and indistinguishable-trajectory lower bound for every measurement t |
| Q3-535 | - | 1/1 | CHALLENGE: The answer omits the quadruples with z>4, namely (K,z,a,b)=(4,z,4,z), where the cancelled pole is b; it requires a≤4 incorrectly. |
| Q3-536 | - | 1/1 | CHALLENGE: For D=0 the answer claims the whole line θ+=−θ−, but k>0 gives only the open ray sgn(S)(θ+−θ−)>0, excluding the origin. |
| Q3-537 | - | 1/1 | CHALLENGE: Wrong moment equations (∫te = A+B/4+C/9 correct but solved wrongly); gets A=-1/7,B=-10/7,C=18/7, one crossing instead of two at - |
| Q3-538 | - | 1/1 | CHALLENGE: Answer claims m=5 with no valid coefficients; reference gives m=4 with unique coefficients, and the m=4 infeasibility derivation  |
| Q3-539 | - | 0/1 | SOLVED: Correct gains Kp=15, Kd=6 with S(0)=1/16; the complex-pair bound b ≤ (3+r)² ≤ 16 holds, and the self-corrected slip doesn't affect r |
| Q3-540 | - | 1/1 | CHALLENGE: The late-origin case maps label 1 to true index 1 (3/2) instead of index 2 (7/4), so that branch is never actually checked. |
| Q3-542 | - | 0/1 | SOLVED: Correctly finds K=4 and T−a=2 with a>0 free, and proves stability for every such triple via Routh–Hurwitz. |
| Q3-543 | - | 1/1 | CHALLENGE: The answer sets τ1τ2τ3=√6 (so abc=6) instead of 6 (abc=36), so its incompatibility proof addresses the wrong system. |
| Q3-544 | - | 0/1 | SOLVED: Correctly finds a=1/2, n=3, total area 3, with valid peak-location and geometric-convergence justification. |
| Q3-545 | - | 0/1 | SOLVED: Correctly finds a=4, b=7; the discriminant of 3s²+8s+7 is negative, so no repeated poles (including triple) at any positive gain. |
| Q3-546 | - | 1/1 | CHALLENGE: The first-minimum location is wrong, so K comes from an unjustified "assume M=1" step. Overdamped/critical exclusion is asserted, |
| Q3-547 | - | 0/1 | SOLVED: The maximum (3+2√2)/288 and directions ±(cos π/8, sin π/8), proportional to (1, √2−1), match the reference; axial directions are cor |
| Q3-548 | - | 0/1 | SOLVED: Correct τ₁=4/3, τ₂=5/3, T=20/3 and 25/3; the ramp is validly rejected because steady tracking requires equal, constant slopes, and t |
| Q3-549 | - | 0/1 | SOLVED: Peak at 4 rad/s, c=16, d=2√3, k=4√3, and interval (√19−√3, √19+√3) all match the reference; numeric approximations are slightly off. |
| Q3-550 | - | 0/1 | SOLVED: Derives r=1/2, a=ln2, C=−2L, g=1+3L; consistency requires ln2=3/4, which is false, so no such plant exists. |
| Q3-553 | - | 0/1 | SOLVED: Correctly finds k=6, a=1, b=2, ω=√2 rad/s, and proves uniqueness via sum/product quadratic with ordering. |
| Q3-555 | - | 0/1 | SOLVED: m=52/√481, n=−26/√481 matches the reference √(13/37)(4s−2)/(s²+2s+5); the sign comes from direction and the scale from the modulus. |
| Q3-556 | - | 0/1 | SOLVED: Correct area K/(1+K)^2, gain counts (two/one/none), reciprocal roots, initial slope K distinguishing branches; proof logic slightly  |
| Q3-558 | - | 0/1 | SOLVED: Gains a=−1/2, b=3/2 and the no-finite-settling conclusion are correct; the early algebra slip (p=−1) is superseded by a valid deriva |
| Q3-559 | - | 0/1 | SOLVED: Matches reference: peak height 2√2/3 V, initial slope 2√6 V/s, and correctly affirms the sign-flipped negative peak shares energy an |
| Q3-560 | - | 0/1 | SOLVED: Correct h, c, feasibility D ≤ AT²/4, coast-vanishing transition, and proof that the larger root gives negative coast or coincides. |
| Q3-561 | - | 0/1 | SOLVED: The answer correctly identifies off-thresholds A:-3, B:-2, C:-1, tracks each relay along the path, and gets the reference's final fo |
| Q3-562 | - | 0/1 | SOLVED: Finds b=2, r=3, threshold H=6 attained, final z=5 mm, matching the reference. |
| Q3-563 | - | 0/1 | SOLVED: Correctly finds T=π/ω and that the only optimal command is two half steps at the window endpoints; the proof steps are sound. |
| Q3-565 | - | 0/1 | SOLVED: Correct h_min = (√(d²+2k) − d)/k, with valid necessity and sufficiency arguments; the mid-text sign slip is self-corrected and doesn |
| Q3-566 | - | 0/1 | SOLVED: Answer gives I∈[6,9), matching reference, with correct endpoint proofs (I=6 single cap at V=9.5; I=9 both capped at V=8) and uniquen |
| Q3-567 | - | 0/1 | SOLVED: Correctly finds τ=2, r_L=1/2, r_S=−1/3, verifies jump timing at 6 μs, and late-time voltage 9/7 V matches reference. |
| Q3-568 | - | 0/1 | SOLVED: Correctly derives H = ln(7/3), t1 = ln(4/3), t2 = ln(16/3), with valid monotonicity proofs for ascending and descending branches. |
| Q3-569 | - | 0/1 | SOLVED: Both pairs (1/2,4),(2,1) found; inverse taps (-c)^j forced uniquely, summable only for /c/<1; exclusion and sufficiency proven corre |
| Q3-570 | - | 0/1 | SOLVED: Matches reference: g=2, k=1, var w=21, slope −1/3 ≠ g, with consistent moments verified for feasibility. |
| Q3-571 | - | 0/1 | SOLVED: Correctly finds n=3 and w=(1,i) with output y1−iy2, and validly shows rejection with w1=1 uniquely fixes w2's phase. |
| Q3-572 | - | 0/1 | SOLVED: Correctly finds w=1, variance 1 V², handles negative weights, and identifies entire interval [-1/2,3/4] as least-favorable. |
| Q3-573 | - | 0/1 | SOLVED: Correct M=[[2,1],[1,2]] via the positive-definite square root, f₁=3/2 and a₂=−1/2; the sign argument is adequate though briefly just |
| Q3-574 | - | 0/1 | SOLVED: Correctly derives J=2(c+1)/3, T⁺=(c²+8)/3, giving strict loss for -1<c<1 with equal energy at both endpoints. |
| Q3-575 | - | 0/1 | SOLVED: Correctly finds α=β=1, gives a valid scaled integral and turning-point convergence, and proves the period strictly decreases, matchi |
| Q3-576 | - | 0/1 | SOLVED: The supremum ε is correct and unattained for all ε. The ε=1 error formula omits an e^{-t} term, but the final result is unaffected. |
| Q3-577 | - | 0/1 | SOLVED: Correct interval [3/7, 6/5], with endpoints realized by constant timings. The proof of attraction from outside the interval is sketc |
| Q3-578 | - | 1/1 | CHALLENGE: The extremal trajectory's second leg, D−v(T−t), is discontinuous at t* and has slope +v; it should be D+v(T−t). The mirror trajec |
| Q3-579 | - | 0/1 | SOLVED: The formula λ = (e^{-ah}+ah−1)/(ah(1−e^{-ah})) matches the reference, and both strict bounds are proved correctly via monotonicity a |
| Q3-580 | - | 0/1 | SOLVED: Correctly identifies θ=π/2, 3π/2 with invisible subspace span(e₂); argument that cosθ≠0 forces b=0 is valid. |
| Q3-581 | - | 0/1 | SOLVED: z=2√3, p=6√3, K=4/√3 match the reference, and the uniqueness argument from ω²=zp and p=3z is sound. |
| Q3-582 | - | 0/1 | SOLVED: Correctly finds q=1/2 and shows any q<1/2 gives negative real part at finite ω, failing for large finite k. |
| Q3-584 | - | 0/1 | SOLVED: Correct inversion, zero weighted-moment condition ∫e^{-s/2}r=0, and unique initialization x(0)=−½∫₀ᵀe^{-s/2}r match reference; bound |
| Q3-585 | - | 0/1 | SOLVED: Correctly finds a=3, b=7/2, σ=1/2; both coefficients positive for all K≥0, so stability is preserved and no failure gain exists. |
| Q3-586 | - | 0/1 | SOLVED: Correct h = π/2 + kπ (k≥0), correct derivation via cos h factor, and valid argument that single sample retains nonzero 5/2 ripple. |
| Q3-587 | - | 0/1 | SOLVED: Correct q=p/(1+p), unique via strict monotonicity of q/(1+q), costs equal; no terminal-state equality assumed. |
| Q3-588 | - | 0/1 | SOLVED: Bounded command u_k=-2^k for k<0, 0 otherwise; peak truncation error 2^{-m}; m=⌈log₂(1/δ)⌉ matches the reference. The m=0 slip doesn |
| Q3-589 | - | 0/1 | SOLVED: Correct R0=2, branches (1,1),(1/4,1/4), minimality and repeated-time-constant argument all match the reference. |
| Q3-590 | - | 0/1 | SOLVED: C1=3 and C2=1/2 match the reference. The proof correctly shows D(-4) is nonzero (it equals -g², which is -gh when h=g), so the zero  |
| Q3-591 | - | 0/1 | SOLVED: Answer finds b=5, a=5, c=4, compliance 4/9, and correctly explains that the spectrum fixes only c² while compliance flips sign with  |
| Q3-592 | - | 0/1 | SOLVED: Correct fixed point φ, valid 1/4 contraction on [1,2] after one step, and uniform bound (1/4)^{n-1} matching the reference. |
| Q3-593 | - | 0/1 | SOLVED: Closed-form ΔI(g) ∝ g(bc−ad)² is correct, so ad=bc is the invisibility condition and every g>0 is otherwise detectable; denominator  |
| Q3-594 | - | 0/1 | SOLVED: Correct ratio 1+(k−2)λ(1−λ), maximum at λ=1/2 with (R₁+R₂)²/(4R₁R₂), unbiased only at λ∈{0,1}; matches reference. |
| Q3-595 | - | 0/1 | SOLVED: Matches reference: family (s,4,2−s), s∈[0,2], outer damping exactly 2, nonnegativity and attainability established including endpoin |
| Q3-596 | - | 1/1 | CHALLENGE: Answer gives limiting impact interval 2 (fall time only); between impacts includes rise and fall, so correct value is 4. |
| Q3-597 | - | 0/1 | SOLVED: Correctly finds x0=0, v=5, C=4, peak 6.25<8; cutout never trips, zero duration, matching reference. |
| Q3-600 | - | 1/1 | CHALLENGE: The uniqueness proof wrongly claims F'<0 on (0,1.9); actually F'(1.8)≈0.37>0. The single sign change of F' is never proved. |
| Q3-601 | - | 1/1 | CHALLENGE: Minimum cost is 162/13≈12.46, not 48; also J(a)→∞ at endpoints claim is false. |
| Q3-602 | - | 1/1 | CHALLENGE: The answer reports the maximum discrepancy as (9+√57)/4, which is the squared error; the discrepancy ‖Eu‖ is √((9+√57)/4). Direct |
| Q3-603 | - | 0/1 | SOLVED: Discriminant −K²(4K+27), classification, triple pole s=−2 at K=0, double s=−7/2 and simple s=1 at K=−27/4 all match reference. |
| Q3-604 | - | 1/1 | CHALLENGE: Claims unique model, missing the attainable j=1 family c(s+1)(s+2)/[(s+3)(s+4)^2] where (s+3) pole cancels in F_i. |
| Q3-605 | - | 0/1 | SOLVED: Matches reference: ω free in (0,π/2), φ=π/2−ω, g0=1/sinω, g1=2/sin2ω; all four samples validated. |
| Q3-606 | - | 0/1 | SOLVED: The answer finds b=1/11 and contraction factor 2/11, and correctly shows the mean gain 23/22>1 fails to predict the steady mean. |
| Q3-607 | - | 0/1 | SOLVED: Correctly classifies 0<z<2, derives rate (2/h)artanh(z/2), proves it exceeds a via positive series, and shows divergence as z↑2. |
| Q3-608 | - | 1/1 | CHALLENGE: The answer misses that tick-to-tick energy strictly decreases for 0<kh<2, and omits the kh=2 boundary (energy repeats) and growth |
| Q3-609 | - | 0/1 | SOLVED: The interval bT/2 ± (L²T²−b²)/(4L) matches the reference; the envelopes and the convex-combination attainability argument are correc |
| Q3-610 | - | 0/1 | SOLVED: Correctly shows the first harmonic forces antipodal stations with equal weights 1/2, so the second harmonic survives; no two-station |
| Q3-611 | - | 0/1 | SOLVED: Correct d=3, α=β=1/2; right-half-plane argument properly shows zero/pole factors contribute zero net phase, resolving wrapping ambig |
| Q3-612 | - | 0/1 | SOLVED: Correctly finds every placement ties at worst-case error 1/2 and no strict improvement, since the untouched leg retains its sharp 1/ |
| Q3-613 | - | 0/1 | SOLVED: Matches reference: θ=2π/3, b=A/2, A=4πm/(2π+3√3), degenerate branches rejected, ω not identifiable. |
| Q3-614 | - | 0/1 | SOLVED: Correctly identifies 8/9 as impulse phase, c=1, r=-1/2, and rigorously rejects other cyclic shifts via geometric-ratio test. |
| Q3-615 | - | 0/1 | SOLVED: Correctly shows the t¹ term forces α=0, then the K-independent t² term d₀/2 remains, so no design works; matches the reference. |
| Q3-616 | - | 0/1 | SOLVED: Correct unique triple ℓ=1, f=−3, g=−2 with a valid necessity argument; the x₂ coefficient slip (fℓ instead of f) doesn't change resu |
| Q3-618 | - | 0/1 | SOLVED: Correct minimum max m_i, valid injectivity lower bound, and a construction with Vandermonde-based recovery from any positive-length  |
| Q3-619 | - | 0/1 | SOLVED: Correctly derives k=2, poles −2 and −5, center −7/2, stability, and shows negative gains give separation below 1 or complex roots. |
| Q3-620 | - | 0/1 | SOLVED: Correctly identifies both neighboring pairs as controllable on the zero-sum subspace and (1,3) as uncontrollable; the PBH/Kalman arg |
| Q3-621 | - | 0/1 | SOLVED: The final answer is correct: feasible iff v^Tf>0 or f=0, minimum trace //f//²/(v^Tf) attained by ff^T/(v^Tf), with valid proofs desp |
| Q3-622 | - | 0/1 | SOLVED: Finds exactly ±(2,1) and correctly proves the sensor output is invariant under x0→−x0 for all t, matching the reference. |
| Q3-623 | - | 1/1 | CHALLENGE: Ignores conjugate ω=2πn−π/3 aliases and unordered-pair ambiguity; wrongly claims second sampler halves aliases, when all first-ex |
| Q3-624 | - | 0/1 | SOLVED: Correctly finds initial states (c,0,c) in ker A, concludes equilibrium, and proves continuation for all time via analyticity and uni |
| Q3-625 | - | 1/1 | CHALLENGE: For δ<9/16 the answer picks the root (3+√(9−16δ))/8 before the minimum; settling requires the smaller root (3−√(9−16δ))/8. |
| Q3-626 | - | 0/1 | SOLVED: The slope aℓ/((a+k_p)ℓ+k_i) > 0 is correct, and the intercept is given in solvable form matching the reference. No bounded ramp erro |
| Q3-627 | - | 0/1 | SOLVED: The bound (a²+4π²/T²)E matches the reference, and the equality waveforms are correctly characterized as fundamental-mode sinusoids o |
| Q3-629 | - | 1/1 | CHALLENGE: Constant term is 2+2A+B = -1, not 0; numerator s²+2s-1 has root -1+√2, so one RHP pole, not zero. |
| Q3-630 | - | 1/1 | CHALLENGE: Never derives correct z−p=m(ω1+ω2); final z+p formula is wrong/incomplete with placeholder "sgn adjustments"; uniqueness argument |
| Q3-631 | - | 0/1 | SOLVED: Correctly derives p=2, n=3 uniquely from slope and its derivative, verifies them, and notes any K>0 fits the data. |
| Q3-632 | - | 0/1 | SOLVED: Correctly finds the unique optimum p=q=√P and shows the same design is optimal at all positive frequencies; minor "maximally flat" m |
| Q3-634 | - | 1/1 | CHALLENGE: The boxed range 0≤η<min(1,1/a) wrongly excludes η=1 when a<1, although aη=a<1 is asymptotically stable there. |
| Q3-635 | - | 0/1 | SOLVED: Correctly derives τ=h and stencil (1/2, 0, −1/2), minimal noise factor 1/2, with valid uniqueness via strict convexity. |
| Q3-636 | - | 0/1 | SOLVED: Matches the reference: p=-1 is necessary, 0<q<2 gives convergence, and q=1 gives deadbeat regulation; the reasoning is essentially c |
| Q3-637 | - | 0/1 | SOLVED: The gain max(/a//r,/b/r), the infimum √/ab/, attainment at r=√/a/b/, and the single-failed-link and both-zero classifications all ma |
| Q3-638 | - | 1/1 | CHALLENGE: The boxed robust condition uses strict inequality, but the reference includes equality, H ≥ Cm(1−m), since the bound is unattaine |
| Q3-639 | - | 0/1 | SOLVED: Answer finds K=1/8 and K=5/8, both stabilizing, and correctly identifies only K=1/8 as giving a monotone step response, matching the |
| Q3-640 | - | 0/1 | SOLVED: The answer correctly finds stability for -8<g<1 and the final range 1≤g<8, including g=1 and excluding g=8. |
| Q3-641 | - | 0/1 | SOLVED: Correct interlacing ω_j² < λ_j < ω_{j+1}², with λ_n > ω_n²; monotonicity proves simplicity; no root below ω₁²; degree-n count comple |
| Q3-642 | - | 0/1 | SOLVED: The minimum k=(r−1)(3−r)/(2−r) with r=1/c matches the reference; the cases c≥1, 1/2<c<1 and c≤1/2 are correct, with c=1/2 unattained |

Entries challenged on at least 1 of 1 tries: 49 of 592.
