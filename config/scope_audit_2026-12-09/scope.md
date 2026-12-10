# Criterion (a) scope audit (gpt-5.4, high), 2026-12-09

Exact question text from submission_claude_fc.md, labelled with the official topic list.

600 questions; verdicts {'OUT': 23, 'IN': 467, 'BORDERLINE': 110}; 0 missing; 133 listed below (A10 or not IN).

| ID | Topic | Scope | Note |
|---|---|---|---|
| Q2-001 | A1 | OUT | Nonlinear spring linearization; this is a statics/mechanics derivative calculation with no dynamic or feedback-control content. |
| Q2-016 | A9 | OUT | Discrete-time delay-filter impulse response is a pure signals-and-systems exercise rather than a feedback-control question. |
| Q2-017 | A1 | BORDERLINE | Viscoelastic spring-dashpot constitutive modeling is related to system dynamics, but it is somewhat beside a standard introductory feedback-control syllabus. |
| Q2-028 | A7 | BORDERLINE | Transient Euclidean-energy growth in a stable nonnormal state-space system is beyond standard introductory eigenvalue-based state-space analysis. |
| Q2-030 | A1 | BORDERLINE | Thermal energy-balance invariants are modeling-related, but finding a conserved weighted mean is more heat-transfer/system-physics than a typical feedback-control question. |
| Q2-041 | A10 | BORDERLINE | Lyapunov/LaSalle-style energy and invariant-set reasoning is control-related but goes beyond the listed introductory topics, which emphasize pole/eigenvalue and Routh/BIBO stability tests rather than energy methods. |
| Q2-049 | A9 | BORDERLINE | Discrete-time minimum-energy reachability is control-related but beyond a standard introductory feedback-control course because it is an optimal-control problem rather than basic sampling or state-space analysis. |
| Q2-057 | A9 | BORDERLINE | Discrete-time moving-average notch design for exact rejection of specified sample-period sinusoids is more digital signal processing than standard introductory feedback control. |
| Q2-058 | A10 | BORDERLINE | Sensitivity/robustness analysis is control-related, but normalized parameter sensitivity is not one of the course's listed core introductory topics. |
| Q2-059 | A8 | BORDERLINE | Anti-windup conditional-integration logic for saturation is control-related but typically beyond basic introductory PID controller design. |
| Q2-060 | A10 | BORDERLINE | Describing-function analysis of relay/dead-zone nonlinearities is a nonlinear-control topic beyond the course's listed introductory material. |
| Q2-072 | A10 | BORDERLINE | Time-delay realization: it is a genuine control topic, but exact realization of a pure delay by finite-dimensional continuous-time LTI state-space is beyond the listed introductory syllabus. |
| Q2-075 | A10 | BORDERLINE | Constrained reachability/time-optimal control: it is control-related, but deadline feasibility with actuator saturation is beyond the course’s standard introductory feedback topics. |
| Q2-079 | A10 | BORDERLINE | Lyapunov stability analysis is control-related but beyond the listed introductory feedback-control topics. |
| Q2-081 | A10 | BORDERLINE | Lyapunov stability analysis is control-related but beyond the listed introductory feedback-control topics. |
| Q2-082 | A10 | BORDERLINE | Switched/periodic system stability is control-related but beyond the listed introductory feedback-control topics. |
| Q2-093 | A7 | BORDERLINE | Reduced-order observer design is control-related but goes beyond the explicitly listed state-space topics, which mention observability but not observer synthesis. |
| Q2-097 | A7 | BORDERLINE | Observer-based regulator eigenstructure is control-related but goes beyond the explicitly listed state-space topics, which do not explicitly include observer/controller interconnection analysis. |
| Q2-100 | A10 | BORDERLINE | Two-degree-of-freedom PI setpoint-weighting or reference-prefilter design is control-related but not explicitly on the listed introductory topics. |
| Q2-101 | A10 | BORDERLINE | Trajectory feedforward or inverse-dynamics tracking is control-related but not explicitly on the listed introductory feedback-control topics. |
| Q2-106 | A9 | BORDERLINE | Periodic packet-loss sampled-data stability is control-related but beyond basic introductory discrete-time and sampling coverage. |
| Q2-107 | A9 | BORDERLINE | Quantized sampled-data control is control-related but beyond standard introductory discrete-time and sampling coverage. |
| Q2-108 | A8 | BORDERLINE | PI anti-windup back-calculation is controller design but is usually beyond basic introductory PID structure and tuning. |
| Q2-109 | A10 | BORDERLINE | Robust control: multiplicative uncertainty via return-difference normalization is control-related but beyond the standard introductory feedback-control syllabus. |
| Q2-110 | A10 | BORDERLINE | Nonlinear control: actuator sector bounds are control-related but belong to absolute-stability analysis beyond a basic introductory course. |
| Q2-111 | A10 | BORDERLINE | Hybrid/nonlinear control: relay thermostat hysteresis and cycle timing are control-related but outside the usual introductory linear feedback-control core. |
| Q2-112 | A6 | BORDERLINE | The Bode sensitivity integral and waterbed limitation are frequency-domain control topics but usually beyond basic introductory Bode and Nyquist coverage. |
| Q2-113 | A7 | BORDERLINE | Periodically time-varying discrete-state stability is control-related but beyond the usual introductory LTI state-space treatment. |
| Q2-118 | A10 | BORDERLINE | Nonlinear stability: the Lyapunov-rate inequality for a nonlinear equilibrium is control-related but beyond the usual introductory linear feedback course. |
| Q2-122 | A3 | OUT | Pure Laplace/time-response of an impulsively forced LTI system, not really a feedback-control question. |
| Q2-123 | A9 | OUT | This is a discrete-time delay and phase puzzle from signals-and-systems rather than control. |
| Q2-125 | A1 | BORDERLINE | Algebraic-loop well-posedness in a direct-feedthrough feedback interconnection is control-related but beyond standard introductory block-diagram treatment. |
| Q2-127 | A4 | BORDERLINE | Uniform exponential stability of a time-varying system is control-related but beyond the course's mainly LTI stability methods. |
| Q2-128 | A10 | OUT | Nonlinear finite-time blow-up of an autonomous ODE is a dynamical-systems question, not really feedback control. |
| Q2-130 | A10 | BORDERLINE | Passivity/positive-realness of a mechanical impedance is control-related but typically beyond or beside a basic introductory feedback-control course. |
| Q2-137 | A10 | BORDERLINE | Backlash/hysteresis sensor nonlinearity is control-related but not one of the listed introductory feedback-control topics. |
| Q2-145 | A10 | BORDERLINE | Nonlinear basins of attraction with a reset map are control-related but beyond the listed introductory linear-control topics. |
| Q2-154 | A10 | BORDERLINE | Preview/feedforward disturbance cancellation with noncausal preview is control-related but beyond the standard introductory feedback topics listed. |
| Q2-161 | A10 | OUT | Pure Laplace-domain signal reconstruction at a specified time is essentially signals-and-systems rather than a control-theory question. |
| Q2-168 | A6 | BORDERLINE | Peak sensitivity from the sensitivity function is a robustness metric that goes beyond the listed introductory Bode/Nyquist and gain/phase-margin topics. |
| Q2-171 | A10 | BORDERLINE | Robust control via the small-gain theorem and the H-infinity norm is beyond a standard introductory feedback-control syllabus. |
| Q2-187 | A10 | BORDERLINE | Nonlinear describing-function analysis of relay limit cycles is control-related but beyond the listed introductory feedback-control topics. |
| Q2-196 | A10 | BORDERLINE | Optimal control/LQR: this is a genuine control-design question, but infinite-horizon quadratic optimal state feedback is beyond the listed introductory feedback topics. |
| Q2-201 | A2 | OUT | Op-amp circuit transfer-function calculation: it is a pure analog-circuits question, not feedback-control analysis or design. |
| Q2-203 | A3 | OUT | Second-order RLC parameter matching: it is a pure circuit exercise with no feedback-control content. |
| Q2-210 | A6 | BORDERLINE | Minimum-phase spectral factorization from magnitude data: it is control-related frequency-response material, but reconstructing G(s) from /G(j\omega)/ is beyond standard introductory Bode/Nyquist coverage. |
| Q2-229 | A10 | BORDERLINE | Nonlinear stability/region of attraction; it is control-related but goes beyond the listed introductory topics apart from linearization. |
| Q2-234 | A10 | BORDERLINE | Discrete-time Lyapunov stability; it is control-related but more advanced than the listed introductory discrete-time and sampling material. |
| Q2-238 | A10 | BORDERLINE | Continuous-time Lyapunov stability; it is control-related but more advanced than the listed introductory state-space topics. |
| Q2-239 | A1 | OUT | DC motor actuator modeling/steady-state calculation; this is essentially a circuits/mechanics computation with no feedback or control-analysis content. |
| Q2-242 | A10 | BORDERLINE | Nonlinear feedback with an actuator dead zone; it is control-related, but analyzing steady-state error caused by a dead-zone nonlinearity is beyond the course's mainly linear introductory topics. |
| Q2-243 | A10 | OUT | Autonomous nonlinear dynamical systems equilibria; this is an ODE/math question with no feedback, input-output, or controller-analysis content. |
| Q2-261 | A5 | BORDERLINE | Root-locus asymptotics: deriving the 1/K limiting offset of a branch near a finite zero via polynomial expansion is beyond the usual introductory plotting/rule-based treatment. |
| Q2-274 | A1 | OUT | Mechanical modeling/virtual work: this is a pure mechanics question with no feedback or control analysis. |
| Q2-276 | A10 | BORDERLINE | Nonlinear dry-friction equilibrium: control-related, but set-valued friction and equilibrium intervals are beyond the standard linear introductory feedback-control syllabus. |
| Q2-277 | A10 | BORDERLINE | Actuator-force allocation under constraints: control-related, but this is a static feasibility question outside the standard introductory feedback-control topics. |
| Q2-278 | A10 | BORDERLINE | Control allocation/optimization: control-related, but quadratic actuator allocation is typically beyond an introductory feedback-control course. |
| Q2-283 | A8 | BORDERLINE | Ideal differentiator/distribution theory: control-related, but asking for the Dirac-impulse coefficient goes beyond standard introductory PID treatment. |
| Q2-285 | A10 | BORDERLINE | Sensitivity interpolation at unstable plant poles: control-related, but this internal-stability property is usually beyond an introductory feedback-control syllabus. |
| Q2-290 | A6 | BORDERLINE | Robust Nyquist geometry with additive complex uncertainty, which is control-related but goes beyond the listed introductory treatment of frequency response and classical gain/phase margins. |
| Q2-295 | A10 | BORDERLINE | Lyapunov stability-rate analysis in state space, which is beyond the listed A7 topics of controllability, observability, eigenvalues, and canonical forms. |
| Q2-299 | A7 | BORDERLINE | Reachability-Gramian controllability analysis, which is state-space control but typically beyond an introductory course focused on controllability/observability tests rather than Gramians. |
| Q2-300 | A9 | BORDERLINE | Sampled-data numerical differentiation for velocity estimation, which is adjacent to control but more signal-processing/estimation than core feedback-control material. |
| Q2-301 | A9 | BORDERLINE | Multirate lifting for a periodically varying sampled-data system is a control topic, but it is beyond standard introductory discrete-time and sampling coverage. |
| Q2-303 | A9 | BORDERLINE | Sampled-data controllability loss at a resonant sampling period is a real control issue, but it is a subtler state-space and sampling topic than most introductory courses cover. |
| Q2-304 | A9 | BORDERLINE | Stability-region mapping under the bilinear transform is control-related, but converting Re(s)<-σ into a polynomial inequality in z is more digital-control math than standard introductory material. |
| Q2-308 | A10 | BORDERLINE | Sliding-mode and Filippov analysis for relay systems is advanced nonlinear control beyond a typical introductory feedback-control course. |
| Q2-309 | A10 | BORDERLINE | Reset-compensator behavior is a control topic, but hybrid reset dynamics are usually beyond introductory feedback-control coverage. |
| Q2-310 | A8 | BORDERLINE | Anti-windup back-calculation under actuator saturation is a practical controller-design extension beyond the listed introductory topics. |
| Q2-311 | A10 | OUT | Actuator backlash geometry by itself is a mechanical kinematics question with no real feedback-control analysis. |
| Q2-312 | A10 | BORDERLINE | Exact tracking under an actuator rate limit is constrained-control material that is adjacent to, but typically beyond, an introductory feedback-control course. |
| Q2-313 | A10 | BORDERLINE | Rosenbrock-matrix and transmission-zero invariance under state feedback is advanced MIMO state-space theory beyond the listed introductory topics. |
| Q2-314 | A10 | BORDERLINE | Transmission zeros and normal-rank arguments for a MIMO plant under sensor permutation are advanced MIMO control concepts beyond an introductory course. |
| Q2-315 | A10 | BORDERLINE | Discrete-time internal-model and annihilator design for polynomial reference tracking is control-related but beyond the listed introductory topics. |
| Q2-316 | A10 | BORDERLINE | Switched/hybrid systems: periodic monodromy-matrix stability is control-related but beyond a standard introductory feedback-control course. |
| Q2-319 | A10 | BORDERLINE | Nonlinear feedback linearization: exact input-output linearization by state feedback is beyond the usual introductory feedback-control course. |
| Q2-325 | A10 | BORDERLINE | Trajectory-tracking feasibility: exact tracking through a reference slope jump under bounded actuation is outside the usual introductory feedback-control topics. |
| Q2-327 | A10 | BORDERLINE | Nonisolated equilibria: stability of a continuum of equilibria caused by redundant controller states is beyond standard introductory control coverage. |
| Q2-329 | A10 | BORDERLINE | System identification: parameter identifiability from a single steady operating point is more identification-oriented than introductory feedback control. |
| Q2-331 | A10 | BORDERLINE | Robust forward invariance under bounded disturbances; this is control-related but beyond the course's listed introductory feedback-control topics. |
| Q2-346 | A3 | BORDERLINE | Time-domain moment/mean-lag analysis of a closed-loop impulse response is control-related but beyond the course's listed transient-spec and steady-state-error material. |
| Q2-348 | A6 | BORDERLINE | Group-delay computation from differential loop-frequency-response data is control-related but beyond standard introductory Bode/Nyquist and margin material. |
| Q2-352 | A1 | BORDERLINE | Linearization of a switched periodic trajectory and computation of its one-period multiplier is control-related but beyond the course's basic linearization material. |
| Q2-355 | A8 | BORDERLINE | Quadratic performance minimization over stabilizing feedback gains is control-related but beyond standard introductory P/PI/PD/PID or lead-lag design material. |
| Q2-356 | A9 | BORDERLINE | Ordinary-versus-Abel convergence of a discrete-time closed-loop impulse-response sum is a z-transform subtlety beyond typical introductory sampled-data control. |
| Q2-375 | A10 | BORDERLINE | Nonlinear Lyapunov stability analysis, which is control-related but beyond the listed introductory LTI/state-space topics. |
| Q2-379 | A1 | OUT | Mechanical drivetrain modeling/optimization rather than control, since it asks for a gear ratio maximizing acceleration with no feedback or control-system analysis. |
| Q2-387 | A1 | OUT | Basic mass-spring mechanics rather than control, since it only computes a natural frequency/stiffness with no input-output or feedback content. |
| Q2-399 | A10 | BORDERLINE | Nonlinear stability of equilibria; deciding asymptotic stability for $\dot x=-x^{3}$ uses nonlinear stability analysis beyond the listed introductory linear-feedback topics. |
| Q2-408 | A4 | BORDERLINE | State-matrix stability via trace and determinant; control-related, but phrased as a standalone linear-algebra claim rather than explicitly as a control-system question. |
| Q2-413 | A4 | BORDERLINE | Internal stability under unstable pole-zero cancellation; control-related, but internal stability and hidden unstable modes are a more advanced nuance than standard introductory pole-location/BIBO tests. |
| Q2-418 | A10 | BORDERLINE | Describing functions for relay nonlinearities; this is nonlinear control analysis and is typically beyond the listed introductory feedback-control topics. |
| Q2-426 | A10 | BORDERLINE | Nonlinear equilibria of autonomous systems; it is control-related via linearization but more dynamical-systems-oriented than a standard introductory feedback-control topic. |
| Q2-432 | A9 | BORDERLINE | Sampled-data zero dynamics under zero-order-hold discretization are control-related but usually beyond the typical introductory discrete-time and sampling coverage. |
| Q2-439 | A9 | OUT | Pure inverse z-transform/sequence recovery is signals-and-systems material rather than a control question. |
| Q2-440 | A2 | OUT | Deriving the transfer function of a passive RC network is a circuits question with no control content. |
| Q2-457 | A10 | BORDERLINE | Nonlinear Lyapunov stability of an unforced pendulum equilibrium, which is control-related but outside the listed introductory stability tools of the course. |
| Q2-468 | A7 | BORDERLINE | Luenberger observer error dynamics are control-related but observers are beyond the listed state-space topics, which name observability but not observer design. |
| Q2-471 | A7 | BORDERLINE | Observer-based state feedback and the combined plant-observer characteristic polynomial are control-related but go beyond the listed state-space topics. |
| Q2-473 | A10 | BORDERLINE | Actuator saturation in a nonlinear feedback loop is control-related but beyond the listed linear-course topics. |
| Q2-474 | A10 | OUT | Sinusoidal steady-state response of an LTI system is essentially signals-and-systems and has no feedback-control content. |
| Q2-478 | A10 | OUT | Discrete-time sinusoidal steady-state response is essentially signals-and-systems and has no feedback-control content. |
| Q2-489 | A10 | BORDERLINE | Time-varying state-space stability; it asks exponential versus asymptotic stability for a nonautonomous system, which is usually beyond an introductory pole-based feedback-control course. |
| Q2-494 | A3 | OUT | Open-loop mechanical-system response; it is essentially a mechanics/final-value problem with no explicit feedback or controller content. |
| Q2-507 | A6 | OUT | Pure signals-and-systems frequency-response computation from an impulse response, with no feedback or control context. |
| Q2-521 | A10 | BORDERLINE | Integral performance index (ISE); control-related but integral error criteria are not part of the listed introductory topics. |
| Q2-523 | A10 | BORDERLINE | Nonlinear feedback with a dead-zone actuator; control-related but the nonlinear equilibrium analysis is beyond the listed linear introductory topics. |
| Q2-528 | A10 | BORDERLINE | Actuator allocation under quadratic command constraints; it is control-related, but mainly a static geometry/optimization problem outside standard introductory feedback-control topics. |
| Q2-529 | A8 | BORDERLINE | Bumpless transfer and controller-state initialization; it is control-related, but manual/automatic handoff implementation is beyond basic introductory PI/PID design. |
| Q2-531 | A10 | OUT | Open-loop stopping-distance mechanics; it only solves a braking ODE and integrates distance, with no feedback or controller-analysis content. |
| Q2-534 | A10 | BORDERLINE | Optimal control/minimum-energy trajectory generation; it is control-related, but uses calculus-of-variations or LQR-style ideas beyond an introductory feedback-control course. |
| Q2-535 | A8 | BORDERLINE | Anti-windup/saturation recovery in a PI actuator; it is control-related, but this implementation detail is beyond core introductory PI/PID design. |
| Q2-536 | A9 | OUT | Discrete-time noise filtering; this is a stochastic signal-processing covariance calculation with no feedback or control analysis. |
| Q3-003 | A6 | BORDERLINE | Bode sensitivity integral; it is control-related, but it relies on a specialized frequency-domain theorem beyond standard introductory Bode/Nyquist coverage. |
| Q3-004 | A10 | OUT | Stochastic linear prediction of a moving-average sequence; this is time-series/estimation material rather than introductory feedback-control from the course topics. |
| Q3-010 | A10 | BORDERLINE | Data-driven state-space identification and perturbation bounds are control-related but beyond the course’s introductory state-space material. |
| Q3-013 | A2 | BORDERLINE | Coprime-factor and polynomial-gcd feedback algebra is related to transfer functions but more abstract than standard introductory poles-and-zeros work. |
| Q3-014 | A7 | BORDERLINE | Observer gain optimization via spectral-radius minimization is state-space control, but observer design/optimization goes beyond the listed introductory A7 topics. |
| Q3-016 | A10 | BORDERLINE | Quantized nonlinear discrete-time servo dynamics are control-related, but the problem sits outside the course’s linear sampled-data material. |
| Q3-017 | A8 | BORDERLINE | Closed-loop transfer shaping with internal-stability characterization is controller-design material, but the internal stabilization aspect is beyond a typical introductory treatment. |
| Q3-018 | A8 | BORDERLINE | Prefilter design and sensor-bias response are controller-design topics, but the internal-stability/closed-loop-transfer formulation is beyond a typical introductory treatment. |
| Q3-021 | A7 | BORDERLINE | State reconstruction from noisy outputs via covariance-weighted least squares goes beyond the listed controllability/observability material. |
| Q3-025 | A7 | BORDERLINE | Reconstructing all real generators A from sparse state samples is a matrix-exponential/logarithm identification problem beyond standard introductory state-space topics. |
| Q3-026 | A1 | BORDERLINE | Parameter identification from sampled first-order data with unknown sensor bias and a transcendental uniqueness proof goes beyond the course's basic modeling material. |
| Q3-028 | A3 | BORDERLINE | Time-domain error-signal moment and zero-crossing analysis is control-related but beyond the course's usual transient-specification and steady-state-error material. |
| Q3-031 | A10 | BORDERLINE | Optimal control with an energy cost and a scheduled control blackout is control-related but beyond the listed introductory feedback-control topics. |
| Q3-032 | A10 | BORDERLINE | Feedforward model matching with pole restrictions and McMillan-degree minimization is beyond the listed introductory feedback-control topics. |
| Q3-045 | A3 | BORDERLINE | Open-loop step-response peak calculation uses transient-response material, but it is essentially a pure LTI/signals-and-systems problem with no feedback or controller analysis. |
| Q3-058 | A9 | BORDERLINE | Matched pole-zero discretization is a specialized digital-control discretization method that is often beyond a first introductory feedback-control course. |
| Q3-059 | A10 | BORDERLINE | Robust control: robust stability under additive uncertainty using the H-infinity norm and small-gain reasoning is beyond a standard introductory feedback-control course. |
| Q3-060 | A10 | BORDERLINE | Nonlinear control: describing-function prediction of relay limit cycles is beyond the standard introductory linear feedback-control syllabus. |
| Q3-062 | A9 | BORDERLINE | Deadbeat polynomial controller synthesis with explicit sampled-delay handling is a more specialized digital-control design topic than typical introductory coverage. |
| Q3-063 | A10 | BORDERLINE | Fundamental limitations/robustness: the Bode sensitivity integral with an unstable open-loop pole is beyond a standard introductory feedback-control course. |
