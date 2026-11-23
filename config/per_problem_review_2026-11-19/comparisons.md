# Comparisons against current submission

Baseline commit and input hashes: inputs.json. These are mathematical review
results, not changes to answer-record verification statuses.

## Completed: Easy 1–7 and Medium 1–9

Easy 1,2,3,4,5,7: agree with derivations in solutions.md; all requested
mathematical parts accounted for. Easy6: calculations and table values agree,
but source-table image recovery is pending in this pass.

Medium1,3,4,5,6,7,8,9: agree. Medium7 supplies a verbal sketch instead of an
image; this follows repository submission formatting but literal plot compliance
is a separate deliverable question. Medium4's pointwise assertion should be
read almost everywhere for arbitrary L1 representatives; norm conclusion correct.

Medium2: current literal False and sign counterexample agree; course convention
remains a review qualification, not a newly found calculation error.


## Medium 10-23
M10 and M11: different valid controller choices, not disagreements. M11
polynomial identity still to be independently checked computationally.
M12-16: agree, including M16 unattained infimum. M13 curve rendering pending.
M17: zero steady error argument agrees; the example's '+infinity' assumes a
positive reference (for negative reference it is -infinity). Main conclusion valid.
M18-23: agree. M19 required a correction to the reviewer's draft, not submission.
M22-23 were written after reading submitted answers; source images were read first.


## Medium 24-37
All main formulas and conclusions agree. M26 provides a verbal locus rather
than an actual plotted figure; separate plot-deliverable qualification applies.
M31 transient formula and numerical table to receive a fresh numerical check.
M29 minor exposition: an upper bound tending to zero establishes sufficiency;
its wording "exactly when" is stronger than that argument proves. Sifting and
convolution conclusions are correct. M35 contains a replacement character in
"Cayley-Hamilton" in the rendered submission; encoding cleanup is warranted.


## Medium 38-49
M38: analytical response, invariant points and peak formula agree. Independent
numerical reproduction of the table is still pending. The derivative of log
overshoot is a/(a*a-a/2+1), confirming the stated minimum at a=0.
M39-49: main mathematical answers agree. M40 reviewer draft incorrectly called
the canonical observability matrix upper triangular; it is LOWER triangular,
as the submitted proof correctly states. Corrected reviewer draft only.
M41: the submitted determinant argument also establishes that the integral
pole survives cancellation, strengthening the realization-level derivation.
M42 and M48 use different valid counterexamples; no disagreement.
M43 noise amplification is an order statement for uncorrelated sample noise,
not an exact variance formula for arbitrary correlated measurement noise.


## Medium 50-58
M50-55,57: formulas agree. M51 and M54 give verbal plot descriptions/data;
actual plot compliance remains a separate qualification. M51 Kcrit=7.24617857;
M53 PM=44.079923 degrees and sm=.669689857 independently reproduced.
M56: example is correct (peaks 1.05199396 versus 1.01176198). The concluding
claim that architecture (b) reduces overshoot needs 'for these parameters'.
Counterexample a=b=kp=ki=kd=1 gives ya=1-.5*exp(-t/2)*(cos(t/2)+sin(t/2))
and yb=1-exp(-t/2)*(cos(t/2)+sin(t/2)); (b) has twice (a)'s overshoot.
This is an overgeneralization, not an error in the requested example.
M58: all six peak/state/control results agree with fresh RK45 and Radau
runs. Maximum inter-solver state difference 1.41e-8; all reached t=20
successfully. Small settling-time rounding differences (~.01s) are immaterial.
M38 rise times and peaks also independently reproduced. See
numeric_medium.py and numeric_medium_results.json for executable evidence.


## Medium 59-68
M59-63,65-66: main results agree. M60 uses the plant's original DC gain;
the review used unit DC gain, both allowed by the problem.
M64: resonance value11 and attenuation1/sqrt122 agree. Minor quantitative
wording issue: loop magnitude is 11 AT w=1, but not exactly a local peak
there; the integrator contributes a negative magnitude slope at w=1.
Time simulation and plotted Bode evidence remain pending in this fresh pass.
M67: submitted quadrature reproduced on100001 frequencies: maximum magnitude
error3.88158724%, phase2.02925209deg, within specifications. The broad claim
of nearly invariant step overshoot is not established merely by phase margin;
requires independent time-domain comparison if retained as a numerical claim.
M68: all14 exact rational controller coefficients match fresh coefficient
solves. Polynomial identities exactly zero. w10 peak109.53399666 at
.01175870s reproduced using modal residues. DC gains match. No disagreement.
See numeric_extra.py/results. Its first attempt failed an overly restrictive
positive-coefficient test for H23; the successful run uses an exact positive
quadratic certificate instead. This was a reviewer-test issue, not answer error.

