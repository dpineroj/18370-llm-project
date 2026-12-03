"""Case studies used to check a second claim in each proof.

Each main task encounters every follow-up exactly once within a domain.
The actual proof is specialized to the same plant as the main calculation.
"""

import re

import filters
import networks
import sympy as sp
from common import s, t, tex, x


def network(case):
    _, edges, bu, cy = networks.CASES[case]
    b = sp.Matrix([int(v) for v in re.findall(r"-?\d", bu)])
    c = sp.Matrix([[int(v) for v in re.findall(r"-?\d", cy)]])
    n = len(b)
    N = sp.zeros(n)
    for edge in edges.split():
        j, i = map(int, edge[-2:])
        N[i, j] = -1 if edge.startswith("-") else 1
    A = N - sp.eye(n)
    v = (sp.eye(n) - N).inv() * b
    g = sp.factor((c * (s * sp.eye(n) - A).inv() * b)[0])
    poly = (c * sum((N**k * t**k / sp.factorial(k) for k in range(n)), sp.zeros(n)) * b)[0].expand()
    obs_index = next(j for j in range(1, n + 1) if c * N**j == sp.zeros(1, n))
    controllable_index = next(j for j in range(1, n + 1) if N**j * b == sp.zeros(n, 1))
    signed = sp.diag(*(1 if j % 2 == 0 else -1 for j in range(n)))
    yield (
        "Determine whether two identical copies in parallel driven by the same input can reach arbitrary antisymmetric states from rest.",
        rf"Subtracting their equations gives $\dot\delta=A\delta$ with zero initial difference, hence $\delta=0$. For example the antisymmetric pair $(b,-b)$ cannot be reached since $b={tex(b)}\ne0$.",
    )
    yield (
        r"For an independent free-response experiment from $x(0)=b$, derive the Laplace transform of the output and identify its relation to the impulse experiment.",
        rf"Unilateral transformation gives $Y=c(sI-A)^{{-1}}b={tex(g)}$. The impulse experiment creates the same state jump $b$, after which both motions are unforced.",
    )
    yield (
        "Determine the smallest number of successive applications of the shifted dynamics matrix to the input vector that produces zero.",
        rf"The least power is ${controllable_index}$: $N^{{{controllable_index - 1}}}b={tex(N ** (controllable_index - 1) * b)}\ne0$ but the next product vanishes. Earlier disappearance would force the displayed vector to vanish too.",
    )
    yield (
        "Determine the least nonnegative integer $j$ such that $cN^j x_0=0$ for every initial state $x_0$.",
        rf"This requires $cN^j=0$ as an entire row. At $j={obs_index - 1}$ the row is ${tex(c * N ** (obs_index - 1))}$ and its next product is zero. Earlier vanishing is impossible by multiplication.",
    )
    yield (
        r"If the decay matrix changes from $-I+N$ to $-2I+N$, derive the new DC output for unit constant input and explain the change of weighting of path lengths.",
        rf"DC is $c(2I-N)^{{-1}}b={tex(g.subs(s, 1))}$. Expanding the finite geometric sum weights a length-$j$ walk by $2^{{-(j+1)}}$, so the result need not halve when longer paths contribute.",
    )
    yield (
        r"Find the free initial state whose entire vector trajectory reproduces the deviation from equilibrium after a unit step from rest.",
        rf"The forced deviation starts at $-x_*={tex(-v)}$ and obeys the homogeneous equation. Uniqueness gives the claimed trajectory, and equality at time zero forces exactly this initial state.",
    )
    yield (
        r"Find the signed first time moment of the output impulse and establish convergence.",
        rf"Every term is a polynomial times $e^{{-t}}$, hence absolutely integrable after multiplication by $t$. Differentiating the resolvent at zero yields $\int_0^\infty t g(t)dt=-G'(0)={tex(-sp.diff(g, s).subs(s, 0))}$.",
    )
    yield (
        r"For a unit impulse, find the total squared output integrated over positive time. Give an exact computation that includes interfering path terms.",
        rf"The impulse is $e^{{-t}}p(t)$ with $p={tex(poly)}$. Expand $p^2=\sum a_jt^j$. Integration gives $\sum a_j j!/2^{{j+1}}={tex(sum(vv * sp.factorial(j) / 2 ** (j + 1) for (j,), vv in sp.Poly(poly**2, t).terms()))}$; squaring before integrating includes cross terms.",
    )
    yield (
        r"Reverse the signs of every second state coordinate (starting with coordinate 2). Find the transformed input and output arrays and prove the transfer is invariant if the dynamics are transformed too.",
        rf"With alternating sign matrix $J$, $J^2=I$. The arrays are $Jb={tex(signed * b)}$ and $cJ={tex(c * signed)}$. Since the new resolvent is $J(sI-A)^{{-1}}J$, the factors cancel in the transfer.",
    )
    yield (
        r"Suppose an additional sensor feedthrough $u$ is added at the output. Derive the distributional impulse response and decide whether its regular part changes.",
        rf"A direct input term adds a unit Dirac mass. The state equation is identical and therefore the result is $\delta(t)+e^{{-t}}({tex(poly)})$ on the causal half-line, with the same regular part.",
    )


