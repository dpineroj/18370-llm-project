### q3-d063
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (1)
Distractors: ok (12-bit ADC, 168 MHz clock, old 100 Hz firmware: all outside the identified G(z), which is explicitly "at the new rate, including hold and sampling", so nothing invites re-discretization)
Labels: ok
Defects: none. Characteristic polynomial z^2+(K-1.5)z+0.5(1+K); Jury: a0<1 gives K<1, P(1)=1.5K>0, P(-1)=3-0.5K>0 gives K<6. Stable set is (0,1); at K=1 the poles lie on the unit circle (|z|=1 checked numerically), so the supremum is 1. "Stable for small K>0" is true (max |z|=0.97 at K=0.01).
Severity: none

### q3-d065
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((162, 3*sqrt(2)))
Distractors: minor: "the plant's actuator also has a 0.2 s rate limit" is dimensionally odd, since a rate limit is a rate (units/s), not a time. A reader could take it as a 0.2 s time constant or delay. The "never reached in small-signal operation" clause rules it out of the calculation, so the answer is unchanged. The removed lead compensator (45 deg PM at 3 rad/s) is clearly not part of the system being asked about.
Labels: ok
Defects: wording only ("0.2 s rate limit").
Severity: minor (wording, still unique)

### q3-d067
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((4, -1/2))
Distractors: minor: "a height of 2 m" sits beside an equilibrium level h=4. That is consistent only because h is stated in "normalized units", but a careless reader may see a contradiction (the tank overfilled). Also, the stated physical data (A=0.5 m^2, 3 cm orifice, g) give a coefficient of about 0.0063 1/sqrt(m)/s, not 2, so the normalization must also rescale time and level. The text asserts this ("already includes the tank area, orifice and gravity constants"), so no answer change. The sensor resolution and the 2 s valve stroke time are harmless.
Labels: ok
Defects: the 2 m tank height next to h=4 is a weak consistency point. Wording: "the level dynamics ... are" (grammar). Neither affects uniqueness.
Severity: minor (wording, still unique)

### q3-d069
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (12.31; exp(-2*pi/3)=0.123145, simulated step peak 12.3145%)
Distractors: ok. The <10% overshoot brief is not met by the tuned loop (12.31%). That is a consistent narrative, not a contradiction, and it does not enter the calculation. The uninstalled s=-20 filter pole is excluded by "exactly T(s)". Mass, rotor count and battery voltage are irrelevant. ("weighs 1.2 kg" is loose usage for mass; harmless.)
Labels: ok
Defects: none
Severity: none
