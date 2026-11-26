### q2-d003
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (X1=U/(s+2), X2=X1/(s+8), Y=X1(1+2/(s+8)) = (s+10)/((s+2)(s+8)); no pole-zero cancellation)
Labels: ok
Defects: none (tried: hidden cancellation, sign of coupling, output definition; all unambiguous)
Severity: none

### q2-d008
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. [B AB] = [[1,5],[1,5]], so the pair is NOT controllable (rank 1). Left null vector w=[1,-1] gives wA = -2w, so the uncontrollable mode is s=-2 (stable); the unstable mode 5 is controllable, so the pair is stabilizable -> true.
Labels: ok (the controllability-rank trap justifies C3)
Defects: none. Note: a solver who tests only controllability would answer false; the question asks about convergence (stabilizability), so "true" is the only right answer.
Severity: none

### q2-d013
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. ydot = -5y + 5Nr - 10y, so Y/R = 5N/(s+15), DC gain N/3 = 1 gives N = 3; the closed loop is stable, so the final value applies.
Labels: ok
Defects: none
Severity: none

### q2-d017
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. One pole (at -5) lies to the right of -6 (odd), and explicitly 1+K/((1)(-1)(3))=0 gives K=3>0.
Labels: ok
Defects: none
Severity: none

### q2-d021
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes, h[k] = delta[k-5], i.e. Kronecker delta_{k,5}
Labels: ok
Defects: The reference notation "\delta_{5 k}" has no comma, so it can be misread as delta evaluated at 5k (nonzero only at k=0), which is a different (wrong) signal. The prompt's parenthetical "(the two indices must coincide)" is awkward wording that a solver must decode as the definition of the two-index Kronecker delta. Suggest writing the reference as $\delta_{k,5}$ (or $\delta[k-5]$) and rewording the prompt to "write it as $\delta[k-k_0]$" or "$\delta_{k,k_0}$". The answer is still unique.
Severity: minor

### q2-d025
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. s^2+10s+K=0, so the poles are -5 +/- j sqrt(K-25), |p| = sqrt(K), and zeta = 5/sqrt(K) = 1/2 gives K=100 (complex since K>25).
Labels: ok
Defects: none (damping definition is stated explicitly; unique positive K)
Severity: none

### q2-d029
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. G = -1/(s+5)^2 + 10/(s+5)^3 = (5-s)/(s+5)^3. For a step: y(0+)=0, y'(0+)=lim sG=0, y''(0+)=lim s^2 G=-1<0, and the final value is 5/125=1/25>0. So B holds; A has a false premise (the slope is 0) and C is false (there is a RHP zero).
Labels: ok
Defects: none. The options are mutually exclusive and only B's premises are true.
Severity: none

### q2-d033
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Kv = k_i/5 = 5 gives k_i = 25. The characteristic polynomial is s^2+(5+k_p)s+25, and s=-10 gives 125-10(5+k_p)=0, so k_p = 15/2 (other pole -2.5, stable, so the ramp error is meaningful).
Labels: ok
Defects: none
Severity: none

### q3-d003
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. y=x2+2x3, y'=x3+2x4, y''=x4, y'''=0, so x2 = y-2y'+4y'' (needs m=2). With m=1, x2 = y-2y'+4x4 depends on the unknown x4, so m=1 fails. The unobservable x1 is irrelevant (trap: answering -1).
Labels: ok
Defects: none
Severity: none

### q3-d009
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Vdot = -10x^4, and -10x^4 <= -c x^2 needs 10x^2 >= c, which fails as x->0. False (no exponential estimate, although the origin is asymptotically stable).
Labels: ok
Defects: none
Severity: none

### q3-d014
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Y/D = G2/(1+10 G1 G2) and G1G2 = 1/(s-5), so Y/D = (1/(s+5))(s-5)/(s+5) = (s-5)/(s+5)^2. The unreduced form (s-5)(s+5)/(s+5)^3 is an equivalent form, and "reduced" selects the given one. The loop is internally stable (the hidden mode at s=-5 is stable; G1's RHP pole is moved to -5).
Labels: ok (C3 is arguable; the trap is mild, at most C2-C3)
Defects: none. The word "reduced" removes any doubt about cancellation.
Severity: none
