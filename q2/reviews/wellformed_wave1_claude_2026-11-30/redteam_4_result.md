### q2-d237
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (V_C/V_s = 1/(LCs^2+RCs+1) = 4/(s^2+2s+4); wn=2, zeta=1/2)
Defects: none
Severity: none

### q2-d244
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (h=e^{-2t}, integral of e^{-4t} = 1/4)
Defects: none. This is a borderline signals item (impulse-response energy, the squared H2 norm), but it is posed on an LTI system G(s), which A&M ch. 5 covers.
Severity: none

### q2-d248
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (C = Kp(Ti s+1)/(Ti s), zero at -1/Ti = -2)
Defects: none
Severity: none

### q2-d252
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (e^{-2T}=e^{-0.2}, T=0.1, the only real solution)
Defects: none
Severity: none

### q2-d256
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (B_d = [T^2/2, T]^T, so the first entry is 0.02 = 1/50)
Defects: none
Severity: none

### q2-d260
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (poles at 0 and 0.5, so the system is stable; sum = H(1) = 2/0.5 = 4)
Defects: none. This is borderline signals content (DC gain of a discrete system) with no explicit control framing. It is acceptable under the sampled-systems material in A&M.
Severity: none

### q2-d264
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (P/(1+PC) = s/(s^2+2s+4))
Defects: none
Severity: none

### q2-d268
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((s+4)/((s+1)(s+2)); no cancellation; zero at -4)
Defects: none
Severity: none

### q2-d272
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s(s+2)(s+5)+10 = s^3+7s^2+10s+10)
Defects: none
Severity: none

### q2-d276
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (P/4 - P = -1, so P = 4/3)
Defects: none
Severity: none

### q2-d280
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (false: a bounded step input gives an unbounded ramp, and h is not absolutely integrable)
Defects: none. The statement bundles a claim and a reason, but both are false, so the answer is unambiguous.
Severity: none

### q2-d284
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (DC gain 10, pole at -2, so 20/(s+2); the conditions "positive DC gain" and "minimum phase stable" rule out the other signs)
Defects: none
Severity: none

### q2-d288
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((0.2z+0.4)/(z-0.6) = (z+2)/(5z-3))
Defects: none. Using u for the controller input and y for its output is unusual for a controller, but the stated equation defines both, so this is not a defect.
Severity: none

### q2-d292
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (-1 rad = -57.2958 deg, which is -57.30)
Defects: none
Severity: none

### q2-d296
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (closed-loop polynomial s^3+6s^2+11s+106 has 2 RHP roots, since Routh gives 66 < 106; N = Z - P = 2 clockwise. The real-axis crossing is at -100/60, so the plot does not pass through -1.)
Defects: none
Severity: none

### q2-d300
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (the complementary locus has asymptotes at 360k/3 = 0, 120 and 240 deg; the smallest positive is 120)
Defects: none. "Smallest positive" correctly excludes the 0-degree asymptote.
Severity: none

### q2-d304
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s^3+7s^2+10s+10; the root sum is -7)
Defects: none. K does not affect the answer (it is a distractor), which is acceptable.
Severity: none

### q2-d308
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (a 2nd-order polynomial is stable iff all coefficients are positive: k>1 and k<2; at the endpoints a root lies on the imaginary axis)
Defects: none
Severity: none

### q2-d312
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (K/10 = 1, so K = 10)
Defects: none
Severity: none

### q3-d084
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (sigma = ln4/0.5 = 2.7726, wd = pi/Tp = 2pi; wn = sqrt(wd^2+sigma^2) = 6.8677, which rounds to 6.868)
Defects: The wording "A plotted unit-step response" refers to a plot that is not provided. All the data needed is stated in the text, so the item is still self-contained and has a unique answer.
Severity: minor (wording, still unique)
