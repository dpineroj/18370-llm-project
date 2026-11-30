**d261.** No. Consider two trajectories driven by the same input whose positions differ by a constant \(c\ne 0\). Since the dynamics involve only derivatives of \(x\), both trajectories satisfy the plant equation and have identical velocity outputs. Their state difference is \(e(t)=(c,0,0)\) for all \(t\). Along this error trajectory the output residual is zero, so every constant output injection gives zero correction. The error persists, ruling out exponential decay for every initial error.

**d367.** Since the measurements are exact, substituting \(x[k]=y[k]\) and \(x[k+1]=y[k+1]\) into the update gives
\[
\boxed{b=y[k+1]-a\,y[k]-u[k].}
\]
For any \(k\), the two outputs and the known command \(u[k]\) fix the right-hand side. Any bias consistent with those observations must equal that value, proving uniqueness.