"""Verify 1.57.medium: PI on b/(s^2+a1 s+a2): char poly s^3+a1 s^2+(a2+b kp)s+b ki; kp=(w0^2+2 z w0 a0-a2)/b, ki=a0 w0^2/b, a0+2 z w0=a1."""

import pathlib
import sys
from itertools import permutations

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.57.medium")
rng = np.random.default_rng(57)

s, b, a1, a2, kp, ki, al, ze, w0 = sp.symbols("s b a1 a2 k_p k_i alpha0 zeta0 omega0")

# ---- 1. exact symbolic closed loop from 1 + C P = 0 (form the loop as a rational function) ----
Pexpr = b / (s**2 + a1 * s + a2)
Cexpr = kp + ki / s
num, den = sp.fraction(sp.together(1 + Cexpr * Pexpr))
char = sp.Poly(sp.expand(num), s)
claimed_char = sp.Poly(s**3 + a1 * s**2 + (a2 + b * kp) * s + b * ki, s)
c.check("sympy: numerator of 1+CP equals claimed char poly", sp.expand(char.as_expr() - claimed_char.as_expr()) == 0,
        str(char.as_expr()))
c.check("s^2 coefficient independent of kp, ki", sp.diff(char.coeff_monomial(s**2), kp) == 0
        and sp.diff(char.coeff_monomial(s**2), ki) == 0, str(char.coeff_monomial(s**2)))

# ---- 2. exact symbolic: substitute claimed gains + constraint -> desired polynomial ----
kp_c = (w0**2 + 2 * ze * w0 * al - a2) / b
ki_c = al * w0**2 / b
target = sp.expand((s + al) * (s**2 + 2 * ze * w0 * s + w0**2))
diff = sp.expand(char.as_expr().subs({kp: kp_c, ki: ki_c, a1: al + 2 * ze * w0}) - target)
c.check("sympy: claimed kp, ki with a1=alpha0+2 zeta0 w0 give exactly the target poly", sp.simplify(diff) == 0, str(diff))
# independent: solve the coefficient equations for (kp, ki) with sympy linsolve
dpoly = sp.Poly(char.as_expr() - target, s)
eqs = [dpoly.coeff_monomial(s**m) for m in (3, 2, 1, 0)]
sol = sp.solve([eqs[2], eqs[3]], [kp, ki], dict=True)
c.check("sympy solve of s^1,s^0 matching agrees with claimed kp, ki",
        len(sol) == 1 and sp.simplify(sol[0][kp] - kp_c) == 0 and sp.simplify(sol[0][ki] - ki_c) == 0, str(sol))
c.check("s^2 equation is exactly the constraint a1 = alpha0 + 2 zeta0 w0",
        sp.simplify(eqs[1] - (a1 - al - 2 * ze * w0)) == 0, str(eqs[1]))

# ---- 3. random numeric instances: place poles, compute closed-loop poles via state space ----
def closed_loop_poles(b_, a1_, a2_, kp_, ki_):
    # State z integrates error: zdot=-y, u=-kp*y+ki*z at r=0.
    A = np.array([[0, 1, 0], [-a2_ - b_ * kp_, -a1_, b_ * ki_], [-1, 0, 0]], dtype=float)
    return np.sort_complex(np.linalg.eigvals(A))

def pole_error(actual, desired):
    # Bijective matching preserves multiplicity (nearest-neighbor matching does not).
    return min(max(abs(actual[i] - order[i]) for i in range(3))
               for order in permutations(desired)) / max(1, max(abs(desired)))

Acl = sp.Matrix([[0, 1, 0], [-a2-b*kp, -a1, b*ki], [-1, 0, 0]])
c.check("physical three-state determinant independently gives characteristic polynomial",
        sp.expand((s*sp.eye(3)-Acl).det()-claimed_char.as_expr()) == 0)
