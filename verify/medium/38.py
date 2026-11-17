"""Verify 1.38.medium: G=(as+1)/(s^2+0.5s+1); y'(0+)=a, invariant points t_k=4k*pi/sqrt15, rise/overshoot table."""

import pathlib
import sys

import numpy as np
import sympy as sp
from scipy import signal
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.38.medium")
rng = np.random.default_rng(3838)
SQ15 = np.sqrt(15.0)
WD = SQ15 / 4

# ---------------------------------------------------------------- simulation engine (independent realization)
# x1'' + 0.5 x1' + x1 = u ; y = x1 + a x1'  (realizes (a s + 1)/(s^2+0.5s+1)), u = 1 (unit step)
_sol = solve_ivp(
    lambda t, x: [x[1], 1.0 - x[0] - 0.5 * x[1]],
    (0.0, 40.0),
    [0.0, 0.0],
    method="RK45",
    rtol=1e-10,
    atol=1e-12,
    dense_output=True,
)
TG = np.linspace(0.0, 30.0, 150001)  # dt = 2e-4
_XG = _sol.sol(TG)
_radau = solve_ivp(
    lambda t, x: [x[1], 1.0 - x[0] - 0.5 * x[1]],
    (0.0, 40.0), [0.0, 0.0], method="Radau",
    rtol=1e-10, atol=1e-12, dense_output=True,
)
c.check("RK45 and Radau succeed and agree on the declared simulation grid",
        _sol.success and _radau.success and
        np.max(np.abs(_XG - _radau.sol(TG))) < 1e-8)


def ysim_fun(a):
    return lambda t: float(_sol.sol(t)[0] + a * _sol.sol(t)[1])


def ygrid(a):
    return _XG[0] + a * _XG[1]


def metrics(a):
    y = ygrid(a)
    f = ysim_fun(a)
    i10 = int(np.argmax(y >= 0.1))
    i90 = int(np.argmax(y >= 0.9))
    t10 = brentq(lambda t: f(t) - 0.1, TG[i10 - 1], TG[i10], xtol=1e-12)
    t90 = brentq(lambda t: f(t) - 0.9, TG[i90 - 1], TG[i90], xtol=1e-12)
    ip = int(np.argmax(y))
    r = minimize_scalar(lambda t: -f(t), bounds=(TG[max(ip - 2, 0)], TG[ip + 2]), method="bounded", options={"xatol": 1e-11})
    tp, ymax = r.x, -r.fun
    im = int(np.argmin(y))
    if y[im] < 0:
        r2 = minimize_scalar(f, bounds=(TG[max(im - 2, 0)], TG[im + 2]), method="bounded", options={"xatol": 1e-11})
        tu, ymin = r2.x, r2.fun
    else:
        tu, ymin = None, float(y[im])
    out = np.nonzero(np.abs(y - 1) > 0.02)[0]
    j = int(out[-1])
    ts = brentq(lambda t: abs(f(t) - 1) - 0.02, TG[j], TG[j + 1], xtol=1e-12)
    # first local max of y (sign change + to - of slope)
    dy = np.diff(y)
    first_max_idx = int(np.nonzero((dy[:-1] > 0) & (dy[1:] <= 0))[0][0]) + 1
    return dict(t10=t10, t90=t90, tr=t90 - t10, tp=tp, ymax=ymax, os=ymax - 1, tu=tu, ymin=ymin, ts=ts, tfirstmax=TG[first_max_idx])


# cross-check engine vs scipy.signal.step (different method: tf -> ss, matrix exponential)
dev_eng = 0.0
for a in (-2.0, 0.0, 1.5):
    Tc = np.linspace(0, 30, 3001)
    _, ys = signal.step(signal.TransferFunction([a, 1.0], [1.0, 0.5, 1.0]), T=Tc)
    dev_eng = max(dev_eng, np.max(np.abs(ys - (_sol.sol(Tc)[0] + a * _sol.sol(Tc)[1]))))
