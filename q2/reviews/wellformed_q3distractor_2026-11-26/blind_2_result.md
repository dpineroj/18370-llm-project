### q3-d063
Final answer: $K = 1$
Confidence: high
Method: Characteristic polynomial z^2+(K-1.5)z+0.5(1+K); Jury conditions: P(1)=1.5K>0, P(-1)=3-0.5K>0, |0.5(1+K)|<1 → K<1 is binding (complex pair reaches |z|=1). Numeric root moduli at K=0.99/1.01 confirm.
Ambiguity: none (ADC bits, clock, old 100 Hz rate are irrelevant; G(z) is given at the new rate).

### q3-d065
Final answer: $(a,b) = (162,\ 3\sqrt{2})$
Confidence: high
Method: s^3+9s^2+18s+K; Routh boundary 9*18=K → K=162, auxiliary 9s^2+162=0 → ω=√18=3√2. Numeric roots at K=162 confirm ±4.2426j.
Ambiguity: none (lead compensator and rate limit are distractors).

### q3-d067
Final answer: $(a,b) = (4,\ -\tfrac{1}{2})$
Confidence: high
Method: Equilibrium u=2√4=4; ∂/∂h(-2√h) = -1/√h = -1/2 at h=4.
Ambiguity: none (physical dimensions, sensor resolution, valve stroke time are distractors; normalized model given).

### q3-d069
Final answer: $12.31\%$
Confidence: high
Method: Poles -2±3j, OS = 100·exp(-σπ/ω_d) = 100·exp(-2π/3) = 12.3145%; confirmed by dense numeric step response (12.3145%).
Ambiguity: none (mass, battery, unused filter pole, 10% spec are distractors; y_inf=1 since DC gain 1).
