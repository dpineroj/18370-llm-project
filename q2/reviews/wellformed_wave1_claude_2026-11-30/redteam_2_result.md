### q2-d226
a: fail  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (omega^2 = k(1/J1+1/J2) = 16, omega = 4; eigenvalues +-4j checked numerically)
Defects: Borderline under the strict content criterion. This is a free two-inertia torsional vibration mode with no input, feedback or controller, so it is pure vibration and modal analysis. Defensible only as A&M ch. 2/4 modeling (eigenvalues of A). Small wording inconsistency: it says "normalized units" but asks for the answer in rad/s.
Severity: minor (content borderline; the answer is unique)

### q2-d242
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((1,3): y(0+)=G(inf)=1, y(inf)=G(0)=3)
Defects: none
Severity: none

### q2-d246
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y=1-e^{-t}-2te^{-t}, minimum at t=1/2, value 1-2e^{-1/2} = -0.21306, checked by simulation)
Defects: none
Severity: none

### q2-d250
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y=1-e^{-t}(cos2t+0.5 sin2t), first zero of the bracket at t=pi/2-atan(2)/2 = 1.0172 s, checked by simulation)
Defects: none
Severity: none

### q2-d254
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (closed-loop pole z=0.5 is stable; e_ss = lim (z-1)E = T/0.5 = 1/5)
Defects: none
Severity: none

### q2-d258
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (omega T/2 = 0.1 rad = 5.7296 deg -> 5.730)
Defects: none
Severity: none

### q2-d262
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((2, 1/2))
Defects: none
Severity: none

### q2-d266
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (false: the zero at s=2 is in the RHP)
Defects: none (the "because" clause makes the statement false under either reading)
Severity: none

### q2-d270
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((3s+5)/(s(s+1)(s+3)), already reduced)
Defects: none
Severity: none

### q2-d274
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (steady state x1=1, x2=1/2, so y=1/2)
Defects: none
Severity: none

### q2-d278
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s^2+2s+(k-3) is stable iff k>3; the infimum is 3)
Defects: none
Severity: none

### q2-d282
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (i=V/R=6 A, tau=0.6 N m)
Defects: none. Inductance is a harmless distractor.
Severity: none

### q2-d286
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (x=0, +-1)
Defects: none
Severity: none

### q2-d290
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (similarity preserves the determinant, det A = -2)
Defects: none
Severity: none

### q2-d294
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (10)
Defects: none
Severity: none

### q2-d298
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (closed-loop s=-2 +- j sqrt(8K/(1+K)-4), which approaches -2+2j from below, so the angle is -90; the angle condition gives 270 = -90)
Defects: none
Severity: none

### q2-d302
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s=-2 requires K = -s(s+3)/(s+1) = -2 < 0)
Defects: none
Severity: none

### q2-d306
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s^2+(2+K)s+K, stable for all K>0)
Defects: none
Severity: none

### q2-d310
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (10 * 4/2 = 20)
Defects: none
Severity: none

### q3-d082
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((4+a^2)/(1+a^2)=8/5 gives a^2=4, a=2, K=2sqrt5*sqrt5=10; unique with positive constants)
Defects: none
Severity: none

### q3-d086
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Routh on s^4+10s^3+Ks^2+2Ks+K gives the s^1 entry 2K-12.5, so K*=25/4; the auxiliary 0.8K s^2+K gives omega=sqrt(5)/2; checked with numerical roots at K=6.2, 6.25, 6.3)
Defects: none
Severity: none
