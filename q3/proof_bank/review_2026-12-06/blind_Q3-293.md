# Load torque to current transfer function (v = 0)

## Derivation

Take Laplace transforms with zero initial conditions (start from rest) and set $V(s)=0$:

$$
(Ls+R)\,I(s) + k_e\,\Omega(s) = 0
$$
$$
(Js+b)\,\Omega(s) = k_t\,I(s) - T(s)
$$

From the electrical equation:

$$
\Omega(s) = -\frac{Ls+R}{k_e}\,I(s)
$$

Substitute this into the mechanical equation:

$$
-\frac{(Js+b)(Ls+R)}{k_e}\,I = k_t I - T
\;\;\Longrightarrow\;\;
T = I\left[k_t + \frac{(Js+b)(Ls+R)}{k_e}\right]
$$

Solving for the ratio gives:

$$
\boxed{\;G_{\tau\to i}(s)=\frac{I(s)}{T(s)}=\frac{k_e}{(Js+b)(Ls+R)+k_tk_e}
=\frac{k_e}{JL\,s^2+(JR+bL)\,s+(bR+k_tk_e)}\;}
$$

## DC gain and its sign

$$
G_{\tau\to i}(0)=\frac{k_e}{bR+k_tk_e}>0
$$

**The DC gain is meaningful.** All three denominator coefficients ($JL$, $JR+bL$, $bR+k_tk_e$) are positive. For a second-order polynomial, that is sufficient for both poles to lie in the left half-plane. The system is therefore stable, and the final-value theorem applies: a step $\tau_0$ drives the current to $i_\infty = k_e\tau_0/(bR+k_tk_e)$.

**The gain is positive, as the physics requires.** At steady state with $v=0$:

$$
Ri = -k_e\omega,\qquad b\omega = k_t i - \tau
\;\;\Rightarrow\;\;
\omega_\infty = -\frac{R\,\tau_0}{bR+k_tk_e}<0,\qquad
i_\infty = \frac{k_e\,\tau_0}{bR+k_tk_e}>0
$$

The causal chain is:

1. A positive load torque pushes the rotor backward, so $\omega<0$.
2. With the terminals held at zero volts, the motor is effectively short-circuited through $R$. The back-EMF $k_e\omega$ is now negative, so it drives a positive current $i=-k_e\omega/R$.
3. That current produces motor torque $k_ti>0$, which opposes the load. This is the dynamic-braking (generator) action of a shorted motor.

Equilibrium is reached when the load torque is balanced by the electromagnetic torque plus friction: $\tau_0 = k_ti_\infty - b\omega_\infty$.

**Limiting cases confirm the sign and size:**
- If $b\to 0$, then $i_\infty\to\tau_0/k_t$. The current alone must cancel the load torque.
- If $k_e\to 0$, there is no back-EMF, so no current is induced and the gain goes to 0.

The gain is positive because the shorted motor's induced current always generates torque that resists whatever is driving it. This is Lenz's law, expressed through $k_e,k_t>0$.
