# Independent comparison of all 147 Question 1 answers

Completed 2026-11-18 against commit 6d8e1ba3acabb35151fb2ba38aadedb3b15d6b2b.

**147/147 compared: 7 easy, 68 medium, 72 hard. Ten questions are flagged below; no substantive disagreement was identified in the other 137.** This does not mean ten headline answers are wrong: the flags include one convention-dependent truth value, an omitted boundary case, erroneous explanations, and minor numerical/wording errors.

The target is build/q1_section.md (the user wrote buld/q1_section.md). No submitted answers, record statuses, or existing verifier evidence were changed. The existing “147 verified” status describes the earlier release, not a certification that this audit found no problems.

## Review these first

| Question | Category | Difference |
|---|---|---|
| 1.2.medium | Convention-dependent headline | “True” requires a gain-sign normalization absent from the question. |
| 1.32.hard | Missing parameter cases | Double and triple positive equilibrium roots are allowed but omitted. |
| 1.68.medium | Incorrect transient explanation; incomplete comparison | A zero is treated as a slow transient mode; actual final values are omitted. |
| 1.63.hard | False implication | Positive frequency integral/peaking does not force step overshoot. |
| 1.72.hard | Nyquist sign convention | The counterclockwise encirclement count has the wrong sign for the usual increasing-frequency traversal. |

Additional corrections: **1.44.medium, 1.44.hard, 1.56.hard, 1.50.hard, 1.60.hard**. Their main conclusions/formulas agree with the independent solutions.

Exact section line numbers, record paths, and solution-file references for every question are in [coverage.md](coverage.md). [flagged_answers.json](flagged_answers.json) preserves the complete submitted text of the ten flagged sections.

## Findings and hand-checkable evidence

### 1.2.medium — the gain sign is missing from the question

The source on rendered page 4 asks whether magnitude alone uniquely determines phase for a stable, minimum-phase transfer function. It does not state positive gain. The submission answers **True**, adding “Standard convention: positive gain, rational, no time delay.”

Under the literal rational reading, the answer is **False without fixing the sign**:

$$
G_+(s)=\frac{1}{s+1},\qquad G_-(s)=-\frac{1}{s+1}.
$$

Both have stable poles and no finite zeros, and their magnitudes agree at every frequency, but their phases differ by 180 degrees. Positive DC gain removes this ambiguity. This is a convention review, not a claim that the normalized gain-phase theorem is false. Decide whether the course definition supplies that normalization; otherwise the headline should be False with this counterexample.

### 1.32.hard — nonhyperbolic equilibria are omitted

The cubic and the simple-root stability test are correct. Page 35 assumes only positive rate constants. Positivity does not exclude repeated roots. The submission discusses one or three distinct equilibria and says the unique equilibrium has strictly positive derivative of its nullcline function. That is not always true.

Set \(k=\beta=\gamma=\delta=1\), \(\alpha_0=1/(3\sqrt3)\), and \(\alpha=8/(3\sqrt3)\). All parameters are positive, but the equilibrium polynomial is

$$
P(p)=(p-1/\sqrt3)^3.
$$

The unique equilibrium is \(p^*=m^*=1/\sqrt3\), with a zero Jacobian eigenvalue. The submitted strict derivative test does not apply.

For a double-root example, set \(k=\beta=\gamma=\delta=1\), \(\alpha=25/16\), and \(\alpha_0=3/16\):

$$
P(p)=(p-\tfrac12)^2(p-\tfrac34).
$$

There are two distinct positive equilibria, another omitted case.

A nonlinear Lyapunov analysis resolves both. Define

$$
F(p)=\beta\left(\frac{\alpha p^2}{1+kp^2}+\alpha_0\right)-\gamma\delta p,
\quad v=\dot p=\beta m-\delta p.
$$

Then \(\dot v=F(p)-(\gamma+\delta)v\). The energy

$$
E(p,v)=\frac12v^2-\int_{p^*}^{p}F(u)\,du,
\qquad \dot E=-(\gamma+\delta)v^2
$$

has a strict quartic potential minimum at the triple root, proving local asymptotic stability by LaSalle, although not exponential stability. At a double root the potential has a cubic leading term, no local minimum, and the saddle-node is unstable in a full neighborhood (with one-sided attraction). Add these cases to the correct simple-root classification.

### 1.68.medium — zeros change residues, not decay exponents

