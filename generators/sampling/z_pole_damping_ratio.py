"""Damping ratio of the continuous pole pair equivalent to a z-plane pole pair.

Conventions: config/conventions.md.

z = r e^{j theta} = e^{sT}: s T = ln r + j theta, so zeta = -ln r / sqrt(ln^2 r + theta^2),
independent of T.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "z-plane pole interpretation",
    "family": "z-pole-damping-ratio",
    "axis_a": "A9",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
    "sig_figs": 4,
}
CONVENTIONS = {"z=e^{sT}": "z=e^{sT}"}

POLES = ((0.5, 0.5), (0.6, 0.3), (0.2, 0.7), (0.8, 0.4), (-0.3, 0.6), (0.4, 0.8))


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    re, im = POLES[rng.randrange(len(POLES))]
    t = rng.choice([0.05, 0.1, 0.2])
    prompt = (
        f"A sampled system with sampling period $T={t:g}$ s has a complex pole pair at "
        f"$z={re:g}\\pm{im:g}j$. Mapping these poles back through $z=e^{{sT}}$ (principal "
        "branch, $|\\operatorname{Im}s|<\\pi/T$), what is the damping ratio $\\zeta$ of the "
        "equivalent continuous-time pole pair? Give 4 significant figures."
    )
    return prompt, (re, im, t)


def solve_symbolic(params):
    import sympy as sp

    re, im, t = (sp.nsimplify(v) for v in params)
    z = re + sp.I * im
    s = (sp.log(sp.Abs(z)) + sp.I * sp.arg(z)) / t
    return sp.N(-sp.re(s) / sp.Abs(s), 30)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    re, im, t = params
    s = np.log(complex(re, im)) / t
    zeta = -s.real / abs(s)
    assert numbers_match(abs(np.exp(s * t) - complex(re, im)), 0.0, rtol=0, atol=1e-12)
    return float(zeta)
