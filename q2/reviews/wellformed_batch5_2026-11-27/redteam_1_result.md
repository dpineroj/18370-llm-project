### q2-d191
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (|S|^2=(w^4+4w^2)/((4-w^2)^2+4w^2); peak at w=sqrt(2+2sqrt3); Ms=1.46789 -> 1.468)
Labels: A6 (sensitivity magnitude over frequency is frequency-response material; A10 acceptable)
Defects: none
Severity: none

### q2-d193
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (|1+j|/|11+j| = sqrt2/sqrt122 = 1/sqrt61)
Labels: A6 (A10 acceptable)
Defects: none
Severity: none

### q2-d195
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (G0 = K/(Rb+K^2) = 0.01/0.1001 = 100/1001)
Labels: ok
Defects: none
Severity: none

### q2-d197
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (2v' = 3-0.5v: v_inf=6, tau=4)
Labels: ok
Defects: none
Severity: none

### q2-d199
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (H=(2s+13)/((s+2)(s+5)), zero -13/2)
Labels: ok
Defects: none
Severity: none

### q2-d201
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((-12+4)/2 = -4)
Labels: ok
Defects: none
Severity: none

### q2-d203
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (ZOH preserves DC gain: G(0)=3/2; checked (3/2)(1-e^-0.2)/(1-e^-0.2))
Labels: ok
Defects: none
Severity: none

### q2-d205
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (2pi/(pi/4) = 8)
Labels: ok
Defects: none (the pair need not be the only poles, but the "decaying sinusoid" is clearly that pair's mode; period unambiguous)
Severity: none

### q2-d207
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y_ss = S(0)*2 = 2/5)
Labels: ok
Defects: none
Severity: none

### q2-d209
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (zeta=0.2, w_r = sqrt(1-2zeta^2) = sqrt(0.92) = sqrt23/5)
Labels: ok
Defects: none
Severity: none

### q2-d211
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Ki/Kp=3, L=Kp/s, T=Kp/(s+Kp), tau=1/Kp=0.2 -> (5,15))
Labels: ok
Defects: none
Severity: none

### q3-d073
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (char poly s^4+7s^3+14s^2+(K+8)s+3K; Routh c1=0 at K=(-65+7sqrt145)/2 = 9.64558 -> 9.646; roots cross jw axis between 9.6 and 9.7)
Labels: ok
Defects: none. Context checked: old loop s^3+3s^2+2s+K stable for 0<K<6 (true); "stable for small K" true (root near -3K/8); PLC/calibration/spec facts cannot change the answer.
Severity: none

### q3-d075
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (inner G2/(1-G2)=1/(s+2); Y/R = 2/(s^2+3s+6))
Labels: ok
Defects: none. Distractor (old negative inner loop) explicitly excluded; sensor gain 2 consistent with R-2Y.
Severity: none

### q3-d077
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (z^2+(K-1.3)z+0.4+0.2K; Jury: a0<1 -> K<3, P(-1)>0 -> K<3.375, P(1)>0 always; |roots|=0.999/1.001 at K=2.99/3.01; sup=3)
Labels: ok
Defects: none. Context check: old poles 0.64=0.8^2, 0.25=0.5^2 are consistent with a doubled (slower) sampling period; "stable for small K" true.
Severity: none

### q3-d079
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (wc=2.37474 rad/s, single crossing confirmed on grid; PM = 180 - 0.1wc(deg) - atan(wc) - atan(wc/2) = 49.334 -> 49.33)
Labels: ok
Defects: none. PM 49.33 >= 30 so the "operators require >=30 deg" context is consistent; the wired/0.3 s alternatives are explicitly excluded.
Severity: none
