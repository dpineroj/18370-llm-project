### q3-d070
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (16, 2*sqrt(2)); char. poly s^3+2s^2+(K-8)s+K, Routh needs 2(K-8)>K, i.e. K>16; at K=16 it factors as (s+2)(s^2+8). Numeric sweep: unstable at K=1, 4, 15.9; stable at 16.1, 100, 500.
Distractors: ok. Every motor/encoder/amplifier/bearing number is explicitly excluded ("None of these numbers enter the model below"). The R/L electrical pole (400 rad/s) is plausibly neglected. Saturation at 24 V does not matter for a linear stability question. "Open-loop unstable" agrees with the pole at s=2, and "K=4 unstable" agrees with K*=16. Test (2) is only weakly met: the motor is physically part of the plant. The explicit exclusion sentence saves it, though.
Labels: ok (the label taxonomy cannot be checked from the input; the content is Routh/root locus with an exact pair)
Defects: Minor physical oddity only. A pendulum "about the vertical" would normally have s^2-a dynamics, not s(s-2). The model is given explicitly, so the answer does not change.
Severity: none

### q3-d071
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (4, -1/2); 0=-2*sqrt(4)+u gives u=4, and d/dh(-2 sqrt h) = -1/sqrt(h) = -1/2 at h=4.
Distractors: The sensor (1 mm, 2 s reporting) and the valve (2 s stroke time) are parts of the same tank loop, so test (2) is only partly met. A pedantic reader could ask whether valve dynamics or sampling belong in the linearized model. However, the question fixes the model form (delta hdot = b delta h + delta u) and says "all tank constants absorbed", so no reasonable reading changes b. Physical-unit context sitting next to a dimensionless model does not conflict: no physical level is stated. The pump sentence is irrelevant and harmless.
Labels: ok (cannot be checked from the input)
Defects: Wording only. The "2 s" figures are in physical time while the model is in normalized time; they are unused, so this is harmless. One could add "these do not enter the model", as d070 does.
Severity: minor (wording, still unique)

### q3-d072
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (162, 3*sqrt(2)); s^3+9s^2+18s+K, with K=9*18=162 at w^2=18. Sweep: stable at K=161, unstable at K=163.
Distractors: ok. The lead compensator is explicitly removed. 45 deg PM at 3 rad/s is achievable: the phase of L(j3) is -161.6 deg, so about 26.6 deg of lead is needed, which is plausible. The rate limit is explicitly never reached in small-signal operation. Neither sentence can change the answer.
Labels: ok (cannot be checked from the input)
Defects: none of substance. "Plant's actuator" plus an integrator in a speed plant is slightly odd physically, but the model is given explicitly. "Two branches cross into the RHP" is true (three asymptotes at +-60 deg and 180 deg).
Severity: none
