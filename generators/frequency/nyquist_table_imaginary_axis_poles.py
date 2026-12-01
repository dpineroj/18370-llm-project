"""Closed-loop RHP pole count from a tabulated Nyquist locus with open-loop poles at +-j w0.

Conventions: config/conventions.md (unity negative feedback; Nyquist criterion Z = N + P on the
standard contour indented to the right of the poles at s = +-j w0, N counted clockwise).

The loop has an undamped pole pair at s = +-j w0 and one open-loop pole in the open right
half-plane (P = 1). Each indentation maps to a large arc, so counting N needs those arcs
as well as the tabulated jw-axis data, which jumps across w0.

Anti-shortcut guards applied in render(seed):
- the jw-axis locus crosses the negative real axis left of -1 at least twice, in both
  directions, and also between -1 and 0;
- Z is neither 0 nor P;
- every crossing is at least 0.05 from -1 and every closed-loop root at least 0.05 from the
  imaginary axis; the exact Routh first column has no zero entry.
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Nyquist criterion with imaginary-axis open-loop poles",
    "family": "nyquist-table-imaginary-axis-poles",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "$Z=N+P$": "$Z=N+P$",
    "clockwise encirclements of $-1$": "clockwise encirclements of $-1$",
    "to the right of each pole on the imaginary axis": (
        "to the right of each pole on the imaginary axis"
    ),
}


def _dec(x):
    return format(float(Fraction(x)), "g")


def _coef(x):
    return "" if Fraction(x) == 1 else _dec(x)


def _sample(rng):
    zeros = rng.sample(["0.2", "0.5", "1", "2", "3", "4", "5", "8"], rng.choice([1, 2, 3]))
    rhp = rng.choice(["0.5", "1", "2"])
    freqs = rng.sample(["1.5", "2", "3", "4", "5", "8", "10"], 2)
    res = tuple((rng.choice(["0.02", "0.05", "0.1"]), w) for w in sorted(freqs, key=Fraction))
    extra = tuple(sorted((rng.choice(["0.5", "1", "2", "5", "10"])
                          for _ in range(rng.choice([0, 1]))), key=Fraction))
    gain = rng.choice(["0.5", "1", "2", "3", "5", "8", "10", "20", "30", "50", "100", "200"])
    w0 = rng.choice(["0.5", "1", "2", "3", "5"])
    if any(w == w0 for _, w in res):
        return None
    return gain, tuple(sorted(zeros, key=Fraction)), rhp, res, extra, w0


def _float_polys(params):
    import numpy as np

    gain, zeros, rhp, res, extra, w0 = params
    f = lambda x: float(Fraction(x))  # noqa: E731
    num = f(gain) * np.poly([-f(z) for z in zeros])
    den = np.polymul([1.0, 0.0, f(w0) ** 2],
                     np.poly(([f(rhp)] if rhp else []) + [-f(p) for p in extra]))
    for z, w in res:
        den = np.polymul(den, [1.0, 2 * f(z) * f(w), f(w) ** 2])
    return num, den


def _polys(params):
    import sympy as sp

    gain, zeros, rhp, res, extra, w0 = params
    s = sp.Symbol("s")
    q = sp.Rational
    num = q(gain) * sp.prod([s + q(z) for z in zeros])
    den = (s**2 + q(w0) ** 2) * (s - q(rhp) if rhp else 1) * sp.prod([s + q(p) for p in extra])
    den *= sp.prod([s**2 + 2 * q(z) * q(w) * s + q(w) ** 2 for z, w in res])
    return sp.Poly(num, s).all_coeffs(), sp.Poly(sp.expand(den), s).all_coeffs()


def _unstable_open(params):
    return 1 if params[2] else 0


def _routh_first_column(coeffs):
    rows = [list(coeffs[0::2]), list(coeffs[1::2])]
    width = len(rows[0])
    rows = [r + [0] * (width - len(r)) for r in rows]
    while len(rows) < len(coeffs):
        a, b = rows[-2], rows[-1]
        if b[0] == 0:
            return None
        rows.append([(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)] + [0])
    return [r[0] for r in rows]


def _closed_loop(params):
    num, den = _polys(params)
    num = [0] * (len(den) - len(num)) + list(num)
    return [a + b for a, b in zip(den, num, strict=True)]


def _crossings(num, den):
    """Negative-real-axis crossings (w > 0) of N(jw)/D(jw): (w, Re, dIm/dw sign)."""
    import numpy as np

    def split(p):
        # Coefficients (in powers of w) of Re p(jw) and Im p(jw).
        p = np.asarray(p, dtype=float)
        e = np.arange(len(p) - 1, -1, -1) % 4
        re = np.where(e == 0, p, np.where(e == 2, -p, 0.0))
        im = np.where(e == 1, p, np.where(e == 3, -p, 0.0))
        return re, im

    nr, ni = split(num)
    dr, di = split(den)
    mul, add, sub = np.polymul, np.polyadd, np.polysub
    imag_c = sub(mul(ni, dr), mul(nr, di))
    real_c, mag_c = add(mul(nr, dr), mul(ni, di)), add(mul(dr, dr), mul(di, di))

    def imag(w):
        return np.polyval(imag_c, w)

    def real(w):
        return np.polyval(real_c, w)

    def mag(w):
        return np.polyval(mag_c, w)

    out = []
    for r in sorted(r.real for r in np.roots(np.trim_zeros(imag_c, "f"))
                    if abs(r.imag) < 1e-9 and r.real > 1e-9):
        if mag(r) < 1e-9 * max(1.0, abs(real(r))):
            continue  # open-loop pole on the imaginary axis, not a crossing
        re = real(r) / mag(r)
        if re < 0:
            out.append((r, re, float(np.sign(np.polyval(np.polyder(imag_c), r)))))
    return out


def _admissible(params):
    import numpy as np

    if params is None:
        return None
    num, den = _float_polys(params)
    w0 = float(Fraction(params[5]))
    if len(num) >= len(den):
        return None
    roots = np.roots(np.polyadd(den, num))
    z = int(np.sum(roots.real > 0))
    if np.min(np.abs(roots.real)) < 0.05 or z in (0, _unstable_open(params)):
        return None
    xs = _crossings(num, den)
    if any(abs(x[1] + 1) < 0.05 or abs(x[0] - w0) < 0.02 * w0 for x in xs):
        return None
    left = [x for x in xs if x[1] < -1]
    right = [x for x in xs if -1 < x[1] < 0]
    if len(left) < 2 or {x[2] for x in left} != {-1.0, 1.0} or not right:
        return None
    if _routh_first_column([Fraction(c) for c in _closed_loop(params)]) is None:
        return None
    return xs


def _table(params, xs):
    import numpy as np

    num, den = _float_polys(params)
    marks = {x[0] for x in xs}
    low = 0.25 * min(x[0] for x in xs)
    top = 3 * max(x[0] for x in xs)
    pool = []
    for w in np.geomspace(low, top, 80):
        w = float(f"{w:.2g}")
        w0 = float(Fraction(params[5]))
        if (w > 0 and w not in pool and abs(w - w0) > 0.03 * w0
                and all(abs(w - m) > 0.03 * max(w, 0.05) for m in marks)):
            pool.append(w)
    need = 16 - len(marks)
    if need > 0:
        if len(pool) < need:
            raise AssertionError("not enough distinct table frequencies")
        marks |= {pool[int(i)] for i in np.round(np.linspace(0, len(pool) - 1, need))}
    lines = ["| $\\omega$ (rad/s) | Re $L(j\\omega)$ | Im $L(j\\omega)$ |", "|---|---|---|"]
    for w in sorted(marks):
        val = np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
        cells = [f"{v:.4f}" for v in (val.real, val.imag)]
        cells = ["0.0000" if c == "-0.0000" else c for c in cells]
        lines.append(f"| {w:.4f} | {cells[0]} | {cells[1]} |")
    assert 14 <= len(lines) - 2 <= 18
    return "\n".join(lines)


def _factored(params):
    gain, zeros, rhp, res, extra, w0 = params
    q = Fraction
    num = _dec(gain) + "".join(f"(s+{_dec(z)})" for z in zeros)
    den = f"(s^{{2}}+{_dec(q(w0) ** 2)})" + (f"(s-{_dec(rhp)})" if rhp else "")
    for z, w in res:
        den += f"(s^{{2}}+{_coef(2 * q(z) * q(w))}s+{_dec(q(w) ** 2)})"
    den += "".join(f"(s+{_dec(p)})" for p in extra)
    return num, den


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        params = _sample(rng)
        xs = _admissible(params)
        if xs:
            try:
                table = _table(params, xs)
            except AssertionError:
                continue
            break
    num, den = _factored(params)
    prompt = (
        "A loop with unity negative feedback has the loop transfer function\n"
        "$$\n"
        f"L(s)=\\dfrac{{{num}}}{{{den}}}\n"
        "$$\n"
        "The table lists $L(j\\omega)$ at selected frequencies $\\omega>0$, including every "
        "frequency $\\omega>0$ at which the locus crosses the negative real axis; entries are "
        "rounded to 4 decimal places, and $L(-j\\omega)$ is the complex conjugate of "
        "$L(j\\omega)$.\n\n"
        f"{table}\n\n"
        "Use the Nyquist criterion $Z=N+P$ on the standard Nyquist contour: up the imaginary "
        "axis, closed by a large semicircle in the right half-plane, and indented by small "
        "semicircles of vanishing radius that pass to the right of each pole on the imaginary "
        "axis. Here $P$ is the "
        "number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of "
        "clockwise encirclements of $-1$ by the image of that contour under $L$. Find $Z$, the "
        "number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give "
        "$Z$ as a single integer."
    )
    return prompt, params


def solve_symbolic(params):
    import sympy as sp

    # Exact Routh array of the closed-loop polynomial with rational coefficients.
    column = _routh_first_column([sp.Rational(c) for c in _closed_loop(params)])
    signs = [sp.sign(c) for c in column]
    return sp.Integer(sum(1 for a, b in zip(signs, signs[1:], strict=False) if a != b))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    num, den = _float_polys(params)
    # Independent route: winding of 1 + L along the shifted line s = eps + jw (the indentations
    # to the right of s = +-j w0 in the limit), counting open-loop poles with Re s > eps.
    eps = 1e-4
    w0 = float(Fraction(params[5]))
    side = np.geomspace(1e-9, 1e-2, 40001)
    near = np.concatenate([w0 - side[::-1], [w0], w0 + side])
    pos = np.sort(np.concatenate([np.linspace(1e-6, 60.0, 600001), near,
                                  np.geomspace(60.0, 1e7, 200001)[1:]]))
    w = np.concatenate([-pos[::-1], [0.0], pos])
    s = eps + 1j * w
    ret = 1 + np.polyval(num, s) / np.polyval(den, s)
    turns = (np.unwrap(np.angle(ret))[-1] - np.angle(ret[0])) / (2 * np.pi)
    clockwise = -turns
    assert numbers_match(clockwise, round(clockwise), rtol=0, atol=1e-3)
    p = int(np.sum(np.roots(den).real > eps))
    assert p == _unstable_open(params)
    z = round(clockwise) + p
    assert z == int(np.sum(np.roots(np.polyadd(den, num)).real > 0))
    return z
