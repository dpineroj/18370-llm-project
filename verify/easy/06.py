"""Verify 1.6.easy: ZN step/frequency tuning of P(s)=e^{-s}/s gives a=1, tau=1, kc=pi/2, Tc=4 and the stated P/PI/PID params, margins, stability."""

import pathlib
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.6.easy")

DT = 1e-3
NDEL = int(round(1.0 / DT))  # delay of 1 s in samples (exact on the grid)

# ---------------------------------------------------------------------------
# 1. Step response of e^{-s}/s by time simulation (delay buffer + trapezoid)
# ---------------------------------------------------------------------------
T_end = 6.0
n = int(round(T_end / DT))
t = np.arange(n + 1) * DT
u = np.ones(n + 1)  # unit step input
y = np.zeros(n + 1)
for k in range(n):
    ud0 = u[k - NDEL] if k - NDEL >= 0 else 0.0
    ud1 = u[k + 1 - NDEL] if k + 1 - NDEL >= 0 else 0.0
    y[k + 1] = y[k] + 0.5 * DT * (ud0 + ud1)

slope = np.gradient(y, DT)
kmax = int(np.argmax(slope[: int(4.0 / DT)]))
# Steepest-tangent: slope is max on a plateau; fit a line on the region where slope ~ max
mask = slope > 0.999 * slope.max()
mask[: NDEL + 5] = False  # skip the kink sample at t=1
p = np.polyfit(t[mask], y[mask], 1)
s_max, icpt = p[0], p[1]
a_meas = -icpt  # tangent intersects y-axis at -a
tau_meas = -icpt / s_max  # tangent intersects time axis at t = tau
c.check("step response: max slope = 1 (integrator gain)", abs(s_max - 1) < 1e-3, f"slope={s_max:.6f}")
c.check("step method: measured a matches claimed a=1", abs(a_meas - 1.0) < 2e-3, f"a_meas={a_meas:.5f}")
c.check("step method: measured tau matches claimed tau=1", abs(tau_meas - 1.0) < 2e-3, f"tau_meas={tau_meas:.5f}")
c.check("step response: y=0 before t=1 (pure delay of 1)",
        np.max(np.abs(y[t < 0.999])) < 1e-12, f"max|y|(t<1)={np.max(np.abs(y[t < 0.999])):.2e}")

# ---------------------------------------------------------------------------
# 2. Ultimate point by frequency response
# ---------------------------------------------------------------------------
def P(w):
    return np.exp(-1j * w) / (1j * w)


wg = np.linspace(0.01, 10, 20001)
imP = np.imag(P(wg))
reP = np.real(P(wg))
idx = np.where((np.sign(imP[:-1]) != np.sign(imP[1:])) & (reP[:-1] < 0))[0]
w180 = brentq(lambda w: np.imag(P(w)), wg[idx[0]], wg[idx[0] + 1], xtol=1e-14)
kc_freq = 1.0 / abs(P(w180))
Tc_freq = 2 * np.pi / w180
c.check("freq: phase crossover w_c = pi/2", abs(w180 - np.pi / 2) < 1e-8, f"w180={w180:.10f}")
c.check("freq: kc = pi/2", abs(kc_freq - np.pi / 2) < 1e-8, f"kc={kc_freq:.10f}")
c.check("freq: Tc = 4", abs(Tc_freq - 4.0) < 1e-8, f"Tc={Tc_freq:.10f}")

# ---------------------------------------------------------------------------
# 3. Ultimate point by closed-loop simulation with P control and exact delay
#    y' = k (0 - y(t-1)), history y = 1 for t <= 0
# ---------------------------------------------------------------------------
def sim_p_loop(kgain, T=150.0, dt=2e-3):
    nd = int(round(1.0 / dt))
    N = int(round(T / dt))
    yy = np.empty(N + nd + 1)
    yy[: nd + 1] = 1.0  # history on [-1, 0]
    for k in range(nd, N + nd):
        yy[k + 1] = yy[k] - kgain * 0.5 * dt * (yy[k - nd] + yy[k + 1 - nd])
    return np.arange(N + 1) * dt, yy[nd:]