Both exact controllers and both polynomial identities agree with independent symbolic coefficient matching. Both closed loops are internally stable. The large fast-design peak is also real.

The explanation nevertheless says the zero at \(-3\), being closer to the imaginary axis, dominates the long-term transient. A transfer-function zero is not a pole and does not create an \(e^{-3t}\) term. For the \(\omega_n=10\) design, the slowest transient modes remain the poles \(-7\pm 7.1414i\), unless their residues vanish. The zero changes their amplitudes and the early transient; it does not replace their decay rates.

The comparison also needs the actual, unnormalized final values:

| Design | Unit-step final value \(T(0)\) | Other independently computed behavior |
|---|---:|---|
| \(\omega_n=1\) | -2.2728414424 | Negative final response, not a conventional unity-tracking second-order response. |
| \(\omega_n=10\) | 1.6911386196 | Peak approximately 109.534 at 0.01176 s. |

These follow directly from \(T(0)=N(0)N_c(0)/F(0)\). Pole assignment alone did not impose unit reference gain. Keep the correct controllers, state these final values, and explain the transient through poles and residues rather than proximity of a zero. The zero is retained by these controllers; stable plant zeros are not universally “immutable” under all controller designs.

### 1.63.hard — frequency peaking does not imply step overshoot

The proved integral identity agrees:

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\,d\omega
=\frac{\pi}{2}T'(0)+\pi\sum_i\operatorname{Re}(1/z_i).
$$

The last paragraph additionally claims a positive right-hand side forces “step response overshoot.” This is false. Use the system already appearing in Medium 55:

$$
T(s)=\frac{6(1-s)}{(s+2)(s+3)},\quad T(0)=1,\quad T'(0)=-11/6,\quad z=1.
$$

It satisfies the assumptions and has integral \(\pi/12>0\), and \(|T(i)|=1.2>1\). Nevertheless its unit-step response is

$$
y(t)=1-9e^{-2t}+8e^{-3t},
\qquad y(t)-1=e^{-2t}(-9+8e^{-t})<0 \quad(t\ge0).
$$

There is no overshoot above the final value. Retain frequency peaking and noise amplification; remove the unconditional step-overshoot conclusion. Independent quadrature reproduced \(\pi/12=0.261799387799\).

### 1.72.hard — specify and correct the encirclement orientation

The disk inequality and warning that frequency bounds do not establish internal stability are correct. The submission requires “\(N=-P_{ol}\) times counterclockwise.”

For the usual Nyquist traversal with frequency increasing from \(-\infty\) to \(+\infty\), closed through the RHP, counterclockwise winding is \(N_{\rm CCW}=P_{ol}-Z_{cl}\). Stability requires **\(N_{\rm CCW}=P_{ol}\)**. Equivalently clockwise winding is \(-P_{ol}\).

Check \(L(s)=2/(s-1)\): one open-loop RHP pole, closed-loop pole \(-1\), and one counterclockwise encirclement of \(-1\). Phase unwrapping of \(1+L(i\omega)\) gives winding approximately \(+0.999999994\). Either change “counterclockwise” to “clockwise” or change the sign and state the traversal.

### 1.44.medium — cancelled modes can still be excited

The zero-state sinusoidal output theorem and proof via \(Y=GU\) agree. The extra sentence “Modes cancelled from \(G\) are not excited from \(x(0)=0\)” is false for reachable but unobservable modes.

For \(A=\operatorname{diag}(-1,1)\), \(B=(1,1)^T\), \(C=(1,0)\), and \(D=0\), the transfer function is \(1/(s+1)\). A unit input from zero gives hidden state \(x_2=e^t-1\). The input excites the cancelled mode, but it does not appear in the output. Replace the sentence with “Cancelled modes do not contribute to the zero-state input-output transfer function.”

### 1.44.hard — restore the known-input term

The realization and observability matrix \(I_2\) agree. Its final explanation nevertheless identifies \(\dot y=\dot\varphi=x_2\), contradicting its state definition \(x_2=\dot\varphi-q\delta\). Correct:

$$
\dot y=x_2+q\delta,\qquad x_2=\dot y-q\delta.
$$

Observability with known input is unchanged. The shorter formula is valid when \(q\delta=0\), including zero forward velocity.

### 1.56.hard — normalize the minimum-phase comparison

The delay/Padé magnitudes, phases, expansion, and pole/zero locations agree. The broad statement that every stable minimum-phase unit-magnitude rational transfer function has zero phase omits the gain sign. \(G=-1\) is a counterexample under the poles-and-zeros definition used in the answer.

