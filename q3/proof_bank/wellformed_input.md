Evaluate every ID against the course well-formedness criteria: (a) control theory within the course, (b) all necessary data and conventions, (c) exactly one correct answer up to equivalent forms and stated rounding, (d) clear requested output and form, (e) text-only solvability. Each ID inherits only the immediately preceding SETUP and its own task. Do not assume it sees neighboring tasks. Distinguish a unique mathematical conclusion with several valid proofs from a request for an underdetermined result. Give PASS/FAIL by criterion, the number checked, and exact IDs and reasons for any genuine failures. Flag substantive ambiguity, missing data, false premises, and output requests with competing readings.

SETUP: A continuous-time serial chain has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0\\1 & 0 & 0\\0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & -1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-001 (a) Find the least state dimension realizing the same scalar transfer. Prove a lower bound and attainability, accounting for hidden modes.

(b) Determine the least nonnegative integer $j$ such that $cN^j x_0=0$ for every initial state $x_0$.

SETUP: A continuous-time branching sensor has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0\\1 & 0 & 0\\-1 & 0 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}1 & 1 & -1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-002 (a) Give any basis (equivalent bases are accepted) for the subspace of states reachable from rest in one unit of time by real square-integrable inputs. Prove every combination of your basis is attainable.

(b) If the decay matrix changes from $-I+N$ to $-2I+N$, derive the new DC output for unit constant input and explain the change of weighting of path lengths.

SETUP: A continuous-time merging actuators has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0\\0 & 0 & 0\\1 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\1\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-003 (a) With zero input, find all initial states giving zero output on the first unit interval. Prove whether indefinite observation shrinks this set.

(b) Find the free initial state whose entire vector trajectory reproduces the deviation from equilibrium after a unit step from rest.

SETUP: A continuous-time coherent diamond has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 1 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-004 (a) Derive the positive-time impulse response and its first nonzero Taylor term at the origin. Explain the role of signed signal paths.

(b) Find the signed first time moment of the output impulse and establish convergence.

SETUP: A continuous-time cancelling diamond has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 1 & -1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-005 (a) Derive the equilibrium vector for arbitrary constant input $U$ and the limiting output. Establish convergence from every initial state.

(b) For a unit impulse, find the total squared output integrated over positive time. Give an exact computation that includes interfering path terms.

SETUP: A continuous-time chain with bypass has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 1 & 0 & 0\\-1 & 0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-006 (a) Define $h_j=cN^jb$. Determine the rank of $H=(h_{i+j})_{0\le i,j<4}$. Exhibit a nonsingular minor and determine whether the rank changes for any larger square Hankel matrix built from the same sequence.

(b) Reverse the signs of every second state coordinate (starting with coordinate 2). Find the transformed input and output arrays and prove the transfer is invariant if the dynamics are transformed too.

SETUP: A continuous-time unequal parallel chains has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0 & 0\\1 & 0 & 0 & 0 & 0\\0 & 0 & 0 & 0 & 0\\0 & 0 & 1 & 0 & 0\\0 & 0 & 0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\1\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & 0 & 0 & -1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-007 (a) From rest apply a unit step. Find the lowest order of one-sided output derivative with a jump at zero and its signed jump. Justify why all lower derivatives match.

(b) Suppose an additional sensor feedthrough $u$ is added at the output. Derive the distributional impulse response and decide whether its regular part changes.

SETUP: A continuous-time nested bypasses has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0 & 0\\1 & 0 & 0 & 0 & 0\\-1 & 1 & 0 & 0 & 0\\0 & 0 & 1 & 0 & 0\\0 & 1 & 0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 1 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-008 (a) For spacing $T>0$ derive both matrices of the exact sample update under a constant hold. Prove every continuous constant-input equilibrium survives sampling.

(b) Determine whether two identical copies in parallel driven by the same input can reach arbitrary antisymmetric states from rest.

SETUP: A continuous-time fork plus isolated driven mode has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 0 & 0 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\1\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & 1 & -1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-009 (a) Determine the unique nonnegative integer $p$ making $e^t g(t)/t^p$ converge to a finite nonzero limit as $t\to+\infty$, where $g$ is the impulse response. Compute that limit and prove uniqueness.

(b) For an independent free-response experiment from $x(0)=b$, derive the Laplace transform of the output and identify its relation to the impulse experiment.

SETUP: A continuous-time merge and downstream tap has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0 & 0\\0 & 0 & 0 & 0 & 0\\1 & -1 & 0 & 0 & 0\\0 & 0 & 1 & 0 & 0\\0 & 0 & -1 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\-1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 0 & 1 & 1\end{matrix}\right)$. Use zero initial state for forced responses.
Q3-010 (a) For smooth inputs derive a monic constant-coefficient differential input-output law of least output order. Prove that permitting more input derivatives cannot lower that order.

(b) Determine the smallest number of successive applications of the shifted dynamics matrix to the input vector that produces zero.

