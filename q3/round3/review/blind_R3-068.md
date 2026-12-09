**(a) Controllable eigenvalues: {−2, 2}**
**(b) Observable eigenvalues: {−1, −2}**

Because A is block upper-triangular, its eigenvalues are those of A₁₁ (−1, −2) together with those of A₂₂ (−3, 2).

I used the equivalent eigenvector form of the PBH tests:
- λ is uncontrollable if and only if some left eigenvector w (wA = λw) satisfies wB = 0.
- λ is unobservable if and only if some right eigenvector v (Av = λv) satisfies Cv = 0.

Each eigenvalue is distinct, so each has exactly one eigenvector (up to scale), and checking that one vector settles the test.

**(a) Controllability (left eigenvectors)**

| λ | left eigenvector w | wB | Result |
|---|---|---|---|
| −1 | [1, 1, 1/3, −1/3] | 1 − 1 = 0 | uncontrollable |
| −2 | [0, −4, 1, 1] | 3 | controllable |
| −3 | [0, 0, 1, 0] | 0 | uncontrollable |
| 2 | [0, 0, 1, 5] | 15 | controllable |

**(b) Observability (right eigenvectors)**

| λ | right eigenvector v | Cv | Result |
|---|---|---|---|
| −1 | [1, 0, 0, 0]ᵀ | 3 | observable |
| −2 | [1, −1, 0, 0]ᵀ | 3 + 1 = 4 | observable |
| −3 | [−3/5, 1/5, 1, −1/5]ᵀ | −9/5 − 1/5 + 2 = 0 | unobservable |
| 2 | [1/12, 1/4, 0, 1]ᵀ | 3/12 − 1/4 = 0 | unobservable |
