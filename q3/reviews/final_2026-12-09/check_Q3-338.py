"""Check the completed Q3-338 key: M = (O^T R^-1 O)^-1 O^T R^-1 minimizes (Y-Ox)^T R^-1 (Y-Ox).
Independent route: scipy minimize of the objective from random starts, plus a whitening
least-squares solve; a full stacked (correlated) R, not I (x) R. Prints PASS/FAIL."""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(338)
ok = True
for trial in range(20):
    n, p, m = rng.integers(2, 4), rng.integers(1, 3), 4
    A, C = rng.normal(size=(n, n)), rng.normal(size=(p, n))
    O = np.vstack([C @ np.linalg.matrix_power(A, k) for k in range(m)])
    G = rng.normal(size=(m * p, m * p))
    R = G @ G.T + 0.5 * np.eye(m * p)          # full correlated stacked covariance
    Y = rng.normal(size=m * p)
    Ri = np.linalg.inv(R)
    M = np.linalg.solve(O.T @ Ri @ O, O.T @ Ri)
    f = lambda x: (Y - O @ x) @ Ri @ (Y - O @ x)
    xs = minimize(f, rng.normal(size=n), method="BFGS", options={"gtol": 1e-12}).x
    L = np.linalg.cholesky(Ri)                  # whitening: Ri = L L^T
    xw = np.linalg.lstsq(L.T @ O, L.T @ Y, rcond=None)[0]
    wrong = np.linalg.solve(O.T @ O, O.T @ Y)   # unweighted map must differ (check can fail)
    xm = M @ Y
    grad = -2 * O.T @ Ri @ (Y - O @ xm)          # stationarity of the objective at M Y
    ok &= f(xm) <= f(xs) + 1e-10 and np.abs(grad).max() < 1e-8
    ok &= np.allclose(xm, xw, atol=1e-9)
    ok &= not np.allclose(M @ Y, wrong, atol=1e-6)
print("PASS" if ok else "FAIL")
