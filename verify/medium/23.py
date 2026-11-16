"""Verify 1.23.medium: normalized state-space model of the two-inertia motor drive with torsional spring."""

import pathlib
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.23.medium")
rng = np.random.default_rng(12345)


def claimed(J1, J2, k, cc, kI):
    w0 = np.sqrt(k * (J1 + J2) / (J1 * J2))
    A = np.array([
        [0, 0, w0, 0],
        [0, 0, 0, w0],
        [-k / (J1 * w0), k / (J1 * w0), -cc / J1, cc / J1],
        [k / (J2 * w0), -k / (J2 * w0), cc / J2, -cc / J2],
    ], dtype=float)
    B = np.array([[0, 0], [0, 0], [kI / (J1 * w0), 0], [0, 1 / (J2 * w0)]], dtype=float)
    return A, B, w0


def make_input(seed):
    r = np.random.default_rng(seed)
    nf = 4
    amp = r.uniform(-1, 1, (2, nf))
    fr = r.uniform(0.2, 5.0, (2, nf))
    ph = r.uniform(0, 2 * np.pi, (2, nf))
    off = r.uniform(-0.5, 0.5, 2)

    def u(t):
        return off + np.sum(amp * np.sin(fr * t + ph), axis=1)  # [I, T_d]
    return u


def original_rhs(t, z, J1, J2, k, cc, kI, u):
    """Physical states z = [phi1, phi2, phi1dot, phi2dot], straight from the given 2nd-order ODEs."""
    p1, p2, v1, v2 = z
    I, Td = u(t)
    a1 = (kI * I - cc * (v1 - v2) - k * (p1 - p2)) / J1
    a2 = (Td - cc * (v2 - v1) - k * (p2 - p1)) / J2
    return [v1, v2, a1, a2]


def to_norm(z, w0):
    z = np.asarray(z)
    return np.vstack([z[0], z[1], z[2] / w0, z[3] / w0])


def sim_compare(J1, J2, k, cc, kI, useed, A, B, w0, T=8.0):
    u = make_input(useed)
    z0 = rng.normal(size=4)
    teval = np.linspace(0, T, 400)
    so = solve_ivp(original_rhs, (0, T), z0, t_eval=teval, args=(J1, J2, k, cc, kI, u),
                   rtol=1e-10, atol=1e-12, method="DOP853")
    x0 = to_norm(z0[:, None], w0)[:, 0]
    sc = solve_ivp(lambda t, x: A @ x + B @ u(t), (0, T), x0, t_eval=teval,
                   rtol=1e-10, atol=1e-12, method="DOP853")
    xo = to_norm(so.y, w0)
    scale = max(1.0, np.max(np.abs(xo)))
    return np.max(np.abs(xo - sc.y)) / scale


def rand_params():
    J1 = 10 ** rng.uniform(-1, 1)
    J2 = 10 ** rng.uniform(-1, 1)
    k = 10 ** rng.uniform(-0.5, 1.5)
    cc = 10 ** rng.uniform(-2, 0)
    kI = rng.uniform(0.2, 3.0)
    return J1, J2, k, cc, kI


# 1) Trajectory comparison: original 2nd-order ODEs vs claimed SS model (random params, inputs, ICs)
params_list = [rand_params() for _ in range(6)]
errs = []
for i, p in enumerate(params_list):
    A, B, w0 = claimed(*p)
    errs.append(sim_compare(*p, 100 + i, A, B, w0))
c.check("trajectories of original ODEs (normalized) match claimed SS model, 6 random cases",
        max(errs) < 1e-6, f"max rel err={max(errs):.2e}")

# also with c = 0 (undamped) and with large damping
for tag, cc_val in [("c=0", 0.0), ("c large", 5.0)]:
    J1, J2, k, _, kI = rand_params()
    A, B, w0 = claimed(J1, J2, k, cc_val, kI)
    e = sim_compare(J1, J2, k, cc_val, kI, 200, A, B, w0)
    c.check(f"trajectory match for {tag}", e < 1e-6, f"rel err={e:.2e}")

# 2) Pointwise derivative check: dx/dt from original vs Ax+Bu at random (state, input) samples
maxd = 0.0
for _ in range(50):
    p = rand_params()
    A, B, w0 = claimed(*p)
    z = rng.normal(size=4) * 3
    uu = rng.normal(size=2) * 3
    dz = np.array(original_rhs(0, z, *p, lambda t: uu))
    dx_true = np.array([dz[0], dz[1], dz[2] / w0, dz[3] / w0])
    x = to_norm(z[:, None], w0)[:, 0]
    maxd = max(maxd, np.max(np.abs(dx_true - (A @ x + B @ uu))) / max(1, np.max(np.abs(dx_true))))
c.check("pointwise dx/dt matches original ODE at 50 random (x,u,params)", maxd < 1e-10, f"max rel err={maxd:.2e}")

# 3) Stated identities k/(J1 w0) = w0 J2/(J1+J2), k/(J2 w0) = w0 J1/(J1+J2)
idmax = 0.0
for _ in range(50):
    J1, J2, k, cc, kI = rand_params()
    w0 = np.sqrt(k * (J1 + J2) / (J1 * J2))
    idmax = max(idmax, abs(k / (J1 * w0) - w0 * J2 / (J1 + J2)) / (k / (J1 * w0)),
                abs(k / (J2 * w0) - w0 * J1 / (J1 + J2)) / (k / (J2 * w0)))
