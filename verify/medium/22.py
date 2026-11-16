"""Verify 1.22.medium: tau = sqrt(EV/(JX)) t, mu = P_m X/(EV) turn J phi'' = P_m - (EV/X) sin phi into phi'' = mu - sin phi."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from sympy.physics.units import ohm, second, volt
from sympy.physics.units.systems.si import dimsys_SI

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.22.medium")


# ---------------------------------------------------------------------------
# Proposed scaling
# ---------------------------------------------------------------------------
def omega_claim(J, E, V, X):
    return np.sqrt(E * V / (J * X))


def mu_claim(Pm, E, V, X):
    return Pm * X / (E * V)


# ---------------------------------------------------------------------------
# 1. Symbolic: substitute t = tau/omega into the original ODE
# ---------------------------------------------------------------------------
J, E, V, X, Pm, t, tau = sp.symbols("J E V X P_m t tau", positive=True)
psi = sp.Function("psi")
om = sp.sqrt(E * V / (J * X))
mu_s = Pm * X / (E * V)
phi_t = psi(om * t)  # phi(t) = psi(tau), tau = om t
resid_orig = J * sp.diff(phi_t, t, 2) - (Pm - E * V / X * sp.sin(phi_t))
# Replace psi''(om t) by the normalized RHS mu - sin(psi): residual must vanish identically
d2 = sp.diff(phi_t, t, 2)  # = om^2 * Subs(psi''(.))
tau_sym = sp.Symbol("s")
psi2 = sp.Derivative(psi(tau_sym), (tau_sym, 2))
d2_expr = d2.doit()
# collect the psi'' factor
pp = sp.Wild("pp")
subs_map = {a: (mu_s - sp.sin(phi_t)) for a in d2_expr.atoms(sp.Subs)}
resid = sp.simplify(resid_orig.doit().xreplace(subs_map))
c.check("symbolic: claimed (tau, mu) maps original ODE onto psi''=mu-sin psi exactly",
        resid == 0, f"residual = {resid}")

# Solve for the unique positive time scale: require J om^2 psi'' = Pm - (EV/X) sin psi
# to read psi'' = a - b sin psi with b = 1; then a is mu.
w = sp.symbols("w", positive=True)
b_coeff = (E * V / X) / (J * w**2)
w_sol = sp.solve(sp.Eq(b_coeff, 1), w)
a_coeff = sp.simplify((Pm / (J * w**2)).subs(w, w_sol[0])) if w_sol else None
c.check("symbolic: unit sin-coefficient forces omega^2 = EV/(JX)",
        len(w_sol) == 1 and sp.simplify(w_sol[0] ** 2 - E * V / (J * X)) == 0, f"w = {w_sol}")
c.check("symbolic: resulting constant term equals mu = P_m X/(EV) = P_m/P_max",
        a_coeff is not None and sp.simplify(a_coeff - mu_s) == 0
        and sp.simplify(a_coeff - Pm / (E * V / X)) == 0, f"a = {a_coeff}")

# ---------------------------------------------------------------------------
# 2. Dimensional analysis (units derived from equation consistency)
# ---------------------------------------------------------------------------
uE, uV, uX = volt, volt, ohm
uPm = uE * uV / uX               # P_m must match (EV/X) sin phi  (phi in rad, dimensionless)
uJ = uPm * second**2              # J * phi'' (rad/s^2) must match P_m
ut = second


def dims(expr):
    q = sp.physics.units.Quantity  # noqa: F841
    from sympy.physics.units.util import convert_to  # local import
    from sympy.physics.units import kilogram, meter, ampere
    conv = convert_to(expr, [kilogram, meter, second, ampere])
    return conv


def is_dimensionless(expr):
    conv = dims(expr)
    return conv.free_symbols == set() and not any(
        isinstance(a, sp.physics.units.Quantity) for a in conv.atoms(sp.physics.units.Quantity)), conv


ok_tau, conv_tau = is_dimensionless(sp.sqrt(uE * uV / (uJ * uX)) * ut)
ok_mu, conv_mu = is_dimensionless(uPm * uX / (uE * uV))
c.check("dimensions: tau = sqrt(EV/(JX)) t is dimensionless", ok_tau, f"[tau] -> {conv_tau}")
c.check("dimensions: mu = P_m X/(EV) is dimensionless", ok_mu, f"[mu] -> {conv_mu}")
# P_m is a power (W): V*V/ohm
ok_pw, conv_pw = is_dimensionless(uPm / sp.physics.units.watt)
c.check("dimensions: P_m and EV/X are powers (watts)", ok_pw, f"[P_m/W] -> {conv_pw}")
# Negative controls: plausible wrong forms must NOT be dimensionless
bad_tau, conv_bt = is_dimensionless(sp.sqrt(uJ * uX / (uE * uV)) * ut)
bad_mu, conv_bm = is_dimensionless(uPm * uE * uV / uX)
c.check("dimensions (neg control): inverted tau sqrt(JX/(EV)) t is NOT dimensionless",
        not bad_tau, f"-> {conv_bt}")
c.check("dimensions (neg control): mu' = P_m EV/X is NOT dimensionless",
        not bad_mu, f"-> {conv_bm}")
_ = dimsys_SI  # keep import explicit (SI system in use)

# ---------------------------------------------------------------------------
# 3. Simulation: original vs normalized, random parameters
# ---------------------------------------------------------------------------
rng = np.random.default_rng(22)
RT = dict(rtol=1e-11, atol=1e-12, method="DOP853")


def sim_orig(Jv, Ev, Vv, Xv, Pmv, x0, t_eval):
    f = lambda tt, y: [y[1], (Pmv - Ev * Vv / Xv * np.sin(y[0])) / Jv]  # noqa: E731
    return solve_ivp(f, (0, t_eval[-1]), x0, t_eval=t_eval, **RT).y


def sim_norm(muv, z0, tau_eval):
    f = lambda tt, y: [y[1], muv - np.sin(y[0])]  # noqa: E731
    return solve_ivp(f, (0, tau_eval[-1]), z0, t_eval=tau_eval, **RT).y


max_err = 0.0
neg_errs_w, neg_errs_mu, neg_errs_inv = [], [], []
for k in range(8):
    Jv = 10 ** rng.uniform(-2, 2)
    Ev = rng.uniform(0.5, 2.0) * 10 ** rng.uniform(0, 3)
    Vv = rng.uniform(0.5, 2.0) * 10 ** rng.uniform(0, 3)
    Xv = 10 ** rng.uniform(-1, 1)
    Pmax = Ev * Vv / Xv
    Pmv = rng.uniform(-1.6, 1.6) * Pmax  # covers |mu|<1 and |mu|>1
    phi0 = rng.uniform(-np.pi, np.pi)
    w = omega_claim(Jv, Ev, Vv, Xv)
    muv = mu_claim(Pmv, Ev, Vv, Xv)
    dphi0 = rng.uniform(-1, 1) * w  # physical rate
    T_tau = 15.0
    tau_e = np.linspace(0, T_tau, 400)
    t_e = tau_e / w
    yo = sim_orig(Jv, Ev, Vv, Xv, Pmv, [phi0, dphi0], t_e)
    yn = sim_norm(muv, [phi0, dphi0 / w], tau_e)
    scale = 1 + np.max(np.abs(yn[0]))
    err = np.max(np.abs(yo[0] - yn[0])) / scale
    err_d = np.max(np.abs(yo[1] / w - yn[1])) / (1 + np.max(np.abs(yn[1])))
    max_err = max(max_err, err, err_d)
    # negative controls
    w_bad = 1.05 * w
    yb = sim_norm(muv, [phi0, dphi0 / w_bad], tau_e)
    yo_b = sim_orig(Jv, Ev, Vv, Xv, Pmv, [phi0, dphi0], tau_e / w_bad)
    neg_errs_w.append(np.max(np.abs(yo_b[0] - yb[0])) / (1 + np.max(np.abs(yb[0]))))
    yb2 = sim_norm(muv * 1.1 + 0.05, [phi0, dphi0 / w], tau_e)
    neg_errs_mu.append(np.max(np.abs(yo[0] - yb2[0])) / (1 + np.max(np.abs(yb2[0]))))

# Inverted time scale sqrt(JX/(EV)) as a negative control, on fixed moderate parameters
# (with random parameters the physical horizon tau/w_inv = tau*w spans ~w^2 oscillation
# periods and the integration takes unbounded time).
for Jv, Ev, Vv, Xv, Pmv in [(1.0, 2.0, 2.0, 1.0, 1.5), (0.5, 3.0, 1.0, 2.0, -0.8)]:
    w = omega_claim(Jv, Ev, Vv, Xv)
    muv = mu_claim(Pmv, Ev, Vv, Xv)
    w_inv = 1.0 / w
    tau_e = np.linspace(0, 15.0, 400)
    yo_i = sim_orig(Jv, Ev, Vv, Xv, Pmv, [0.3, 0.2], tau_e / w_inv)
    yb3 = sim_norm(muv, [0.3, 0.2 / w_inv], tau_e)
    neg_errs_inv.append(np.max(np.abs(yo_i[0] - yb3[0])) / (1 + np.max(np.abs(yb3[0]))))

c.check("simulation: original trajectory equals normalized one under t = tau/omega (8 random sets)",
        max_err < 1e-6, f"max rel err = {max_err:.2e}")
c.check("simulation (neg control): 5% perturbed omega mismatches",
        min(neg_errs_w) > 1e-3, f"min rel err = {min(neg_errs_w):.2e}")
c.check("simulation (neg control): perturbed mu mismatches",
        min(neg_errs_mu) > 1e-3, f"min rel err = {min(neg_errs_mu):.2e}")
c.check("simulation (neg control): inverted omega = sqrt(JX/(EV)) mismatches",
        min(neg_errs_inv) > 1e-3, f"min rel err = {min(neg_errs_inv):.2e}")

# ---------------------------------------------------------------------------
# 4. Pendulum analogy: m l^2 th'' = T - m g l sin th with J<->m l^2, EV/X<->m g l, P_m<->T
# ---------------------------------------------------------------------------
m_, l_, g_ = 0.7, 1.3, 9.81
Tq = 0.6 * m_ * g_ * l_
Jp, Pmax_p = m_ * l_**2, m_ * g_ * l_
Ep, Vp = 1.0, Pmax_p  # pick E V / X = m g l with X = 1
wp = omega_claim(Jp, Ep, Vp, 1.0)
c.check("pendulum: omega reduces to sqrt(g/l), mu to T/(m g l)",
        abs(wp - np.sqrt(g_ / l_)) < 1e-12 and abs(mu_claim(Tq, Ep, Vp, 1.0) - 0.6) < 1e-12,
        f"omega={wp:.6f} vs {np.sqrt(g_/l_):.6f}")

# Energy (tilted washboard) H = 0.5 psi'^2 - mu psi - cos psi conserved along normalized flow
yH = sim_norm(0.4, [0.3, 1.2], np.linspace(0, 40, 2000))
H = 0.5 * yH[1] ** 2 - 0.4 * yH[0] - np.cos(yH[0])
c.check("normalized flow conserves H = psi'^2/2 - mu psi - cos psi (pendulum + constant torque)",
        np.ptp(H) < 1e-7, f"ptp H = {np.ptp(H):.2e}")

# ---------------------------------------------------------------------------
# 5. Equilibria
# ---------------------------------------------------------------------------
# One full period chosen so that neither arcsin(mu) in (-pi/2, pi/2) nor pi - arcsin(mu) in
# (pi/2, 3pi/2) can sit on the grid boundary (on [-pi, pi], mu = 0 put the root pi exactly at
# the endpoint, where the sign-change test cannot see it).
grid = np.linspace(-np.pi / 2, 3 * np.pi / 2, 200001)
eq_ok, stab_ok, stay_ok, sad_ok = True, True, True, True
det = []
for muv in [-0.95, -0.5, -0.1, 0.0, 0.3, 0.7, 0.99]:
    f = muv - np.sin(grid)
    roots = grid[:-1][np.sign(f[:-1]) != np.sign(f[1:])]
    ps = np.arcsin(muv)
    # arcsin(mu) must be one of the roots, the other is pi - arcsin(mu) (mod 2pi)
    other = np.pi - ps
    found = [np.min(np.abs(roots - x)) < 1e-4 for x in (ps, other)]
    if not all(found) or len(roots) > 3:
        eq_ok = False
        det.append(f"mu={muv}: roots={roots}")
    # stability: linearization psi'' = -cos(ps) dpsi -> centre (stable for pendulum) iff cos>0
    if not (np.cos(ps) > 0 and np.cos(other) < 0):
        stab_ok = False
    # resting at arcsin(mu) stays there
    y = sim_norm(muv, [ps, 0.0], np.linspace(0, 50, 200))
    if np.max(np.abs(y[0] - ps)) > 1e-6:
        stay_ok = False
    # small kick: bounded oscillation near ps
    y = sim_norm(muv, [ps + 0.02, 0.0], np.linspace(0, 100, 2000))
    if np.max(np.abs(y[0] - ps)) > 0.05:
        stay_ok = False
    # the other equilibrium is a saddle: tiny kick departs
    y = sim_norm(muv, [other + 1e-4, 0.0], np.linspace(0, 40, 400))
    if np.max(np.abs(y[0] - other)) < 0.1:
        sad_ok = False
c.check("|mu|<1: equilibria exist at arcsin(mu) and pi-arcsin(mu)", eq_ok, "; ".join(det))
c.check("|mu|<1: arcsin(mu) linearly stable (held angle), pi-arcsin(mu) unstable", stab_ok)
c.check("|mu|<1: rest at arcsin(mu) persists, small kick stays bounded", stay_ok)
c.check("|mu|<1: pi-arcsin(mu) departs under tiny kick (saddle)", sad_ok)

# Physical units: P_m < EV/X gives equilibrium at arcsin(P_m X/(EV)) in the ORIGINAL equation
Jv, Ev, Vv, Xv = 2.5, 110.0, 230.0, 3.0
Pmv = 0.55 * Ev * Vv / Xv
phs = np.arcsin(mu_claim(Pmv, Ev, Vv, Xv))
rhs = (Pmv - Ev * Vv / Xv * np.sin(phs)) / Jv
c.check("original ODE: phi* = arcsin(P_m X/(EV)) is an equilibrium", abs(rhs) < 1e-9 * Ev * Vv / Xv,
        f"phi''(phi*) = {rhs:.2e}")

# |mu| > 1: no equilibrium, monotone whirling (loss of synchronism)
no_eq, whirl = True, True
wdet = []
for muv in [-2.0, -1.2, 1.05, 1.3, 3.0]:
    f = muv - np.sin(grid)
    if np.any(np.sign(f) != np.sign(muv)):
        no_eq = False
    for z0 in rng.uniform(-3, 3, size=(3, 2)):
        y = sim_norm(muv, list(z0), np.linspace(0, 200, 4000))
        drift = (y[0, -1] - y[0, 0]) * np.sign(muv)
        # after transient velocity has sign of mu forever
        late = y[1, 2000:] * np.sign(muv)
        if drift < 20 or np.min(late) <= 0:
            whirl = False
            wdet.append(f"mu={muv}, z0={z0}, drift={drift:.2f}")
c.check("|mu|>1: mu - sin phi has no zero", no_eq)
c.check("|mu|>1: phi runs away monotonically (pendulum whirls over the top)", whirl, "; ".join(wdet))
# negative control for the whirling test: |mu|<1 from rest at equilibrium shows no drift
y = sim_norm(0.8, [np.arcsin(0.8) + 0.1, 0.0], np.linspace(0, 200, 4000))
c.check("whirl test (neg control): |mu|<1 near equilibrium does not drift",
        abs(y[0, -1] - y[0, 0]) < 1.0, f"drift={y[0,-1]-y[0,0]:.3f}")

c.finish()
