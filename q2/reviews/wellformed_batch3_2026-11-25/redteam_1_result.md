### q2-d036
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (J = 2 + 75/5^2 = 5)
Labels: ok
Defects: none. Tried two attacks: (1) the gear ratio could be misread, but the question says "load speed = motor speed / 5", so the inertia is divided by 25, not multiplied; (2) "Referred to the load" is ruled out by the explicit "referred to the motor".
Severity: none

### q2-d040
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (7 poles > 5 zeros, so the transfer function is strictly proper and D = 0; minimality is irrelevant)
Labels: ok
Defects: The wording has small problems. "Rational SISO transfer" is missing the word "function". A "Can it ...?" question answered with "true or false" is awkward, because "false" has to be read as "no". The answer is still unique.
Severity: minor

### q2-d044
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Tp = pi/omega_d = pi/5; with no zeros and positive DC gain, the first extremum is the first peak)
Labels: ok
Defects: none
Severity: none

### q2-d048
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The change in energy is (g^2-1)y^2 - (24/25)x^2. At x=0, y!=0 a strict decrease needs g<1, so U=1. At g=1 the state (0,y) has equal energy before and after, so the endpoint is correctly excluded. The trap (asymptotic stability holds for g<25) is legitimate.
Labels: ok
Defects: none
Severity: none

### q2-d052
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((-21 - (-5))/2 = -8)
Labels: ok
Defects: none
Severity: none

### q2-d057
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. G(j2) = 5 - 2j, so y = 3 Re[(5-2j)e^{j2t}] = 15cos2t + 6sin2t.
Labels: ok
Defects: "Quadrature gain of minus 2" alone is convention-dependent: if quadrature gain means the sine coefficient per unit input, it would be +2. The "i.e. imaginary part = -2" clause settles it. The phrase "using a cosine reference" is unclear but harmless. The answer is still unique.
Severity: minor

### q2-d061
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The constraints are 2u0+u1 = 10 and u0+u1+u2 = 0. The minimum-norm solution is u = (5, 0, -5), so u0 = 5.
Labels: B5 is defensible, but B1 fits better: no spec is designed here; one optimal value is computed. The relabel is optional.
Defects: none. The minimum-energy reachability input is slightly beyond the AM08 core, but it is reachability material, so it stays in scope.
Severity: none

### q2-d065
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The derivative acts only on -y. Because y is continuous with a bounded derivative, there is no impulse.
Labels: ok
Defects: none. "PID loop" is used without describing the integral path, which does not affect the answer.
Severity: none

### q2-d069
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((1 - e^{-5T})/5)
Labels: ok
Defects: none. The phrase "for arbitrary initial level" is redundant.
Severity: none

### q2-d074
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. N(A) reaches its maximum at A = d*sqrt2, where N_max = 2/(pi d) = 2/(5pi). kN = 1 has a solution iff k >= 5pi/2. Including tangency gives 5pi/2.
Labels: ok
Defects: none. "Admissible" means "kN(A)=1 has a solution with A>d". This is implicit but the only sensible reading.
Severity: none

### q3-d017
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The nominal trajectory is x0 = 5e^t for t>0, so delta xdot = delta x + 5e^t delta u.
Labels: ok
Defects: none. The trap is linearizing about a time-varying trajectory rather than an equilibrium, and it is fair.
Severity: none

### q3-d022
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. x = m/(1-mt) escapes at t = 1/m for m>0. Staying finite on [0,1/5] needs m<5, and m=5 blows up exactly at the endpoint. For m<=0 the denominator stays above 0. The set is {-2,...,4}.
Labels: A4 is borderline because this is finite escape and existence of solutions (AM08 Sec. 3/4 existence-uniqueness example), not a stability test. A10 or A3 would fit better. Minor.
Defects: none. The question is well-formed.
Severity: none

### q3-d026
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. From y0: p0 + 10 = 11, so p0 = 1. Then p1 = 1 + v0 + 5 and y1 = p1 = 11, so v0 = 5.
Labels: B5 does not fit because nothing is designed to meet a spec; the task is computing an initial state. Suggest B1. D2 rather than D3 also fits better, because state difference equations and an output equation are given.
Defects: none
Severity: none

### q3-d030
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. x = (1 - cos5t)/25. At t = T = 2pi/5, x = 0 and xdot = 0, so every sample is zero, but x(T/2) = 2/25. The answer is false.
Labels: ok
Defects: none. The premise "sampled positions all equal zero" is consistent: it follows from the dynamics and does not contradict them.
Severity: none