With real coefficients these functions are constant \(+1\) or \(-1\); the normalization \(G(0)=1\) selects \(+1\). Add that normalization. The particular comparison functions already have DC value \(+1\), so their calculated phases remain correct.

### 1.50.hard — a quoted finite-frequency phase is inaccurate

The exact transfer function and poles agree:

$$
G(s)=-\frac{10^6(s+1)}{0.01s^2+10001.01s+1}.
$$

The answer calls \(\omega=10^{-6}\) “DC” and quotes exact phase \(-180.0^\circ\). With the same continuous phase branch it is **\(-180.5729393^\circ\)**, rounding to \(-180.6^\circ\). Actual DC is \(\omega=0\), where phase is \(-180^\circ\). This is a minor numeric-label correction; the main Bode structure is unchanged.

### 1.60.hard — the optimal distance is constant, not strictly monotonic

The stabilizing gain intervals, optimum, and ratios agree. The statement that distance is “strictly monotonic across all frequencies” fails at

$$
k^*=\frac{2p}{p+z}.
$$

Substitution yields

$$
|1+L(i\omega)|=\frac{|p-z|}{p+z}
$$

at every frequency. Say “monotonic or constant”; the endpoint formula and optimal margin remain valid.

## Scope, independence, and limitations

Problems were read from rendered source pages, not the PDF text layer. Easy 6's table was checked against the already obtained rendering of the 2008 first edition, Table 10.1. Independent derivations were saved before opening the corresponding submitted sections for this comparison.

Fresh earlier reviewers supplied Medium 1–34, Medium 35–58, and Hard 1–36. The root reviewer completed Easy 1–7, Medium 59–68, and Hard 37–72 and compared the entire set. The root reviewer had historical conversation exposure to some answers; this is independent calculation, **not a claim of a completely blind review or two independent numerical verifications of every problem**. The four solution files preserve this provenance. The Medium 35–68 file stops at 58; its remaining ten solutions are in the root file.

Different valid designs in Medium 11, 15, 33, 42, 60, 67 and Hard 17, 18, 23, 24, 25, 55 were not treated as disagreements merely because coefficients differed. Selected submitted designs were checked directly, including exact identities for Medium 11 and 68, sensitivity extrema for Medium 15, and the submitted ten-node approximation in Medium 67.

Fresh numerical results reproduce Medium 51/53 margins, all six Medium 58 saturation simulations, Easy 6's six tuning margins, the Hard 43/45/46 time-domain calculations, Hard 55's margin, Hard 57's illustrative trajectories, and Hard 71's sensitivity peaks. Sampling and numerical optimization support these checks but are not global proofs by themselves. Exact derivations and counterexamples are identified separately.

Some questions request plots. Repository rules prohibit images in Final Answer sections, and the answers often substitute formulas, tables and curve descriptions. **This audit does not certify literal plot-deliverable compliance** or supply a complete new figure set. It also does not certify every formatting requirement or numerical digit. Medium 56's overshoot reduction holds for its chosen parameters, not universally; no separate error flag is assigned because the answer specifies that example.

Working notes retain historical “pending” numerical-check wording. Completed follow-ups are recorded in the results here; original wording preserves derivation chronology. “No disagreement identified” is the result of this review, not a guarantee against all remaining errors.

## Files and reproduction

- [coverage.md](coverage.md): all 147 IDs, verdicts, submission lines, independent-solution references.
- [root_solutions.md](root_solutions.md): Easy 1–7, Medium 59–68, Hard 37–72.
- [medium01_34_solutions.md](medium01_34_solutions.md), [medium35_68_solutions.md](medium35_68_solutions.md), [hard01_36_solutions.md](hard01_36_solutions.md): earlier independent derivations.
- [supplementary_results.json](supplementary_results.json), [root_numeric_results.txt](root_numeric_results.txt), [remaining_numeric_results.txt](remaining_numeric_results.txt): fresh calculation output.
- [manifest.json](manifest.json): SHA-256 input/artifact hashes and provenance.

From the repository root:

~~~powershell
.\.venv\Scripts\python.exe config/independent_audit_2026-11-18/run_checks.py
~~~

This reruns independent numerical calculations and writes their local results. It does not change submitted answers or confer verified record status. The manifest describes the delivered snapshot; different dependency versions may change floating-point output bytes.
