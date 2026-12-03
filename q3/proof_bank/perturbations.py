"""Additional plant-specific tests of reasoning about gains, energy, and feedback."""

import feedback
import loci
import mechanics
import sympy as sp
from common import s, tex, x


def locus(case):
    d, n = loci.PLANTS[case]
    k = sp.Symbol("K", real=True)
    p = sp.Poly(d + k * n, s)
    degree = p.degree()
    yield (
        "Determine exactly which real gains preserve an origin pole and prove whether any nonzero gain can leave that pole hidden in an unreduced expression.",
        rf"At zero the pencil is $K N(0)=({tex(n.subs(s, 0))})K$, so only $K=0$ works. For nonzero gain the polynomial itself is nonzero at zero, ruling out even a hidden origin root.",
    )
    yield (
        "Compute the product of all closed-loop pole locations as a function of gain. Explain how to interpret it when a pole is zero.",
        rf"The polynomial is monic of degree ${degree}$, so its constant coefficient equals the product times $(-1)^{{{degree}}}$. The product is ${tex(sp.factor((-1) ** degree * p.nth(0)))}$, valid at zero roots by the same polynomial identity.",
    )
    yield (
        "Derive the signed sum of squared closed-loop poles, counting algebraic multiplicity and using squares without complex conjugation.",
        rf"For monic coefficients $a_1,a_2$ immediately after the leading term, Newton's identity gives $p_2=a_1^2-2a_2={tex(sp.expand(p.nth(degree - 1) ** 2 - 2 * p.nth(degree - 2)))}$. This sums algebraic squares and remains valid at repeated roots.",
    )
    yield (
        "Determine whether the root multisets at two distinct real gains can intersect at any finite location. Include complex locations in the proof.",
        rf"Subtracting the two characteristic equations at a common location gives $(K_1-K_2)N=0$. The location would then annihilate both $N={tex(n)}$ and $D={tex(d)}$, which have no common factor. No finite intersection exists.",
    )
    yield (
        "For unit positive gain find the high-frequency leading coefficient and exponent of the complementary sensitivity. Prove feedback preserves that leading term.",
        rf"At infinity $P$ has leading term $s^{{-{sp.degree(d, s) - sp.degree(n, s)}}}$ because both polynomials are monic. Since $P\to0$, division by $1+P$ changes only higher-order terms. The leading coefficient remains one.",
    )
    yield (
        "Reverse the sign convention at the feedback junction. Identify the exact gain transformation that preserves the original characteristic polynomial and justify uniqueness.",
        rf"The positive-feedback pencil becomes $D-K' N$. Equality with $D+KN$ for every $s$ demands $(K'+K)N=0$. Since $N={tex(n)}$ is a nonzero polynomial, exactly $K'=-K$ works.",
    )
    a = sp.Integer(5)
    v = sp.factor(-d.subs(s, a) / n.subs(s, a))
    yield (
        "Determine the signed gain required to force a pole at the real location five. Decide whether strictly positive gain suffices there.",
        rf"Substitution yields exactly $K=-D(5)/N(5)={tex(v)}$ because $N(5)\ne0$. Its {'positive' if v > 0 else 'negative'} sign {'permits' if v > 0 else 'excludes'} strictly positive gain.",
    )
    d0 = d.subs(s, -4)
    n0 = n.subs(s, -4)
    yield (
        "Determine the set of real gains for which the characteristic polynomial evaluated at minus four is strictly positive.",
        rf"The condition is ${tex(d0)}+({tex(n0)})K>0$. Its nonzero slope gives $K{'>' if n0 > 0 else '<'}{tex(-d0 / n0)}$; the endpoint makes the evaluation zero and is excluded.",
    )
    der = sp.factor((sp.diff(n, s) * d - n * sp.diff(d, s)).subs(s, 3) / d.subs(s, 3) ** 2)
    yield (
        r"Compute the plant slope $P'(3)$ and explain the additional term that appears when differentiating a rational plant compared with differentiating its numerator alone.",
        rf"The quotient rule yields $(N'D-ND')/D^2$. Since $D(3)={tex(d.subs(s, 3))}\ne0$, evaluation gives $P'(3)={tex(der)}$. The term involving $D'$ captures motion of the denominator.",
    )
    yield (
        "Suppose a unity-gain sensor is replaced by a sensor of gain two, with controller gain held fixed. Derive the new command transfer for unit scalar controller gain and distinguish its denominator from its numerator.",
        rf"With $u=r-2y$ and $y=Pu$, rearrangement gives $y/r=P/(1+2P)={tex(sp.factor(n / (d + 2 * n)))}$. Only the loop denominator acquires the sensor factor because the command enters before the feedback subtraction.",
    )