c.check("simulation engine (solve_ivp) agrees with scipy.signal.step", dev_eng < 1e-8, f"max dev={dev_eng:.2e}")

# ---------------------------------------------------------------- exact symbolic step response via residues
t, a = sp.symbols("t a", real=True)
s = sp.Symbol("s")  # complex Laplace variable (must NOT be real, else complex poles are dropped)
D = s**2 + sp.Rational(1, 2) * s + 1
Y = (a * s + 1) / (s * D)
poles = sp.solve(sp.Eq(D, 0), s)
y_exact = sp.Integer(1)  # residue at s=0 : G(0)=1
for p in poles:
    y_exact += sp.simplify(((a * s + 1) / (s * sp.diff(D, s))).subs(s, p)) * sp.exp(p * t)
y_exact = sp.simplify(sp.expand_complex(sp.expand(y_exact)))
w = sp.sqrt(15) / 4
y_claim = 1 - sp.exp(-t / 4) * (sp.cos(w * t) + (1 - 4 * a) / sp.sqrt(15) * sp.sin(w * t))
diff_cf = sp.simplify(sp.expand_complex(y_exact - y_claim))
c.check("claimed closed form y_a(t) equals exact residue inverse-Laplace (symbolic)", diff_cf == 0, f"difference simplifies to {diff_cf}")

# numeric spot check of the closed form against simulation for random a
f_claim = sp.lambdify((t, a), y_claim, "numpy")
cf_dev = 0.0
for av in rng.uniform(-4, 4, size=12):
    cf_dev = max(cf_dev, np.max(np.abs(f_claim(TG, av) - ygrid(av))))
c.check("claimed closed form vs simulation, 12 random a in [-4,4]", cf_dev < 1e-9, f"max dev={cf_dev:.2e}")

# ---------------------------------------------------------------- (a) initial slope
slope_exact = sp.limit(s * (s * Y), s, sp.oo)
c.check("initial value theorem: lim s*(s*Y(s)) = a exactly", sp.simplify(slope_exact - a) == 0, f"limit={slope_exact}")
slope_rhs = sp.simplify(sp.diff(y_exact, t).subs(t, 0))
y0_rhs = sp.simplify(y_exact.subs(t, 0))
c.check("exact y(0+)=0 and y'(0+)=a from residue solution", y0_rhs == 0 and sp.simplify(slope_rhs - a) == 0, f"y(0+)={y0_rhs}, y'(0+)={slope_rhs}")
h = 1e-5
sl_err = 0.0
for av in np.concatenate([[-5.0, -1.0, -0.01, 0.0, 0.01, 1.0, 5.0], rng.uniform(-3, 3, size=8)]):
    est = ysim_fun(av)(h) / h  # y(0)=0 ; error ~ h/2 * y''(0)
    sl_err = max(sl_err, abs(est - av))
c.check("simulated initial slope y(h)/h matches a (incl. negative)", sl_err < 1e-4, f"max |slope-a|={sl_err:.2e}")
neg_ok = all(ysim_fun(av)(0.05) < 0 for av in (-0.2, -1.0, -3.0))
c.check("a<0: output initially moves negative (inverse response)", neg_ok, "y(0.05)<0 for a=-0.2,-1,-3")
zeros = [sp.solve(sp.Eq(av * s + 1, 0), s)[0] for av in (-2, -1, sp.Rational(-1, 2))]
c.check("a<0 gives RHP zero s=-1/a>0", all(z > 0 for z in zeros), f"zeros={zeros}")

