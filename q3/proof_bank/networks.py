"""Reachability, propagation and identification for directed signal networks."""

import sympy as sp
from common import item, s, t, tex

# Each digit pair is a directed edge. A minus sign reverses its gain.
CASES = [
    ("serial chain", "01 12", "100", "01-1"),
    ("branching sensor", "01 -02", "100", "11-1"),
    ("merging actuators", "02 12", "110", "001"),
    ("coherent diamond", "01 02 13 23", "1000", "0001"),
    ("cancelling diamond", "01 02 13 -23", "1000", "0101"),
    ("chain with bypass", "01 12 23 -03", "1000", "0001"),
    ("unequal parallel chains", "01 23 34", "10100", "0100-1"),
    ("nested bypasses", "01 12 23 34 -02 14", "10000", "00101"),
    ("fork plus isolated driven mode", "01 02", "1001", "011-1"),
    ("merge and downstream tap", "02 -12 23 -24 34", "1-1000", "00011"),
]


def generate():
    import re

    for name, edges, bu, cy in CASES:
        b = sp.Matrix([int(i) for i in re.findall(r"-?\d", bu)])
        c = sp.Matrix([[int(i) for i in re.findall(r"-?\d", cy)]])
        n = len(b)
        N = sp.zeros(n)
        for edge in edges.split():
            a, d = map(int, edge[-2:])
            N[d, a] = -1 if edge.startswith("-") else 1
        A = N - sp.eye(n)
        R = sp.Matrix.hstack(*(N**j * b for j in range(n)))
        observability = sp.Matrix.vstack(*(c * N**j for j in range(n)))
        h = [(c * N**j * b)[0] for j in range(n)]
        m = max(j for j, v in enumerate(h) if v)
        k = next(j for j, v in enumerate(h) if v)
        G = sp.factor(sum(v / (s + 1) ** (j + 1) for j, v in enumerate(h)))
        g = sum(v * t**j / sp.factorial(j) for j, v in enumerate(h))
        v = -A.inv() * b
        assert N**n == sp.zeros(n) and sp.cancel(G - (c * (s * sp.eye(n) - A).inv() * b)[0]) == 0
        H = sp.Matrix([[h[i + j] if i + j < n else 0 for j in range(n)] for i in range(n)])
        assert H.rank() == m + 1 and A * v + b == sp.zeros(n, 1)
        setup = rf"A continuous-time {name} has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N={tex(N)}$, $b={tex(b)}$ and $c={tex(c)}$. Use zero initial state for forced responses."

        def add(topic, labels, q, p, setup=setup):
            return item(setup, topic, labels + " D2", q, p)

        moments = rf"Multiplication gives $(cN^jb)_{{j=0}}^{{{n - 1}}}={tex(tuple(h))}$. "
        expansion = (
            rf"Since $N^{n}=0$, $((s+1)I-N)^{{-1}}=\sum_{{j=0}}^{{{n - 1}}}N^j/(s+1)^{{j+1}}$. "
        )
        yield add(
            "Minimal input-output realization order",
            "A2 B1 C3",
            "Find the least state dimension realizing the same scalar transfer. Prove a lower bound and attainability, accounting for hidden modes.",
            expansion
            + moments
            + rf"The highest nonzero pole power is ${m + 1}$. A dimension-$d$ realization has denominator dividing its degree-$d$ characteristic polynomial. Conversely a chain of ${m + 1}$ first-order filters $1/(s+1)$ with output taps weighted by the listed moments realizes the expansion.",
        )
        yield add(
            "Reachable terminal states",
            "A7 B4 C2",
            "Give any basis (equivalent bases are accepted) for the subspace of states reachable from rest in one unit of time by real square-integrable inputs. Prove every combination of your basis is attainable.",
            rf"The basis consists of the columns of ${tex(sp.Matrix.hstack(*R.columnspace()))}$. The endpoint map integrates $e^{{(-I+N)t}}b$ against a time-reversed input. Its Gramian quadratic form integrates $e^{{-2t}}|w^T\sum_j N^jbt^j/j!|^2$. This vanishes precisely when every polynomial coefficient vanishes. Thus the endpoint map and the Krylov matrix $[b,Nb,\ldots]$ have equal range, by taking orthogonal complements. Column reduction gives the displayed basis.",
        )
        null = observability.nullspace()
        basis = rf"the column span of ${tex(sp.Matrix.hstack(*null))}$" if null else r"$\{0\}$"
        yield add(
            "Invisible initial states",
            "A7 B4 C2",
            "With zero input, find all initial states giving zero output on the first unit interval. Prove whether indefinite observation shrinks this set.",
            rf"The set is {basis}. Multiplying the output by $e^t$ gives the polynomial $\sum_j cN^jx(0)t^j/j!$. Vanishing on an interval forces every coefficient to vanish. Stacking those rows gives ${tex(observability)}$, whose nullspace is the answer. The same polynomial therefore vanishes forever.",
        )
        yield add(
            "Impulse propagation",
            "A3 B2 C2",
            "Derive the positive-time impulse response and its first nonzero Taylor term at the origin. Explain the role of signed signal paths.",
            moments
            + rf"The matrix exponential terminates after removing the common decay, giving $g(t)=e^{{-t}}({tex(g)})$. Each moment sums the signed weights of length-$j$ walks from input to sensor. The first surviving term is ${tex(g.as_leading_term(t))}$, unchanged by multiplication by a factor with constant term one.",
        )
        yield add(
            "Equilibrium under constant forcing",
            "A1 B2 C2",
            "Derive the equilibrium vector for arbitrary constant input $U$ and the limiting output. Establish convergence from every initial state.",
            rf"Solving $(I-N)x=bU$ yields $x_*={tex(v)}U$ and $y_*={tex((c * v)[0])}U$. Invertibility follows from the terminating geometric series. Each state deviation is a sum of terms $e^{{-t}}t^jN^j(x(0)-x_*)/j!$. Each tends to zero, proving convergence.",
        )
        yield add(
            "Hankel rank from shifted moments",
            "A7 B1 C3",
            rf"Define $h_j=cN^jb$. Determine the rank of $H=(h_{{i+j}})_{{0\le i,j<{n}}}$. Exhibit a nonsingular minor and determine whether the rank changes for any larger square Hankel matrix built from the same sequence.",
            moments
            + rf"The final nonzero moment is $h_{{{m}}}={h[m]}$. The leading ${m + 1}$ square block becomes triangular after column reversal, with that moment on the diagonal. All rows of higher index vanish even after extending the matrix. The rank is therefore ${m + 1}$.",
        )
        yield add(
            "Derivative jump at step onset",
            "A3 B1 C2",
            "From rest apply a unit step. Find the lowest order of one-sided output derivative with a jump at zero and its signed jump. Justify why all lower derivatives match.",
            moments
            + rf"For $t>0$, $y'(t)=e^{{-t}}\sum_j h_jt^j/j!$. Its first nonzero Taylor coefficient occurs at degree ${k}$. Integration gives first nonzero derivative $y^{{({k + 1})}}(0^+)={h[k]}$, while the prehistory is identically zero.",
        )
        yield add(
            "Exact held-input update",
            "A9 B2 C3",
            "For spacing $T>0$ derive both matrices of the exact sample update under a constant hold. Prove every continuous constant-input equilibrium survives sampling.",
            rf"Set $F=e^{{-T}}\sum_{{j=0}}^{{{n - 1}}}N^jT^j/j!$ and $B_d=(I-F){tex(v)}$. Variation of constants gives $x_{{k+1}}=Fx_k+B_du_k$ since the exponential integral times $b$ is $(I-F)(I-N)^{{-1}}b$. Substitution of $x_k={tex(v)}U$ and $u_k=U$ returns the same state.",
        )
        yield add(
            "Normalized late impulse response",
            "A3 B1 C2",
            r"Determine the unique nonnegative integer $p$ making $e^t g(t)/t^p$ converge to a finite nonzero limit as $t\to+\infty$, where $g$ is the impulse response. Compute that limit and prove uniqueness.",
            moments
            + rf"Removing the exponential leaves ${tex(g)}$. Its degree is ${m}$ and its leading coefficient is ${tex(h[m] / sp.factorial(m))}$. Higher exponents give zero; lower ones give unbounded magnitude. This proves uniqueness.",
        )
        yield add(
            "Least-order input-output law",
            "A1 B2 C3",
            "For smooth inputs derive a monic constant-coefficient differential input-output law of least output order. Prove that permitting more input derivatives cannot lower that order.",
            expansion
            + moments
            + rf"Reduction gives $G(s)={tex(G)}$. With $D=d/dt$ the law is $(D+1)^{{{m + 1}}}y=P(D)u$ with $P(s)={tex(sp.cancel(G * (s + 1) ** (m + 1)).expand())}$. The highest pole coefficient is nonzero, so $P(-1)\ne0$. Any polynomial identity for all test inputs must give the same rational ratio, forcing its output polynomial to contain the whole reduced denominator.",
        )