## Hard 1-23
H1-16,19-22: mathematical results agree. H12 submitted Bezout identity was
expanded independently and equals zero residual exactly. H17,18,23 have
different valid designs/counterexamples from the fresh solutions.
H17's controller is directly verified by its quadratic characteristic
polynomial; no recalled parity-interlacing theorem is needed for the result.
H23 submitted k=.5 satisfies the stronger exact bound |W*S|<=.5: after
clearing positive denominators the gap for this bound is
x*(40000*x^3+369988*x^2-470011*x+159905)/4, x=w^2. The quadratic part
has positive leading coefficient and negative discriminant, so gap>0 forx>0.
The submitted verbal argument from weight rolloff alone is not a proof, but
the claimed bound is true. Numerical Bode peak and plot rendering pending.


## Hard 24-31
Main conclusions agree. H24 different feasible designs; submitted exact
(s+3)^3 expansion checks directly. Its claimed precise weighted norm and
Bode peaks still need independent numeric/certificate checks.
H25 both supremum1.01 and nonattainment agree; submitted explicit family
matches the fresh construction under tau=1/b. Extra sentence suggesting finite
plant DC gain alone prevents infinite closed-loop DC gain is too broad;
internal stability is the reason here. H26-30 proofs agree.
H31 circuit equations and radial attraction agree. Its LaSalle statement
should explicitly restrict to the invariant annulus excluding0; globally
{Wdot=0} also contains the origin. Prior radial monotonicity supplies that
restriction, so the final nonzero-initial-state attraction conclusion holds.


## Hard 32-41
H32-36,38,40-41: agree, including H32 repeated-root discussion and triple-root
stable example. H37: equilibrium, transfer and under/overdamped responses
agree; critical damping is omitted as an explicit time formula, but general
Laplace formula includes it. Add limit response1-(1+a*t)exp(-a*t) if desired.
H39 agrees for forward speed v0>=0 under J=mh? approximation. If v0 is
allowed signed, determinant also vanishes at -a*sqrt(g/h); at that negative
speed the lost mode is stable, so reachability fails but stabilizability may
remain. Current prose lists only positive critical velocity. Flag as domain
qualification, since question calls v0 'forward velocity' without explicit sign.


## Hard 42-47
All main answers agree. H43 exact feedback K and kr reproduced; y30 and
steady offset match. H45 observer gain reproduced exactly; pulse concentrations
at10,30,100,300 agree, as does identically zero error under specified initial
conditions. H46 all five current peaks reproduced on100001 time samples
including t0; this is numerical corroboration, not a proof of the additional
all-time/all-bandwidth inequality. H47 covariance and known-mean handling agree.
See numeric_hard.py/results for computations from the printed matrices.


## Hard 48-53
H48 exact modal matrices agree; H49-53 main derivations agree.
H49 supplementary inverse-state formula assumes kappa not in spectrum(A),
which the raw ODE problem does not guarantee (no coprimeness assumption).
For example a(s)=s(s+1), b(s)=s has shared zero/pole0; y=0,u=1 solves
ODE but (A-0I)^-1 is undefined in the corresponding nonminimal realization.
Flag this extra interpretation; the requested differential-operator proof is valid.
H50 exact formulas and branch agree, plotted comparison remains pending.


## Hard 54-59
Main formulas agree. H54 stationary primary mass means the sinusoidal steady state, not the startup transient; decay requires damping. H55 inverse-delay scheduling agrees; submitted optimized numerical constants still need independent recomputation (our sufficient choice k*tau=0.3 proves the requested existence). H56 phase/magnitude and H57 equilibrium rays and phase orientation agree. H57 numerical basin boundary 1.879 and sample terminal point remain to be recomputed. H58 equivalence and H59 gain/limit agree.

