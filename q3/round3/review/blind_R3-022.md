**t_p ≈ 2.175 s and y_max ≈ 1.198**

**1. Partial fractions**

The DC gain is G(0) = 6.375 / (1.5·4.25) = 1, so the response settles at 1.

Y(s) = G(s)/s has these residues:
- At s = 0: 1
- At s = −1.5: 6.375 / [(−1.5)(5)] = −0.85
- At s = −0.5 + 2j: 6.375 / (−4 − 18j) = −0.075 + 0.3375j

This gives

$$y(t)=1-0.85e^{-1.5t}-e^{-0.5t}\left(0.15\cos 2t+0.675\sin 2t\right)$$

As a check, y(0) = 1 − 0.85 − 0.15 = 0.

**2. Peak condition**

Differentiate to get the impulse response:

$$\dot y(t)=1.275e^{-1.5t}+e^{-0.5t}\left(0.6375\sin 2t-1.275\cos 2t\right)$$

Setting this to zero and dividing by 0.6375e^{−0.5t} gives

$$2\cos 2t-\sin 2t = 2e^{-t}$$

The left side can be written as √5·cos(2t + φ), where φ = arctan(0.5) = 0.46365.

Near t = 0 the derivative is positive. y(t) first stops rising when 2t + φ is just past 3π/2. Fixed-point iteration on 2t + φ = 3π/2 + arcsin(2e^{−t}/√5) converges as follows:

t = 2.1779 → 2.1751 → 2.17526

So **t_p ≈ 2.175 s**.

This first stationary point is the global maximum. Later local peaks are smaller because the oscillatory term decays as e^{−0.5t}.

**3. Peak value**

At t = 2.17526:
- e^{−1.5t} = 0.038278, so the second term is −0.032536.
- e^{−0.5t} = 0.337015.
- cos 2t = −0.35403 and sin 2t = −0.93523.
- The oscillatory term is 0.337015 × (0.053105 + 0.631283) = 0.230649.

y_max = 1 − 0.032536 + 0.230649 ≈ **1.198** (about 19.8% overshoot).