def spring(case):
    f = mechanics.SPRINGS[case]
    roots = sp.roots(f, x)
    a = max(v for v in roots if v.is_real)
    b = sorted(v for v in roots if v.is_real)[-2]
    k = sp.diff(f, x).subs(x, a)
    yield (
        "At the rightmost equilibrium, replace the damper with a negative damper of coefficient minus two. Decide exponential stability of the resulting linearization.",
        rf"The polynomial is $s^2-2s+{tex(k)}$. Its roots have sum $2$, so at least one root has strictly positive real part, including when stiffness vanishes.",
    )
    yield (
        "Determine the instantaneous rate of mechanical energy change at the rightmost equilibrium position with velocity one, force input zero.",
        r"The energy balance is $\dot E=\dot x(u-2\dot x)$, so its instantaneous value is $-2$. Potential-force cancellation is exact even away from equilibrium.",
    )
    yield (
        "If only the velocity output is measured in an unforced experiment, decide whether a permanently zero output identifies a unique resting position.",
        rf"A trajectory with permanently zero velocity must have constant position and $f(x)=0$. Both ${tex(a)}$ and ${tex(b)}$ are force zeros, giving distinct indistinguishable rest states. Thus identification fails.",
    )
    slope = sp.diff(f, x).subs(x, b)
    yield (
        "Derive the trace and determinant of the state Jacobian at the second-rightmost equilibrium and decide whether the linearization has a zero eigenvalue.",
        rf"Using position and velocity as states gives rows $(0,1)$ and $(-f'({b}),-2)$. Trace is $-2$ and determinant ${tex(slope)}$. A zero eigenvalue is {'present' if slope == 0 else 'absent'} since its presence is equivalent to a zero determinant.",
    )
    yield (
        "Determine the unique constant force holding the position halfway between the two rightmost equilibria. Prove that velocity damping does not enter this static result.",
        rf"The midpoint is $x_m={tex((a + b) / 2)}$. Both time derivatives vanish there, so force balance requires exactly $u=f(x_m)={tex(f.subs(x, (a + b) / 2))}$. The damper exerts zero force at rest.",
    )
    yield (
        "Decide whether a nonconstant periodic unforced orbit can exist anywhere in the phase plane. Give an argument that also covers trajectories spanning several wells.",
        r"Integrating $\dot E=-2\dot x^2$ over a period gives zero on the left by periodicity. Continuity forces velocity identically zero, so every periodic motion is constant. The argument does not depend on which wells the orbit visits.",
    )
    yield (
        "If the mass is doubled with the spring and damper unchanged, derive the resulting small-signal characteristic polynomial at the rightmost equilibrium and decide whether the trace doubles.",
        rf"The normalized linear equation is $\ddot\xi+\dot\xi+({tex(k / 2)})\xi=0$, obtained by dividing the force balance by two. The trace is now $-1$, half its old value, and the monic characteristic polynomial is $s^2+s+{tex(k / 2)}$.",
    )
    deg = sp.degree(f, x)
    yield (
        "For large positive displacement identify the leading growth of the potential and use it to justify bounded positions on a fixed finite energy sublevel.",
        rf"The spring is monic of odd degree ${deg}$, so its primitive grows as $x^{{{deg + 1}}}/{deg + 1}$ at both ends. Kinetic energy is nonnegative, hence any fixed finite mechanical-energy sublevel bounds position.",
    )
    yield (
        "At zero velocity derive the locus in the position-force plane where initial acceleration vanishes and decide whether a point on it stays at rest under constant input.",
        rf"Zero acceleration gives exactly $u=f(x)={tex(sp.factor(f))}$. Holding that value constant admits the constant trajectory through the point; the polynomial dynamics are locally Lipschitz, so uniqueness forces that trajectory.",
    )
    yield (
        "Starting at the rightmost equilibrium with zero velocity, apply constant force one at time zero. Give the first nonzero right Taylor term of displacement relative to the initial position and justify it.",
        rf"Immediately after switching, $f({a})=0$ and the damping force is zero. Thus $\ddot x(0^+)=1$, while the initial velocity is zero. Taylor expansion gives $x(t)-{a}=t^2/2+O(t^3)$.",
    )


