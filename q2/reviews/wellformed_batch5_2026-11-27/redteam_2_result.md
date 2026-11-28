### q2-d192
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (4; wn=4, zeta=1/sqrt2, |T(j4)|=1/sqrt2, |T| monotone so crossing unique)
Labels: A6 B1 C1 D1 (bandwidth is a frequency-response quantity; A10 acceptable but A6 fits better)
Defects: none (label suggestion only)
Severity: none

### q2-d194
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (1/2; ||G||inf = G(0) = 2, small gain needs ||G|| ||Delta|| < 1)
Labels: A4 B4 C2 D1 (robust stability; A10 acceptable)
Defects: none. Feedback sign is irrelevant to small gain; "strictly less than" is consistent with the bound 1/2.
Severity: none

### q2-d196
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((-3+sqrt5)/2; A=[[-2,1],[1,-1]], char s^2+3s+1)
Labels: A1 B1 C2 D3 (answer is a number, B1 rather than B2)
Defects: none. Circuit is unambiguous (unloaded output, equal R and C).
Severity: none

### q2-d198
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (-1; ydot(0+) = lim s*G(s) = -1)
Labels: A3 B1 C2 D1 (initial-slope of step response is time response; A2 acceptable)
Defects: none
Severity: none

### q2-d200
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (1/(s+3); (s+2)/((s+2)(s+3)) with cancellation)
Labels: ok
Defects: none. "reduced form" makes the cancellation explicit.
Severity: none

### q2-d202
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (3; segments [-1,0] and [-5,-3]; (-inf,-5) is not on the locus, so the exclusion clause is vacuous but harmless)
Labels: ok
Defects: none
Severity: none

### q2-d204
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (5/7; closed loop 0.25/(z-0.65), stable, DC gain 0.25/0.35)
Labels: ok
Defects: none
Severity: none

### q2-d206
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (ln(3)/2 = ln sqrt3 ~ 0.549 s; h=(e^-t - e^-3t)/2)
Labels: ok
Defects: none ("log" in reference is natural log; equivalent form)
Severity: none

### q2-d208
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (5*sqrt2)
Labels: ok
Defects: none
Severity: none

### q2-d210
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (53.13 deg; sin phi = 8/10 at w=3)
Labels: ok
Defects: none
Severity: none

### q2-d212
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (4/pi; phase crossover w=sqrt2, |G|=1, 4/(pi A)=1)
Labels: ok
Defects: none
Severity: none

### q3-d074
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (0.0500 = 0.1 ramp part - 0.05 load part; closed loop s^2+2s+40 stable)
Labels: A3 B1 C3 D1 (model is given as a transfer function, D1 rather than D3)
Defects: none. Distractors checked: no-load ramp error is indeed 0.1; the PI loop s^3+2s^2+40s+10 is stable (80>10) and type 2, so it removes ramp error (and the input-load error); overshoot claim is a non-numeric judgment and cannot change the answer.
Severity: none

### q3-d076
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((26, 28/13, -7); char factors as (s+7)(s^2+4s+8))
Labels: ok
Defects: none. Distractors checked: the pole -20 design exists (K=56, z=17/7); the chosen design's closed-loop bandwidth is about 4.5 rad/s, so it meets the 20 rad/s limit.
Severity: none

### q3-d078
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((8,12,4); closed-loop char s^3+(2+k3)s^2+(k2-1)s+(k1-2))
Labels: ok
Defects: none. Open loop (s+2)(s+1)(s-1) is unstable, which fits maglev; the all-at--2 design exists (k=(10,13,4)); the saturation claim cannot change the answer.
Severity: none

### q3-d080
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((1792/27, -4/3); third pole -28/3 < -8, which matches the stated context; the breakaway is at about -1.69, inside (0,-4))
Labels: A5 B5 C2 D1 (C3 is arguable; standard damping-ratio placement)
Defects: none. On this branch the zeta=0.7 candidate has wn of about 2.18 against 2.67 for zeta=0.5, so "too slow" is consistent (in the rise-time sense).
Severity: none
