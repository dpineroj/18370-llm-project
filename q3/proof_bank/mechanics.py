"""Nonlinear spring-damper plants, including flat wells and stationary shoulders."""

import sympy as sp
from common import item, tex, x

SPRINGS = [
    (x + 1) * x * (x - 1),
    (x + 1) * x * (x - 1) ** 3,
    (x + 1) ** 3 * x**3 * (x - 1),
    (x + 2) * (x + 1) * x * (x - 1) * (x - 2),
    (x + 1) * x * (x - 1) * (x**2 + 1),
    (x + 2) * (x + 1) ** 2 * x * (x - 1),
    (x + 1) * x * (x - 1) ** 5,
    (x + 2) * (x + 1) * x * (x - 1) * (x - 2) ** 3,
    (x + 1) * x**3 * (x - 1) ** 3 * (x**2 + 1),
    (x + 2) ** 3 * (x + 1) ** 2 * x**3 * (x - 1),
]


def generate():
    for f in SPRINGS:
        roots = sorted(r for r in sp.roots(f, x) if r.is_real)
        a, b = roots[-1], roots[-2]
        V = sp.integrate(f, x)
        V = sp.expand(V - V.subs(x, a))
        barrier = V.subs(x, b)
        m = sp.roots(f, x)[a]
        c = sp.diff(f, x, m).subs(x, a) / sp.factorial(m)
        stiffness = sp.diff(f, x).subs(x, a)
        assert sp.diff(V, x).expand() == f.expand() and barrier > 0 and m % 2 == 1 and c > 0
        setup = rf"A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)={tex(sp.factor(f))}$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$."

        def add(topic, labels, q, p, setup=setup):
            return item(setup, topic, labels + " D3", q, p)

        zeroes = tex(tuple(roots))
        yield add(
            "Stationary configurations and energy landscape",
            "A1 B3 C2",
            "Find every unforced equilibrium and classify its potential as a strict local minimum, strict local maximum or neither. Prove the classification even at roots with zero slope.",
            rf"At equilibrium velocity is zero and $f(x)=0$, giving positions ${zeroes}$. Since $V'=f$, the signs immediately on both sides decide the type. "
            + " ".join(
                rf"At ${tex(r)}$ the first nonzero Taylor term of $f$ is ${tex(sp.diff(f, x, j).subs(x, r) / sp.factorial(j))}(x-({tex(r)}))^{{{j}}}$, giving a {kind}."
                for r in roots
                for j in [sp.roots(f, x)[r]]
                for kind in [
                    (
                        "stationary point with neither extremum"
                        if j % 2 == 0
                        else "strict minimum"
                        if sp.diff(f, x, j).subs(x, r) > 0
                        else "strict maximum"
                    )
                ]
            ),
        )
        yield add(
            "Small-signal compliance",
            "A1 B2 C2",
            rf"Linearize about the resting equilibrium at $x={a}$, with input perturbation as force and output perturbation as position. Derive the zero-state transfer and decide whether its DC gain is finite.",
            rf"Write $x={a}+\xi$. The constant force vanishes and the linear stiffness is $f'({a})={tex(stiffness)}$. Ignoring terms of order at least two gives $\ddot\xi+2\dot\xi+({tex(stiffness)})\xi=\delta u$. Thus $G(s)=1/(s^2+2s+{tex(stiffness)})$. "
            + (
                rf"Its DC gain is ${tex(1 / stiffness)}$."
                if stiffness
                else "The origin is a pole, so the linearized DC gain is unbounded."
            ),
        )
        yield add(
            "Energy certificate for capture in a well",
            "A4 B4 C3",
            rf"Normalize potential by $V({a})=0$. Starting at $x={a}$, find the open interval of velocities satisfying the strict energy test $E(0)<V({b})$. Prove that each certified trajectory converges to $({a},0)$.",
            rf"Integrating the force gives $V(x)={tex(V)}$ and barrier $V({b})={tex(barrier)}$. The interval is $|\dot x(0)|<{tex(sp.sqrt(2 * barrier))}$. Energy $E=\dot x^2/2+V$ obeys $\dot E=-2\dot x^2$, preventing passage through ${b}$. The component of the closed sublevel $E\le E(0)$ containing the initial condition is compact by coercivity; its only equilibrium is $({a},0)$. On $\dot E=0$ a trajectory can remain at rest only at a force zero. The invariance principle gives convergence. The endpoints have equality in the specified test.",
        )
        yield add(
            "Work for reversible displacement",
            "A1 B1 C2",
            rf"An actuator supplies the exact force needed to move the mass from $x={a}$ to $x={b}$. Compute the limiting signed actuator work and prove the viscous loss vanishes for a fixed smooth rest-to-rest position profile stretched to duration $T\to\infty$.",
            rf"Multiplying the force law by velocity gives $W=\Delta(\dot x^2/2+V)+2\int\dot x^2dt$. The kinetic endpoint term is zero. For $x(t)=X(t/T)$, the viscous term is $(2/T)\int_0^1(X')^2d\tau$, which vanishes. The remaining signed work is $\int_{{{a}}}^{{{b}}} f(x)dx={tex(barrier)}$.",
        )
        yield add(
            "Exact nonlinear tracking feedback",
            "A8 B5 C2",
            r"Find the unique force law depending on current position, velocity and a twice differentiable reference and its first two derivatives that enforces $\ddot e+5\dot e+6e=0$ identically, where $e=x-r$. Prove global tracking for arbitrary finite initial errors.",
            rf"Solving the plant equation for the input gives $u={tex(sp.factor(f))}+2\dot x+\ddot r-5(\dot x-\dot r)-6(x-r)$. Each term follows by requiring the prescribed acceleration at every state; the input coefficient is one, so the value is unique. Substitution yields the homogeneous error equation with roots $-2,-3$. Both transients decay, independently of the reference.",
        )
        yield add(
            "Equilibrium shift under a small bias",
            "A1 B2 C3",
            rf"Apply a constant positive bias $u=\epsilon$ tending to zero. For the equilibrium immediately to the right of $x={a}$, derive the leading displacement including its coefficient. Prove local existence and explain whether finite linear compliance predicts it.",
            rf"Near $a={a}$ one has $f(a+h)={tex(c)}h^{{{m}}}+O(h^{{{m + 1}}})$. The force is strictly increasing for sufficiently small positive $h$, from zero, so the local solution exists uniquely. Inversion gives $h\sim(\epsilon/{tex(c)})^{{1/{m}}}$. "
            + (
                "Here the nonzero tangent stiffness predicts the same compliance."
                if m == 1
                else "The tangent stiffness is zero, so a finite linear compliance cannot describe this fractional-power response."
            ),
        )
        yield add(
            "Dissipated energy after release",
            "A3 B1 C3",
            rf"Release the unforced mass at $x={a}$ with positive speed $\sqrt{{V({b})}}$, where $V'=f$ and $V({a})=0$. Evaluate $\int_0^\infty \dot x(t)^2dt$ exactly. Justify the terminal state used in the energy balance.",
            rf"The barrier height is $B=\int_{{{a}}}^{{{b}}}f(x)dx={tex(barrier)}$. Initial energy is $B/2<B$, so the orbit is confined to the compact right well by $\dot E=-2\dot x^2$. The only invariant motion with zero velocity in this component is the equilibrium $x={a}$. Thus final energy is zero and integration gives $\int\dot x^2dt=B/4={tex(barrier / 4)}$.",
        )
        yield add(
            "Local proportional stabilization",
            "A8 B4 C2",
            rf"Use additional feedback $u=-k(x-{a})$ with real $k$. Find exactly the gains for which the equilibrium $({a},0)$ has an exponentially stable linearization. Prove necessity, including the boundary.",
            rf"The linearized polynomial is $s^2+2s+({tex(stiffness)}+k)$. A monic real quadratic with positive linear coefficient is Hurwitz precisely for positive constant term (sum and product of roots, or the quadratic criterion). Thus $k>{tex(-stiffness)}$. Equality leaves a zero eigenvalue; below the threshold the real roots have opposite signs.",
        )
        yield add(
            "Lossless feedback potential shaping",
            "A8 B5 C3",
            rf"Restrict the actuator to a position-only force. Design it so the closed-loop mechanical potential, normalized to vanish at $x={a}$, is exactly $(x-{a})^4/4$. Prove uniqueness and global asymptotic stability, including the flat minimum.",
            rf"The target restoring force is the potential derivative $(x-{a})^3$, forcing $u={tex(sp.factor(f))}-(x-{a})^3$ pointwise. This establishes uniqueness. The target energy plus kinetic energy is positive definite and radially unbounded about the desired equilibrium, and its derivative is $-2\dot x^2$. The only invariant trajectory in the zero-derivative set has zero velocity and zero cubic force. Compact sublevels and invariance imply global asymptotic stability.",
        )
        yield add(
            "Passivity and the storage offset",
            "A4 B6 C3",
            "For force input and velocity output, prove passivity using a nonnegative mechanical storage. Determine the smallest additive offset that makes the potential primitive with value zero at the rightmost equilibrium globally nonnegative.",
            rf"The normalized primitive is $V(x)={tex(V)}$. It grows to positive infinity in both directions, so its minimum occurs among the force zeros ${zeroes}$. In that order their values are ${tex(tuple(V.subs(x, r) for r in roots))}$. The required offset is ${tex(-min(V.subs(x, r) for r in roots))}$, sharp at a minimizer. Adding kinetic energy gives storage with derivative $u\dot x-2\dot x^2\le u\dot x$, which integrates to the passivity inequality.",
        )
