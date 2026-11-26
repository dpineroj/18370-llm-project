### q2-d039
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (t = 5 tau, dv/dtau = 5 dv/dt = u - 10v)
Labels: ok (C1 would also fit; it is a single chain-rule step)
Defects: none. Tried: inverse reading tau = 5t (excluded by the explicit tau = t/5); unit ambiguity (removed by "retain same units").
Severity: none

### q2-d043
a: fail  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (first moments of unit-area impulse responses add under convolution: 5 + 7 = 12)
Labels: ok
Defects: (a) Scope. "Two stable causal filters", first moments of impulse responses, and convolution make this a signals-and-systems moment property with no feedback content. The strict criterion fails it. To rescue it, frame it as process-control lag, e.g. the average residence time T_ar = -G'(0)/G(0) of two cascaded process stages in a loop-tuning context. (d, minor) It asks for a line of reasoning plus a value. The value is the one graded quantity, so this is acceptable but wordy.
Severity: fatal (out of scope under strict (a); borderline)

### q2-d047
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (e = 1 on [0,5), then e^{-(t-5)/2} >= 0; IAE = 5 + 2 = 7)
Labels: ok
Defects: none. Tried: open-loop versus closed-loop reading (it is a plain cascade, unambiguous); sign of the error (always nonnegative, so |e| = e).
Severity: none

### q2-d051
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (denominator = (s+2)(s^2+25); s^1 row is (50-50)/2 = 0; auxiliary 2s^2+50 gives omega = 5)
Labels: ok
Defects: none
Severity: none

### q2-d056
a: fail  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (-dphi/domega = -(-5) = 5 s)
Labels: ok
Defects: (a) Scope. Group delay of a "stable filter", with no loop, plant or controller, is filter-design / signals theory, so it fails the strict criterion. (Triviality) The question states the phase slope and also defines group delay as minus that slope, so the answer is restated rather than derived. The "nonzero magnitude near 4 rad/s" detail is irrelevant. To rescue it, ask for the phase slope of a loop transfer with a delay at crossover, or the phase-margin loss caused by a delay.
Severity: fatal (out of scope under strict (a))

### q2-d060
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (x1 = (z1+z2)/2, x2 = (z1-z2)/2, so y = 3z1 - 2z2)
Labels: ok (C1 also plausible)
Defects: none
Severity: none

### q2-d064
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (x_ss = 15/(5+k) <= 1 gives k >= 10; 2s^2+3s+5+k is Hurwitz for all k >= 0, so the final value exists)
Labels: ok
Defects: none. Tried: sign of the displacement (always positive); stability boundary (none for k >= 0); inclusive endpoint (stated).
Severity: none

### q2-d068
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (cos(2*pi*15k/20) = cos(3*pi*k/2) = cos(pi*k/2), i.e. 5 Hz; unique in [0,10])
Labels: ok
Defects: none. Note on scope: aliasing is pure sampling theory and passes only because "sampling" is on the course list. It has no control content and sits closer to the line than other items.
Severity: none

### q2-d073
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (command 6 > 5, so saturated high; error < 0 and Ki > 0 give a negative increment, which moves the command back toward the limit, so the integrator stays enabled)
Labels: suggest A8 or A10 (anti-windup is controller implementation; A10 acceptable) and D4 rather than D3 (no ODE or physical model is given; the description is verbal)
Defects: none substantive. The sign with which the integral enters the command (standard +Ki * integral of e) is implicit but conventional. The question spells out the rule almost completely, so it is a near-direct readout.
Severity: none

### q2-d077
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y[0] = lim_{z->inf} H(z) z/(z-1) = 2; pole at 1/6 is stable, so y_inf = H(1) = 6/5; 2 > 1.2)
Labels: ok
Defects: none
Severity: none

### q3-d021
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (x(t) = x(t0) exp(-(t-t0) + 5(sin t - sin t0)), so |x(t)| <= e^{10} e^{-(t-t0)} |x(t0)|, uniform in t0)
Labels: ok
Defects: none. Note on scope: linear time-varying stability goes slightly beyond the LTI/Lyapunov coverage in A&M. It is still a stability question with the definition stated, so it passes. The trap is that the coefficient is positive for part of each period.
Severity: none

### q3-d025
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (T(-5I)T^{-1} = -5I can never equal the nondiagonalizable Jordan block, in either direction)
Labels: ok
Defects: none
Severity: none

### q3-d029
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s+5 = 10z/(z+1), so G = (z+1)^2/(4z^2); numerator (z^2+2z+1)/4)
Labels: ok
Defects: none. A monic denominator makes the scaling of the numerator unique, and no common factor remains after reduction. The trap (both poles mapping to z = 0) is mild for a q3 item.
Severity: none