c.check("identities k/(J1 w0)=w0 J2/(J1+J2) and k/(J2 w0)=w0 J1/(J1+J2)", idmax < 1e-12, f"max rel err={idmax:.2e}")

# 4) Eigenvalues for c = 0: {0, 0, +-i w0}
eigmax = 0.0
for _ in range(20):
    J1, J2, k, _, kI = rand_params()
    A, B, w0 = claimed(J1, J2, k, 0.0, kI)
    ev = np.linalg.eigvals(A)
    ev = ev[np.argsort(np.abs(ev))]
    target_nz = np.sort_complex(np.array([1j * w0, -1j * w0]))
    e1 = np.max(np.abs(ev[:2]))
    e2 = np.max(np.abs(np.sort_complex(ev[2:]) - target_nz))
    eigmax = max(eigmax, e1 / w0, e2 / w0)
c.check("c=0 eigenvalues are {0,0,+-i w0}", eigmax < 1e-6, f"max rel dev={eigmax:.2e}")

# Independent physical check: oscillation frequency of original sim (c=0, u=0) equals w0
J1, J2, k = 0.7, 2.3, 4.1
w0 = np.sqrt(k * (J1 + J2) / (J1 * J2))
T = 40.0
tt = np.linspace(0, T, 40001)
so = solve_ivp(original_rhs, (0, T), [0.3, -0.1, 0, 0], t_eval=tt, args=(J1, J2, k, 0.0, 1.0, lambda t: np.zeros(2)),
               rtol=1e-11, atol=1e-13, method="DOP853")
d = so.y[0] - so.y[1]
d = d - d.mean()
zc = tt[np.where(np.diff(np.sign(d)) != 0)[0]]
f_est = np.pi / np.mean(np.diff(zc))
c.check("original undamped ODE twist oscillates at w0 (independent of claimed A)",
        abs(f_est - w0) / w0 < 1e-3, f"est={f_est:.5f}, w0={w0:.5f}")

# 5) c > 0 adds damping: nonzero eigenvalues have negative real part; remaining one at 0 (rigid-body)
ok_damp = True
detail = []
for _ in range(20):
    J1, J2, k, cc, kI = rand_params()
    A, B, w0 = claimed(J1, J2, k, cc, kI)
    ev = np.linalg.eigvals(A)
    ev = ev[np.argsort(np.abs(ev))]
    if not (np.all(ev[2:].real < -1e-9) and np.max(np.abs(ev[:2])) < 1e-6 * w0):
        ok_damp = False
        detail.append(str(ev))
    # damping should equal c (1/J1+1/J2)/2 for underdamped pair: sum of eigs = trace
    tr = -cc / J1 - cc / J2
    if abs(np.sum(ev).real - tr) > 1e-8 * max(1, abs(tr)):
        ok_damp = False
c.check("c>0: nonzero eigenvalues strictly in LHP, trace = -c(1/J1+1/J2)", ok_damp, "; ".join(detail[:2]))

# Damped energy decay in claimed model with u=0: relative twist amplitude decays
J1, J2, k, cc, kI = 1.0, 2.0, 3.0, 0.3, 1.0
A, B, w0 = claimed(J1, J2, k, cc, kI)
sc = solve_ivp(lambda t, x: A @ x, (0, 30), [1, 0, 0, 0], t_eval=np.linspace(0, 30, 3001), rtol=1e-10, atol=1e-12)
tw = sc.y[0] - sc.y[1]
c.check("c>0: twist amplitude decays in claimed model",
        np.max(np.abs(tw[-300:])) < 0.1 * np.max(np.abs(tw[:300])),
        f"early={np.max(np.abs(tw[:300])):.3f}, late={np.max(np.abs(tw[-300:])):.2e}")

# 6) Negative controls: perturbing any single nonzero entry of A or B must break trajectory match
p = params_list[0]
A0, B0, w0 = claimed(*p)
caught = []
for M, name in [(A0, "A"), (B0, "B")]:
    for idx in zip(*np.nonzero(M)):
        Ap, Bp = A0.copy(), B0.copy()
        tgt = Ap if name == "A" else Bp
        tgt[idx] *= 1.1
        e = sim_compare(*p, 100, Ap, Bp, w0)
        caught.append((f"{name}{idx}", e))
missed = [n for n, e in caught if e < 1e-4]
c.check("negative control: 10% perturbation of each nonzero A/B entry breaks trajectory match",
        len(missed) == 0, f"{len(caught)} perturbations, missed={missed}, min err={min(e for _, e in caught):.2e}")

# Negative control: unnormalized (physical) model or wrong w0 scaling also fails
Aw, Bw, _ = claimed(*p)
Aw2 = Aw.copy(); Aw2[0, 2] = 1.0; Aw2[1, 3] = 1.0
e = sim_compare(*p, 100, Aw2, Bw, w0)
c.check("negative control: dropping w0 in kinematic rows breaks match", e > 1e-4, f"err={e:.2e}")

c.finish()
