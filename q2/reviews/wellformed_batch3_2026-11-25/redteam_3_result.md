### q2-d038
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (equilibrium: 10 sin(pi/6) = u, so u = 5)
Labels: B5 is a stretch. This is a one-line equilibrium computation, so B1 fits better. C2 could also be C1.
Defects: none. Tried two attacks. "Hold at rest" does not require stability, since the theta = pi/6 equilibrium of the downward pendulum is stable anyway. The sign convention is fixed by "positive torque as written".
Severity: none

### q2-d042
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. y = (6+z)e^{zt} = 0 gives z = -6 and b = -6. Then c = z^2 + 7z + 10 = 4, so u = 4e^{-6t}.
Labels: ok. B1 is arguable, but B2 is acceptable.
Defects: none. Normalizing the x1 coefficient to 1 makes the amplitude unique, and the transmission zero is unique (s = -6).
Severity: none

### q2-d046
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. x = (1 + (v+5)t)e^{-5t} and x' = e^{-5t}[v - 5(v+5)t]. Then x' <= 0 for all t >= 0 iff -5 <= v <= 0, and x >= 0 iff v >= -5. Endpoints: v = 0 has x'(0) = 0, which is still nonincreasing. v = -5 gives x = e^{-5t}.
Labels: ok
Defects: none. "Never increasing" means nonincreasing, so v = 0 is included. A strictly-decreasing reading would also keep v = 0, because x' < 0 for t > 0, so the answer does not change.
Severity: none

### q2-d050
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Simple purely imaginary eigenvalues of a real 2x2 system give a center, which is Lyapunov stable but not asymptotically stable.
Labels: ok
Defects: none. Lyapunov stability is defined in the question, and "simple" rules out a Jordan block (not possible in 2-D with distinct eigenvalues anyway).
Severity: none

### q2-d055
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The characteristic polynomial is s^3 + 15s^2 + 50s + K. Routh gives instability for K > 15*50 = 750, with the crossing at s = +/- j sqrt(50). Re(ds/dK) > 0 there.
Labels: ok
Defects: minor. The free-form "explain" request plus a true/false ending gives two deliverables, but only the true/false is gradable. Still unique.
Severity: minor (wording, still unique)

### q2-d059
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. |jw - 5| = |jw + 5| for all w. The positive-DC-gain condition only fixes the sign of the leading gain, so the magnitude data are identical for both candidates. The answer is false (cannot determine).
Labels: ok
Defects: minor. The question "Can those data determine...?" is answered as "true/false", which maps false = "no". That is slightly awkward but unambiguous. Also checked: "stable causal" plus "one pole at -7" leaves no extra freedom, and the zero sign cannot be identified (classic minimum- vs non-minimum-phase ambiguity).
Severity: minor (wording, still unique)

### q2-d063
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. lambda^2 - 5 lambda - 14 = 0 gives lambda = 7 and -2. The invariant lines are x2 = 7 x1 and x2 = -2 x1, and "positive" selects 7.
Labels: B4 is a stretch. A single value is computed, so B1 fits better.
Defects: none
Severity: none

### q2-d067
a: pass (borderline)  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. With X1 = 0, the auxiliary equation gives (k - 1*25)X2 = 0. A nonzero X2 forces k = 25, and then X2 = -F/25, which is nonzero. Consistent.
Labels: A8 (controller design) does not fit. This is a passive tuned vibration absorber with no controller or feedback. It is better labeled A1 (modeling) or A2 (it places a transmission zero of the force-to-primary transfer at j5).
Defects: minor/scope. The content is mechanical vibrations (an undamped dynamic absorber), not feedback control. It survives (a) only as modeling or a transfer-function zero. The force amplitude is unspecified, but that is irrelevant to k.
Severity: minor (label wrong; scope borderline)

### q2-d072
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. T = a/(s+2a) and dT/da = s/(s+2a)^2. The normalized sensitivity is s/(s+2a), which at a = 5 is s/(s+10).
Labels: ok
Defects: none. "Varies in both occurrences" removes the ambiguity.
Severity: none

### q2-d076
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. s(s+10) + 10(s+z) = 0 at s = -5 gives -25 - 50 + 10z = 0, so z = 15/2. The closed-loop denominator is (s+5)(s+15) and the numerator is s + 7.5, so there is no cancellation and -5 really is a pole of T.
Labels: A5 is questionable because no locus reasoning is needed. A8 (pole placement by compensator zero) or A2 fits better.
Defects: none
Severity: none

### q3-d020
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. y = 1 + sin 5t has no limit (the final value theorem does not apply because of the j-axis poles), so the answer is false.
Labels: ok
Defects: none. "Ordinary limit" blocks a Cesaro/average reading, which would give 1.
Severity: none

### q3-d024
a: pass (borderline)  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. Re Z(jw) = 1 + 5k/(25 + w^2). For k <= 0 the minimum is at w = 0, which gives 1 + k/5 >= 0, so k >= -5 and the set is {-5,...,0}.
Labels: ok (A6 B4)
Defects: minor/scope. Passivity of a mechanical impedance is closer to network theory than to course control content, but it is a plain frequency-response evaluation. The phrase "including zero under the stated formula" handles the w = 0 subtlety (a DC "sinusoid" would not have a 1/2 factor), so the endpoint k = -5 (Re = 0 at w = 0) is decided.
Severity: minor (scope borderline, still unique)

### q3-d028
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The noise-to-command transfer is -5 - Ks/(1 + s/5), which tends to -(5 + 5K) as s -> infinity. Setting 5 + 5K = 15 gives K = 2.
Labels: ok
Defects: none. Tried a sign attack (-5 + 5K = 15 would give K = 4). It fails because both terms enter with the same negative sign.
Severity: none

### q3-d032
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. P/(1 + 2P) = 8/(s+16) gives P = 8/s.
Labels: ok (A1 also plausible)
Defects: none. "Measured" could suggest the sensed output 2Y, but the transfer is stated explicitly as Y(s)/R(s), which closes that reading.
Severity: none
