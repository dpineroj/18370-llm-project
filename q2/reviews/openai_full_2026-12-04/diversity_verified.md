# Q2 diversity review

**FAIL** across 545 accepted questions.

GPT-4.1 classified each question on the four rubric axes and reviewed each group sharing topic and task type for near-duplicates. Rule outcomes were calculated from the returned labels and cluster members.

## Rules

- R1 PASS — 10 topics
- R2 PASS — [('A3', 84)]
- R3 FAIL — [('B1', 197)]
- R4 FAIL — [('C2', 331)], C3=111
- R5 PASS — 4 representations
- R6 FAIL — 108/545 clustered, largest cluster 5

## Counts

A3=84, A9=69, A7=66, A6=65, A8=58, A2=55, A1=54, A4=41, A5=41, A10=12

B1=197, B3=145, B2=117, B4=54, B6=18, B5=14

C2=331, C3=111, C1=103

D1=300, D3=131, D2=83, D4=31

## Near-duplicate clusters

- 29, 533 — Both ask for the (exact) inertia/response time constant as seen by the motor in a two-inertia (motor+load) system with gear ratio given, differing only by specific values and required quantity (inertia vs. time constant), but use equivalent plant models and require combining inertias across a lossless gear.
- 172, 246 — Both ask for the steady-state gain/torque for a DC motor subject to a constant voltage and given electrical/mechanical parameters, differing by specific parameter values and whether speed (gain) or torque (stall) is required, but both are static analyses at equilibrium with similar governing equations.
- 174, 195 — Both ask for the steady-state drive/terminal condition for a vehicle subject to constant input force/push and resisting friction (linear viscous/friction and incline in 195 and only viscous in 174), differing only by parameter values and exact nature of resistance, but both require balance between drive and resistance for equilibrium.
- 196, 166 — Both ask, for a system where storage (water or heat) balances loss and constant input, for the equilibrium input required to hold at a particular steady state; both additionally ask for a parameter of the linearized model (pole/time constant), differing only by context (tank vs oven), but mathematically equivalent.
- 227, 514 — Both ask to find parameters or form of first-order transfer function G(s)=K/(τs+1) given different information (explicit function vs response characteristics). Differ only in how K and τ are specified or determined.
- 436, 460 — Both ask for the transfer function of a system with two first-order elements (poles), no zeros, and different parameterizations (arbitrary a,b vs p1,p2). Differ in names and the subtraction operation in the output (436) vs only DC gain constraint (460).
- 355, 364 — Both ask for all real k such that a specified mechanical feedback or actuation configuration (with spring, damper and actuator) gives strictly negative real parts (internal poles/all equilibria asymptotically stable); they differ in mechanical setup and details of the system.
- 371, 396 — Both ask for the exact open interval of real gain values (K or k_i), as an ordered pair or interval, giving closed-loop stability (roots/characteristic polynomial strictly negative real parts). They differ in system being analyzed.
- 268, 301 — Both concern the closed-loop polynomial equation D(s) + K N(s) = 0, with questions about the behavior of roots as a function of gain K. 268 asks for limiting behavior of a root as K→∞, while 301 asks for the sensitivity (ds/dK) at a finite simple pole s₀ and gain K₀.
- 211, 496 — Both ask for unity negative feedback with L(s)=K/(s+1)^3, K>0, with K set for a specified gain margin of 2, and then require a derived quantity: 211 asks for K, 496 asks for steady-state error for that K.
- 131, 421 — Both ask about properties of changing coordinates (similarity transformation/diagonalizability) for specific 2D systems, differing in the matrices involved.
- 253, 495 — Both questions involve the discrete-time system H(z) = 0.5/(z-0.5) with zero initial conditions: 253 asks for the output y[3] to a unit step, 495 for the amplitude of the steady-state output to a cosine input. They differ only by the input.
- 8, 303 — Both questions ask about the possibility of constructing a causal, BIBO-stable rational inverse/pre-filter for a biproper SISO transfer function, differing only in the specific transfer function parameters and surface wording.
- 185, 18 — Both concern phase lead of lead compensator/network C(s). 185 asks for the max phase lead in degrees for given C(s); 18 asks for the zero location maximizing phase lead at specified frequency for general form. Both differ in values (numbers) and surface wording, but are about the maximum phase lead of a lead compensator.
- 208, 210 — Both ask for the controller gain to achieve a specific pole location for a classical unity-feedback plant (plant C(s) with controller). 208: Place pole at s=-4, find K. 210: Achieve repeated real pole (critical damping), find K_i. They differ in plant/controller form and goal location, but are structurally identical and about closed-loop pole placement by choosing controller gain.
- 373, 392, 519 — All ask for a quantity related to percent overshoot or its corresponding damping ratio/constraint in standard second-order systems. They differ in which of: overshoot, damping ratio, or gain constraint is provided or required.
- 182, 215, 498 — All refer to the steady-state output or accumulated output response of the closed-loop system with plant P(s)=1/(s+1) (or similar first-order plants), unity feedback, and a step input (either as input or disturbance). They differ in the controller structure and whether the response is output value or integral.
- 13, 300 — Both questions ask if a specific real point strictly to the left of an open-loop pole lies on the root locus for $L(s)=K/(s+a)^2$ (or similar), varying only the value of $a$ and the precise point of interest; both require a yes/no (true/false) answer and justify regarding the sign of the gain.
- 453, 530 — Both deal with rational z-transform expressions involving the denominator (z-1)(z-0.5) and their implications for time-domain behavior: 453 asks for the inverse z-transform sequence, 530 asks for the ramp steady-state error given a closely related open-loop transfer function.
- 309, 56 — Both ask for the exact coefficient multiplying the input/command in the one-step sampled update of a first-order system with continuous state, but differ in general parameterization: 309 uses arbitrary decay rate a, 56 uses a specific value (a=5).
- 380, 387, 500, 461, 491 — All require finding the output/response of a first- or second-order linear system (with transfer function or ODE), given a specific input and initial rest/initial condition. Differ in the transfer function, input (unit step, impulse, ramp, or sinusoid), and parameter names.
- 515, 518, 521 — All require expressions for key quantities in single-loop feedback systems with proportional/PI/PD controllers, given system and controller parameters. Differ by plant/controller transfer functions and the quantity asked (initial output, integral of error, steady-state error).
- 383, 19 — Both ask for the squared (magnitude) amplitude ratio of a rational transfer function evaluated at $j\omega$ as a function of $\omega$, differing only in the transfer function: 383 is for $L(s)=K(s+10)/[s(s+1)]$, 19 is for $G(s)=(s+5)/(s+7)$. Both require the exact rational function in $\omega$.
- 194, 245 — Both questions involve the matrix A with rows (0,1), (-2,-3) for the system \( \dot{x} = Ax \). One asks for the (1,2) entry of the state-transition matrix \( e^{At} \) as a function of t, the other for the (1,1) entry of the symmetric solution P to the Lyapunov equation \( A^T P + P A = -I \). Near-duplicate because both concern standard matrix functions/solutions for the same explicit A; differ only in the specific matrix property (state transition entry vs Lyapunov solution entry) but are about the same underlying matrix instance.
- 382, 402 — Both ask about the location of roots of degree-4 real polynomials and whether all roots have negative real part; one is for a specific polynomial (382), the other is a general claim (402).
- 269, 499 — Both ask about closed-loop stability for all positive gain K>0 for explicit unity feedback loop transfer functions differing only in the particular formula for L(s).
- 411, 118 — Both ask about stability at the equilibrium for similar nonlinear scalar systems of the form \( \dot x = -cx^3 \) (differing only in the presence of a Lyapunov function and a constant condition in 118).
- 26, 186 — Both ask for the exact controller gains for a unity negative feedback loop with a first order plant and a PI controller, requiring certain closed-loop pole locations and specific steady-state criteria. They differ in the plant parameters and precise numeric requirements, as well as in whether both PI gains or only kp is requested.
- 61, 297 — Both analyze Nyquist point(s) with additive complex uncertainty filling a disk, asking for the largest radius or parameter range such that the disk remains a safe distance from -1; they differ in numerical values and variable names.
- 155, 207 — Both consider unity-feedback loops with P controllers for the plant 1/(s(s+1)), asking for the precise P gain to meet a stability-related criterion (stability limit vs. specified phase margin). They differ in exact criterion and presence/absence of delay.
- 389, 414, 454, 466, 473 — All questions ask for the transfer function of a classic engineering system (mechanical/electrical/thermal) from input to output, differing only in the physical scenario: DC motor (389), rotational inertia-spring-damper (414), cascaded RC circuit (454), mass-spring-damper with base excitation (466), and thermal circuit (473).
- 444, 488 — Both ask for the characteristic polynomial of a closed-loop/observer system for a double integrator plant, expressed in terms of the same parameters (k1, k2, l1, l2/a), differing only in whether it is plant+observer joint system (488) or estimation-error dynamics (444) and minor surface formulation.
- 313, 335 — Both require finding the set of gains for a scalar system (plant or error equation) so the state (or error) converges to zero with specific monotonicity or exponential decay constraints, potentially for all initial states/intervals. They differ in plant dynamics (discrete vs sampled continuous) and details of monotonicity vs contraction.
- 43, 157 — Both ask for characteristics of the closed-loop poles at the stability boundary, including the frequency of sustained oscillations (poles on the imaginary axis) for a continuous-time system, differing in the system and what other information must be reported.
- 422, 445 — Both ask whether a property of a compensator/controller causes its frequency response to increase without bound at high frequency or not, with a true/false answer. 422 focuses on a PID controller's integrator, while 445 focuses on a lead compensator, asking about high-frequency gain and noise. Surface wording and specific transfer function differ but both address high-frequency gain effects.
- 456, 503 — Both ask for a property of a PID/PI/PD controller given in standard forms, answering for an algebraic expression in gains as a function of the controller coefficients. They differ in which controller (PI vs. PD with filter), which parameter, and the specific parameter to relate algebraically (time constant versus high-frequency gain), but both require manipulating or interpreting the canonical controller formula for a specific representation.
- 72, 105 — Both ask if a finite-dimensional system can realize a pure delay exactly, but differ in the system (continuous state-space with a chain of lags vs. sampled shift register) and the delay value (6 s vs. 13 half-samples).
- 375, 433 — Both ask about stability of a discrete closed loop or its origin for a given difference equation or system, differing in problem data (characteristic polynomial vs. system equations).
- 431, 457 — Both ask if a discrete system with a given difference equation or transfer function is causal or BIBO stable, differing in the given equations and specific property (BIBO stability vs. causality).
- 410, 446, 465, 474, 479 — All are of the format 'Claim: (property) holds for all rational/stable/causal systems under a transformation or mapping—true or false', differing in the specific claim made (forward-Euler stability, minimum-phase discretization, root locus mapping, digital-implementation stability, finite impulse response for all-poles-at-zero).
- 223, 232, 234, 344 — All ask for the DC gain or DC value of some transfer function (i.e., value at s=0). They differ in surface wording and the specific system (transfer function or closed-loop system) provided, but are all requesting the same quantity for different configurations.
- 176, 225, 233, 345 — All ask for the finite zero(s) of a specified transfer function (or system). They differ in wording (sometimes 'zero exactly', 'finite zero', 'find that zero'), and supply different systems or representation, but each wants the location of a transfer function zero.
- 71, 102 — Both require designing a first-order compensator/controller C(s) or F(s) with prescribed transfer function properties; they differ in numerical values but are structurally the same (compensator design via transfer functions).
- 262, 438 — Both ask for the breakaway point gain for root loci of transfer functions with two real poles (of form K/(s+a)(s+b)), differing only in parameterization: 262 gives specific numbers (s(s+4)), while 438 asks in terms of generic parameters (a, b).
- 374, 477 — Both ask about the phase margin of a unity negative feedback loop L(s)=K/[s(s+a)] for varying K>0. 374 asks if phase margin is always positive for every K>0 and a=8; 477 asks if increasing K strictly increases phase margin for a=1. They differ in the value of a and the nature of the claim about phase margin.
- 427, 439 — Both questions ask about properties/consequences of linear vs nonlinear dynamical systems (superposition property for responses in 427, uniqueness of equilibrium for 439), and both require determining if a general structural claim about system classes (linear, nonlinear) is true or false. The difference lies in the specific property addressed, but both fundamentally test distinguishing dynamical system classes by universal properties.