c.check("zero integral gain leaves an internal zero eigenvalue",
        sp.factor((s*sp.eye(3)-Acl.subs(ki, 0)).det()) == s*(a1*s+a2+b*kp+s**2))

max_err = 0.0
for _ in range(400):
    b_ = rng.choice([-1, 1]) * 10 ** rng.uniform(-2, 2)
    a2_ = rng.uniform(-10, 10)
    al_ = rng.uniform(0.01, 10)
    w_ = 10 ** rng.uniform(-1, 1)
    ze_ = rng.choice([rng.uniform(0.05, 1.5), 1.0, 0.0])
    a1_ = al_ + 2 * ze_ * w_
    kp_ = (w_**2 + 2 * ze_ * w_ * al_ - a2_) / b_
    ki_ = al_ * w_**2 / b_
    p = closed_loop_poles(b_, a1_, a2_, kp_, ki_)
    want = np.sort_complex(np.roots(np.polymul([1, al_], [1, 2 * ze_ * w_, w_**2])))
    # match poles irrespective of order
    err = pole_error(p, want)
    max_err = max(max_err, err)
c.check("400 random instances (b sign +-, zeta in {0,1,random}): eig(A_cl) = desired poles", max_err < 1e-5,
        f"max rel err {max_err:.2e}")

# ---- 4. any conj-closed pole set with sum -a1 is reachable; others are not ----
reach_err, unreach_ok = 0.0, True
for _ in range(300):
    b_ = rng.choice([-1, 1]) * 10 ** rng.uniform(-1, 1)
    a2_ = rng.uniform(-5, 5)
    if rng.random() < 0.5:
        pr = rng.uniform(-5, 2, 2)
        poles = np.array([pr[0], pr[1], 0.0])
    else:
        x, y = rng.uniform(-5, 2), rng.uniform(0.1, 4)
        poles = np.array([x + 1j * y, x - 1j * y, 0.0])
    poles[2] = rng.uniform(-5, 2)
    a1_ = -np.sum(poles).real
    co = np.real(np.poly(poles))
    # Coefficients formed directly from the requested poles.
    kp_, ki_ = (co[2] - a2_) / b_, co[3] / b_
    p = closed_loop_poles(b_, a1_, a2_, kp_, ki_)
    reach_err = max(reach_err, pole_error(p, poles))
    # perturb sum: whatever kp, ki, the eigenvalue sum is -a1 (trace), so shifted target unreachable
    for _t in range(5):
        kpr, kir = rng.normal(0, 10, 2)
        tr = np.sum(closed_loop_poles(b_, a1_, a2_, kpr, kir)).real
        if abs(tr + a1_) > 1e-8 * max(1, abs(a1_)) * 1e3:
            unreach_ok = False
c.check("300 random conj-closed pole sets with sum -a1 are placed exactly", reach_err < 1e-5, f"max rel err {reach_err:.2e}")
c.check("random kp, ki: pole sum always -a1 (so sum != -a1 is unreachable)", unreach_ok, "")

# counterexample check: claim must fail if constraint dropped
b_, a1_, a2_ = 2.0, 3.0, 1.0
al_, ze_, w_ = 2.0, 0.7, 2.0  # alpha+2 zeta w = 4.8 != 3
kp_ = (w_**2 + 2 * ze_ * w_ * al_ - a2_) / b_
ki_ = al_ * w_**2 / b_
p = closed_loop_poles(b_, a1_, a2_, kp_, ki_)
want = np.roots(np.polymul([1, al_], [1, 2 * ze_ * w_, w_**2]))
c.check("without the constraint the formulas do NOT give the target (constraint is needed)",
        max(min(abs(p - q)) for q in want) > 0.1, f"got {np.round(p,3)} want {np.round(want,3)}")

# ---- 5. time simulation: step reference, integral action -> zero error; matches pole decay ----
b_, a2_, al_, ze_, w_ = 1.5, 2.0, 1.0, 0.6, 2.0
a1_ = al_ + 2 * ze_ * w_
kp_ = (w_**2 + 2 * ze_ * w_ * al_ - a2_) / b_
ki_ = al_ * w_**2 / b_

