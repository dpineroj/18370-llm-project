**Minimum worst-case error: 1.**

**Unique optimal coefficient vector**, in chronological order (t = −2, −1, 0, 1): **(0, −½, 0, ½)**

That is, r′(0) ≈ [y(1) − y(−1)]/2, the central difference.

**Exactness constraints.** Let the weights be w = (a, b, c, d). For the rule to be exact on 1, t and t², we need:
- a + b + c + d = 0
- −2a − b + d = 1
- 4a + b + d = 0

Solving gives a one-parameter family: w = (a, −½ − 3a, 3a, ½ − a).

**Upper bound.** If the reading errors eᵢ satisfy |eᵢ| ≤ 1, the estimate's error is Σ wᵢeᵢ. Its worst case is Σ|wᵢ|. For this family:

f(a) = 4|a| + |3a + ½| + |a − ½|

f is convex and piecewise linear, with kinks at −1/6, 0 and ½:
- f(−1/6) = 4/3
- f(0) = 1
- f(½) = 4
- The slope is −2 on (−1/6, 0) and +6 on (0, ½).

So the minimum is f(0) = 1, attained only at a = 0. That gives w = (0, −½, 0, ½).

**Lower bound and sharpness witness.** Let q(t) = −½ + t + ½t². At the four times, q(−2), q(−1), q(0), q(1) = (−½, −1, −½, 1). All of these lie in [−1, 1], and q′(0) = 1.

Take the true command r ≡ 0 and the errors e = (−½, −1, −½, 1). The readings are then exactly the noise-free samples of q. Any exact rule must therefore return q′(0) = 1, while the true derivative is 0. So every admissible rule has worst-case error at least 1.

For the central difference, the error is also 1 here, since ½·1 − ½·(−1) = 1. A simpler witness for that rule is e = (0, −1, 0, 1).

**Why the optimum is unique.** The witness e has |e₁| = |e₃| = ½ < 1. For a rule to reach error 1 on e, it must put zero weight at t = −2 and t = 0. Together with the exactness constraints, that forces (0, −½, 0, ½).