SETUP: A physical tapped delay line (cascaded backward differences) sums scaled copies of a scalar input delayed by $0,1,\ldots,3$ sample periods. In increasing delay order its gains are $\left( 1, \  -3, \  3, \  -1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-011 (a) For polynomial inputs applied for all integer time, determine the greatest degree through which every polynomial is annihilated (use $-1$ if constants survive). Compute the output to the first surviving monomial and prove the threshold is sharp.

(b) Determine whether reversing all taps reproduces the original output, its negative, or neither, for every input.

SETUP: A physical tapped delay line (averager followed by a two-sample comb) sums scaled copies of a scalar input delayed by $0,1,\ldots,3$ sample periods. In increasing delay order its gains are $\left( 1, \  1, \  1, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-012 (a) For all two-sided real inputs bounded in magnitude by one, find the largest attainable magnitude of the output at sample zero. Exhibit a maximizing history and prove global optimality.

(b) Feed the line the alternating sequence with value one at even indices. Here the sequence takes value minus one at odd indices. Determine its exact output and justify the phase.

SETUP: A physical tapped delay line (alternating three-tap notch) sums scaled copies of a scalar input delayed by $0,1,\ldots,2$ sample periods. In increasing delay order its gains are $\left( 1, \  -1, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-013 (a) Drive the line by independent zero-mean inputs of unit variance at every integer. Derive the normalized lag-one output correlation. Identify precisely which pairs survive the expectation.

(b) For the unit input ramp $u[k]=k$ applied for all integer time, determine the exact output as an affine function of sample index.

SETUP: A physical tapped delay line (difference across unequal delay paths) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  0, \  -1, \  1, \  -1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-014 (a) Decide whether an exact causal BIBO-stable rational inverse exists for all inputs with zero prehistory. Justify the location criterion using the delay variable, including unit-modulus roots.

(b) For the two-sided complex input $e^{j\pi k/2}$, determine the exact complex gain. Explain what the result implies for the real cosine input.

SETUP: A physical tapped delay line (two cascaded alternating averagers) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  1, \  0, \  1, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-015 (a) Design the unique causal equalizer with taps indexed $0$ through $4$ whose cascade has unit impulse output at zero and zero output at the next $4$ samples. Prove uniqueness without assuming the infinite inverse is stable.

(b) If every delay element doubles its delay while all gains stay fixed, derive the resulting transfer in the delay variable and the new last possible nonzero impulse index.

SETUP: A physical tapped delay line (sparse echo canceller) sums scaled copies of a scalar input delayed by $0,1,\ldots,3$ sample periods. In increasing delay order its gains are $\left( 1, \  0, \  0, \  -2\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-016 (a) Switch a unit input on at sample zero after zero prehistory. Find the first nonnegative sample from which the output equals its final value forever. Prove minimality even if the output visits that value earlier.

(b) For every finite-support input, find the constant $c$ such that $\sum_{k\in\mathbb Z}y[k]=c\sum_{k\in\mathbb Z}u[k]$. Prove the identity.

SETUP: A physical tapped delay line (positive binomial smoother) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  4, \  6, \  4, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-017 (a) Design the unique history $(u[-i])_{i=0}^{4}$ of least squared Euclidean norm producing $y[0]=1$. Take other samples zero. Derive both the history and its energy, proving uniqueness.

(b) Only even-indexed input samples may be nonzero. Set $v[n]=u[2n]$ and $w[n]=y[2n+1]$. Derive the transfer from $v$ to $w$, with $qv[n]=v[n-1]$.

SETUP: A physical tapped delay line (mixed causal and anticausal inverse factors) sums scaled copies of a scalar input delayed by $0,1,\ldots,2$ sample periods. In increasing delay order its gains are $\left( 1, \  - \frac{7}{3}, \  \frac{2}{3}\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-018 (a) Two unknown input values repeat alternately for all integer time. Decide whether the two output phases uniquely determine both input values. Give the rank of the observation map and prove it.

(b) Compute the direct feedthrough and prove whether deleting the undelayed path can leave the operator unchanged on all inputs.

SETUP: A physical tapped delay line (four-sample differencer with repeated Nyquist zero) sums scaled copies of a scalar input delayed by $0,1,\ldots,6$ sample periods. In increasing delay order its gains are $\left( 1, \  2, \  1, \  0, \  -1, \  -2, \  -1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-019 (a) Derive a real cosine-polynomial expression for squared frequency gain at normalized angular frequency $\omega$. Prove that reversing the tap order leaves that expression invariant.

(b) If two identical lines are cascaded, determine the first and last nonzero impulse samples, their values, and whether intermediate cancellations can shorten the support.

SETUP: A physical tapped delay line (reciprocal real echo pair) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  - \frac{5}{2}, \  2, \  - \frac{5}{2}, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.
Q3-020 (a) Determine the minimum dimension of a causal finite-dimensional discrete-time LTI state realization, allowing direct feedthrough. Prove a lower bound and construct a realization that achieves it.

(b) For arbitrary two-sided inputs, decide whether moving the backward differencer $v[k]\mapsto v[k]-v[k-1]$ from the input to the output preserves all output samples. Give the equivalent tap polynomial.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s + 1$ and $D(s)=s \left(s + 2\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-021 (a) As positive gain tends to zero, determine the full set of leading coefficients and the common exponent of the characteristic roots issuing from the origin. Justify that every coefficient corresponds to a branch.

(b) Determine whether the root multisets at two distinct real gains can intersect at any finite location. Include complex locations in the proof.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s - 1$ and $D(s)=s \left(s + 1\right)^{2}$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-022 (a) Find every real location that is a closed-loop root for some finite strictly positive gain. Give the union of intervals, account for repeated factors, and justify all excluded endpoints.

(b) For unit positive gain find the high-frequency leading coefficient and exponent of the complementary sensitivity. Prove feedback preserves that leading term.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s + 2$ and $D(s)=s^{2} \left(s + 3\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-023 (a) Derive the common constant displacement and all leading directions in the large-gain expansion $s=c+K^{1/(\deg D-\deg N)}u+o(1)$ of the unbounded branches as $K\to+\infty$. Give the constant $c$ and every possible $u$, and justify the remainder $o(1)$.

(b) Reverse the sign convention at the feedback junction. Identify the exact gain transformation that preserves the original characteristic polynomial and justify uniqueness.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s - 2$ and $D(s)=s \left(s^{2} + 2 s + 5\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-024 (a) Allow either sign of gain. At the gain placing a root at $s=-1/2$, compute the signed derivative $ds/dK$ of that branch. Prove the branch is locally unique and the derivative finite.

(b) Determine the signed gain required to force a pole at the real location five. Decide whether strictly positive gain suffices there.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s + 1\right)^{2}$ and $D(s)=s \left(s - 1\right) \left(s + 3\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-025 (a) Focus on roots converging to $a=-1$ as $K\to+\infty$. Determine their number, convergence exponent and complete set of leading displacement coefficients. Explain why other branches cannot enter this cluster.

(b) Determine the set of real gains for which the characteristic polynomial evaluated at minus four is strictly positive.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s + 1$ and $D(s)=s^{2} \left(s^{2} + 4\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-026 (a) Replace the scalar gain by a formal PD law $k_p+k_d s$ with unrestricted real coefficients. Choose the unique pair that makes $-1/2$ a root of multiplicity at least two of the resulting polynomial. Verify both conditions.

(b) Compute the plant slope $P'(3)$ and explain the additional term that appears when differentiating a rational plant compared with differentiating its numerator alone.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s - 1\right) \left(s + 1\right)$ and $D(s)=s \left(s + 2\right)^{3}$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-027 (a) At $\omega=3$ rad/s choose $K\ge0$ minimizing the Nyquist distance $|1+KP(j\omega)|$. Find both the minimizing gain and the exact distance and prove global uniqueness.

(b) Suppose a unity-gain sensor is replaced by a sensor of gain two, with controller gain held fixed. Derive the new command transfer for unit scalar controller gain and distinguish its denominator from its numerator.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s - 2\right)^{2}$ and $D(s)=s \left(s + 1\right) \left(s^{2} + 4 s + 8\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-028 (a) For every strictly negative gain, decide whether the closed loop must have a strictly positive real pole. Prove your decision using the polynomial and explain whether pole-zero cancellation can hide that root in $KP/(1+KP)$.

(b) Determine exactly which real gains preserve an origin pole and prove whether any nonzero gain can leave that pole hidden in an unreduced expression.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s + 3\right) \left(s^{2} + 1\right)$ and $D(s)=s^{3} \left(s - 2\right) \left(s + 1\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-029 (a) Derive the arithmetic mean of all closed-loop poles as a function of gain. Decide whether moving the gain can move this mean, and explain why complex pole pairs cause no ambiguity.

(b) Compute the product of all closed-loop pole locations as a function of gain. Explain how to interpret it when a pole is zero.

SETUP: A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s - 1\right) \left(s + 1\right)$ and $D(s)=s \left(s^{2} + 1\right) \left(s^{2} + 4\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.
Q3-030 (a) The gain may take any real value in $[-r,r]$. Find all $r\ge0$ guaranteeing $s=4$ is excluded as a pole for every admissible gain. Establish sharpness at the endpoint.

(b) Derive the signed sum of squared closed-loop poles, counting algebraic multiplicity and using squares without complex conjugation.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right) \left(x + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-031 (a) Find every unforced equilibrium and classify its potential as a strict local minimum, strict local maximum or neither. Prove the classification even at roots with zero slope.

(b) Derive the trace and determinant of the state Jacobian at the second-rightmost equilibrium and decide whether the linearization has a zero eigenvalue.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right)^{3} \left(x + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-032 (a) Linearize about the resting equilibrium at $x=1$, with input perturbation as force and output perturbation as position. Derive the zero-state transfer and decide whether its DC gain is finite.

(b) Determine the unique constant force holding the position halfway between the two rightmost equilibria. Prove that velocity damping does not enter this static result.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x^{3} \left(x - 1\right) \left(x + 1\right)^{3}$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-033 (a) Normalize potential by $V(1)=0$. Starting at $x=1$, find the open interval of velocities satisfying the strict energy test $E(0)<V(0)$. Prove that each certified trajectory converges to $(1,0)$.

(b) Decide whether a nonconstant periodic unforced orbit can exist anywhere in the phase plane. Give an argument that also covers trajectories spanning several wells.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 2\right) \left(x - 1\right) \left(x + 1\right) \left(x + 2\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-034 (a) An actuator supplies the exact force needed to move the mass from $x=2$ to $x=1$. Compute the limiting signed actuator work and prove the viscous loss vanishes for a fixed smooth rest-to-rest position profile stretched to duration $T\to\infty$.

(b) If the mass is doubled with the spring and damper unchanged, derive the resulting small-signal characteristic polynomial at the rightmost equilibrium and decide whether the trace doubles.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right) \left(x + 1\right) \left(x^{2} + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-035 (a) Find the unique force law depending on current position, velocity and a twice differentiable reference and its first two derivatives that enforces $\ddot e+5\dot e+6e=0$ identically, where $e=x-r$. Prove global tracking for arbitrary finite initial errors.

(b) For large positive displacement identify the leading growth of the potential and use it to justify bounded positions on a fixed finite energy sublevel.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right) \left(x + 1\right)^{2} \left(x + 2\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-036 (a) Apply a constant positive bias $u=\epsilon$ tending to zero. For the equilibrium immediately to the right of $x=1$, derive the leading displacement including its coefficient. Prove local existence and explain whether finite linear compliance predicts it.

(b) At zero velocity derive the locus in the position-force plane where initial acceleration vanishes and decide whether a point on it stays at rest under constant input.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right)^{5} \left(x + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-037 (a) Release the unforced mass at $x=1$ with positive speed $\sqrt{V(0)}$, where $V'=f$ and $V(1)=0$. Evaluate $\int_0^\infty \dot x(t)^2dt$ exactly. Justify the terminal state used in the energy balance.

(b) Starting at the rightmost equilibrium with zero velocity, apply constant force one at time zero. Give the first nonzero right Taylor term of displacement relative to the initial position and justify it.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 2\right)^{3} \left(x - 1\right) \left(x + 1\right) \left(x + 2\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-038 (a) Use additional feedback $u=-k(x-2)$ with real $k$. Find exactly the gains for which the equilibrium $(2,0)$ has an exponentially stable linearization. Prove necessity, including the boundary.

(b) At the rightmost equilibrium, replace the damper with a negative damper of coefficient minus two. Decide exponential stability of the resulting linearization.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x^{3} \left(x - 1\right)^{3} \left(x + 1\right) \left(x^{2} + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-039 (a) Restrict the actuator to a position-only force. Design it so the closed-loop mechanical potential, normalized to vanish at $x=1$, is exactly $(x-1)^4/4$. Prove uniqueness and global asymptotic stability, including the flat minimum.

(b) Determine the instantaneous rate of mechanical energy change at the rightmost equilibrium position with velocity one, force input zero.

SETUP: A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x^{3} \left(x - 1\right) \left(x + 1\right)^{2} \left(x + 2\right)^{3}$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.
Q3-040 (a) For force input and velocity output, prove passivity using a nonnegative mechanical storage. Determine the smallest additive offset that makes the potential primitive with value zero at the rightmost equilibrium globally nonnegative.

(b) If only the velocity output is measured in an unforced experiment, decide whether a permanently zero output identifies a unique resting position.

SETUP: The normalized continuous-time SISO plant is $P(s)=\frac{1}{s + 1}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-041 (a) Design the unique proper controller yielding command map $y/r=P(s)/(1+s)$ with other inputs zero. Prove internal stability using all four standard internal maps, including the actuator response.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. For simultaneous identical command and sensor-noise waveforms with zero disturbance, decide whether the plant or actuator can respond from rest.

SETUP: The normalized continuous-time SISO plant is $P(s)=\frac{1}{\left(s + 1\right)^{2}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-042 (a) Choose the loop so $C/(1+PC)=1/(1+s)$. For a unit command step with other inputs zero, find the signed area $\int_0^\infty(r-y)\,dt$. Prove convergence and explain why sign changes in the error do not invalidate the result.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. If a disturbance is added after the plant instead of before it, derive its transfer to the actual disturbed output and compare the DC result with the plant-input disturbance.

SETUP: The normalized continuous-time SISO plant is $P(s)=\frac{4}{s^{2} + 2 s + 4}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-043 (a) Restrict $C/(1+PC)=1/(1+\tau s)$ to $\tau>0$. Determine exactly the possible values of $M=\int_0^\infty t\,g(t)dt$ for the command impulse response $g$. Prove every claimed value is attained by an internally stabilizing controller.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Compare two unit steps from rest: one applied directly to the plant input with the loop open, the other to the command with the nominal loop closed. Compute the open-loop final output minus the closed-loop final output.

SETUP: The normalized continuous-time SISO plant is $P(s)=- \frac{s - 1}{\left(s + 1\right)^{2}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-044 (a) Fix $C/(1+PC)=1/(1+s)$. Apply a command prefilter $F=(1+a s)/(1+s)$ only to $r$. Find the unique real $a$ making the signed unit-step tracking-error area zero for the original command. Prove the prefilter preserves internal stability.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Add a unit sensor bias at time zero with zero command. Derive the final true output and final measured output separately.

SETUP: The normalized continuous-time SISO plant is $P(s)=\frac{5 \left(s + 1\right)}{s^{2} + 2 s + 5}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-045 (a) Can a stable proper feedforward block $F$ satisfy $PF=(1+s)^{-m}$ for some nonnegative integer $m$? Give the least such integer if it exists, or prove impossibility for all orders. Disable feedback in part (a).

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Determine the DC gain and high-frequency limit from command to tracking error, explaining any direct passage of a command jump.

SETUP: The normalized continuous-time SISO plant is $P(s)=\frac{8 \left(s - 1\right)^{2}}{\left(s + 2\right)^{3}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-046 (a) For $C/(1+PC)=1/(1+s)$ derive the leading high-frequency term of the noise-to-output map and its asymptotic Bode magnitude slope in dB per decade. Explain the sign of the transfer directly from the summing convention.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. For a unit command impulse, determine the total absolute actuator effort integrated over positive time. Prove why a signed integral gives the same number in this experiment.

SETUP: The normalized continuous-time SISO plant is $P(s)=\frac{s^{2} + 4}{4 \left(s + 1\right)^{3}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-047 (a) Use $C/(1+PC)=1/(1+s)$. Apply a unit-slope ramp plant-input disturbance from rest, with zero command and noise. Determine the limiting output and justify application of the final-value theorem despite the double pole of the input.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Replace only the command by its time derivative, interpreted for smooth compactly supported commands starting from rest. Derive the transfer from the original command to plant output $y$ and decide its properness.

SETUP: The normalized continuous-time SISO plant is $P(s)=- \frac{\left(s - 1\right) \left(s + 2\right)}{\left(s + 1\right) \left(s^{2} + 2 s + 2\right)}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-048 (a) With $C/(1+PC)=1/(1+s)$, derive the exact coefficient of $\omega^2$ in $|y(j\omega)/r(j\omega)|^2$ near zero, other inputs zero. Explain why the linear term vanishes and how both plant derivatives enter the coefficient.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Find the final actuator value for a unit command step and prove it exists.

SETUP: The normalized continuous-time SISO plant is $P(s)=\frac{s^{2} + 2 s + 3}{\left(s + 1\right)^{2} \left(s + 3\right)}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-049 (a) With $C/(1+PC)=1/(1+s)$, decide whether a stable causal rational equalizer can recover an arbitrary command from its tracking error exactly. Compute the multiplicity of any origin obstruction and prove your conclusion.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Determine the complete transfer from sensor noise to the measured quantity (plant output plus noise), including its instantaneous term.

SETUP: The normalized continuous-time SISO plant is $P(s)=- \frac{20 \left(s - 1\right) \left(s^{2} + 1\right)}{\left(s + 2\right)^{2} \left(s^{2} + 2 s + 5\right)}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.
Q3-050 (a) Choose $C/(1+PC)=1/(1+s)$ nominally and hold that controller fixed. At $\omega=2$ find the magnitude of the relative first-order change of the command transfer per unit relative plant gain perturbation, using its continuous frequency limit if the nominal transfer vanishes. Derive the limit from the perturbed rational map.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. For a unit step input disturbance, derive the steady actuator correction. Explain how it balances the injected disturbance.

SETUP: A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.
Q3-051 Derive the unique allocation minimizing $u^TWu$ for symmetric positive definite $W$. Prove the matrix inverse in the solution exists.
Q3-052 Characterize every force-preserving redistribution around a feasible command and derive its dimension.
Q3-053 Does the least Euclidean-norm allocation necessarily minimize the largest absolute individual actuator command? Decide with a two-actuator example.
Q3-054 After one specified actuator fails at zero command, characterize when every generalized force remains achievable and describe the achievable set when it does not.
Q3-055 Prove that adding one unrestricted actuator cannot increase minimum Euclidean effort for a fixed target. Derive the precise condition for no improvement, using its new column $b$.
Q3-056 An actuator allocation uses $u=(3,4)^T$ and the actual actuator map is $B+E$, with $E=(0.02,-0.01)$. Compute the signed error in delivered force, actual minus nominal.
Q3-057 Among exact allocations choose the command closest in Euclidean norm to a preferred preload $u_0$. Determine when simply using $u_0$ is optimal.
Q3-058 With independent symmetric limits $|u_i|\le U_i$, derive the maximum achievable component of generalized force along a specified unit direction $d$. Prove the bound is attainable.
Q3-059 Can a nonzero self-equilibrating preload exist if one additionally requires it to belong to the row space of $B$? Prove the answer.
Q3-060 Suppose a different generalized-force coordinate system uses nonsingular $S$ so the map and target become $SB,Sf$. Prove whether this changes the exact allocation minimizing $u^TWu$ for a fixed symmetric positive definite $W$.

SETUP: Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.
Q3-061 Initially all tracer mass $M>0$ is dissolved in tank one. Find the first time the concentration difference has fallen to one tenth of its initial value.
Q3-062 A mass pulse may be divided between tanks. Find the unique split of a fixed positive total mass producing no mixing transient when both tanks start tracer-free.
Q3-063 With a mass injection rate input $u$ into tank one only, derive the zero-state transfer from that rate to the concentration in tank two. Show which pole expresses conservation.
Q3-064 A tracer pulse of mass $12$ g is added to initially tracer-free tanks of volumes $2$ L and $4$ L. Compute the uniform concentration in g/L at equilibrium.
Q3-065 If each tank additionally loses tracer mass at rate $\ell V_i c_i$ with the same $\ell>0$, determine when the concentration ratio tends to one for every initial distribution of a fixed positive total mass.
Q3-066 For initially unequal concentrations prove neither concentration crosses the final common value in finite time. Include the ordering when tank one starts more concentrated.
Q3-067 Derive the time-dependent tracer mass in tank two after an instantaneous dose $M$ into tank one from an initially tracer-free condition. Verify both initial slope and ultimate partition.
Q3-068 With known volumes choose the unique recirculation rate giving a prescribed half-mixing time $H>0$, defined by halving any nonzero concentration difference.
Q3-069 If the flow direction labels on both recirculation pipes are exchanged while the common rate remains equal, can a concentration experiment distinguish that relabeling? Justify using the two mass balances.
Q3-070 A proportional sink in tank one removes tracer at mass rate $h c_1$ with $h>0$. Determine whether all initial concentration deviations decay to zero and show how the former conservation pole moves off the origin.

SETUP: The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.
Q3-071 Choose the unique real gains for unit DC tracking and prescribed closed-loop pole $-p$, $p>0$. Explain which constraint fixes each gain.
Q3-072 Suppose $k_r$ is fixed and the feedback coefficient must satisfy $k_y\ge0$. Determine all desired positive DC command gains $g$ that can be obtained with a strictly stable pole, treating either sign of $k_r$.
Q3-073 If a constant disturbance enters before the plant, derive the steady-state disturbance-to-actuator and disturbance-to-output gains for a strictly stable loop. Explain their force balance.
Q3-074 Can real constant gains enforce exact command tracking at a nonzero sinusoidal frequency, with equality of both phase and magnitude, while keeping the pole stable?
Q3-075 Allow the reference path $k_r+k_d s$ only for differentiable references starting at zero. Design this path for identically zero tracking error at all times with a specified stabilizing $k_y$. Prove uniqueness.
Q3-076 For a unit step with $k_r=a+k_y>0$ compute the integral of squared tracking error. Explain how requiring nonnegative $k_y$ bounds the attainable integral.
Q3-077 Set $a=2$ and $k_y=3$. Choose $k_r$ so that a constant command of 2 produces a steady output of 6.
Q3-078 Prove that a change of command gain alone can move no disturbance-response pole and cannot alter the free response to a nonzero initial plant-state displacement at zero command.
Q3-079 If noiseless measurements give only the closed-loop command transfer, with both plant parameter and feedback gain unknown, decide whether $a$ and $k_y$ are separately identifiable when $k_r\ne0$.
Q3-080 Add a reference ramp with unit slope and choose stabilizing gains giving unit DC tracking. Derive the persistent ramp lag and relate it to the first moment of the command impulse response.

SETUP: A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.
Q3-081 Starting with $v_0>0$, characterize the distances to a wall for which maximum braking can prevent penetration, allowing contact at zero speed. Assume forward motion until stopping.
Q3-082 For a rest-to-rest displacement $D>0$ in minimum time, derive the switching instant and prove global optimality without assuming bang-bang control in advance.
Q3-083 At fixed horizon $T$ starting at rest and imposing final signed velocity $V=AT$, determine the only feasible position displacement and explain why the velocity constraint removes all freedom.
Q3-084 Starting from zero position and velocity, at a fixed horizon $T>0$ derive the support function of the endpoint set in direction $(p,q)$. Exhibit a maximizing acceleration for every real direction.
Q3-085 Prove the fixed-time endpoint set from rest is centrally symmetric and convex even when the control can switch arbitrarily often. Explain separately which input property gives each conclusion.
Q3-086 The cart starts at rest with $A=3$. It accelerates at $+A$ for two seconds and then coasts for one second. Find the displacement during the coasting interval, taking position in meters and time in seconds.
Q3-087 Ignoring a terminal position constraint, design the unique constant acceleration reaching prescribed signed velocity $V$ from $v_0$ in fixed time $T>0$. Determine when this also minimizes $\int_0^T u(t)^2\,dt$ among all feasible inputs.
Q3-088 For which time scales $h>0$ is exact tracking from compatible initial conditions possible for the rescaled trajectory $x_d(t)=X(t/h)$ of a fixed twice continuously differentiable rest-to-rest path? Give a necessary and sufficient condition using $M=\sup|X''|<\infty$.
Q3-089 A known constant opposing acceleration $d$ is added so $\dot v=u-d$. Derive the translation of the entire fixed-time endpoint set from initial rest relative to the nominal set.
Q3-090 Starting at rest prove that returning to the original position with nonnegative velocity throughout forces the stationary trajectory, even if the final speed was unspecified.

SETUP: The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.
Q3-091 Derive the autonomous scalar estimation-error equation using $e=h-x$. For $l>a$ compute the exact limiting bias in the estimate.
Q3-092 Determine all real $k,l$ yielding exponential decay of every bias-free plant and observer initial condition. Prove necessity even when the two assigned rates coincide.
Q3-093 Assign desired error decay $p>0$ and state-feedback decay $q>0$, then derive the unique gains and decide when the observer injection vanishes.
Q3-094 With known input and exact continuous measurement, is the constant bias observable as an augmented state? Characterize precisely the exceptional plant parameter.
Q3-095 Under bias-free stable gains and nonzero initial estimation error derive the forced component of plant state when both diagonal rates equal $-p$. Explain the polynomial factor.
Q3-096 Prove that the closed-loop bias-free pole assignment depends on the sign of the estimation-error convention only through an off-diagonal sign.
Q3-097 Let $x(0)=h(0)=0$, $l=4$ and $d=-2$. What is the initial rate of change of the observer state?
Q3-098 When the initial estimate equals the true state and a sensor bias steps from zero to $d$, compute the instantaneous right derivative of estimation error $h-x$ and determine whether a state jump occurs.
Q3-099 Add a known bias estimate $\hat d$ to the observer by replacing the innovation with $y-h-\hat d$. Assume $l>a$ and $l\ne0$. For a given bias $d$, determine which $\hat d$ eliminates the steady estimation error $h-x$, and derive that error for a calibration excess $\delta=\hat d-d$.
Q3-100 If the input channel used by the observer is omitted while the true plant receives a known constant nonzero command, is the bias-free error guaranteed to decay to zero even for $l>a$? Replace the feedback control law by the stated open-loop constant command for this experiment.

SETUP: Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.
Q3-101 Derive the leading low-frequency discrepancy from an ideal delay of $\alpha$ samples. Include the first nonzero order and coefficient in the interpolator transfer minus the ideal-delay transfer, using $z=e^{j\omega}$.
Q3-102 For which interpolation weights is the inverse causal and BIBO stable? Distinguish the borderline from an unstable causal inverse.
Q3-103 Prove that complementary weights $\alpha$ and $1-\alpha$ have identical magnitude response but possibly different phase. Establish when the two full transfers agree.
Q3-104 Determine the minimum magnitude of the transfer over all frequencies and the unique weight producing a complete notch.
Q3-105 Design two identical cascaded interpolation stages giving prescribed low-frequency total group delay $d$. State feasible $d$ and compare their Nyquist magnitude with a perfect delay.
Q3-106 For a two-sided affine input $u_k=mk+b$, is the output identical to evaluating that affine function at $k-\alpha$? Does the same hold for $u_k=k^2$?
Q3-107 Derive the explicit impulse sequence of $n$ cascaded stages for any positive integer $n$. Identify its temporal centroid and variance.
Q3-108 Choose the interpolation weight so that the older sample contributes three times the coefficient of the current sample.
Q3-109 If the input is an arbitrary monotonically nondecreasing two-sided sequence, can the interpolated output exceed the current input or fall below the previous sample? Prove both bounds.
Q3-110 Add a parallel one-step first-difference path $d(u_k-u_{k-1})$. Find the unique $d$ that makes the composite map a pure one-sample delay for every input.

SETUP: Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.
Q3-111 Given a known initial state $v$, characterize the earliest nonnegative sample when its free state has vanished forever. Distinguish it from the nilpotency index of the matrix.
Q3-112 Derive the complete forced-state expression at sample $k\ge n$ and decide how many past inputs can influence it.
Q3-113 For zero commanded input and any initial state, show that adding the constant vector $d$ to the state update each step yields an exactly attained constant equilibrium after finitely many steps, not just asymptotic convergence.
Q3-114 Can every deadbeat discrete realization be obtained by exact zero-order-hold sampling of a real finite-dimensional continuous realization of the same dimension with identical full-state sample update?
Q3-115 Derive the exact number of nonzero eigenvalues of $I+F$ counted with algebraic multiplicity and compute its determinant for dimension $m$.
Q3-116 Suppose an implementation adds a scalar state leakage $\epsilon I$. Characterize strict Schur stability and exact finite settling separately for real $\epsilon$.
Q3-117 Derive the accumulated quadratic state cost for free motion with symmetric $Q\succeq0$ as a finite matrix expression. Prove uniqueness of the corresponding discrete Lyapunov solution.
Q3-118 If only the output becomes zero after one sample for every free initial condition, must the full state be dead after one sample? Give an explicit observable or unobservable witness as appropriate.
Q3-119 Could a nonzero state be a fixed point of the unforced update $x_{k+1}=Fx_k$? Justify your decision using $F^n=0$.
Q3-120 Prove that any polynomial in $F$ with nonzero constant coefficient is invertible. Give a finite computational formula requiring no eigenvectors.

SETUP: Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.
Q3-121 Prove the reciprocal pairing of roots with multiplicity and decide whether a finite gain can place a pole at zero.
Q3-122 Can any gain make this fourth-order system strictly Schur stable? Give a proof that also covers repeated roots.
Q3-123 Reduce the root-locus equation to a quadratic in $w=z+1/z$ and derive a reconstruction of the complete four-root multiset.
Q3-124 Characterize all gains for which every pole lies on the unit circle, allowing multiplicity. State the criterion using the two roots of the quadratic obtained by setting $w=z+1/z$.
Q3-125 Choose a gain placing a pole at $z=-1$ and determine the multiplicity of this pole as a function of $a$.
Q3-126 Take $a=1$. At what gain is $z=-2$ a closed-loop pole? Verify by substitution.
Q3-127 A single measured positive real pole exceeds one. Must there be a positive real pole inside the unit circle at the same gain? Prove your answer and determine it from the measurement.
Q3-128 At a simple root away from $z=\pm1$, derive $dz/dK$ using $w=z+1/z$ and $w^2+aw+K-2=0$. Identify both algebraic mechanisms by which the sensitivity formula becomes singular.
Q3-129 For fixed $a=0$ characterize gains giving four distinct purely imaginary poles, and show why the endpoints cannot be included.
Q3-130 Given a desired nonreal unit pole $z=e^{j\theta}$ and a specified second unit pole $e^{j\psi}$ with distinct cosines, design both $a,K$. Prove uniqueness.

SETUP: Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.
Q3-131 Find the damping range for which the largest frequency magnitude occurs strictly away from DC. Prove the equality case.
Q3-132 Derive the frequency of quadrature, meaning purely negative imaginary response, and explain why it is independent of damping.
Q3-133 A measured magnitude at quadrature is $M$. Design the unique underdamped sensor matching it and give the exact feasible range of $M$.
Q3-134 Derive the first nonconstant term of the unwrapped phase near DC and relate its coefficient to the zero-frequency group delay.
Q3-135 Show that the two squared frequencies giving a specified common gain have a sum independent of that gain, whenever two distinct positive solutions exist.
Q3-136 Does a nonmonotone magnitude necessarily imply a nonmonotone unwrapped phase for this family? Derive a phase derivative to decide.
Q3-137 Derive the exact frequency at which magnitude first falls to half the DC magnitude, allowing a resonant peak before the crossing.
Q3-138 With $\zeta=1/4$, find the magnitude at angular frequency one. Show the complex denominator at that frequency.
Q3-139 From a single exact complex response at a known frequency $w>0$, decide whether a candidate measured value $g\ne0$ is compatible with this family and whether damping is uniquely identified.
Q3-140 Prove the identity relating gain at reciprocal frequencies $w$ and $1/w$, and determine whether a finite positive frequency distinct from one can give equal gains.

SETUP: Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.
Q3-141 Derive the unique angular frequency giving maximal phase lead, and prove it is not changed by the gain.
Q3-142 Given a target peak frequency $w$ and peak phase $0<\phi<\pi/2$, choose the unique pole and zero locations.
Q3-143 Compute the magnitude at the peak-phase frequency and prove it is the geometric mean of the limiting magnitudes.
Q3-144 For a target magnitude $m$ find the precise range in which a unique finite positive crossing occurs, and derive the crossing frequency.
Q3-145 Set $z=2$ and $p=10$. Choose $K$ to make the high-frequency gain equal to one.
Q3-146 Derive the direct feedthrough and the signed area of the strictly proper remainder of the impulse response.
Q3-147 Can a cascade of two identical such sections ever achieve a finite positive frequency at which the complex response lies on the strictly negative real axis? Prove the answer without a Nyquist plot.
Q3-148 Normalize the gain so the maximum absolute logarithmic magnitude deviation from unity over all frequencies is minimized. Prove uniqueness.
Q3-149 Determine the set of frequencies with phase at least half its peak, expressed as roots of a quadratic interval. Explain why both roots are positive.
Q3-150 Prove that interchanging the pole and zero, with unchanged gain, reverses the phase and preserves the product of the old and new magnitudes at every frequency.

SETUP: At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.
Q3-151 Derive exact real parts and imaginary parts of both sensitivity values and prove their imaginary parts cancel.
Q3-152 Find every phase margin giving $|S|\le M$ for a prescribed $M>0$. Treat infeasible endpoint cases.
Q3-153 Design the smallest additive complex loop perturbation in magnitude that makes the return difference zero. Give its direction, magnitude and uniqueness.
Q3-154 If only $|S|=|T|$ is measured at an arbitrary finite loop value with nonzero return difference, does that certify unit loop magnitude? Explain any possible zero exception.
Q3-155 For an additional real positive loop multiplier $k$ derive the value minimizing $|1+kL|$ over $k\ge0$, allowing the endpoint.
Q3-156 Prove that a lower bound on the distance at this single crossover does not bound the peak sensitivity over all frequencies using crossover information alone. Allow proper real-rational loops whose closed-loop internal maps are stable. The open-loop transfer may have unstable poles.
Q3-157 A multiplicative uncertainty obeys $|\Delta|\le r$. Find all nonnegative radii guaranteeing the perturbed point $L(1+\Delta)$ never equals minus one, and exhibit the boundary perturbation.
Q3-158 Determine the signed derivative at $k=1$ of $\log|kL/(1+kL)|$ with respect to $\log k$. Explain its independence of phase margin.
Q3-159 Can the arguments of $S$ and $T$ be equal at this crossover? Decide for the stated range of $\phi$ using a branch-independent criterion.
Q3-160 At $\phi=\pi/2$, insert a phase-only actuator factor $e^{j\beta}$. Find the smallest nonnegative $\beta$ that puts the modified loop value on the positive real axis.

SETUP: Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.
Q3-161 Derive the exact on-time and off-time of a cycle and prove both crossings occur in finite time.
Q3-162 Holding the upper threshold fixed, find the admissible lower thresholds giving duty cycle one half. Establish existence or absence from the parameter inequalities.
Q3-163 Derive a balance identity for the time-average temperature in terms of duty cycle and the two equilibria. Prove it without integrating either exponential explicitly.
Q3-164 If both equilibrium temperatures and both thresholds are shifted by the same constant, can threshold crossing times identify that shift? Determine which signals change.
Q3-165 Derive the period sensitivity to the upper threshold with the lower threshold and equilibria fixed. Determine its sign and its behavior near the upper heating equilibrium.
Q3-166 Design the upper threshold to achieve a prescribed heating time $\tau>0$ with lower threshold fixed. Prove uniqueness and feasibility.
Q3-167 Take $a=2$, $X_H=9$, and $L=5$. Compute the temperature slope immediately after the heater switches on at the lower threshold.
Q3-168 If the upper threshold is moved exactly to $X_H$, does the relay complete another cycle in finite time? Analyze the first event rather than extrapolating the finite-band period formula.
Q3-169 With a common additive temperature-sensor bias $b$, the physical thresholds become $L-b,H-b$. Find the exact biases preserving finite cycling in both directions.
Q3-170 Prove that changing only the common rate $a$ rescales the period but leaves the duty cycle and the cycle-average temperature unchanged.

SETUP: A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.
Q3-171 Derive the spacing of consecutive displacement zeros and show why it identifies the damped frequency independently of phase.
Q3-172 Given two successive positive local maxima at times separated by $T$ and amplitudes $A_1>A_2>0$, reconstruct both physical ODE coefficients uniquely.
Q3-173 If only the zero-crossing times for all future time are available and the initial state is unknown, is the damping rate identifiable? Provide a family of indistinguishable motions.
Q3-174 Derive the amplitude envelope constant $R$ from $x(0),\dot x(0)$ and identify the phase-space quadratic whose square root is $R$.
Q3-175 Show that the quadratic $W=x^2+(\dot x+\sigma x)^2/\omega^2$ decays exactly exponentially rather than merely monotonically. Give its rate.
Q3-176 A trajectory starts at $x(0)=0,\dot x(0)>0$. Find the first positive maximum time and compare it with one quarter of the damped oscillation period.
Q3-177 Find all positive observation times $T$ for which displacement depends only on initial displacement and is independent of initial velocity.
Q3-178 If a trajectory has nonzero displacement and zero acceleration at a time instant, determine whether its velocity must have the same sign as its displacement. Prove the decision.
Q3-179 Take $\sigma=2,\omega=3,x(0)=1$ and $\dot x(0)=-1$. Find the initial acceleration.
Q3-180 Choose the unique initial velocity producing zero displacement at a prescribed $T>0$ from given $x_0$, assuming $\sin\omega T\ne0$. Determine the formula and explain the exclusion.

SETUP: A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.
Q3-181 Give the exact condition for uniqueness of all entries of $[A\ B]$ assuming a consistent record. Prove necessity constructively.
Q3-182 Derive a data consistency test that applies even when uniqueness fails. Express it as a condition on linear relations among the observed experiments.
Q3-183 Only closed-loop data under a fixed known gain $u=Kx$ are collected. Even if the observed states span the whole state space, can they separate $A$ from $B$?
Q3-184 If arbitrary initial states and inputs may be chosen independently for one-step experiments, find the minimum number of experiments needed to identify $A,B$ of dimensions $n\times n,n\times m$. Give one design attaining that number and prove minimality.
Q3-185 Even when the complete model is ambiguous, characterize the new state-input pairs whose successor the data fix uniquely. Give the prediction rule.
Q3-186 With state dimension $n$ and stacked data matrix of rank $r$, compute the dimension of the affine family of compatible models, for input dimension $m$.
Q3-187 Prove that reordering experiments or multiplying the experiment columns on the right by an invertible mixing matrix preserves the entire model solution set.
Q3-188 Suppose $Z$ is square invertible and only the measured successor matrix is perturbed from $X_+$ to $X_++E$. Derive a sharp bound for the induced matrix 2-norm of the identification error when $\|E\|_2\le\epsilon$.
Q3-189 With noiseless full-row-rank data, does duplicating one experiment change either the exact identified model or its consistency? Prove it without counting equations only.
Q3-190 In a scalar experiment every applied input is zero. Can the records identify the scalar input coefficient $B$, even when $A$ is known?

SETUP: Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.
Q3-191 Can a causal compensator make the output equal an undelayed first-order target $1/(s+b)$ for every command, $b>0$? Prove the answer from the support of a step response.
Q3-192 Design the exact stable proper compensator to realize target $e^{-Ds}/(s+b)$ with $D\ge\tau,b>0$. Prove uniqueness as a transfer.
Q3-193 A command is available $h$ seconds in advance. Find the least preview horizon permitting exact tracking of the undelayed command transfer $1/(s+b)$ for a given $b>0$; justify necessity for arbitrary future commands.
Q3-194 A compensator designed for assumed delay $\hat\tau$ realizes a target delay $D\ge\hat\tau$ on the nominal plant. Derive the actual command delay and the unwrapped actual-minus-target phase error at angular frequency $w$, taking zero error at DC, if only the true delay differs.
Q3-195 Prove that no single fixed nonzero feedforward transfer can realize the same nonzero command map for two distinct plant delays, even if the common target may include arbitrarily large delay.
Q3-196 For an uncompensated unit step, compute the unique time at which the output reaches fraction $q\in(0,1)$ of its final value. Separate transport and dynamic contributions.
Q3-197 For the uncompensated plant derive the phase delay and group delay separately at $w>0$ using unwrapped phase. Explain their distinct high-frequency corrections.
Q3-198 A design tolerates at most $\epsilon$ radians of unwrapped phase error over $0\le w\le W$ with $W>0$. Find the full admissible interval for delay estimation error and prove sharpness.
Q3-199 Does exact knowledge of the entire plant frequency magnitude suffice to distinguish a pure transport delay from additional stable lag in this specified first-order family? Determine exactly what can be identified.
Q3-200 Take $a=4$. A unit step is applied directly to the resting plant. Find the output one second after the transport delay has elapsed.

SETUP: A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.
Q3-201 Derive the transfer from measured signal to reported signal and determine what portion of an instantaneous jump appears at the output.
Q3-202 Can an unknown constant measurement offset be separated from an unknown constant physical signal using only the steady reported signal? Prove the decision for all offset magnitudes.
Q3-203 Starting from $h(0)=0$, for a step at zero of unknown amplitude $|A|\le M$, determine all $T>0$ guaranteeing $|z(t)|\le\delta$ for every $t\ge t_0>0$, assuming $0<\delta<M$.
Q3-204 Choose the unique initialization of $h$ that eliminates the startup pulse when the sensor already reads a known constant $Y$. Explain why the zero-state convention would generally fail.
Q3-205 Prove that with a differentiable sensor signal the filter can be interpreted as a low-pass estimator of its derivative, including the necessary initial condition for exact equivalence.
Q3-206 For a permanent ramp $y(t)=mt$ from zero determine the eventual washout output and compare it with the response to a permanent bias.
Q3-207 Show that the signed integral of the reported signal over any finite interval can be computed exactly from just the two filter-state endpoints. Explain when the integral is zero.
Q3-208 Can an exact stable proper filter driven by $z$ reconstruct every zero-state sensor input $y$? Establish the obstruction using both the transfer and a step experiment.
Q3-209 Combine the raw sensor and the reported signal as $w=y-kz$. Determine the unique $k$ that eliminates direct feedthrough and derive the resulting transfer.
Q3-210 Starting at $h(0)=0$, apply a constant sensor reading of 8. What does the washout channel report after one time constant?

SETUP: Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.
Q3-211 Derive the exact power balance and prove Lyapunov stability of the origin for arbitrary skew interconnection.
Q3-212 Give a necessary and sufficient condition for convergence of every state to the origin when $R$ is singular, expressed through the largest $J$-invariant subspace in $\ker R$.
Q3-213 If $R\succeq rI$ with $r>0$, give the sharp norm-decay bound uniform over every compatible $J,R$ and show attainability.
Q3-214 Does a zero eigenvalue of $R$ by itself imply a zero or imaginary-axis pole of $J-R$? Provide a two-state counterexample.
Q3-215 For a complex eigenpair $(J-R)v=\lambda v$ derive an exact expression for $\Re\lambda$ and show that any imaginary-axis eigenvector is annihilated by $R$.
Q3-216 Add isotropic damping $u=-dx$ with $d\ge0$ to guarantee $\dot V\le-2\alpha V$ for every state and prescribed $\alpha>0$. Find the least such $d$ for known $R$.
Q3-217 Derive the volume contraction factor for the linear flow from time zero to $t$ and decide whether the skew term affects it.
Q3-218 At an instant when $x=(1,2)^T$ and $R=\operatorname{diag}(3,1)$, find the instantaneous energy dissipation rate $-\dot V$.
Q3-219 Is the Euclidean norm of the free flow monotone for every state even if $J$ and $R$ do not commute? Decide without factoring the exponential.
Q3-220 Characterize the initial states for which no energy is dissipated at any time using a finite stack of matrix equations, for state dimension $n$.

SETUP: Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.
Q3-221 At a real right-half-plane plant zero $z$ prove the interpolation conditions for both $S$ and $T$. Explain why internal stability prevents engineering around them by a controller pole there.
Q3-222 At a real unstable plant pole $p$ derive $T(p)$ and the order of the zero in $S$ when the controller is finite and nonzero there.
Q3-223 Can a stable closed loop with a positive real plant zero have a nonzero command impulse response that is everywhere nonnegative? Assume $T$ is strictly proper.
Q3-224 Let the closed-loop command step settle at one. With a positive real plant zero $z$, prove that the command step itself must become negative somewhere if it is continuous.
Q3-225 A candidate stable rational target $F$ is prescribed for the command map. Give the necessary finite-point tests at each real right-half-plane plant pole and zero, and show by a relative-degree counterexample that such tests alone need not suffice for a proper controller.
Q3-226 For positive distinct real $p,z$ and chosen $a>0$, find the unique target of form $F(s)=k(s-z)/(s+a)^2$ satisfying the unstable-pole interpolation condition at $p$. Determine the sign of its gain coefficient.
Q3-227 A stable sensitivity has $S(z)=1$ for real $z>0$. Give a sharp universal lower bound on $\sup_\omega |S(j\omega)|$ using only that interpolation and bounded rationality.
Q3-228 A loop has $P(0)C(0)=19$. For a resting unit command step, compute the steady tracking error in unity feedback.
Q3-229 If a strictly proper plant has a finite controller gain at infinity, can the complementary sensitivity approach a nonzero constant at arbitrarily high frequencies? Prove the high-frequency pair of limits.
Q3-230 For this hypothetical, drop the assumptions of internal stability and no unstable cancellations. Suppose a controller zero cancels an unstable plant pole in the loop product. Derive the transfer from an additive plant-input disturbance to the plant output and decide whether that pole survives. Assume the remaining return difference is finite and nonzero there.

SETUP: A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.
Q3-231 Derive the transfer and show that its apparent origin pole is removable. Derive its first-order low-frequency approximation.
Q3-232 Find every positive angular frequency completely rejected and decide whether the harmonic at zero frequency belongs to the same null set.
Q3-233 Derive the earliest time at which the resting step reaches exactly its final value and remains there. Explain why an exponential approximation cannot give this exact finite settling time.
Q3-234 Can the complete two-sided input be recovered from this sensor even if nonlinear offline reconstruction is allowed and the input is merely assumed bounded? Exhibit indistinguishable bounded inputs.
Q3-235 Derive the impulse response of two identical moving-average sensors cascaded and locate its peak. Give its support and normalization.
Q3-236 Choose the smallest window length rejecting two specified sinusoidal frequencies $w_1,w_2>0$ with ratio $w_1/w_2=m/n$ in lowest positive integers. Prove minimality.
Q3-237 A two-sided ramp has $u(t)=2t+1$. For window length $T=4$, what reading does the moving-average sensor return at $t=5$?
Q3-238 For real inputs with Lipschitz constant at most $L$, find the sharp upper bound on the instantaneous error between the raw input and the sensor average.
Q3-239 Derive an exact differential equation for the output involving only the current and delayed inputs. Explain the extra initial datum required if that differential equation is used as a realization.
Q3-240 Can an exactly rectangular pulse of width $T$ at the input produce an exactly rectangular pulse at the output of one such sensor? For a positive pulse from rest derive the shape and decide.

SETUP: Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.
Q3-241 Derive the characteristic polynomial of $A_k$ in terms of the original characteristic polynomial and an adjugate, valid even at eigenvalues of $A$.
Q3-242 If a right eigenvector $v$ of $A$ is invisible to the sensor, can any gain move that particular eigenpair? Prove the precise invariant statement.
Q3-243 For a prescribed real $s_0$ outside the spectrum of $A$, determine exactly when a real gain makes $s_0$ a closed-loop eigenvalue. Derive every such gain.
Q3-244 Compute the exact slope of the sum of all eigenvalues with respect to $k$, counting multiplicity. Explain why individual crossings do not affect it.
Q3-245 For a simple eigenvalue $\lambda$ with left vector $w^*$ and right vector $v$, derive its derivative at zero gain. Identify when the first-order shift vanishes.
Q3-246 Assume $A$ invertible and $g=c^TA^{-1}b\ne0$. Choose the unique gain making $A_k$ singular and construct a corresponding nonzero eigenvector.
Q3-247 If $A$ is symmetric and $c=b$, prove the largest eigenvalue is a convex nondecreasing function of $k$. Explain why this proof does not assume simple eigenvalues.
Q3-248 In the symmetric case $c=b\ne0$ with $A$ negative definite, determine exactly which gains preserve negative definiteness.
Q3-249 For two gains $k_1,k_2$ and a complex $s$ outside both spectra, factor the difference of their resolvents. Use this to bound its rank.
Q3-250 In two dimensions let $b=(1,0)^T$ and $c=(0,1)^T$. Which entries of $A$ can this static output injection change?

SETUP: Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.
Q3-251 Find the zero positions for which a nonzero gain can produce a repeated real pole. Distinguish an isolated tangency from crossing at a fixed pole.
Q3-252 For $z>2$ derive the exact circle containing the nonreal part of the locus and give its center and radius.
Q3-253 Choose $K,z>0$ uniquely to realize the specified poles $-\sigma\pm j\omega$ for given $\sigma,\omega>0$, or prove infeasibility.
Q3-254 For $0<z<2$ prove that increasing gain can never create an underdamped pair, even if the damping-ratio minimum occurs at finite gain. Find the minimum ratio.
Q3-255 For $z\ne2$ derive the leading displacement about the finite high-gain limiting pole and decide from which real side it is approached.
Q3-256 For which value of $z$ can a pole remain fixed for every nonnegative gain, and which common factor cancels in the positive-gain command map $K(s+z)/[s(s+2)+K(s+z)]$?
Q3-257 Set $z=3$ and $K=4$. Find the sum of the two closed-loop poles, counting multiplicity.
Q3-258 At gain zero compute the signed initial velocities of both root branches. Establish when they start by moving in the same direction.
Q3-259 If only an unordered pair of measured poles at one known positive gain is available, prove a necessary and sufficient test of consistency with a real positive $z$ and recover it.
Q3-260 Suppose the zero location fluctuates slightly at fixed gain. Derive the sensitivity of each simple pole to $z$ and explain why the sum of these sensitivities vanishes.

SETUP: A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.
Q3-261 Derive the exact locus of every branch and prove each branch is a straight ray at all finite positive gains.
Q3-262 Find the full stability interval and the first crossing frequency. Justify which pair reaches the imaginary axis first.
Q3-263 Can two different positive gains give the same damping angle as measured from the origin for a fixed nonreal branch? Prove the answer, disregarding only the choice of continuous phase branch.
Q3-264 Compute the minimum distance between distinct poles and prove which pairs attain it for every gain.
Q3-265 Choose the unique gain maximizing separation between nearest poles subject to every real part being at most $-\eta$, where $0<\eta<a$.
Q3-266 Derive the exact sum of the centered pole powers $\sum_m(s_m+a)^q$ for all positive integers $q$. Identify the role of divisibility.
Q3-267 Can a positive gain give a repeated root or a pole exactly at the center of the cloud? Prove both decisions directly from the polynomial.
Q3-268 A gain is known only within the closed interval $[K_1,K_2]$ with $0<K_1\le K_2$. Give an exact test for all possible poles to lie inside the disk $|s+a|<R$ and to remain strictly stable.
Q3-269 For $n=3$ and $K=8$, find the distance of every pole from the point $-a$ in the complex plane.
Q3-270 Show that a measured distance to the center identifies gain but cannot identify branch index, and determine the extra angular datum required.

SETUP: For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.
Q3-271 Derive the entire internal pole multiset and identify which modes have zero residue in the reduced command transfer regardless of gain. Treat coincident poles by comparing multiplicities.
Q3-272 Determine all gains at which a moving pole meets the fixed pole and classify when this meeting can be triple.
Q3-273 Can the reduced command step response distinguish two different positive values of $c$ at one or many positive gains? Prove the conclusion for all inputs applied from rest.
Q3-274 For prescribed decay margin $\alpha>0$ find every positive gain ensuring that all internal modes have real part below $-\alpha$. Identify all necessary restrictions independent of gain.
Q3-275 Find the positive-gain interval producing two distinct negative real moving poles and derive the boundary gain separating repeated from nonreal moving poles, if such a positive boundary exists.
Q3-276 For desired oscillation frequency $w>0$ choose the unique positive gain producing moving poles with imaginary parts $\pm w$, or establish infeasibility.
Q3-277 Show that the sum of the reciprocals of all internal poles differs from that for the command poles by an invariant offset, and derive both expressions.
Q3-278 Compute the static closed-loop command gain and its derivative with respect to gain. Decide whether its limiting value is ever achieved at finite positive gain.
Q3-279 Suppose the fixed mode is excited by an initial condition and is measured through an auxiliary output independently of the commanded channel. Will a transfer-only minimal realization necessarily reproduce that output experiment? Justify the decision.
Q3-280 For $a=1,b=5,K=4,c=2$, a unit command step is applied from rest. Find the initial right-hand output acceleration.

SETUP: Two insulated bodies have heat capacities $c_1,c_2>0$ and exchange heat at rate $k(T_1-T_2)$, $k>0$, from body 1 to body 2. A heater supplies power $u$ to body 1. All temperatures are deviations from a common reference.
Q3-281 Derive an exact scalar model for the capacity-weighted mean temperature, and prove whether the internal conductance can enter this model.
Q3-282 Characterize all linear combinations of the two temperatures that remain constant for every unforced initial condition.
Q3-283 With unknown initial temperatures and no heater input, decide whether observing only the difference for all positive time identifies the initial stored heat.
Q3-284 For a constant positive heater power, derive the long-time temperature difference and the common asymptotic warming rate.
Q3-285 A second heater may apply signed power to body 2. Find the unique pair of powers enforcing a prescribed rates $v=d[(c_1T_1+c_2T_2)/(c_1+c_2)]/dt$ and $w=d(T_1-T_2)/dt$ at a given temperature pair.

SETUP: A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.
Q3-286 Derive the small-signal time constant as a function of a positive steady inflow and show how it scales when that inflow doubles.
Q3-287 With known $A$ but unknown $b,\alpha$, decide whether the entire steady sensor-versus-flow curve identifies both unknowns. Prove the decision by characterizing the ambiguity.
Q3-288 Design the unique positive inflow for steady sensor reading $Y>0$, and establish local asymptotic stability with this inflow held fixed.
Q3-289 Starting from $h_0>0$ and shutting off the inflow, find the first time the tank reaches zero. Explain why extrapolating the positive-level solution beyond this time is invalid.
Q3-290 Prove that scaling the height coordinate by a positive factor preserves the input-output model if the parameters transform appropriately. Determine all parameter changes induced by $h'=\lambda h$ with the same physical inflow and sensor reading.

SETUP: A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.
Q3-291 From rest derive the load-torque-to-current transfer at fixed zero voltage and justify the sign of its DC gain.
Q3-292 For unforced motion characterize all positive weights $a,d$ making the cross term vanish from the derivative of $(aLi^2+dJ\omega^2)/2$. Use the result to establish stability.
Q3-293 Does neglecting armature inductance preserve the exact stationary torque-speed relation for every constant voltage and load? Derive that relation and decide.
Q3-294 With constant load $\tau_0$, design the unique open-loop voltage yielding a prescribed twice differentiable speed trajectory, assuming compatible initial conditions. Explain the regularity requirement.
Q3-295 At a constant-voltage step from an initially resting unpowered motor with zero load, derive the first nonzero speed Taylor term for step amplitude $V\ne0$.

SETUP: Masses $m_1,m_2>0$ with positions $x_1,x_2$ are connected only by a spring of stiffness $k>0$ and a viscous element of coefficient $b>0$ in parallel. The positions are displacements from an unstretched reference configuration. External forces $u_1,u_2$ act in the positive coordinate direction on the respective masses.
Q3-296 Determine the unique force split that accelerates the center of mass at prescribed rate $a$ while contributing zero external forcing to the relative-acceleration equation.
Q3-297 For equal and opposite external forces $u_1=f,u_2=-f$, derive the zero-state relative compliance $(X_1-X_2)/F$ and identify its static limit.
Q3-298 Do all unforced initial conditions approach a pair of finite positions? Determine the necessary and sufficient condition on the initial velocities.
Q3-299 Derive the total viscous energy loss from unforced initial positions and velocities after subtracting all kinetic energy that remains indefinitely.
Q3-300 Show how two force sensors measuring only equal-and-opposite spring and damper reactions together can recover relative velocity and displacement if the two elements are instrumented separately. State the ambiguity for absolute positions.

SETUP: Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.
Q3-301 Determine the unique positive frequency of smallest gain and its exact value. Prove global minimality.
Q3-302 For $\eta/\zeta<m<1$ determine the product of the two frequencies at which magnitude equals $m$. Explain why two distinct frequencies exist.
Q3-303 Derive the exact width between the two crossings of a specified magnitude $m$ satisfying $\eta/\zeta<m<1$, in rad/s rather than logarithmic units.
Q3-304 Given center frequency $w$, center magnitude $h=|H(jw)|\in(0,1)$ and the difference $W>0$ in rad/s between the two positive frequencies at magnitude $m$, where $h<m<1$, determine the unique damping pair.
Q3-305 Prove that the response at the notch center is real and positive and that its phase changes sign through that point.
Q3-306 Can this stable filter exactly eliminate a nonzero sustained sinusoid anywhere on the real frequency axis? Compare a positive-depth notch to a complete transmission zero.
Q3-307 Derive the signed impulse area of the strictly proper part after removing the direct term. Explain why it vanishes despite nonzero transient response.
Q3-308 For which parameter choices does the rational inverse remain stable, and can it be realized properly without adding poles? Derive its peak gain.
Q3-309 Design a postfilter of the same notch form, permitting positive damping ratios in either order, to remove all frequency distortion exactly. Find the unique inverse transfer.
Q3-310 Set $\eta=0.1,\zeta=0.5$. Express the magnitude at the notch center in decibels.

SETUP: Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.
Q3-311 Derive a partial-fraction representation of $J$ and determine how repeated roots appear in it.
Q3-312 Derive the high-frequency limit of $sJ(s)$ and determine exactly which plant degree information that one scalar identifies.
Q3-313 If two nonzero reduced plants have identical $J$, must they have the same transfer? Characterize all ambiguity and prove sufficiency.
Q3-314 A candidate $J$ is strictly proper rational with simple poles and no polynomial part. Give necessary and sufficient residue conditions for it to arise from some real-rational plant, assuming conjugate-symmetric pole data.
Q3-315 Show how series connection combines the two logarithmic derivatives even when an exact pole-zero cancellation occurs between factors.
Q3-316 Derive the local magnitude slope $d\log|G(j\omega)|/d\log\omega$ using $J$, excluding axis poles and zeros. Justify the real-part operation.
Q3-317 At a real point $x$ where $G(x)\ne0$ is finite, derive the fractional first-order change in gain from a small real shift $x\mapsto x+h$. Explain when the linear term cancels.
Q3-318 Attach one real zero $-a$ with $a>0$ and no added poles to make $J_{\rm new}(0)=0$. Assume the original plant has no pole or zero at zero. Determine exact feasibility and uniqueness.
Q3-319 If a measured pole of $J$ has residue minus two, decide whether the underlying reduced plant could have only a simple pole there. Explain why a cancelled factor in an unreduced model cannot alter the answer.
Q3-320 Does multiplying $G$ by the nonzero calibration factor $-2$ change its logarithmic derivative at any point where $J$ is defined?

SETUP: Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.
Q3-321 Prove that every nonnegative input produces nonnegative states and output. Supply a matrix-exponential argument.
Q3-322 Determine the sharp induced bounded-input peak gain using only the static response. Explain how a constant input approaches the bound.
Q3-323 Can the output overshoot its own final value after a positive unit step? Decide even if some state coordinates have oscillatory internal modes.
Q3-324 Derive the second raw impulse moment in terms of $A^{-1}$, and prove the sign of the resulting scalar despite alternating signs in the matrix formula.
Q3-325 Give a graph-walk condition for the impulse response to be identically zero, using the directed graph of positive off-diagonal entries and allowing length-zero paths.
Q3-326 Prove that increasing one off-diagonal transfer rate while preserving Hurwitz stability and holding all other entries fixed cannot decrease the DC input-output gain.
Q3-327 A diagonal measurement scaling $y_{\rm new}=\alpha y$ is to give unit step limit. Characterize feasibility with finite positive $\alpha$ and derive the unique value when feasible.
Q3-328 If $0\le u(t)\le U$ and the initial state is zero, find the smallest componentwise constant upper bound valid for every state at every time.
Q3-329 With $b=(2,1)^T$, $c=(1,3)^T$ and a unit input step from rest, compute the initial right derivative of the output.
Q3-330 After a zero-order hold with interval $T>0$ derive the sampled state and input matrices and prove the resulting discrete model remains positive and stable.

SETUP: A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.
Q3-331 Characterize the length-$m$ output records consistent with some initial state and give a residual test using the Moore-Penrose inverse.
Q3-332 Derive the entire affine set of initial states compatible with a consistent record; identify its unique minimum-norm element.
Q3-333 For a given row $l$ determine when $lx_0$ can be reconstructed uniquely even though $x_0$ may be ambiguous. Construct a reconstruction when possible.
Q3-334 Prove that if $\ker O_m=\ker O_{m+1}$ with $m\ge1$, all subsequent observation horizons have the same kernel.
Q3-335 Does multiplying every measurement by a known invertible output calibration change which initial states are distinguishable? Prove your answer for every horizon.
Q3-336 Suppose $O_m$ has full column rank and additive measurement noise has known positive definite covariance $R$. Derive the matrix mapping each stacked measurement $Y$ to the minimizer of $(Y-O_m x)^T R^{-1}(Y-O_m x)$.
Q3-337 Must observability of $(C,A)$ imply observability after keeping only even samples? Give a two-state counterexample or prove the implication.
Q3-338 With measurements available only at indices in a finite specified set $J$, derive the necessary and sufficient condition to predict the output $CA^p x_0$ at a specified future index $p>\max J$ exactly for every state.
Q3-339 Prove that full observability over a horizon implies a strictly positive lower bound for the total output energy on the unit state sphere, and give the sharp bound.
Q3-340 To distinguish two specified states $x_a,x_b$ using one scalar projection of their full records, choose a unit row maximizing the projected record of $x_a$ minus the projected record of $x_b$. Assume the records differ.

SETUP: Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.
Q3-341 With one input column $b$, find the exact condition on its entries for controllability. Identify a triangular matrix certifying it.
Q3-342 With the actuator at coordinate $j$, find the reachable subspace for any positive time and determine its dimension.
Q3-343 For initial condition $e_n$ and no input, compute the leading coefficient of the first-coordinate response after removing $e^{\lambda t}$. Explain why lower powers vanish there.
Q3-344 If an input is injected at the first coordinate only, can full-state feedback move all eigenvalues simultaneously to a distinct prescribed point? Prove your answer.
Q3-345 With input at the last coordinate, design a row $K$ so $u=-Kx$ moves the characteristic polynomial to $(s-\lambda)^n+c$ for given real $c$. Show uniqueness.
Q3-346 Prove that no diagonal change of coordinates can remove every superdiagonal coupling, even when the repeated eigenvalue is negative.
Q3-347 Which output rows $c$ have transfer $c(sI-A)^{-1}e_n$ of relative degree exactly $r$, for prescribed $1\le r\le n$?
Q3-348 With $n=3$, $\lambda=-2$, and no input, start at the third coordinate vector. Find the initial derivative of the second coordinate.
Q3-349 Can the matrix be orthogonally diagonalized over the reals? Decide using an invariant that distinguishes it from any diagonal matrix with the same spectrum.
Q3-350 For an impulse at the last coordinate and measurement at coordinate $i$, derive the ratio of consecutive sensor impulses $g_i(t)/g_{i+1}(t)$ for $i<n,t>0$.

SETUP: A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.
Q3-351 Derive both Gramian transformation laws from their defining integrals and decide whether their traces must individually be invariant.
Q3-352 Prove the eigenvalues of $W_cW_o$ are positive real and invariant under any similarity of the state realization.
Q3-353 Among changes of coordinates constrained to use the symmetric positive definite inverse square root of a Gramian, whiten the controllability Gramian. Derive the resulting observability Gramian in those coordinates.
Q3-354 If $W_o=\operatorname{diag}(2,5)$, compute the total free-output energy from $x(0)=(1,-2)^T$.
Q3-355 Can a stable minimal realization have $\det W_c$ made arbitrarily small by a coordinate change while keeping the transfer fixed? Explain why this does not establish physical loss of controllability.
Q3-356 Suppose a coordinate change keeps both $W_c=I$ and the state inner product Euclidean. Characterize all such changes and show why they preserve the observability eigenvalues.
Q3-357 For a free state from a random zero-mean ensemble with covariance $W_c$, derive the expected output energy and prove coordinate independence.
Q3-358 Prove that reciprocal actuator and sensor scalings $B\mapsto aB,C\mapsto C/a$ for nonzero real $a$ preserve both the transfer and the Gramian product, without changing $A$.
Q3-359 Can a nonzero state yield zero free-output energy yet require positive reachability energy in this minimal realization? Identify exactly which assumption forbids it.
Q3-360 If all time constants are stretched by $h>0$ through $A'=A/h,B'=B/h,C'=C$, derive the new Gramians and the fate of their product.

SETUP: A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.
Q3-361 Decompose the impulse into fast and slow exponentials and determine from their coefficients which mode fixes the ultimate sign.
Q3-362 Find exactly the zero locations for which the resting unit-step response is monotone nondecreasing. Explain why nonnegative residues are sufficient but unnecessary.
Q3-363 For $z<a$ derive the time of the sole step extremum and identify whether it is a maximum or minimum.
Q3-364 For $z=0$ does a unit step produce zero output at every time, or a nontrivial pulse with zero terminal value? Prove the decision and determine its signed area.
Q3-365 Choose $z$ to make the right derivative of the ordinary impulse response vanish at $t=0^+$. Determine whether the resulting impulse is locally flat to second order as well.
Q3-366 For $z\ne0$ derive the signed mean delay, defined as the first impulse moment divided by the signed zeroth moment. Find when it is negative for positive $z$.
Q3-367 Prove that changing $z$ while holding the poles fixed shifts the full step trajectory pointwise in the same direction at every positive time.
Q3-368 For a rectangular unit input of duration $H>0$, characterize all $z$ for which the free output after switch-off has no slow exponential component.
Q3-369 With known poles and an unknown nonzero input step amplitude, decide whether the first two right derivatives of the output at zero identify both the amplitude and $z$.
Q3-370 At $z=b$ compute the time at which the step reaches a fraction $0<q<1$ of its terminal value. Explain why the nominal second pole does not enter.

SETUP: Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.
Q3-371 Under constant input $U$ derive the exact post-reset scalar map and its affine offset. Distinguish flow before reset from reset before flow.
Q3-372 Determine when a unique globally attracting periodic motion exists for every constant input and reset bias, including cases with negative $r$.
Q3-373 At $r=e^{aT}$ classify periodic motion versus secular drift for constant $U,d$. Prove whether a unique cycle can occur.
Q3-374 For a periodic motion with one jump per period, given desired post-reset level $X_*$ and pre-reset level $Y_*$, design the unique pair of constant flow input and additive reset bias with fixed multiplier $r$.
Q3-375 For a periodic orbit with post-reset value $X_*$, derive its average over one interval under constant $U$. Explain why the jump does not directly add to the average integral.
Q3-376 With constant flow input $U$, prove that post-reset sampling can show a constant sequence while the physical trajectory varies within every cycle. Characterize exactly when a fixed-point orbit is constant in continuous time.
Q3-377 For zero flow input and bias, derive the decay exponent per unit time of post-reset magnitudes when $r\ne0$. Determine how it combines flow and reset effects.
Q3-378 Suppose each reset multiplier may vary arbitrarily in $[-R,R]$ with zero input and bias. Find the condition for uniform exponential convergence for every switching sequence.
Q3-379 A reset must erase all dependence on the pre-reset state after exactly one jump and leave prescribed value $H$. Find the unique affine reset with this property.
Q3-380 At a reset the pre-jump state is 5 and the fixed multiplier is $r=0.4$. Choose $d$ to put the post-jump state at $-1$.

SETUP: Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.
Q3-381 Derive the zeroth and first moments of a cascade of two such impulse responses in terms of the individual moments. State why the integration order may be changed.
Q3-382 For two nonnegative unit-area stages prove that temporal variances add in cascade. Identify the term that would be missed by simply adding second moments.
Q3-383 Can a signed unit-area impulse response have zero temporal variance while being an ordinary spread-out function? Give an explicit stable strictly proper example or prove impossibility.
Q3-384 Let a pulse with nonzero area pass through a zero-DC stage $g$. Determine the exact condition for its output also to have zero first moment, independent of pulse shape.
Q3-385 Derive the change in all three moments when a pure delay $D\ge0$ is added to the output and explain which moment detects delay first if the pulse area is zero.
Q3-386 Let $M_0(g)=1$ and $M_1(g)=m$. Combine its output with a copy delayed by $D>0$ using real weights to retain unit DC gain and cancel the first moment. Derive the unique weights.
Q3-387 For the causal impulse $g(t)=ae^{-at}$ on $t\ge0$, with $a>0$, and a positive unit-area pulse with centroid $c$, compute the output centroid and decide whether either $a$ or $c$ is individually identifiable from that observation when both are unknown.
Q3-388 Suppose a normalized nonnegative impulse has mean $m>0$. Bound its total mass after $H>m$ solely from these two facts. Show the bound is sharp as a supremum over ordinary nonnegative causal pulses.
Q3-389 Derive the relation between $M_0,M_1,M_2$ and the first three right-side Taylor coefficients of the Laplace transform at zero real frequency. Justify differentiation.
Q3-390 Do the first three temporal moments identify an arbitrary stable strictly proper rational transfer uniquely? Exhibit a rational perturbation invisible to those measurements.

SETUP: Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.
Q3-391 Give necessary and sufficient conditions for the whole ellipse to be strictly Hurwitz. Explain why testing just the center is insufficient.
Q3-392 Derive the least possible value over the ellipse of the constant coefficient after the pole shift $s=w-\alpha$ for prescribed $\alpha>0$.
Q3-393 Derive an exact criterion for every uncertain pole to satisfy $\Re s<-\alpha$. Explain why one physical point need not simultaneously be worst in both inequalities.
Q3-394 Add a constant damper increment $u$ by replacing $d$ by $d+u$. Find the infimum nonnegative increment giving strict robust stability and whether it is attained. Assume $k_0>K$.
Q3-395 If two ellipses are joined by taking the convex hull of their union and both original ellipses are strictly Hurwitz, is the hull strictly Hurwitz? Prove the answer.
Q3-396 If the center is Hurwitz, compute the supremal uniform dilation of both semiaxes preserving strict stability. State whether the critical dilated closed ellipse qualifies.
Q3-397 Can an imaginary-axis crossing at strictly positive frequency occur on the uncertain family when the entire ellipse lies in $d>0$? Distinguish an origin crossing.
Q3-398 Derive the set of all possible sums of the two poles and prove that each intermediate value is achieved even under the coupled ellipse constraint.
Q3-399 Set $d_0=3$, $D=1/2$. Find the largest damping coefficient represented anywhere in the uncertainty ellipse.
Q3-400 Prove that evaluating the constant coefficient of $p(w-\alpha)$ only at the four axial endpoints can overestimate its minimum for every $\alpha>0$. Quantify the overestimate.

SETUP: At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.
Q3-401 For the disk $|\delta|\le r<|q|$ derive the largest sensitivity magnitude and the unique perturbation attaining it when $r>0$.
Q3-402 If uncertainty is restricted to real $\delta\in[-r,r]$, characterize when sensitivity can actually become singular. Explain why intersecting the complex uncertainty disk is insufficient.
Q3-403 For real $\delta\in[-r,r]$ with $r\ge0$, derive the minimum possible denominator modulus for an arbitrary complex $q$.
Q3-404 Under uncertainty restricted to the circle $|\delta|=r$ rather than its interior, can arbitrarily large radii guarantee that a singular point is attainable? Prove the exact criterion.
Q3-405 A corrective bias phasor $c$ of fixed magnitude $b>0$ may be added before an adversarial disk error $|\delta|\le r$, with $r<|q|+b$. Choose $c$ to maximize the minimum return magnitude.
Q3-406 For $r<|q|$ derive the exact circle traced by sensitivity as $\delta$ ranges over $|\delta|=r$. Find its center and radius in the complex plane.
Q3-407 Prove that two independent complex disk errors of radii $r_1,r_2$ have exactly the same attainable sum as a single disk of radius $r_1+r_2$. Use this to give the singularity test.
Q3-408 Let $q=x+jy$ and let the error vary over the rectangle $|\Re\delta|\le u,|\Im\delta|\le v$. Characterize precisely when every allowed sensitivity has magnitude at most $M>0$.
Q3-409 For a one-dimensional error $\delta=t e^{j\theta}$ with unrestricted real $t$, find the minimum distance from $q+\delta$ to zero and identify the real minimizer.
Q3-410 With nominal return difference $q=1+j$, choose an additive error that makes the perturbed sensitivity equal to one.

SETUP: Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.
Q3-411 Derive the unique minimum-variance unbiased weight without a nonnegativity constraint. Explain why the denominator cannot vanish.
Q3-412 Determine exactly when the unconstrained optimum uses a negative weight on one sensor. Give the constrained optimum if both weights must be nonnegative.
Q3-413 Compute the minimum achievable noise variance and compare it with using only either sensor, identifying the equality cases.
Q3-414 With equal sensor variances, does changing noise correlation alter the optimal weight or only the resulting variance? Prove the distinction.
Q3-415 Suppose the weight is implemented with additive error $\epsilon$ about the unconstrained optimum. Derive the exact excess variance for every real error, not only to leading order.
Q3-416 Show that at the optimal weight the fused estimation error is uncorrelated with the sensor disagreement. Explain why this property characterizes the optimum uniquely.
Q3-417 A deterministic calibration offset $d\ne0$ affects only sensor one. Keeping the two weights constrained to sum to one, choose the weight minimizing total mean squared error including this offset.
Q3-418 For $a=4,b=9,c=0$ the instruments are averaged with equal weights. Compute the variance of the estimate.
Q3-419 If both sensors acquire the same unknown additive bias, can any constant unity-sum fusion eliminate it identically for arbitrary $x$ and bias? Prove the answer.
Q3-420 Close a stable discrete-time SISO loop whose transfer from additive sensor noise to true output is $H(z)$. For jointly temporally white sensor samples (all nonzero-lag cross-covariances vanish) with the stated covariance, derive the output-noise spectrum and show when the same constant weight minimizes it at each frequency.

SETUP: The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.
Q3-421 Derive the minimal scalar recurrence satisfied by all sampled output trajectories. Include the exceptional periods at which its order drops.
Q3-422 Find the sampling periods at which the two columns of the two-sample observation matrix are orthogonal and both nonzero.
Q3-423 Assuming $\sin(\omega T)\ne0$, design the two-tap formula recovering the initial second coordinate from $y[0],y[1]$. Prove uniqueness among linear reconstructors.
Q3-424 With the exact full-state update matrix known at a given sampling period, can positive angular frequency be identified uniquely if no frequency band is supplied? Derive the entire ambiguity class for the full update.
Q3-425 Derive the spectral norm and determinant of the exact sampled update and recover $a$ from the determinant alone.
Q3-426 For forward Euler rather than exact sampling, characterize the step sizes that preserve bounded norm for every initial state, including the boundary that gives constant norm.
Q3-427 Add a held input with direction $e_1$. Derive a matrix expression for its exact sampled input column and prove it cannot vanish at any positive period when $a>0$.
Q3-428 For an initial state of Euclidean norm 6, sample at $T=(\log 2)/a$. Find the norm at the first sample.
Q3-429 Suppose the sample update is a negative scalar times the identity. Prove there is no real scalar continuous-time first-order generator whose sampled scalar output dynamics reproduce that multiplier.
Q3-430 Attach a linear output $c^Tx$ of unit sensor norm. For known nonzero initial state choose the sensor maximizing signed output at a specified physical time $t_0>0$.

SETUP: A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.
Q3-431 Derive the two-interval lifted update using two independently chosen held values. Identify which command has more endpoint authority and why.
Q3-432 From rest design a pair of held commands producing endpoint $X$ with zero sum of the two command values. Derive both signs for $X>0$.
Q3-433 Starting at $x_0$ with each command bounded by $U>0$, characterize the exact two-step reachable interval, proving all interior points are attainable.
Q3-434 When only every other state is observed and two commands are always equal, can an experiment distinguish a two-interval hold from a single hold lasting $2T$ on this plant?
Q3-435 From rest, apply $U$ for one hold interval and then zero forever. Compute the ratio of total output area after the switch to area during the initial hold, taking output $y=x$ and $U>0$.
Q3-436 For a bounded alternating hold $u_k=(-1)^k U$ derive the unique periodic steady sample trajectory and prove attraction from arbitrary initial state.
Q3-437 For sampled feedback $u_k=-Kx_k$ find gains giving monotone decay to zero in magnitude with no sign reversals, allowing deadbeat convergence.
Q3-438 Suppose $p=1/2$, $g=2$ and $x_k=4$. Choose a held command that makes $x_{k+1}=3$.
Q3-439 Show that zero-order-hold discretization preserves the static gain, and derive its relative error if the input column alone is replaced by the rectangle approximation $bT$.
Q3-440 An unknown constant command is held forever, but only two successive noiseless samples and the known $a,b,T$ are available. Decide whether both that command and its limiting equilibrium are identifiable.

SETUP: Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.
Q3-441 Derive its complete impulse sequence, including the direct term, and prove its signed sum vanishes.
Q3-442 Find the exact total squared impulse energy and explain how the sign of $r$ affects it.
Q3-443 For which $r$ is the resting unit-step output nonnegative at every sample and strictly decreasing until it first reaches zero or tends to zero?
Q3-444 Design $r$ such that the gain for a two-sided alternating input is a specified real $M>1$. Prove the design lies in the stability interval.
Q3-445 Determine whether a bounded two-sided constant input can be inferred uniquely from the steady output and whether a resting step amplitude can be inferred from its first sample. Resolve both decisions.
Q3-446 With a resting unit ramp $u_k=k$ for $k\ge0$, derive the final output and prove convergence directly by a recurrence.
Q3-447 Prove that a stable causal inverse is impossible even if it is allowed a finite pure reconstruction delay.
Q3-448 Derive the peak frequency gain on the unit circle and locate every maximizing frequency in one period.
Q3-449 Derive the output variance for independent input samples of variance $\sigma^2$ and prove when that variance exceeds the input variance. Use the stationary two-sided response.
Q3-450 Add a real constant direct path $d$ in parallel with $H$ so the new filter has a zero at a given real $z_0>1$. Derive the unique gain and decide whether it also preserves the old DC zero.

SETUP: A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.
Q3-451 Derive the complete strict stability region in the parameter plane and decide which segments of the coordinate axes it touches at finite points.
Q3-452 Where $ab=1,a>0$, factor the polynomial and obtain the crossing frequency. Show the real root remains strictly stable there.
Q3-453 Choose nonnegative $a,b$ minimizing $a+b$ subject to $ab\ge 1+\epsilon$ with fixed $\epsilon>0$. Show the unique solution guarantees strict stability.
Q3-454 Is the strict stability region convex in the original coordinates? Justify the answer without sampling points.
Q3-455 For $a=3,b=4$ evaluate the characteristic polynomial at $s=-1$ and decide whether $-1$ is a pole.
Q3-456 If independent fabrication intervals are $a\in[A_-,A_+], b\in[B_-,B_+]$, find a necessary and sufficient robust Hurwitz test using as few corner checks as possible.
Q3-457 For a prescribed real pole $-r$ with $r>0$, parameterize every stable pair $(a,b)$ having that pole. Prove no feasible pair is omitted.
Q3-458 Show a reversal of coefficient order exchanges $a$ and $b$ without changing strict stability. Explain why the absence of zero roots matters.
Q3-459 Find the unique parameter pair producing a triple pole, and prove the pole is real.
Q3-460 For positive $a,b$ with $ab<1$ count right-half-plane poles and decide whether any is real.

SETUP: A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.
Q3-461 Derive the period matrix from the flow and prove it is symmetric positive definite for any dwell time.
Q3-462 Find the exact product of the Floquet multipliers and determine whether both can exceed one simultaneously.
Q3-463 Derive the exact condition for exponential stability of the specified periodic switching and express it in terms of $\sinh h$.
Q3-464 Does strict stability of each frozen matrix imply stability of this periodic system? Produce a finite counterexample with a justified dwell time.
Q3-465 Find exactly the couplings for which Euclidean squared norm is nonincreasing in each mode at every state.
Q3-466 Prove that reversing the switching order leaves the period spectrum unchanged, but determine whether it leaves the actual period map unchanged.
Q3-467 For a single interval under $A_1$ starting at $(0,1)^T$, find the second state component at the end of the interval.
Q3-468 Decide whether the Euclidean norm gain over one period is identical for all unit initial directions. Justify your conclusion.
Q3-469 For a known $c,h$ choose a unit initial direction maximizing end-of-period state norm. Give the entire set of maximizers up to sign.
Q3-470 Prove that for $c>2$ a unique positive critical dwell time separates unstable fast switching from stable slow switching.

SETUP: A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.
Q3-471 For $b<a$ prove delay-independent exclusion of the entire closed right half-plane using a magnitude argument.
Q3-472 Decide whether the boundary $a=b$ admits any imaginary-axis root at finite delay. Explain why the crude magnitude inequality alone is insufficient.
Q3-473 For $b>a$ derive every positive imaginary crossing frequency and all delays giving it.
Q3-474 At a positive imaginary crossing derive the sign of $d\,\operatorname{Re}s/dT$ for the crossing pole as delay increases.
Q3-475 For fixed $b>a$ characterize the full stability interval in delay. You may use continuity of roots and constancy of the number of unstable roots between crossings.
Q3-476 For $b>a$, compute the spacing in delay between consecutive crossings by the positive-imaginary pole, and derive its asymptotic behavior as $b\downarrow a$ at fixed $a$.
Q3-477 Can a positive real root occur even at a delay for which the system is unstable? Prove the answer and interpret the type of instability.
Q3-478 Let $a=2,b=3$. At zero delay find the time constant of the free exponential mode.
Q3-479 Given a desired real pole $-r$ and a fixed positive $T$, design a positive gain $b$ that places it exactly, or prove infeasibility.
Q3-480 Prove that changing the time unit reduces the stability geometry to two dimensionless parameters and derive the inverse transformation for physical poles.

SETUP: Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.
Q3-481 Prove that exact magnitude measurements over the entire frequency axis cannot identify $a$. Determine whether adding one unwrapped phase measurement at a fixed $\omega_0>0$ resolves the ambiguity.
Q3-482 Derive the difference of the group delays of $H_a$ and $G$ at every finite frequency and compute its integral over the positive axis. Define group delay as minus the unwrapped phase derivative.
Q3-483 Can any stable causal proper rational postfilter recover the output of $G$ exactly from the output of $H_a$ for every input? Prove your conclusion even when a stable factor cancels in the given product.
Q3-484 Classify the values of $a$ at which the minimal order of $H_a$ changes and give the order in each case. Distinguish pole coincidence from actual cancellation.
Q3-485 Compute the DC gain of $H_a$ for any allowed $a$ and explain why it is independent of $a$.

SETUP: Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.
Q3-486 Derive the reduced denominator of the command map using a polynomial greatest common divisor. Prove that cross-cancellation can occur even when each component is individually coprime.
Q3-487 In the special case $M=1$, prove that feedback preserves all finite plant zeros with their multiplicities. Identify the polynomial fact that rules out exceptions.
Q3-488 Suppose instead the sensor is constant $m$. For a prescribed finite real $p$, determine every real $m$ that places a pole of the command map at $p$, including the case $N(p)=0$.
Q3-489 If a second constant sensor gain gives exactly the same command transfer as a first gain, must the two gains coincide? Prove the statement under the given assumptions.
Q3-490 With the sensor retained, derive the transfer from additive sensor noise to the plant input when noise is added after the sensor and $r=0$. State its high-frequency limit.

SETUP: Two independent filters have transfers $G_1(s)=1/(s+a)$ and $G_2(s)=1/(s+b)$ with $0<a<b$. Their inputs are identical; both start at rest.
Q3-491 Design unique constant signed output weights for a summed transfer with zero DC gain and leading high-frequency coefficient one in $1/s$.
Q3-492 For the output $G_1-kG_2$, find all real $k$ producing a strictly positive finite zero and prove exclusion of the endpoint cases.
Q3-493 Prove that $(G_1-G_2)/(b-a)$ has a finite limit as $b\downarrow a$ both as a transfer and as an impulse response at each fixed positive time. Derive both limits.
Q3-494 Find the time of the unique positive maximum of the impulse response of $G_1-G_2$ and prove no endpoint attains it.
Q3-495 Prove that no nontrivial constant weighted sum of the two impulse responses vanishes throughout an interval of positive length contained in $t>0$; explain why equality of the decay rates would invalidate the proof.

SETUP: With $T>0$, a causal echo path has transfer $P(s)=1+\gamma e^{-sT}$ for real $\gamma$. Interpret impulse responses as signed measures; BIBO stability requires finite total absolute mass.
Q3-496 Determine all real echo gains for which an exact causal BIBO-stable inverse exists. Prove necessity directly from the impulse coefficients.
Q3-497 Derive the exact smallest possible magnitude over all real frequencies, and specify the frequencies attaining it for $\gamma>0$ and $\gamma<0$.
Q3-498 With $\gamma=-1$, derive the leading low-frequency error when the operator $P/T$ approximates the time derivative; give the first nonzero term of $P/T-s$ near the origin.
Q3-499 For $\gamma=1$ and zero prehistory, can a nonzero bounded input produce output identically zero at all nonnegative times? Reconcile the answer with a frequency notch.
Q3-500 Design the unique finite compensator $F=\sum_{k=0}^{m}f_ke^{-ksT}$ for a fixed integer $m\ge1$ making $PF$ a direct unit path with no echoes at $T$ through $mT$. Derive the residual echo.