def rhs(t, x):
    y, yd, z = x
    e = 1.0 - y
    u = kp_ * e + ki_ * z
    return [yd, -a1_ * yd - a2_ * y + b_ * u, e]

sol = solve_ivp(rhs, [0, 30], [0, 0, 0], rtol=1e-10, atol=1e-12, dense_output=True)
sol_radau = solve_ivp(rhs, [0, 30], [0, 0, 0], method="Radau",
                      rtol=1e-10, atol=1e-12, dense_output=True)
grid = np.linspace(0, 30, 601)
c.check("RK45 and Radau succeed and agree on all three states",
        sol.success and sol_radau.success
        and np.max(np.abs(sol.sol(grid)-sol_radau.sol(grid))) < 1e-8)
c.check("simulation: step tracking error -> 0 (integral action, stable placement)", abs(1 - sol.y[0, -1]) < 1e-6,
        f"y(30)={sol.y[0,-1]:.9f}")
# decay rate: error envelope ~ e^{-min(alpha0, zeta w0) t}
slow = min(al_, ze_ * w_)
e20, e25 = abs(1 - sol.sol(20)[0]), abs(1 - sol.sol(25)[0])
c.check("simulation decay rate consistent with slowest placed pole", e25 < e20 * np.exp(-slow * 5) * 50 and e25 > 0,
        f"e(20)={e20:.2e}, e(25)={e25:.2e}, slowest rate {slow}")

# ---- 6. limiting/special cases and units ----
c.check("special case alpha0=0 -> ki=0 (pole at origin, P controller)", sp.simplify(ki_c.subs(al, 0)) == 0, "")
c.check("special case kp=0 required iff w0^2+2 zeta w0 alpha0 = a2", sp.simplify(kp_c.subs(a2, w0**2 + 2 * ze * w0 * al)) == 0, "")
c.check("repeated triple pole is exact symbolically",
        sp.expand(target.subs({al: 2, ze: 1, w0: 2})-(s+2)**3) == 0)
c.check("undamped pair endpoint factors exactly (not asymptotically stable)",
        sp.expand(target.subs({al: 1, ze: 0, w0: 2})-(s+1)*(s**2+4)) == 0)
for label, altered in (("kp", kp_c+sp.Rational(1, 10)), ("ki", ki_c+sp.Rational(1, 10))):
    gains = {kp: altered if label == "kp" else kp_c,
             ki: altered if label == "ki" else ki_c, a1: al+2*ze*w0}
    c.check(f"negative control: perturbing {label} breaks coefficient matching",
            sp.expand(char.as_expr().subs(gains)-target) != 0)
# units: with time in s, a1 [1/s], a2 [1/s^2], b [units_y/(units_u s^2)] -> kp [u/y], ki [u/(y s)].
# scaling time by T: s->s/T multiplies a1 by 1/T, a2,b by 1/T^2, w0,alpha0 by 1/T => kp invariant, ki scales 1/T
T = 3.0
f_kp = sp.lambdify((b, a2, al, ze, w0), kp_c)
f_ki = sp.lambdify((b, a2, al, ze, w0), ki_c)
args = (1.3, 0.7, 1.1, 0.5, 2.2)
args_T = (1.3 / T**2, 0.7 / T**2, 1.1 / T, 0.5, 2.2 / T)
c.check("dimension check under time scaling: kp invariant, ki scales by 1/T",
        abs(f_kp(*args_T) - f_kp(*args)) < 1e-12 and abs(f_ki(*args_T) - f_ki(*args) / T) < 1e-12,
        f"kp {f_kp(*args):.6f}/{f_kp(*args_T):.6f}, ki {f_ki(*args):.6f}/{f_ki(*args_T)*T:.6f}")

c.finish()