# ---------------------------------------------------------------- (b) invariant points, exact
dyda = sp.diff(y_exact, a)
inv_ok = True
val_ok = True
tab_t = [0, 3.2446, 6.4892, 9.7339, 12.9785, 16.2231]
tab_y = [0, 1.4443, 0.8026, 1.0877, 0.9610, 1.0173]
tab_ok = True
details = []
for k in range(6):
    tk = 4 * k * sp.pi / sp.sqrt(15)
    dv = sp.simplify(dyda.subs(t, tk))
    yv = sp.simplify(y_exact.subs(t, tk))
    target = 1 - (-1) ** k * sp.exp(-k * sp.pi / sp.sqrt(15))
    if dv != 0:
        inv_ok = False
    if sp.simplify(yv - target) != 0 or yv.has(a):
        val_ok = False
    if abs(float(tk) - tab_t[k]) > 6e-5 or abs(float(yv.subs(a, 0)) - tab_y[k]) > 6e-5:
        tab_ok = False
    details.append(f"k={k}: t={float(tk):.5f}, y={float(yv.subs(a, 0)):.5f}")
c.check("dy/da = 0 exactly at t_k = 4k*pi/sqrt15, k=0..5", inv_ok, "")
c.check("y(t_k) = 1-(-1)^k exp(-k*pi/sqrt15), independent of a (exact)", val_ok, "")
c.check("invariant-point table values (4 dp)", tab_ok, "; ".join(details))

# simulation: curves for many a coincide at t_k
sim_inv = 0.0
for k in range(1, 6):
    tk = 4 * k * np.pi / SQ15
    vals = [ysim_fun(av)(tk) for av in (-3, -2, -1, -0.5, 0, 0.5, 1, 2, 3)]
    sim_inv = max(sim_inv, max(vals) - min(vals), abs(vals[4] - tab_y[k]) - 5e-5)
c.check("simulation: curves for a in [-3,3] coincide at t_k (spread < 1e-9)", sim_inv < 1e-9, f"max spread={sim_inv:.2e}")

# these are the ONLY invariant points: y_2 - y_{-1} changes sign only near t_k on (0, 17)
dd = ygrid(2.0) - ygrid(-1.0)
mask = TG < 17.0
sc = np.nonzero(np.sign(dd[mask][1:]) * np.sign(dd[mask][:-1]) < 0)[0]
tcross = TG[sc]
expected = 4 * np.arange(1, 6) * np.pi / SQ15
only_ok = len(tcross) == 5 and np.max(np.abs(tcross - expected)) < 1e-3
c.check("no other invariant points on (0,17): curves cross only at t_1..t_5", only_ok, f"crossings={np.round(tcross, 4)}")

# pivot pattern: sign(y_a - y_0) = sign(a * y0')
pv_ok = True
y0g = ygrid(0.0)
y0p = _XG[1]
for av in (-1.5, 0.7):
    m = np.abs(y0p) > 1e-6
    pv_ok &= bool(np.all(np.sign(ygrid(av)[m] - y0g[m]) == np.sign(av * y0p[m])))
c.check("pivot pattern: y_a above y_0 where y_0 rising iff a>0", pv_ok, "")