def line(case):
    p = list(filters.LINES.values())[case].expand()
    d = sp.degree(p, x)
    h = [p.coeff(x, i) for i in range(d + 1)]
    rev = sp.expand(x**d * p.subs(x, 1 / x))
    even = sum(h[::2])
    odd = sum(h[1::2])

    def show(a):
        return tex(a).replace("x", "q")

    yield (
        "Compute the direct feedthrough and prove whether deleting the undelayed path can leave the operator unchanged on all inputs.",
        rf"The feedthrough is $h_0={tex(h[0])}$. A unit impulse applied now produces this value before any delay returns. Removing the path changes that sample, regardless of the later taps.",
    )
    yield (
        "If two identical lines are cascaded, determine the first and last nonzero impulse samples, their values, and whether intermediate cancellations can shorten the support.",
        rf"The product polynomial has constant ${tex(h[0] ** 2)}$ and degree ${2 * d}$ coefficient ${tex(h[-1] ** 2)}$. Both endpoints have a single contributing product and are nonzero. Internal cancellations cannot remove either endpoint.",
    )
    yield (
        r"For arbitrary two-sided inputs, decide whether moving the backward differencer $v[k]\mapsto v[k]-v[k-1]$ from the input to the output preserves all output samples. Give the equivalent tap polynomial.",
        rf"Delay commutes with itself and distribution over sums gives $(1-q)P(q)=P(q)(1-q)={show(sp.expand((1 - x) * p))}$. This argument uses consistent two-sided histories on both sides.",
    )
    yield (
        "Determine whether reversing all taps reproduces the original output, its negative, or neither, for every input.",
        rf"The reversed polynomial is ${show(rev)}$. Coefficient comparison with $P$ and $-P$ gives {'the original' if p == rev else 'its negative' if sp.expand(p + rev) == 0 else 'neither'}. An impulse distinguishes any unequal coefficient arrays.",
    )
    yield (
        "Feed the line the alternating sequence with value one at even indices. Here the sequence takes value minus one at odd indices. Determine its exact output and justify the phase.",
        rf"Delaying $(-1)^k$ by $i$ multiplies it by $(-1)^i$. The signed factor is $P(-1)={tex(even - odd)}$, so $y[k]=({tex(even - odd)})(-1)^k$, including the possibility of complete cancellation.",
    )
    yield (
        "For the unit input ramp $u[k]=k$ applied for all integer time, determine the exact output as an affine function of sample index.",
        rf"Expanding $\sum h_i(k-i)$ gives $({tex(even + odd)})k-({tex(sum(i * v for i, v in enumerate(h)))})$ for the unit ramp $u[k]=k$.",
    )
    yield (
        r"For the two-sided complex input $e^{j\pi k/2}$, determine the exact complex gain. Explain what the result implies for the real cosine input.",
        rf"Each unit delay contributes $-j$. Thus the gain is $P(-j)={tex(sp.expand(p.subs(x, -sp.I)))}$. Real coefficients imply the cosine output is the real part of this gain times the complex exponential.",
    )
    yield (
        "If every delay element doubles its delay while all gains stay fixed, derive the resulting transfer in the delay variable and the new last possible nonzero impulse index.",
        rf"Each path originally delayed by $i$ now delays by $2i$, so the new polynomial is $P(q^2)={show(p.subs(x, x**2))}$. Its nonzero leading coefficient remains ${tex(h[-1])}$ and the last index is ${2 * d}$.",
    )
    yield (
        r"For every finite-support input, find the constant $c$ such that $\sum_{k\in\mathbb Z}y[k]=c\sum_{k\in\mathbb Z}u[k]$. Prove the identity.",
        rf"Interchanging the finite tap sum and the sample sum gives $\sum_k y[k]=(\sum_i h_i)\sum_k u[k]={tex(even + odd)}\sum_k u[k]$. Every shifted complete record has the same signed sum.",
    )
    yield (
        r"Only even-indexed input samples may be nonzero. Set $v[n]=u[2n]$ and $w[n]=y[2n+1]$. Derive the transfer from $v$ to $w$, with $qv[n]=v[n-1]$.",
        rf"At $k=2m+1$ only odd delay taps survive, giving $y[2m+1]=\sum_j h_{{2j+1}}u[2(m-j)]$. Thus the compressed transfer is ${show(sum(v * x**i for i, v in enumerate(h[1::2])))}$.",
    )