def growth(kgain):
    tt, yy = sim_p_loop(kgain)
    a1 = np.max(np.abs(yy[(tt > 40) & (tt < 60)]))
    a2 = np.max(np.abs(yy[(tt > 130) & (tt < 150)]))
    return np.log(a2 / a1)


lo, hi = 1.0, 2.0
g_lo, g_hi = growth(lo), growth(hi)
c.check("sim: k=1 decays, k=2 grows (bracket for ultimate gain)", g_lo < 0 < g_hi, f"g(1)={g_lo:.3f}, g(2)={g_hi:.3f}")
for _ in range(16):
    mid = 0.5 * (lo + hi)
    if growth(mid) > 0:
        hi = mid
    else:
        lo = mid
kc_sim = 0.5 * (lo + hi)
tt, yy = sim_p_loop(kc_sim, T=150.0)
sel = tt > 50
zc = tt[sel][:-1][np.sign(yy[sel][:-1]) != np.sign(yy[sel][1:])]
Tc_sim = 2 * np.mean(np.diff(zc))
amp_ratio = np.max(np.abs(yy[tt > 130])) / np.max(np.abs(yy[(tt > 50) & (tt < 70)]))
c.check("sim: ultimate gain from sustained oscillation ~ pi/2", abs(kc_sim - np.pi / 2) < 2e-3,
        f"kc_sim={kc_sim:.5f} vs pi/2={np.pi / 2:.5f}")
c.check("sim: oscillation period at kc ~ 4", abs(Tc_sim - 4.0) < 0.01, f"Tc_sim={Tc_sim:.5f}")
c.check("sim: oscillation at kc_sim is sustained (amplitude ratio ~1)", 0.95 < amp_ratio < 1.05,
        f"ratio={amp_ratio:.4f}")

# ---------------------------------------------------------------------------
# 4. Apply ZN tables (Astrom & Murray, as stated) to MY measured values
# ---------------------------------------------------------------------------
a_m, tau_m, kc_m, Tc_m = a_meas, tau_meas, kc_sim, Tc_sim
mine = {
    "step P": (1.0 / a_m, None, None),
    # Astrom & Murray (published 2nd ed.) Table 11.1, "Original Ziegler-Nichols tuning
    # rules", as read from the book by the user on 2026-11-16 (the 2019 preprint differs).
    "step PI": (0.9 / a_m, tau_m / 0.3, None),
    "step PID": (1.2 / a_m, tau_m / 0.5, 0.5 * tau_m),
    "freq P": (0.5 * kc_m, None, None),
    "freq PI": (0.45 * kc_m, Tc_m / 1.2, None),
    "freq PID": (0.6 * kc_m, Tc_m / 2, Tc_m / 8),
}
claimed = {
    "step P": (1.0, None, None),
    "step PI": (0.9, 3.333, None),
    "step PID": (1.2, 2.0, 0.5),
    "freq P": (0.7854, None, None),
    "freq PI": (0.7069, 3.333, None),
    "freq PID": (0.9425, 2.0, 0.5),
}
for name in claimed:
    cm, mm = claimed[name], mine[name]
    ok = True
    parts = []
    for lbl, cv, mv in zip(("kp", "Ti", "Td"), cm, mm):
        if cv is None and mv is None:
            continue
        if (cv is None) != (mv is None):
            ok = False
            continue
        rel = abs(cv - mv) / abs(mv)
        ok &= rel < 5e-3
        parts.append(f"{lbl}: claimed {cv} vs measured-table {mv:.4f}")
    c.check(f"params {name} agree with table applied to measured a,tau,kc,Tc", ok, "; ".join(parts))

# exact symbolic forms claimed for freq gains
c.check("freq P kp = pi/4", abs(0.5 * kc_freq - np.pi / 4) < 1e-8, f"{0.5 * kc_freq:.6f}")
c.check("freq PI kp = 9pi/40", abs(0.45 * kc_freq - 9 * np.pi / 40) < 1e-8, f"{0.45 * kc_freq:.6f}")
c.check("freq PID kp = 3pi/10", abs(0.6 * kc_freq - 3 * np.pi / 10) < 1e-8, f"{0.6 * kc_freq:.6f}")

