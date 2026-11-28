### q3-d070
Final answer: $(16,\ 2\sqrt{2})$
Confidence: high
Method: Characteristic polynomial s^3+2s^2+(K-8)s+K; Routh needs 2(K-8)>K, so K>16. At K=16 it factors as (s+2)(s^2+8), giving w=2*sqrt(2). Checked numerically with np.roots at K=15.9, 16 and 16.1.
Ambiguity: none. The unstable trial at K=4 agrees with K*=16. The motor and encoder data are irrelevant.

### q3-d071
Final answer: $(4,\ -\tfrac{1}{2})$
Confidence: high
Method: At equilibrium 0=-2*sqrt(4)+u, so u=4. The pole is b=d/dh(-2 sqrt h)=-1/sqrt(h)=-1/2 at h=4. Checked with a finite difference.
Ambiguity: none. Sensor, valve and pump details are irrelevant.

### q3-d072
Final answer: $(162,\ 3\sqrt{2})$
Confidence: high
Method: Characteristic polynomial s^3+9s^2+18s+K; Routh boundary K=9*18=162. The auxiliary equation 9s^2+162=0 gives w=sqrt(18)=3*sqrt(2). Checked numerically with np.roots at K=161, 162 and 163.
Ambiguity: none. The lead-compensator history and rate limit are irrelevant.