# ---------------------------------------------------------------- (c) table
table = {
    -2.0: (2.149, 2.744, 0.595, 4.186, 1.860, 86.0, -0.936, 0.942, 18.2),
    -1.0: (1.576, 2.447, 0.871, 3.925, 1.593, 59.3, -0.334, 0.681, 17.5),
    -0.5: (1.070, 2.162, 1.092, 3.664, 1.490, 49.0, -0.103, 0.420, 14.6),
    0.0: (0.469, 1.729, 1.260, 3.245, 1.444, 44.4, None, None, 14.1),
    0.5: (0.178, 1.225, 1.047, 2.723, 1.506, 50.6, None, None, 13.7),
    1.0: (0.098, 0.841, 0.743, 2.303, 1.689, 68.9, None, None, 16.1),
    2.0: (0.050, 0.466, 0.416, 1.883, 2.249, 124.9, None, None, 18.5),
}
T3 = 6e-4  # 3-decimal rounding tolerance (+ margin)
T1 = 0.06  # 1-decimal rounding tolerance
M = {}
for av, row in table.items():
    mt = metrics(av)
    M[av] = mt
    t10, t90, tr, tp, ymax, osp, ymin, tu, ts = row
    errs = {
        "t10": abs(mt["t10"] - t10),
        "t90": abs(mt["t90"] - t90),
        "tr": abs(mt["tr"] - tr),
        "tp": abs(mt["tp"] - tp),
        "ymax": abs(mt["ymax"] - ymax),
    }
    ok = all(v < T3 for v in errs.values())
    c.check(
        f"a={av:+.1f}: rise time t10/t90/tr (10-90%) and t_p, y_max",
        ok,
        f"sim t10={mt['t10']:.4f} t90={mt['t90']:.4f} tr={mt['tr']:.4f} tp={mt['tp']:.4f} ymax={mt['ymax']:.4f}",
    )
    c.check(f"a={av:+.1f}: overshoot {osp}%", abs(100 * mt["os"] - osp) < T1, f"sim overshoot={100 * mt['os']:.3f}%")
    if ymin is None:
        c.check(f"a={av:+.1f}: no undershoot (y >= 0)", mt["tu"] is None and mt["ymin"] >= 0, f"min y={mt['ymin']:.3e}")
    else:
        c.check(
            f"a={av:+.1f}: undershoot y_min={ymin} at t_u={tu}",
            mt["tu"] is not None and abs(mt["ymin"] - ymin) < T3 and abs(mt["tu"] - tu) < T3,
            f"sim ymin={mt['ymin']:.4f} at tu={mt['tu']}",
        )
    c.check(f"a={av:+.1f}: 2% settling time {ts}", abs(mt["ts"] - ts) < T1, f"sim ts={mt['ts']:.3f}")
    c.check(f"a={av:+.1f}: first local max is the global max", abs(mt["tfirstmax"] - mt["tp"]) < 1e-3, f"first max at {mt['tfirstmax']:.4f}")

# ---------------------------------------------------------------- closed-form overshoot / peak / undershoot vs simulation (random a)
phi = lambda av: np.arctan2(av, (4 - av) / SQ15)  # noqa: E731
Mp = lambda av: np.sqrt(av**2 - av / 2 + 1) * np.exp(-(np.pi - phi(av)) / SQ15)  # noqa: E731
mp_err = 0.0
tp_err = 0.0
for av in np.concatenate([rng.uniform(-6, 6, size=40), [-10.0, 10.0, 3.99, 4.0, 4.01]]):
    y = ygrid(av)
    mp_err = max(mp_err, abs((y.max() - 1) - Mp(av)))
    tp_err = max(tp_err, abs(TG[np.argmax(y)] - 4 * (np.pi - phi(av)) / SQ15))
c.check("overshoot formula M_p(a) vs simulated max(y)-1, 45 a in [-10,10]", mp_err < 1e-6, f"max err={mp_err:.2e}")
c.check("peak time formula t_p=4(pi-phi)/sqrt15 vs simulation", tp_err < 5e-4, f"max err={tp_err:.2e}")
um_err = 0.0
for av in rng.uniform(-6, -0.05, size=20):
    y = ygrid(av)
    ph = phi(av)
    um_err = max(um_err, abs(y.min() - (1 - np.sqrt(av**2 - av / 2 + 1) * np.exp(ph / SQ15))), abs(TG[np.argmin(y)] + ph / WD) - 2e-4)
c.check("undershoot formula y_min and t_u=-phi/w_d vs simulation, 20 a<0", um_err < 1e-6, f"max err={um_err:.2e}")

# overshoot minimal at a=0 and monotone on each side (simulation sweep)
A_sw = np.linspace(-3, 3, 241)
OS_sw = np.array([ygrid(av).max() - 1 for av in A_sw])
i0 = int(np.argmin(OS_sw))
mono = bool(np.all(np.diff(OS_sw[: i0 + 1]) < 0) and np.all(np.diff(OS_sw[i0:]) > 0))
c.check(
    "overshoot minimal at a=0 (=e^{-pi/sqrt15}=44.43%), decreasing for a<0, increasing for a>0",
    abs(A_sw[i0]) < 1e-12 and mono and abs(OS_sw[i0] - np.exp(-np.pi / SQ15)) < 1e-8,
    f"argmin a={A_sw[i0]:.3f}, OS={100 * OS_sw[i0]:.3f}%",
)
# exact derivative claim d/da ln Mp = a/(a^2-a/2+1)
phis = sp.atan2(a, (4 - a) / sp.sqrt(15))
lnMp = sp.log(sp.sqrt(a**2 - a / 2 + 1)) - (sp.pi - sp.atan(a * sp.sqrt(15) / (4 - a))) / sp.sqrt(15)  # valid for a<4
dln = sp.simplify(sp.diff(lnMp, a) - a / (a**2 - a / 2 + 1))
c.check("exact: d/da ln M_p = a/(a^2-a/2+1) (branch a<4)", dln == 0, f"residual={dln}")

