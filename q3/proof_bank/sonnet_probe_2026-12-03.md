# Sonnet stand-in probe of the 42 selected bank entries (2026-12-03)

Diagnostic only; see q3/proof_bank/sonnet_probe.py. Judge: claude-opus-5-5, tool-free.

| Bank | Submission | Verdict | Model |
|---|---|---|---|
| Q3-072 | Q3-007 | SOLVED: Characteristic polynomial matches the reference; positive coefficients give stable roots, and the origin pole correctly moves to about −h/(V₁+V₂). | claude-sonnet-5-5 |
| Q3-089 | Q3-008 | SOLVED: Correct constant u=(V−v₀)/T, feasibility /V−v₀/≤AT, Cauchy–Schwarz bound with a.e. uniqueness all match the reference. | claude-sonnet-5-5 |
| Q3-105 | Q3-009 | SOLVED: Magnitude equality proven via symmetric /H/² and reversed-polynomial conjugate form; transfers coincide only at α=1/2, matching reference. | claude-sonnet-5-5 |
| Q3-121 | Q3-010 | SOLVED: Correctly concludes no; iterating Fx=x gives x=Fⁿx=0, matching the reference; eigenvalue argument is extra, correct detail. | claude-sonnet-5-5 |
| Q3-128 | Q3-011 | SOLVED: Correctly finds K = −7/4 and verifies by substitution; the extra root and stability analysis is also correct. | claude-sonnet-5-5 |
| Q3-139 | Q3-012 | SOLVED: Correct quadratic, positive root chosen, and simplification 1−2ζ²+2√(1−ζ²+ζ⁴) matches the reference; first-crossing reasoning is valid. | claude-sonnet-5-5 |
| Q3-147 | Q3-013 | SOLVED: K = 0.2 matches the reference, since the high-frequency gain Kp/z = 5K is set to 1; the extra details are also correct. | claude-sonnet-5-5 |
| Q3-168 | Q3-014 | SOLVED: Derives H* = X_H − (X_H − L)e^{−aτ}, proves uniqueness via strict monotonicity and feasibility via L < H* < X_H for all τ>0. | claude-sonnet-5-5 |
| Q3-179 | Q3-015 | SOLVED: T = nπ/ω and x(T) = (−1)^n e^{−σT}x0 match the reference; the "x0 ≠ 0" aside is a minor unrequired slip. | claude-sonnet-5-5 |
| Q3-190 | Q3-016 | CHALLENGE: The sharpness witness is wrong. u_minᵀZ⁻¹ ≠ v_minᵀ/σ_min; the correct choice is E = ε q v_minᵀ. | claude-sonnet-5-5 |
| Q3-202 | Q3-017 | SOLVED: Answer gives y(τ+1) = (1 − e^{-4})/4 ≈ 0.245, matching the reference exactly with correct derivation. | claude-sonnet-5-5 |
| Q3-206 | Q3-018 | SOLVED: Correctly derives h(0)=Y as the unique equilibrium initialization and explains zero-state yields pulse Y e^{-t/T} unless Y=0. | claude-sonnet-5-5 |
| Q3-231 | Q3-019 | SOLVED: Correctly shows L=PC→0 from strictly proper P and finite C(∞), giving S→1 and T→0, matching the reference. | claude-sonnet-5-5 |
| Q3-235 | Q3-020 | SOLVED: The answer correctly derives the ramp min(t/T, 1), exact settling at t = T, and explains why an exponential tail never exactly reaches its limit. | claude-sonnet-5-5 |
| Q3-262 | Q3-021 | SOLVED: The derived sensitivity dr/dz = -K/(2r+2+K) matches the reference, and the zero sum is correctly explained by the z-independent pole sum. | claude-sonnet-5-5 |
| Q3-268 | Q3-022 | SOLVED: The answer gives n(−K)^{q/n} when n divides q and 0 otherwise, matching the reference, and correctly explains the cancellation from rotational symmetry. | claude-sonnet-5-5 |
| Q3-288 | Q3-023 | SOLVED: Derives h̄=(q̄/b)², τ=2Aq̄/b², and shows doubling inflow doubles τ, matching the reference exactly. | claude-sonnet-5-5 |
| Q3-309 | Q3-024 | SOLVED: Correctly gives D=1, G(s)=2(η−ζ)ws/(s²+2ζws+w²), and area G(0)=0, explained by the zero at s=0 making the positive and negative lobes cancel. | claude-sonnet-5-5 |
| Q3-315 | Q3-025 | SOLVED: Correctly shows equal J iff G₂=cG₁ (c≠0 real), proves sufficiency via vanishing log-derivative of quotient; matches reference. | claude-sonnet-5-5 |
| Q3-343 | Q3-026 | SOLVED: Correct condition b_n ≠ 0; the reversed Krylov matrix is actually upper triangular, not lower, but the diagonal b_n and determinant ±b_n^n are right. | claude-sonnet-5-5 |
| Q3-355 | Q3-027 | SOLVED: The answer correctly takes S = W_c^{-1/2}, which gives W_c' = I and W_o' = W_c^{1/2} W_o W_c^{1/2}, matching the reference. | claude-sonnet-5-5 |
| Q3-366 | Q3-028 | SOLVED: Correct response (e^{-at}−e^{-bt})/(b−a), strictly positive pulse with zero terminal value, area 1/(ab), matching reference. | claude-sonnet-5-5 |
| Q3-393 | Q3-029 | SOLVED: Correctly gives d₀>D and k₀>K with necessity/sufficiency via axial endpoints, and validly explains why center testing fails. | claude-sonnet-5-5 |
| Q3-442 | Q3-030 | SOLVED: Correctly derives u=(x₁−p·x₀)/g and equilibrium bu/a, matching the reference; both identifiable without earlier samples. | claude-sonnet-5-5 |
| Q3-445 | Q3-031 | SOLVED: Correctly derives y[n]=rⁿ and concludes 0≤r<1, handling r=0 and negative r exactly as the reference does. | claude-sonnet-5-5 |
| Q3-456 | Q3-032 | SOLVED: Correctly derives the region a>0, b>1/a via Routh–Hurwitz and proves convexity using the epigraph of the convex function 1/a. | claude-sonnet-5-5 |
| Q3-482 | Q3-033 | SOLVED: The time unit T gives the valid two-parameter form z+α+βe^{-z}=0 with inverse s=z/T; T=0 is handled separately; half-plane preservation is proved. | claude-sonnet-5-5 |
| Q3-486 | Q3-034 | SOLVED: Matches reference: order 2 at a=2 via true cancellation, order 3 elsewhere, a=3 is pole coincidence without cancellation. | claude-sonnet-5-5 |
| Q3-488 | Q3-035 | SOLVED: Correctly derives NB/(DB+NA) reduced by gcd, and gives a valid coprime example (N=s−1, B=s−1) showing cross-cancellation. | claude-sonnet-5-5 |
| Q3-512 | Q3-036 | SOLVED: Matches reference: condition k2²≥2k1, weights q1=k1², q2=k2²−2k1, P positive definite, closed loop Hurwitz, observability/controllability justified. | claude-sonnet-5-5 |
| Q3-529 | Q3-037 | SOLVED: Correct interval [1, 17/13], correct derivation, sign constraints verified, and both endpoints explicitly shown feasible with rms exactly 1. | claude-sonnet-5-5 |
| Q3-541 | Q3-038 | SOLVED: Region, shifted-coordinate lemma, robustness and marginal cases match the reference; the one wrong imaginary part (0.97 vs 1.98) affects no result. | claude-sonnet-5-5 |
| Q3-551 | Q3-039 | SOLVED: Correct minimum 1/2, unique gain (1, 1/4); proof covers real, repeated and complex poles and matches the reference argument. | claude-sonnet-5-5 |
| Q3-552 | Q3-040 | SOLVED: Correctly finds h=1, unique start 1/2 via monotone terminal map, peak 1−e⁻¹, and rules out endpoint-touching pulses. | claude-sonnet-5-5 |
| Q3-554 | Q3-041 | SOLVED: Matches the reference: a=ln4/T, r=8ln2·m/(3T), region 0<m<3T/(8ln2), and correct boundary meanings for r→0 and r→1. | claude-sonnet-5-5 |
| Q3-557 | Q3-042 | SOLVED: Correctly derives c=4 and 2<b<6 with both endpoints excluded, and correctly argues no real pole can equal −1 at included points. | claude-sonnet-5-5 |
| Q3-564 | Q3-043 | SOLVED: Matches the reference: n=4, coefficients (1,−2,3,−2,1), unique, and the minimum is not achievable with nonnegative increments. | claude-sonnet-5-5 |
| Q3-583 | Q3-044 | SOLVED: Matches the reference: B_max = 2√(AC) or A+C, unity-DC B = 2(A+C/3−1), and admissibility 0 ≤ B ≤ B_max, correctly expanded. | claude-sonnet-5-5 |
| Q3-598 | Q3-045 | SOLVED: Correctly finds r=0 only; proves period-2 alternation for residues outside I∩J, with ties handled by the half-open intervals. | claude-sonnet-5-5 |
| Q3-617 | Q3-046 | SOLVED: Correct solution e₂=−ℓ²te^{−ℓt}, peak ℓ/e at t=1/ℓ, range 0<ℓ<eM, and fast poles correctly ruled out. | claude-sonnet-5-5 |
| Q3-628 | Q3-047 | SOLVED: The answer correctly derives a+b=15 and 0<a<15, reconstructs C, checks the cancellations at −2 and s=1, and verifies internal stability. | claude-sonnet-5-5 |
| Q3-633 | Q3-048 | SOLVED: The answer gets n=2 and the unique design a₁=a₂=ω₀(√2−1)=ω₀cot(3π/8), with correct phase, delay and minimality arguments. | claude-sonnet-5-5 |

CHALLENGE: 1 of 42
