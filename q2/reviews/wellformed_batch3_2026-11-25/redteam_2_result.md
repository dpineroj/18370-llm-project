### q2-d037
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (2*T1' = -3(T1-T2), 10*T2' = +3(T1-T2) => 2T1+10T2 conserved; normalized so a+b=1: a=1/6, b=5/6)
Labels: ok (B6 wrapper with a numeric end; B1/B2 would also fit)
Defects: none substantive. The 3 W/K conductance does not affect the answer (a harmless distractor). "Temperature difference" is implicitly T1-T2, consistent with the stated direction of flow. Uniqueness holds because a+b=1 and proportionality to (2,10) fix both coefficients.
Severity: none

### q2-d041
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (residue at s=-5 is (s+8)/(s+7) evaluated there = 3/2; the e^{-7t} coefficient is -1/2)
Labels: ok
Defects: none
Severity: none

### q2-d045
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y(2)=1-e^{-10}, followed by a free decay e^{-5h})
Labels: ok
Defects: none. Calling a first-order lag a "filter" is cosmetic; this is a standard time-response computation.
Severity: none

### q2-d049
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Edot = 0 for all future time requires xdot = 0 identically, so xddot = 0, and the ODE gives 7x = 0, so x(0) = 0. This is the LaSalle argument.)
Labels: ok
Defects: minor wording. It has two asks (explain, then give the value), but only one quantity is graded. Initial velocity must also be zero; the question asks only for displacement, so the answer is still unique.
Severity: none

### q2-d053
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Departure angle = 180 - atan(1/2) - 90 = 63.4 deg, which points rightward. Perturbation check: delta = -K/den'(p0) = K(2+4j)/20, so the real part increases.
Labels: ok
Defects: none. "Larger real part" is unambiguous (-5 moves toward -4.9).
Severity: none

### q2-d058
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (p^2/(225+p^2) <= 1/10 gives 9p^2 <= 225, so p <= 5, inclusive)
Labels: ok
Defects: scope risk only. The question is pure filter attenuation with no feedback context ("unity-DC low-pass filter"). It survives (a) as first-order frequency-response magnitude, but a strict grader could read it as filter design. Framing it as a sensor or noise filter in a loop would remove the risk.
Severity: minor (scope wording)

### q2-d062
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (the only unobservable mode is stable at -5, so (A,C) is detectable)
Labels: ok
Defects: none. "The pair" is implicitly (A,C); that is acceptable.
Severity: none

### q2-d066
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (R = 10/s^3 and e_ss = lim 10 s^{m-2}/K. With m=2 the error is the finite nonzero 10/K; with m=3 it is 0. A type-3 loop can be stabilized with zeros.)
Labels: ok (B4 would also fit)
Defects: none
Severity: none

### q2-d071
a: pass (borderline)  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The zeros of an N-tap average are at 2*pi*k/N, k not 0 mod N, so N must be a multiple of 5 and of 6, giving N=30. This stays true under the alternative reading where "period 5 samples" includes the aliased frequency 4*pi/5 (and 5*pi/3 for period 6): N=30 nulls those as well, and no smaller N does.
Labels: ok
Defects: scope risk. The content is FIR comb-zero placement (signals/DSP). The "sampled servo / sensor disturbance" wrapper is thin and a strict reading of (a) could fail it. Tying the filter to loop behavior (for example, the disturbance's effect on the controlled output) would harden it.
Severity: minor (scope risk)

### q2-d075
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (min |15j + delta| = 15 - r, attained at delta = -j r; 15 - r >= 5 gives r <= 10, with the closed boundary included)
Labels: ok
Defects: none
Severity: none

### q3-d018
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (u = r + x/5 + u gives 0 = r + x/5, which at t=0 reads 0 = 1, so there is no solution; the algebraic loop is ill-posed)
Labels: ok (C3 is arguably better: a well-posedness/algebraic-loop trap is a nonstandard feature)
Defects: none. The infeasible interconnection is the intended trap, and the question asks about it explicitly, so this is not a self-contradictory premise.
Severity: none

### q3-d023
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (6 x -45 deg = -270 deg, unwrapped and not +90)
Labels: ok
Defects: none
Severity: none

### q3-d027
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (2(2.5-5) + I = 15, so I = 20)
Labels: ok
Defects: minor wording. "In normalized signal units ... in volts" mixes units awkwardly, and "before integration" is slightly opaque (it means the stored integrator value before this step's update). The answer is still unique.
Severity: minor (wording)

### q3-d031
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (the output follows to 10 as the input reaches 15; after reversal |9-10| = 1 < 5, so the output holds at 10)
Labels: ok
Defects: none. This is backlash as a nonlinear element, which is in scope via describing-function material.
Severity: none
