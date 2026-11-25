# Q1 conventions and source authority

Use this file in every solving, independent-verification and adversarial-review task.
The course problem's explicit wording overrides defaults. Preserve reference/ byte-for-byte.
This file is outside reference/ because the execution prompt also forbids adding or changing files there.

## Source-verified edition and tuning table

Authority: Astrom and Murray, Feedback Systems, first edition (2008), authors' electronic
revision v2.11b, 28 September 2012:
https://www.cds.caltech.edu/~murray/books/AM08/pdf/am08-complete_28Sep12.pdf

Printed pp302-303, Figure 10.7 and Table 10.1, visually inspected from rendered pages
by the solving agent and independently by the principal reviewer on 2026-11-16.
For the step-response tangent, vertical intercept is -a, time intercept tau, slope a/tau.
For C(s)=kp(1+1/(Ti s)+Td s), omitted integral/derivative terms are zero:

| Method | Type | kp | Ti | Td |
|---|---|---|---|---|
| Step | P | 1/a | omitted | omitted |
| Step | PI | 0.9/a | 3 tau | omitted |
| Step | PID | 1.2/a | 2 tau | 0.5 tau |
| Frequency | P | 0.5 kc | omitted | omitted |
| Frequency | PI | 0.4 kc | 0.8 Tc | omitted |
| Frequency | PID | 0.6 kc | 0.5 Tc | 0.125 Tc |

kc is the proportional ultimate gain; Tc is its oscillation period. Do not substitute
second-edition PI rows. Ideal derivative control may be improper; explicitly distinguish
characteristic-root stability from well-posed/proper internal input-output stability.

## Operational mathematical definitions

The following are explicit project defaults, not a claim that their exact wording or
normalization has yet been checked against every textbook citation. Before promoting a
problem that depends on a named textbook-specific convention, inspect its source and
record the relevant printed page. Direct definitions in the course problem are authoritative.

- Default unity negative feedback: e=r-y, L=PC, S=1/(1+L), T=L/(1+L).
  Positive feedback uses 1-L; diagrams and stated signs always override the default.
- Gain margin is a multiplicative gain factor at an appropriate negative-real crossing:
  GM=1/|L(jw_pc)|. Report dB only as 20 log10(GM). Phase margin is
  pi+arg L(jw_gc) at |L|=1, with a continuous phase branch and radians converted
  explicitly to degrees. Multiple crossings require inspecting all relevant boundaries;
  a positive reported margin alone does not prove internal stability.
- Continuous-time H2: squared norm is (1/(2 pi)) integral from -infinity to infinity
  of trace(G(jw)* G(jw)) dw, for a stable strictly proper rational system.
  A nonzero continuous-time feedthrough makes this norm infinite.
- H-infinity for stable systems: supremum over frequency of the largest singular value.
  For SISO this is supremum of magnitude. A frequency-axis magnitude for an unstable
  transfer function is not an assertion that it belongs to the stable Hardy space.
- Discrete-time H2: replace the frequency integral by [-pi,pi] on G(exp(jw)); a
  finite feedthrough contribution is allowed. Discrete stability means poles strictly
  inside the unit circle, continuous stability strictly in the open left half-plane.
- Continuous state equation uses xdot=Ax+Bu. Discrete default uses x[k+1]=Ax[k]+Bu[k],
  y[k]=Cx[k]+Du[k]. Initial-state and impulse indexing must be stated, never inferred
  from a continuous-time formula.
- For normalized time theta=t/T, d/dtheta=T d/dt and the normalized Laplace variable
  is s_theta=T s_t. Thus A_theta=T A_t and B_theta=T B_t; frequencies transform
  as omega_theta=T omega_t. Record T and the direction of transformation.
- Internal stability requires all retained internal state modes to be stable, in addition
  to proper stable S, PS, CS and T. Minimalization can conceal an unstable mode and
  cannot by itself certify an unreduced physical realization.
- New ODE verification uses RK45 and Radau (or LSODA), rtol=1e-10, atol=1e-12,
  checks success and agreement on a finite declared grid. Exact symbolic endpoints
  decide open versus closed stability intervals; a floating-point sign near zero does not.

## Evidence and provenance

Record actual model/version and unknown effort as null. Earlier execution records
reported gpt-6-astra; that is historical provenance, not evidence of the runtime
identity of a later agent. If exact runtime identity is unavailable, say so explicitly.
Same-family agents are independent contexts, not model diversity.
Numerical sweeps and falsification provide evidence and counterexamples, not universal
proofs. A verifier must reject meaningful negative controls. Hashes detect stale inputs;
they do not establish mathematical correctness or authenticate human review.

## Generated questions

Each generator declares the applicable defaults in its CONVENTIONS dictionary and states each convention explicitly in the rendered question. Every display-math delimiter occupies its own line.
