### q2-d078
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (dh' = 2u du - dh = 12du - dh; du = -2dh gives -25)
Labels: ok
Defects: "signed coefficient ... in the linearized closed-loop level equation" does not fix the form of the equation. Written as d(dh)/dt + 25 dh = 0, the coefficient would be +25. The standard state form d(dh)/dt = -25 dh gives -25, so the answer is still unique under the natural reading.
Severity: minor

### q2-d082
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (6x'' = 4x'' - x + d gives 2x'' = -x + d, still second order with nonzero leading coefficient)
Labels: ok
Defects: none
Severity: none

### q2-d086
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (F = (s+6)/(6(s+1)): proper, stable and unique)
Labels: ok
Defects: none
Severity: none

### q2-d090
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (needs T >= 12/2 = 6; reading the deadline as x(T)=12 or as reaching it at some t <= T gives the same set)
Labels: A3 is acceptable; A10 or A8 (actuator-limit constraint) would fit at least as well.
Defects: none
Severity: none

### q2-d094
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Vdot = v(-6x-2v) + 6xv = -2v^2)
Labels: ok
Defects: Calling the mass "unforced" while the servo applies u is slightly self-contradictory wording. It is clearly meant as "no external input", and the answer is unaffected.
Severity: minor

### q2-d098
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (8 - 6 = 2)
Labels: ok
Defects: none
Severity: none

### q2-d102
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (relative degree 3 gives asymptotes at +-60 deg and 180 deg, so two branches enter the RHP for all large K; false)
Labels: B6 should be B3, because the deliverable is a true/false decision with no justification asked.
Defects: label only
Severity: minor

### q2-d106
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (GM = 12 - m >= 6 gives m <= 6, endpoint inclusive)
Labels: ok
Defects: The question does not say the loop is closed-loop stable or that it is open-loop stable. Gain margin as a stability margin presupposes this, and for an open-loop-unstable loop "gain margin" can be read as a lower margin, which changes the meaning. Under the standard definition GM = 1/|L(j w_pc)| the answer is unique.
Severity: minor

### q2-d110
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (A = diag(-6,0), C = [1 1]; O = [[1,1],[-6,0]], det = 6, nonzero)
Labels: ok
Defects: none
Severity: none

### q2-d114
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s^2 + (6+b)s + a = s^2 + 3ps + 2p^2, so a = 2p^2 and b = 3p - 6)
Labels: ok
Defects: none
Severity: none

### q2-d118
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (e^{-6})
Labels: ok
Defects: none
Severity: none

### q2-d122
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (-6/24 = -0.25 rounds to 0 with no tie, so u = 0 for all time and x stays at 1/24)
Labels: ok
Defects: none
Severity: none

### q2-d126
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (on time 2h/2 = h, off time 2h/1 = 2h, both >= 6 gives h >= 6, inclusive)
Labels: ok. The scope is borderline but acceptable: on-off control with hysteresis appears in A&M.
Defects: none
Severity: none

### q3-d035
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (sympy: A = s+6, B = -(2s+7)/(s+1). The map (D,N) -> (M,U) has determinant -2/(s+8), which is nonzero, so A and B are unique.)
Labels: ok
Defects: none. A is improper, but the question does not ask for causality.
Severity: none

### q3-d039
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (the basin of -1 is x0 < 2, so p > 0. At p = 0, x0 = 2 is an unstable equilibrium. At p = 3, x0 = -1 is the equilibrium itself, which counts as converging.)
Labels: ok
Defects: none
Severity: none

### q3-d043
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Im = 0 gives sin w (1 + 2cos w) = 0, so w = 2pi/3 with m = 8 or w = pi with m = 6. A numeric sweep confirms these two, and m = 2 touches -1 only as w -> 0, which is excluded.)
Labels: ok
Defects: none
Severity: none

### q3-d047
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (integral of u^2 = 2k, so k <= 5; k = 0 does not converge)
Labels: ok
Defects: none
Severity: none
