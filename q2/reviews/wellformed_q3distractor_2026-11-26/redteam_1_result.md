### q3-d062
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((16, 2*sqrt(2)); char poly s^3+2s^2+(K-8)s+K, Routh K>16, at K=16 factors (s+2)(s^2+8); numeric roots at K=15.9/16.1 confirm crossing)
Distractors: ok, with one soft point. "the motor's open-loop step response settles in about 3 s" is loosely in tension with the model (if the s=-4 pole were the motor's mechanical pole, settling would be about 1 s; an angle output with an integrator never settles). It is explicitly fenced off ("None of these numbers enter the model below"), so it cannot change the answer. L=5 mH, R=2 ohm gives an electrical pole near -400 that the model neglects, which is consistent. "Trial at K=4 unstable" agrees with K*=16. "Open-loop unstable" agrees with the pole at +2.
Labels: ok
Defects: minor wording only. The "settles in about 3 s" statement is mildly inconsistent with an unstable/integrating plant; consider "the motor's speed step response".
Severity: minor (wording, still unique)

### q3-d064
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes ((9, 20); det(sI-A+LC)=s^2+l1 s+l2 = (s+4)(s+5))
Distractors: ok. The wheel inertia, the 5-arcsec accuracy and the 10 Hz star-tracker rate are hardware facts. The model is stated "in normalized units" and the controller is explicitly excluded. The 10 Hz update could suggest a discrete observer, but the question gives the continuous observer equation explicitly, so the update rate cannot be folded in.
Labels: C2 is generous; this is a single coefficient match (C1). Otherwise ok.
Defects: none (label nit only)
Severity: none

### q3-d066
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (3; denominator s^3+6s^2+11s+6, phase -180 deg at w=sqrt(11), L(j sqrt(11)) = 20/(-60) = -1/3)
Distractors: ok. The 60 W element, the thermocouple, the 25 s rise time "with a different controller" and the room drift of 1 deg C/h are all clearly outside the given L(s). The drift is a slow disturbance and does not affect the margin.
Labels: ok
Defects: none
Severity: none

### q3-d068
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (0.325 = 13/40; ramp term 3/Kv with Kv=8 gives 0.375; input-load term -0.5/K = -0.05; closed loop s^2+5s+40 is stable, so the final value theorem applies)
Distractors: ok. The belt mass, the roller radius, the replaced PI tuning (overshoot 12%) and the 200 Hz sensor are excluded by "in normalized units" and by "the current controller is the pure gain". The replaced PI could tempt someone to assume an integrator, but the text unambiguously says the current controller is a pure gain.
Labels: C3 (nonstandard) is arguable; the problem is a superposition of a standard ramp error and a standard input-disturbance error, so C2 fits better. Otherwise ok.
Defects: none (label nit only)
Severity: none
