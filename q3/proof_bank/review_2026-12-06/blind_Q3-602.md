**Maximum discrepancy: ‖Eu‖² = (9+√57)/4 ≈ 4.137, so ‖Eu‖ = √(9+√57)/2 ≈ 2.034.** It is attained only at the two opposite inputs u = ±(0.9816, 0.1350).

**1. Recover the Gram matrix from the measurements**

Write Q = EᵀE, so that ‖Eu‖² = uᵀQu. Q is symmetric and positive semidefinite.

- At (1,0): Q₁₁ = 4.
- At (0,1): Q₂₂ = 1.
- At (1,1): Q₁₁ + 2Q₁₂ + Q₂₂ = 7, so Q₁₂ = 1.

This gives

  Q = [[4, 1], [1, 1]].

The data do not determine E itself. Any E′ = RE with R orthogonal gives the same Q, which is why the individual output-error signs are unknown. But the objective depends only on Q, so the answer does not need those signs. Q is positive definite (determinant 3), so a real E consistent with the data exists.

**2. Constrained maximization**

The problem is to maximize uᵀQu subject to uᵀDu = 1, where D = diag(1, 2).

Setting a Lagrange multiplier gives the generalized eigenproblem Qu = λDu. At such a point, uᵀQu = λ·uᵀDu = λ, so the maximum value is the largest λ. The characteristic equation is

  det(Q − λD) = (4−λ)(1−2λ) − 1 = 2λ² − 9λ + 3 = 0,

so λ = (9 ± √57)/4.

The maximum is

  **max ‖Eu‖² = (9+√57)/4 ≈ 4.1375.**

The minimum on the ellipse is (9−√57)/4 ≈ 0.3625.

**3. Maximizing directions**

The first row of (Q − λD)u = 0 gives (4−λ)u₁ + u₂ = 0. Hence u₂ = (λ−4)u₁ = ((√57 − 7)/4)·u₁.

Substituting into u₁² + 2u₂² = 1 gives

  u₁² = (57 + 7√57)/114,  u₂² = (57 − 7√57)/228.

The maximizers are exactly

  **u = ±( √((57+7√57)/114), √((57−7√57)/228) ) ≈ ±(0.9816, 0.1350),**

with u₁ and u₂ taking the same sign. These two antipodal points are the only maximizers, because the generalized eigenvalues are distinct.
