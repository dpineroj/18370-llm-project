### q2-d081
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (pressure up -> command up -> reverse-acting valve lowers pressure: negative feedback; sensor gain 6 is a harmless distractor)
Labels: ok (B3 would also fit; B6 acceptable since a stated claim with justification is judged)
Defects: none
Severity: none

### q2-d085
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (residue of k/[s(s+6)] at s=-6 is -k/6; 1/(s+2) contributes no e^{-6t}; absent iff k=0)
Labels: ok
Defects: none (easy: the mode vanishes only when the term is literally removed, but unique and well-posed)
Severity: none

### q2-d089
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (resonant forcing, e(0)=0 gives t e^{-6t}; checked by substitution)
Labels: ok
Defects: none (control framing is thin; it is a first-order ODE with resonant input, but time response of an error equation is in scope)
Severity: none

### q2-d093
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (spectral abscissa = max Re = -6, decay margin 6)
Labels: ok (A2 would also fit)
Defects: none. "Spectral abscissa" is not defined in the text but is a standard term (largest real part of the poles/eigenvalues); the pole list removes any ambiguity.
Severity: none

### q2-d097
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Monodromy e^{A2}e^{A1} = e^{-2}[[1,6],[6,37]], eigenvalues e^{-2}(19 +/- sqrt(360)); spectral radius ~ 5.14 > 1, unstable (same result for either start order). Statement false.
Labels: ok
Defects: none
Severity: none

### q2-d101
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (angle condition 2*phi + 0 = 180 deg -> phi = +/-90 deg; small-K check (s+6)^2 ~ -K/2 gives s = -6 +/- j sqrt(K/2))
Labels: ok
Defects: none
Severity: none

### q2-d105
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (clockwise count = -6 = Z - 6, Z = 0)
Labels: ok
Defects: none (cosmetic: capital "True" mid-sentence)
Severity: none

### q2-d109
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. d/dt(x3 - 2x1 - 6x2) = 0 and zero start; controllability matrix [B, AB, A^2B] = [(1,0,2),(0,1,6),0] has rank 2, so (x1,x2) free and x3 = 2x1 + 6x2 on the whole reachable set.
Labels: ok
Defects: none
Severity: none

### q2-d113
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (|Ki/(j6)| = 2 -> Ki = 12)
Labels: ok
Defects: none ("parallel PI" pins the Kp + Ki/s form, excluding the Kp/Ti reading)
Severity: none

### q2-d117
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (k = 1, 2k/p = 6 -> p = 1/3)
Labels: ok
Defects: none
Severity: none

### q2-d121
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Reception multiplier 2-(2-1/64) = 1/64; per cycle 2^m/64 = 2^{m-6}; converges iff m <= 5. Boundary m = 6 gives cycle multiplier exactly 1 (no convergence for x0 != 0), correctly excluded. Cycle phase at start is irrelevant.
Labels: minor: D2 is questionable for a scalar difference equation (D3 fits better); otherwise ok
Defects: none
Severity: none

### q2-d125
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (sat(x)/x = 1 on |x|<=6, 6/|x| in (0,1) outside; within [0,1])
Labels: ok
Defects: none
Severity: none

### q3-d034
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Difference w obeys d/dt[(6+t)w] = -2w, so (6+t)w' = -3w, w = (6/(6+t))^3 = 216/(t+6)^3. Trap (J' term) is legitimate.
Labels: ok
Defects: none
Severity: none

### q3-d038
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. r/2 - y jumps from -1-1 = -2 to 1-4 = -3, jump -1; impulse area 6*(-1) = -6. The formula uses measured y, so the sensor jump counts; the proportional term contributes no impulse.
Labels: ok
Defects: none
Severity: none

### q3-d042
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Controller 1/L = conj(2-6j) = 2+6j; L(1+delta) = -1 -> 1+delta = -(2+6j) -> delta = -3-6j; Im = -6. (Without the conjugation one gets +6, which is the intended trap.)
Labels: C1 understates it (convention conversion + critical-point equation); C2 or C3 fits better
Defects: none
Severity: none

### q3-d046
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. e = h - x obeys e' = -3e + 12u (observer omits the 6u feedthrough); e(0)=0, u=1 -> e -> 4, not zero. Statement false.
Labels: ok
Defects: none
Severity: none
