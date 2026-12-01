# Blind second-model solve: q3 d121

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A nonlinear system with states $x_{1},x_{2}$, input $u$ and output $y$ obeys
$$
\dot x_{1}=-4x_{1}+x_{2}^{2}-1u,\qquad \dot x_{2}=x_{1}x_{2}-4x_{2}+3,\qquad y=x_{1}-x_{2}
$$
It has an equilibrium at $x_{1}^{*}=2$, $x_{2}^{*}=1.5$ with constant input $u^{*}=-5.75$. Linearize the system about this equilibrium and find the small-signal DC gain $\delta y/\delta u$ of the linearized model (the steady-state change in $y$ per unit small constant change in $u$). Give it as a single number to 4 significant figures.
````

## Response

The small-signal DC gain is **δy/δu = −1/7 ≈ −0.1429**.

**1. Check the equilibrium**
- ẋ₁ = −4(2) + (1.5)² − (−5.75) = −8 + 2.25 + 5.75 = 0
- ẋ₂ = (2)(1.5) − 4(1.5) + 3 = 3 − 6 + 3 = 0

Both derivatives are zero, so the point is a valid equilibrium.

**2. Jacobians at the equilibrium**

The partial derivatives are evaluated at x₁ = 2, x₂ = 1.5:

$$
A=\begin{bmatrix}-4 & 2x_2\\ x_2 & x_1-4\end{bmatrix}=\begin{bmatrix}-4 & 3\\ 1.5 & -2\end{bmatrix},\quad
B=\begin{bmatrix}-1\\0\end{bmatrix},\quad
C=\begin{bmatrix}1 & -1\end{bmatrix}
$$

**3. DC gain**

At steady state the linearized derivatives are zero, so 0 = A δx + B δu. With δu = 1 this gives A δx = [1, 0]ᵀ:
- −4a + 3b = 1
- 1.5a − 2b = 0

The second equation gives a = 4b/3. Substituting into the first gives −7b/3 = 1, so b = −3/7 and a = −4/7.

The output change is then:

$$
\delta y = a - b = -\tfrac{4}{7} + \tfrac{3}{7} = -\tfrac{1}{7}
$$

**δy/δu ≈ −0.1429**
