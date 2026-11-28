### q3-d050
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (K = 2.149670401919..., w180 = 1.306542374...; later phase crossovers at w=12.72 (K=162.4) etc. are irrelevant since the stable set is (0, 2.14967))
Labels: ok
Defects: none. "Plant with a pure transport delay" only names the delay; the stated L(s) fixes the problem anyway. 2.14967 is far from the 2.1495/2.1505 rounding boundaries.
Severity: none

### q3-d052
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (K = 4.361993867...; ZOH: G(z) = (0.1065307 z + 0.0902040)/((z-1)(z-0.6065307)), checked against scipy c2d; Jury |a0|<1 is the binding condition. The other conditions give K=0 and K=196.8)
Labels: ok
Defects: none. Sampled-data/ZOH sits only at the edge of A&M 1st ed. (sec. 10.5 on implementation), but it is still control content. "Closes the loop at the sampling instants" implies no computational delay; it would help to say so outright.
Severity: none

### q3-d054
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (k1 = 1/2, k2 = 3/2; A-BK = [[1,2],[-1/2,-1]] is nonzero, and (A-BK)^2 = 0, so N = 2)
Labels: ok
Defects: none. The sign convention u = -Kx is stated, and N is uniquely determined because A-BK is a nonzero nilpotent matrix.
Severity: none

### q3-d056
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (characteristic polynomial s^3+5s^2+7s+3+K; Routh gives 35 = 3+K, so K_u = 32 and w_u^2 = 7; at K=8 the loop is stable and G0 = 8/(3+8) = 8/11)
Labels: ok (A4 if that is the stability/Routh category)
Defects: none
Severity: none

### q3-d058
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y(t) = e^{-t}(2t + 1 - sqrt2 sin(2t+pi/4))/4, so y(2) = 0.216889885...)
Labels: ok
Defects: none. This is mostly a Laplace-inversion exercise; the words "feedback system" are cosmetic, so it fits course content (a) only weakly. 0.21689 is not near a rounding boundary.
Severity: none

### q3-d060
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (dK/ds = 0 gives s = -0.522490994857 (K = 0.4509) and a complex pair -3.4888 ± 1.4775j that is not on the locus; only one real candidate lies in (-1, 0))
Labels: ok
Defects: none
Severity: none