# ---------------------------------------------------------------------------
# 5. Loop margins (ideal controller, exact delay), computed from scratch
# ---------------------------------------------------------------------------
exact = {
    "step P": (1.0, None, None),
    "step PI": (0.9, 10 / 3, None),
    "step PID": (1.2, 2.0, 0.5),
    "freq P": (np.pi / 4, None, None),
    "freq PI": (9 * np.pi / 40, 10 / 3, None),
    "freq PID": (3 * np.pi / 10, 2.0, 0.5),
}
# PI margins: values computed independently by Solver B (simulation run) for these
# classic constants; P and PID rows are unchanged from the earlier verification.
claimed_margins = {
    "step P": (32.7, 1.57),
    "step PI": (18.3, 1.47),
    "step PID": (31.4, 1.41),
    "freq P": (45.0, 2.00),
    "freq PI": (24.9, 1.87),
    "freq PID": (32.6, 1.79),
}


def Cjw(w, kp, Ti, Td):
    val = kp * np.ones_like(w, dtype=complex)
    if Ti is not None:
        val = val + kp / (1j * w * Ti)
    if Td is not None:
        val = val + kp * 1j * w * Td
    return val


def L(w, prm):
    return Cjw(np.atleast_1d(w).astype(float), *prm) * P(np.atleast_1d(w).astype(float))


def margins(prm):
    w = np.linspace(1e-3, 200.0, 2_000_001)
    Lw = L(w, prm)
    mag = np.abs(Lw)
    ph = np.unwrap(np.angle(Lw))
    # gain crossovers: |L| = 1
    gi = np.where(np.sign(mag[:-1] - 1) != np.sign(mag[1:] - 1))[0]
    pms = []
    for i in gi:
        wc = brentq(lambda x: abs(L(x, prm)[0]) - 1, w[i], w[i + 1], xtol=1e-13)
        phc = np.interp(wc, w, ph)
        # wrap phase to (-360, 0] relative frame: PM = 180 + phase(mod 360 into (-360,0])
        phd = np.degrees(phc)
        phd = phd - 360.0 * np.ceil(phd / 360.0)
        pms.append(180.0 + phd)
    # phase crossovers: phase = -180 (mod 360) -> L real negative
    im = np.imag(Lw)
    pi_ = np.where((np.sign(im[:-1]) != np.sign(im[1:])) & (np.real(Lw[:-1]) < 0))[0]
    gms = []
    for i in pi_:
        wp = brentq(lambda x: np.imag(L(x, prm)[0]), w[i], w[i + 1], xtol=1e-13)
        gms.append(1.0 / abs(L(wp, prm)[0]))
    return pms, gms, gi.size


for name, prm in exact.items():
    pms, gms, ngc = margins(prm)
    pm, gm = min(pms), min(gms)
    cpm, cgm = claimed_margins[name]
    c.check(f"margins {name}: PM claimed {cpm} deg", abs(pm - cpm) < 0.15,
            f"computed PM={pm:.3f} deg (#gain crossovers={ngc})")
    c.check(f"margins {name}: GM claimed {cgm}", abs(gm - cgm) < 0.011, f"computed GM={gm:.4f}")


# ---------------------------------------------------------------------------
# 6. Closed-loop stability with exact delay: (a) time simulation, (b) argument principle
# ---------------------------------------------------------------------------
def sim_closed(prm, T=600.0, dt=1e-3):
    """r=1 step, ideal PID with D on measurement (same char. eq.). y' = u(t-1).
    u = kp*(e + z/Ti) - kp*Td*y',  y'(t) = u(t-1), z' = e."""
    kp, Ti, Td = prm
    nd = int(round(1.0 / dt))
    N = int(round(T / dt))
    uu = np.zeros(N + 1)
    yv = np.zeros(N + 1)
    z = 0.0
    ki = 0.0 if Ti is None else kp / Ti
    kd = 0.0 if Td is None else kp * Td
    yk = 0.0
    e_prev = 1.0
    uu[0] = kp * 1.0
    for k in range(N):
        ud0 = uu[k - nd] if k - nd >= 0 else 0.0
        ud1 = uu[k + 1 - nd] if k + 1 - nd >= 0 else 0.0
        yk = yk + 0.5 * dt * (ud0 + ud1)
        e = 1.0 - yk
        z = z + 0.5 * dt * (e_prev + e)
        e_prev = e
        uu[k + 1] = kp * e + ki * z - kd * ud1
        yv[k + 1] = yk
    return np.arange(N + 1) * dt, yv