## Hard 60-72 (comparison by Claude Opus 5.5, Claude Code, 2026-11-19)
Method: problems re-read from pages 48-52; Codex's fresh derivations in
solutions.md (written before reading current answers) were spot-checked by an
independent script run BEFORE reading the current answers
(claude_numeric_hard60_72.py/_results.txt): H60 margin sweep for three (p,z)
pairs, H60 ratios {1/5,5}, H66 sm numerically for n=1.2,1.5,1.8, H68 unstable
roots for n=2,10,50, H71 K, L, Cc, P, L, S, T, perturbed and nominal
eigenvalues, Ms and Mt. All agree with solutions.md. Submitted numeric side
claims were then checked in claude_numeric_hard68_71_claims.py/_results.txt.

H60, H61, H62, H63, H64, H65, H72: main results and proofs agree. H63's
illustrative example T=(1-s/10)/(s+1)^2 checked: T'(0)=-2.1, |T|<=1. H63 sign
of the contour result also checked against T=1/(s+1), integral -pi/2.
H66: phase margin, sm=sin(pi(1-n/2)), crossover wc, minimizing frequency and
ray geometry agree. The requested Bode and Nyquist plots are described in words,
not plotted (same plot qualification as M7, M26, M51 and M54).
H67: the formulas agree, but the submission only restates S and T and checks
S+T=1. It does not derive them from C. DELIVERABLE GAP for a "show that"
question; a two-line derivation is missing:
1+PC=(1+P0C0)/(1+P0C0(1-e^{-s tau})).
H68: S, T agree. The submission uses a different valid construction:
tau_m=1+-1/(2m), s=sigma+2*pi*m*i, x+x^tau=1. Its examples were checked:
sigma=.6607 (tau=1.1), .7303 (tau=.9), .6897 (tau=1.01), |char|<1e-14. It
covers delays both above and below nominal. Agrees.
H69: the singular-value formula and 1/d_v identity agree, but the submission
asserts "rank 1, singular values 0 and sigma-bar" without proof. The
outer-product step H=[1;C][1 P]/(1+PC), sigma-bar=|u||v|/|1+PC|, is missing.
DELIVERABLE GAP for a "show that" question.
H70: proof and Riemann-sphere limit cases agree, including the case where
both P and C go to infinity.
H71: every number agrees: K=[70/3,-50/3], L=[-89,-11]^T, C, P, L, S, T,
perturbed eigenvalues -2.0958+-6.5285i and -6.9042+-2.5637i, zeta .306,
Ms=21.1198 at w=6.909, Mt=20.1202, critical B-scale 1.04971. The Doyle (1978)
citation is recalled from memory, not checked against a source. It is not
needed for the answer.

Summary for Hard 60-72: no mathematical disagreements. Deliverable gaps: H67
and H69 (derivations missing for "show that"). Plot qualification: H66.


## Closing evidence update (Codex, 2026-11-20)
All 147 source-image derivations and comparisons are now recorded. Codex also
read and compared Hard60-72; Claude's separately attributed notes above are
retained. Agreement is an audit conclusion, not a guarantee or status update.

Easy6: resolved source dependency. Visually read am08-index-313.png and
am08-index-314.png (printed302-303), downloaded from
https://www.cds.caltech.edu/~murray/books/AM08/pdf/am08-complete_28Sep12.pdf .
Table10.1 confirms the submitted first-edition constants, including PI step
Ti=3*tau and frequency kp=.4*kc, Ti=.8*Tc. No text-layer extraction used.

Supplemental.py completed successfully: M11 submitted characteristic identity
is exactly zero; M31 transient table matches; H24 norm22/45 has an exact
positive-coefficient gap certificate (results JSON), superseding the weaker
verbal rolloff argument. H55 sm=.6287369637, minimizing theta1.144233904,
kmax=.5439560894 agree. H57 basin threshold1.878507307 and terminal state
(-1.382714592,1.382714592) from(0,2) agree by exact piecewise dynamics and
matrix exponentials. The first supplemental run had a reviewer bracketing
error in H57 (saturation exit threshold2.5, not1.5); it failed before saving
results, was corrected, then succeeded. This was not a submitted-answer error.

