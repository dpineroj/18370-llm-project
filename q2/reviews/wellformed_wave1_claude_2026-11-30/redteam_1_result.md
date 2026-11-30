### q2-d225
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (F = 50*20 + 1000*9.8*0.02 = 1196)
Defects: none (grade direction is fixed by the given equation's sign; all parameters given)
Severity: none

### q2-d238
a: fail  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (k_eq = 6*3/9 = 2, omega = sqrt(2/0.5) = 2)
Defects: Pure spring-mass vibration (series-spring natural frequency) with no feedback/control element; under the strict content rule it is mechanics/vibration, not control (only defensible as AM ch. 2 modeling). Parameters complete, answer unique.
Severity: minor (content criterion borderline; answer unique)

### q2-d245
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (omega_180 = sqrt(3), |L| = K/8, GM = 8/K = 2 -> K = 4)
Defects: none
Severity: none

### q2-d249
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Y = P/(1+PC) * 1/s = 1/(s^2+3s+3), integral = Y(0) = 1/3; closed loop stable)
Defects: none
Severity: none

### q2-d253
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y = 1 - 2e^{-t} + e^{-2t}; at ln2: 1 - 1 + 1/4 = 1/4)
Defects: none
Severity: none

### q2-d257
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (10/4 = 5/2)
Defects: none (trivial but well-formed)
Severity: none

### q2-d261
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (K = -s(s+1)(s+5) at s=-6 = 30; s=-6 has 3 real poles to its right, so on the K>0 locus)
Defects: none
Severity: none

### q2-d265
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (zero at s = 2/tau = 5)
Defects: none material; "location" answered as the scalar 5 (meaning s = 5) is acceptable.
Severity: none

### q2-d269
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (F(0) = -(1/3)/(2) = -1/6)
Defects: none
Severity: none

### q2-d273
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (impulse response t e^{-t} >= 0, L1 norm = 1; u = 1 gives y -> 1, so no M < 1 works)
Defects: none
Severity: none

### q2-d277
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (1/(s+3) * 1/(s+3) = 1/(s+3)^2)
Defects: none
Severity: none

### q2-d281
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (p12 = 1/4, p22 = 1/4, p11 = 2p22 + 3p12 = 5/4)
Defects: none
Severity: none

### q2-d285
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (rest set |2e| <= 0.5 -> |e| <= 1/4; boundary is an equilibrium)
Defects: none (from outside, e approaches 1/4 only asymptotically, but the question asks for the largest possible rest error and the boundary point is a valid rest point)
Severity: none

### q2-d289
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y[k] = 0.5y[k-1] + 0.5u[k-1]: 0, 1/2, 3/4, 7/8)
Defects: none
Severity: none

### q2-d293
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (relative degree 2 -> -40 dB/dec)
Defects: none
Severity: none

### q2-d297
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (1/(2*0.3*sqrt(0.91)) = 1.74714 -> 1.747; zeta < 0.707 so peak exists)
Defects: none
Severity: none

### q2-d301
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (180 - 135 - 90 = -45)
Defects: none
Severity: none

### q2-d305
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (n-m = 4, angles 45, 135, 225, 315)
Defects: none
Severity: none

### q2-d309
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (upper triangular, eigenvalues -1, -2)
Defects: none
Severity: none

### q3-d081
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (solved node equations with sympy: 4(s^2+s+2)/(s^3+7s^2+10s+12), already reduced)
Defects: none
Severity: none

### q3-d085
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (P = 1 RHP pole, closed-loop s^2+s+6 stable so Z = 0, N = Z - P = -1; numeric winding of 1+L over the stated contour = +1 counterclockwise)
Defects: none
Severity: none
