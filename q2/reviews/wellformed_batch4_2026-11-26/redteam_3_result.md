### q2-d080
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (equilibrium needs u = 6 sin q; |u| <= 2 gives integers -2..2, all reachable since |m| <= 6)
Labels: ok
Defects: none. Checked alternative readings: closed endpoints are stated as inclusive; stability of the equilibrium is not asked; every m in [-2,2] can be reached by some q.
Severity: none

### q2-d084
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (C/(1+PC) = 2(s+6)/(s^2+6s+2), coprime)
Labels: ok
Defects: none
Severity: none

### q2-d088
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (tau*(ln10 - ln(10/9)) = 6 ln 9, about 13.18 s)
Labels: ok
Defects: none of substance. "First-order" could in principle include a closed loop with a zero, (as+1)/(tau s+1), but "unity-gain first-order servo with time constant 6" reads as 1/(6s+1) under the standard reading. "log" in the reference means the natural log, which the question allows.
Severity: none

### q2-d092
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (linearity plus zero initial state: the whole response scales by 6, so the ratio is unchanged)
Labels: ok (B3 is also defensible)
Defects: none
Severity: none

### q2-d096
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Vdot = -2x^2 + 4xy - 2k y^2; negative definite iff 4k - 4 > 0, i.e. k > 1; k = 1 is only semidefinite)
Labels: ok
Defects: none
Severity: none

### q2-d100
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (roots -6 +/- sqrt(36-K); for K <= 36 both roots are in the strip iff K > 35; K = 36 gives a double root at -6; for K > 36 the real part is -6)
Labels: ok
Defects: none. The boundary at K = 35 (root at -5) is correctly excluded by the strict inequality.
Severity: none

### q2-d104
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (6g/w^2 = 1 gives w = sqrt(6g))
Labels: ok
Defects: none
Severity: none

### q2-d108
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (8 - 2 = 6)
Labels: ok
Defects: none. The question is close to tautological because it defines the observer as having one state per unmeasured coordinate, but it is still well-formed.
Severity: none

### q2-d112
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (joint matrix [[-6, BK],[0,-6]]; when BK != 0, which is the generic case whenever A != -6, it is a Jordan block with one eigenvector; so the claim fails for "every")
Labels: ok
Defects: none
Severity: none

### q2-d116
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (2*2 + 6*2t + t^2 = t^2 + 12t + 4)
Labels: ok
Defects: none
Severity: none

### q2-d120
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (6.5 samples is not a whole number of samples)
Labels: ok
Defects: none. The answer is "false" under every reading, including the reading that the device cannot reproduce a continuous waveform exactly even with an integer delay.
Severity: none

### q2-d124
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((1 + L + dL)/(1 + L) = 1 + d T, with T = 6/(s+6))
Labels: ok
Defects: none
Severity: none

### q3-d033
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y = -6h - h^2, so u = 6g h + g h^2; the linear coefficient is 6g)
Labels: ok
Defects: minor scope concern only. The control content is thin: this is a directional first-order Taylor coefficient wrapped in feedback vocabulary. It is acceptable as A1 linearization. The answer is unique.
Severity: minor (borderline (a) under a strict reading; not malformed)

### q3-d037
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (band [-63, -54]; index 0 (-64) and index 4 (-53) are outside; the endpoints -63 and -54 are included)
Labels: minor relabel suggested, B4 -> B3. The task is to classify each sample as in or out of the band, not to find a range on a parameter.
Defects: none for well-formedness. The control content is only a settling-band membership check, which is mostly arithmetic, but it is still A3.
Severity: none

### q3-d041
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (angle of L at -6+6j = 90 - 135 - 45 = -90 degrees. K < 0 needs a total angle of 0 mod 360, so the network adds +90 degrees counterclockwise, which is -90 under the clockwise-positive convention)
Labels: ok
Defects: none. The magnitude is free and nonnegative, so the network cannot absorb the 180-degree sign; the representative in (-180, 180] is unique.
Severity: none

### q3-d045
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (c = (0,1,-6), cF = (0,0,6), cF^2 = 0. So r[0] and r[1] are not guaranteed zero, and r[k] = 0 for k >= 2, which gives stamps {3,4,5})
Labels: ok (B3 is also defensible)
Defects: none
Severity: none