def rhp_zeros(prm, R=60.0, M=400_000):
    """Count zeros of f(s) = s^2 + s*C(s)*e^{-s} in Re s > 0 (multiplied out, no poles)."""
    kp, Ti, Td = prm
    ki = 0.0 if Ti is None else kp / Ti
    kd = 0.0 if Td is None else kp * Td

    def f(s):
        return s * s + (kd * s * s + kp * s + ki) * np.exp(-s)

    # For P/PI, f(0)=0 when ki=0 (P): use f/s instead -> s + kp e^{-s}
    if ki == 0.0:
        def f(s):  # noqa: F811
            return s + (kd * s + kp) * np.exp(-s)
    eps = 1e-6
    yax = np.linspace(R, -R, M)  # down the imaginary axis (shifted slightly left so axis zeros are excluded? no: right)
    seg1 = eps + 1j * yax
    th = np.linspace(-np.pi / 2, np.pi / 2, M)
    seg2 = eps + R * np.exp(1j * th)
    s = np.concatenate([seg1, seg2])
    fv = f(s)
    dphi = np.diff(np.unwrap(np.angle(fv)))
    wind = dphi.sum() / (2 * np.pi)
    return wind, np.min(np.abs(fv))


for name, prm in exact.items():
    tt, yv = sim_closed(prm)
    e = 1 - yv
    tail = np.max(np.abs(e[tt > 550]))
    mid = np.max(np.abs(e[(tt > 250) & (tt < 300)]))
    ok = np.isfinite(tail) and tail < 1e-3 and tail <= mid + 1e-12
    c.check(f"stability (sim, exact delay) {name}", ok, f"max|e| t in[250,300]={mid:.2e}, t>550={tail:.2e}")
    wind, fmin = rhp_zeros(prm)
    c.check(f"stability (argument principle) {name}: 0 RHP roots", abs(wind) < 0.05 and fmin > 1e-6,
            f"winding={wind:.4f}, min|f| on contour={fmin:.2e}")

# sanity that the simulation detector can flag an unstable loop (PI with kp above kc)
tt_b, yv_b = sim_closed((1.7, 3.0, None), T=200.0)
e_b = np.abs(1 - yv_b)
c.check("sim detector flags unstable PI kp=1.7, Ti=3 (error grows)",
        (not np.all(np.isfinite(e_b))) or np.max(e_b[tt_b > 150]) > 10 * np.max(e_b[(tt_b > 50) & (tt_b < 100)]),
        f"max|e| t>150={np.nanmax(e_b[tt_b > 150]):.2e}")

# sanity that the argument-principle counter can detect instability (k above kc)
wind_bad, _ = rhp_zeros((1.7, None, None))
c.check("argument-principle detector flags unstable P gain 1.7 > kc", abs(wind_bad - 2) < 0.05,
        f"winding={wind_bad:.4f}")

# ---------------------------------------------------------------------------
# 7. Comparison statements
# ---------------------------------------------------------------------------
r_P = 1.0 / (np.pi / 4)
r_PI = 0.9 / (9 * np.pi / 40)
r_PID = 1.2 / (3 * np.pi / 10)
c.check("every step-method gain is 4/pi ~ 1.273 times the frequency-method gain",
        all(abs(r - 4 / np.pi) < 1e-12 for r in (r_P, r_PI, r_PID)),
        f"ratios P={r_P:.4f}, PI={r_PI:.4f}, PID={r_PID:.4f}")
c.check("Ti and Td identical between methods (measured tau, Tc)",
        abs(tau_m / 0.3 - Tc_m / 1.2) < 0.01 and abs(tau_m / 0.5 - Tc_m / 2) < 0.01
        and abs(0.5 * tau_m - Tc_m / 8) < 0.01,
        f"PI Ti {tau_m / 0.3:.3f} vs {Tc_m / 1.2:.3f}; PID Ti {tau_m / 0.5:.3f} vs {Tc_m / 2:.3f}, "
        f"Td {0.5 * tau_m:.3f} vs {Tc_m / 8:.3f}")

c.finish()
