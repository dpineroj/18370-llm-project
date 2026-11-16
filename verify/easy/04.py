"""Verify 1.4.easy: xdot=ax+u, y=x: exp response, G(s)=1/(s-a), and s=a response e^{at}x0 + t e^{at}."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.4.easy")

t, tau = sp.symbols("t tau", real=True)
a, s, x0 = sp.symbols("a s x0")

# ---- Proposed claims ----
x_claim = (x0 - 1 / (s - a)) * sp.exp(a * t) + sp.exp(s * t) / (s - a)   # (1)
G_claim = 1 / (s - a)                                                      # (2)
x_res_claim = sp.exp(a * t) * x0 + t * sp.exp(a * t)                       # (3)

# ---- (1) ODE residual and initial condition, exact ----
res1 = sp.simplify(sp.diff(x_claim, t) - a * x_claim - sp.exp(s * t))
c.check("(1) satisfies xdot = a x + e^{st} exactly (s != a)", res1 == 0, f"residual={res1}")
ic1 = sp.simplify(x_claim.subs(t, 0) - x0)
c.check("(1) satisfies x(0)=x0", ic1 == 0, f"x(0)-x0={ic1}")

# ---- (1) independent: sympy dsolve ----
xf = sp.Function("x")
sol = sp.dsolve(sp.Eq(xf(t).diff(t), a * xf(t) + sp.exp(s * t)), xf(t), ics={xf(0): x0})
diff1 = sp.simplify(sp.expand(sol.rhs - x_claim))
c.check("(1) matches sympy dsolve (generic s)", diff1 == 0, f"dsolve diff={diff1}")

# ---- (1) independent: variation-of-constants convolution integral ----
conv = sp.piecewise_fold(
    sp.exp(a * t) * x0 + sp.integrate(sp.exp(a * (t - tau)) * sp.exp(s * tau), (tau, 0, t))
)
if isinstance(conv, sp.Piecewise):  # pick the generic branch (s != a), not the Eq(s, a) branch
    conv = [e for e, cnd in conv.args if not isinstance(cnd, sp.Eq)][0]
diffc = sp.simplify(conv - x_claim)
c.check("(1) matches convolution integral e^{at}x0 + int e^{a(t-tau)}e^{s tau}", diffc == 0, f"diff={diffc}")

# ---- (2) Transfer function: steady exponential ansatz x = G e^{st} ----
Gsym = sp.symbols("G")
Gsol = sp.solve(sp.Eq(sp.diff(Gsym * sp.exp(s * t), t), a * Gsym * sp.exp(s * t) + sp.exp(s * t)), Gsym)
c.check("(2) exponential ansatz gives G = 1/(s-a)", len(Gsol) == 1 and sp.simplify(Gsol[0] - G_claim) == 0, f"G={Gsol}")

# (2) via Laplace transform with zero IC
X = sp.symbols("X")
Ssym = sp.symbols("S")
Xsol = sp.solve(sp.Eq(Ssym * X, a * X + 1), X)[0]  # U=1, sX - 0 = aX + U
c.check("(2) Laplace (zero IC) Y/U = 1/(s-a)", sp.simplify(Xsol.subs(Ssym, s) - G_claim) == 0, f"Y/U={Xsol}")

# (2) via state-space formula C (sI-A)^{-1} B + D
Gss = (sp.Matrix([[1]]) * (s * sp.eye(1) - sp.Matrix([[a]])).inv() * sp.Matrix([[1]]))[0, 0]
c.check("(2) C(sI-A)^{-1}B+D = 1/(s-a)", sp.simplify(Gss - G_claim) == 0, f"Gss={Gss}")

# (2) the coefficient of e^{st} in claimed response (1) equals G(s)
coef = sp.simplify(sp.expand(x_claim).coeff(sp.exp(s * t)))
c.check("(2) e^{st} coefficient in (1) equals G(s)", sp.simplify(coef - G_claim) == 0, f"coef={coef}")

# (2) pole location exactly
poles = sp.solve(sp.denom(sp.together(G_claim)), s)
c.check("(2) sole pole of G is s=a (exact)", poles == [a], f"poles={poles}")

# (2) numerical: python-control / scipy ss2tf on random a
try:
    import control as ct
    rng = np.random.default_rng(0)
    ok = True
    det = []
    for av in rng.uniform(-3, 3, 5):
        sys_ = ct.ss([[av]], [[1.0]], [[1.0]], [[0.0]])
        tf_ = ct.ss2tf(sys_)
        num = np.atleast_1d(np.squeeze(tf_.num[0][0]))
        den = np.atleast_1d(np.squeeze(tf_.den[0][0]))
        num = np.trim_zeros(num, "f"); den = np.trim_zeros(den, "f")
        good = np.allclose(num / den[0], [1.0]) and np.allclose(den / den[0], [1.0, -av])
        ok &= good
        det.append((round(av, 3), num.tolist(), den.tolist()))
    c.check("(2) python-control ss2tf gives 1/(s-a) for random a", ok, f"{det[:2]}")
except ImportError:
    from scipy.signal import ss2tf
    rng = np.random.default_rng(0)
    ok = True
    for av in rng.uniform(-3, 3, 5):
        num, den = ss2tf([[av]], [[1.0]], [[1.0]], [[0.0]])
        num = np.trim_zeros(num[0], "f")
        ok &= np.allclose(num / den[0], [1.0]) and np.allclose(den / den[0], [1.0, -av])
    c.check("(2) scipy ss2tf gives 1/(s-a) for random a", ok, "")

# ---- (3) s = a resonant case ----
res3 = sp.simplify(sp.diff(x_res_claim, t) - a * x_res_claim - sp.exp(a * t))
c.check("(3) e^{at}x0 + t e^{at} satisfies xdot = a x + e^{at}", res3 == 0, f"residual={res3}")
c.check("(3) satisfies x(0)=x0", sp.simplify(x_res_claim.subs(t, 0) - x0) == 0, "")

sol3 = sp.dsolve(sp.Eq(xf(t).diff(t), a * xf(t) + sp.exp(a * t)), xf(t), ics={xf(0): x0})
c.check("(3) matches sympy dsolve with s=a", sp.simplify(sol3.rhs - x_res_claim) == 0, f"dsolve={sol3.rhs}")

conv3 = sp.exp(a * t) * x0 + sp.integrate(sp.exp(a * (t - tau)) * sp.exp(a * tau), (tau, 0, t))
c.check("(3) convolution integral with s=a equals claim", sp.simplify(conv3 - x_res_claim) == 0, f"conv={conv3}")

lim = sp.limit(x_claim, s, a)
c.check("(3) limit s->a of (1) equals (3)", sp.simplify(lim - x_res_claim) == 0, f"limit={lim}")

# negative control: a wrong candidate must fail the residual test (shows the test discriminates)
wrong = sp.exp(a * t) * x0 + sp.exp(a * t) / 2
c.check("negative control: e^{at}x0 + e^{at}/2 does NOT satisfy s=a ODE",
        sp.simplify(sp.diff(wrong, t) - a * wrong - sp.exp(a * t)) != 0, "")

# ---- Numerical simulation (random real and complex s) ----
rng = np.random.default_rng(1234)
maxerr = 0.0
cases = []
for k in range(12):
    av = rng.uniform(-2, 1)
    if k % 3 == 0:
        sv = av  # resonant
    elif k % 3 == 1:
        sv = complex(rng.uniform(-2, 1), rng.uniform(-3, 3))
    else:
        sv = rng.uniform(-2, 1)
    xv = rng.uniform(-2, 2)

    def f(tt, z, av=av, sv=sv):
        x = z[0] + 1j * z[1]
        dx = av * x + np.exp(sv * tt)
        return [dx.real, dx.imag]

    T = np.linspace(0, 3, 31)
    sim = solve_ivp(f, (0, 3), [xv, 0.0], t_eval=T, rtol=1e-11, atol=1e-12)
    xs = sim.y[0] + 1j * sim.y[1]
    if sv == av:
        xa = np.exp(av * T) * xv + T * np.exp(av * T)
    else:
        xa = (xv - 1 / (sv - av)) * np.exp(av * T) + np.exp(sv * T) / (sv - av)
    err = np.max(np.abs(xs - xa)) / (1 + np.max(np.abs(xa)))
    maxerr = max(maxerr, err)
    cases.append(err)
c.check("simulation (solve_ivp) matches (1)/(3) for 12 random cases incl. complex s and s=a",
        maxerr < 1e-7, f"max rel err={maxerr:.2e}")

# near-resonant numeric continuity: (1) at s=a+eps close to (3)
av, xv, tv = 0.3, 0.7, 2.0
f1 = sp.lambdify((a, s, x0, t), x_claim, "mpmath")
import mpmath as mp  # noqa: E402
mp.mp.dps = 40
eps = mp.mpf("1e-15")
v1 = f1(mp.mpf(av), mp.mpf(av) + eps, mp.mpf(xv), mp.mpf(tv))
v3 = mp.e ** (av * tv) * xv + tv * mp.e ** (av * tv)
c.check("near-resonance: (1) at s=a+1e-15 approx (3) (high precision)", abs(v1 - v3) < 1e-12, f"|diff|={float(abs(v1 - v3)):.2e}")

# ---- Special / limiting cases ----
# a = 0 : pure integrator, G=1/s; resonant s=0 -> x0 + t (ramp)
x_a0 = sp.simplify(x_claim.subs(a, 0))
c.check("special a=0: (1) gives x0 + (e^{st}-1)/s", sp.simplify(x_a0 - (x0 + (sp.exp(s * t) - 1) / s)) == 0, f"{x_a0}")
c.check("special a=0,s=0: (3) gives ramp x0 + t", sp.simplify(x_res_claim.subs(a, 0) - (x0 + t)) == 0, "")
# s = 0 : step input, steady-state gain G(0) = -1/a; for a<0 x(inf) = -1/a
x_step = x_claim.subs(s, 0)
an = sp.symbols("an", negative=True)
xinf = sp.limit(x_step.subs(a, an), t, sp.oo)
c.check("special s=0, a<0: step response -> G(0) = -1/a", sp.simplify(xinf + 1 / an) == 0, f"x(inf)={xinf}")
# x0 = 1/(s-a): no transient, pure exponential G(s) e^{st}
c.check("special x0=G(s): response is pure G(s)e^{st}",
        sp.simplify(x_claim.subs(x0, 1 / (s - a)) - sp.exp(s * t) / (s - a)) == 0, "")
# y = x : output equals state, so G from u to y has C=1, D=0 -> no direct term; G(inf)=0
c.check("G(s) strictly proper: lim_{s->oo} G = 0", sp.limit(G_claim, s, sp.oo) == 0, "")

c.finish()