M64 simulation to100 confirms amplitudes .09053553 versus .99999790.
Quantitative disagreement in supplementary wording: submitted local peak11
atw1; actual local peak11.01389115 atw.99747587. Value atw1 is exactly11.

M67 sampled step peaks at gains(.1,.2,.5,1,2,5,10) were
(1.291481,1.300205,1.306321,1.299592,1.293189,1.301075,1.308626).
This supports approximate overshoot invariance on those samples; it does not
prove invariant damping/resonance or a uniform all-gains bound. Values in
m67_steps.json use 11-state realization ydot=k*sum(wj*zj),
zjdot=1-y-pj*zj, zero initial state; eigendecomposition at20001 samples
over[0,40/k^(2/3)]. All sampled poles stable.

Supplemental plots were generated and visually inspected for M13,M26,M64,
H24,H66. These are audit evidence, not edits to submission. Requested plot
deliverables remain a grading/format qualification where the submission gives
only prose; not every requested plot has been separately rendered in this pass.

Additional minor qualification H63: the sentence that without T(0)=1 the
integral necessarily diverges is too broad. Real T(0)=-1 also gives log|T(0)|=0;
example T=-1/(s+1) has a finite integral. The theorem and proof under the
printed normalization T(0)=1 remain correct.

Remaining undecided matters: course convention in M2; signed-speed domain in
H39; whether prose plots satisfy the course submission format; full uniform
M67 damping/resonance assertion; optional all-bandwidth/all-time H46 peak
claim. H71's historical Doyle attribution has not been source-checked and is
not needed for its mathematical answer. No main requested result was shown
incorrect; qualifications, supporting-claim disagreements and missing proof
steps should still be reviewed before submission.


## Further side-claim audit (2026-11-20)
Source page40 was re-read visually. Hard46 asks for five bandwidths .5,1,2,5,10
and a qualitative speed/current explanation. Those five numerical results
remain correct. However, the unqualified statement max|Iff|=(1000/9)*wm^3
for all wm>0 is FALSE. Counterexample wm=.01, t=65.28 (inside the requested
0..100 horizon): Iff=.0002954174635309578564 A, while Dff=.0001111111111111111 A.
Independent 60-digit Talbot and de Hoog inverse Laplace calculations agree,
as does the state-space step computation. See side_claims.py and
h46_counterexample.json. At wm=.02 the peak is also above its initial jump.
Restrict cubic peak scaling to the tested bandwidths; the transfer function
and feedthrough formula themselves remain correct. This resolves the earlier
H46 uncertainty as a definite supporting-claim disagreement, not a failure
of its five requested numerical answers.

M67 expanded to101 logarithmically spaced gains .1..10, each with4001 time
samples over0..40/k^(2/3), and frequency-peak optimization after a4001-point
grid. Sampled phase margins43.57361..46.41754 degrees; step overshoot
29.14781..30.86263 percent; complementary-sensitivity peaks1.377847..1.447446.
All sampled closed-loop poles have negative real part. The submission's
'virtually unchanged' overshoot is supported as an approximation; exact
invariance is not true and phase margin alone does not establish it.
The resonance peak varies about5percent across this sample. No objective
tolerance was specified for 'virtually', so this is a qualification, not
a newly demonstrated violation of the requested approximation tolerances.
The rational closed loop has11 states: a unique second-order 'damping ratio'
is not defined without specifying a pole pair or reduction. Dense sampling
is not a uniform proof; retain that limitation. Executable evidence and
full101-row results are retained in side_claims.py/side_claims_results.json.


## Independent-pass preparation and convention check (2026-11-20)
The corrected147 Final Answers are frozen for comparison in
independent_pass/comparison_baseline.json, with record, Final Answer and source
image hashes. Fresh reviewer authorization requested; no isolated reviewers
have been started and no new independent-pass completions are claimed.

Visually re-read the authoritative textbook printed282-283, rendered as
am08-index-293.png and am08-index-294.png. Page283 states the phase/gain
relation for systems without RHP poles/zeros and gives positively normalized
examples; it does not explicitly settle a negative constant-gain convention.
Thus M2 remains a course-convention qualification. The literal negative-gain
counterexample is mathematically valid, while the intended normalized theorem
has a different reading. No answer changed on an inferred convention.