def loop(case):
    raw = feedback.PLANTS[case]
    P = sp.factor(raw / raw.subs(s, 0))
    T = sp.factor(P / (1 + s))
    S = sp.factor(1 - T)
    # All probes use the same nominal loop, explicitly even on feedforward questions.
    intro = r"In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. "

    def pair(question, answer):
        return intro + question, answer

    yield pair(
        "Find the final actuator value for a unit command step and prove it exists.",
        r"The command-to-actuator map is $Q=1/(1+s)$. Its step response is $1-e^{-t}$, so the unique limiting actuator value is one.",
    )
    yield pair(
        "Determine the complete transfer from sensor noise to the measured quantity (plant output plus noise), including its instantaneous term.",
        rf"Plant response to noise is $-T$, hence the measured signal has map $1-T={tex(S)}$. Since $T$ is strictly proper, direct feedthrough equals one.",
    )
    yield pair(
        "For a unit step input disturbance, derive the steady actuator correction. Explain how it balances the injected disturbance.",
        rf"The disturbance-to-actuator map is $-QP=-T={tex(-T)}$. All poles are stable and $T(0)=1$. Thus the steady correction is $-1$, cancelling the injected unit before the plant.",
    )
    yield pair(
        "For simultaneous identical command and sensor-noise waveforms with zero disturbance, decide whether the plant or actuator can respond from rest.",
        r"The controller sees only $r-n-y$. If $r=n$ the exogenous forcing cancels. The stable zero-state interconnection gives identically zero actuator and plant response for every common waveform.",
    )
    yield pair(
        "If a disturbance is added after the plant instead of before it, derive its transfer to the actual disturbed output and compare the DC result with the plant-input disturbance.",
        rf"Writing $y=Pu+d_o$ gives $y/d_o=S={tex(S)}$. The plant-input map is $PS$. Both have zero DC gain because $S(0)=0$, although their full transfers differ.",
    )
    yield pair(
        "Compare two unit steps from rest: one applied directly to the plant input with the loop open, the other to the command with the nominal loop closed. Compute the open-loop final output minus the closed-loop final output.",
        r"Both plant and closed-loop command map are stable with DC gains $P(0)=T(0)=1$. The final-value theorem therefore gives difference zero, without asserting identical transients.",
    )
    yield pair(
        "Add a unit sensor bias at time zero with zero command. Derive the final true output and final measured output separately.",
        r"The true output tends to $-T(0)=-1$. Adding the unit measurement bias gives measured output zero. Stability of $T$ justifies taking the step limit.",
    )
    yield pair(
        "Determine the DC gain and high-frequency limit from command to tracking error, explaining any direct passage of a command jump.",
        rf"The error map is $S={tex(S)}$. Its DC gain is zero by normalization, and its high-frequency limit is one because $P/(1+s)$ is strictly proper. A command jump therefore passes immediately to error.",
    )
    yield pair(
        "For a unit command impulse, determine the total absolute actuator effort integrated over positive time. Prove why a signed integral gives the same number in this experiment.",
        r"The actuator impulse response is $e^{-t}$ because the actuator map is $1/(1+s)$. It is nonnegative at every positive time; signed and absolute integrals both equal one.",
    )
    yield pair(
        "Replace only the command by its time derivative, interpreted for smooth compactly supported commands starting from rest. Derive the transfer from the original command to plant output $y$ and decide its properness.",
        rf"Differentiation multiplies by $s$, giving $sT={tex(sp.factor(s * T))}$. The original $T=P/(1+s)$ has relative degree at least two; multiplying by $s$ leaves a strictly proper map.",
    )