# ---------------------------------------------------------------- trends
avs = sorted(table)
t90s = [M[x]["t90"] for x in avs]
tps = [M[x]["tp"] for x in avs]
c.check("trend: t90 and t_p strictly decrease as a increases (tabulated a)", bool(np.all(np.diff(t90s) < 0) and np.all(np.diff(tps) < 0)), f"t90={np.round(t90s, 3)}")
trs = {x: M[x]["tr"] for x in avs}
c.check("trend: 10-90% rise time largest at a=0 among tabulated", max(trs, key=trs.get) == 0.0, f"tr={ {k: round(v, 3) for k, v in trs.items()} }")
tss = {x: M[x]["ts"] for x in avs}
c.check("trend: 2% settling time smallest at a=0.5 among tabulated", min(tss, key=tss.get) == 0.5, f"ts={ {k: round(v, 2) for k, v in tss.items()} }")
ums = [M[x]["ymin"] for x in (-0.5, -1.0, -2.0)]
c.check("trend: undershoot deepens as a more negative", bool(ums[0] > ums[1] > ums[2]), f"{ums}")

# envelope amplitude 4/sqrt15*sqrt(a^2-a/2+1)
env_err = 0.0
for av in (-2.0, 0.0, 1.0, 3.0):
    m = (TG > 2) & (TG < 2 + 2 * np.pi / WD)
    amp = np.max(np.abs(ygrid(av)[m] - 1) * np.exp(TG[m] / 4))
    env_err = max(env_err, abs(amp - 4 / SQ15 * np.sqrt(av**2 - av / 2 + 1)))
c.check("envelope amplitude 4/sqrt15*sqrt(a^2-a/2+1) e^{-t/4}", env_err < 1e-6, f"max err={env_err:.2e}")

# ---------------------------------------------------------------- limiting / special cases
# small a: y_a(t) ~ y0(t+a), error O(a^2)
e1 = np.max(np.abs(ygrid(0.01)[:100000] - np.interp(TG[:100000] + 0.01, TG, y0g)))
e2 = np.max(np.abs(ygrid(0.02)[:100000] - np.interp(TG[:100000] + 0.02, TG, y0g)))
c.check("limit small a: y_a(t) ~ y0(t+a) with O(a^2) error", e1 < 1e-4 and 3.0 < e2 / e1 < 5.0, f"err(0.01)={e1:.2e}, ratio={e2 / e1:.2f}")
# large |a|: overshoot ~ |a| * const (ratio M_p(2a)/M_p(a) -> 2)
r_big = (ygrid(40.0).max() - 1) / (ygrid(20.0).max() - 1)
c.check("limit large a: overshoot grows ~ proportionally to |a|", abs(r_big - 2) < 0.1, f"Mp(40)/Mp(20)={r_big:.3f}")
# final value 1 for all a; units: omega_d = sqrt(1-zeta^2)*omega_n
fv = max(abs(ysim_fun(av)(38.0) - 1) for av in (-3, 0, 3))
c.check("final value G(0)=1 for all a; omega_d=sqrt(1-0.25^2)=0.968 rad/s", fv < 1e-3 and abs(WD - np.sqrt(1 - 0.25**2)) < 1e-12 and abs(WD - 0.968) < 5e-4, f"|y(38)-1|<= {fv:.1e}, wd={WD:.4f}")

c.finish()
