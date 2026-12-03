# Independent checks of additions from Q3-561

For each row I read the complete question, solved the requested conclusion from that question alone, and checked (a) controls relevance, (b) sufficient data and conventions, (c) a unique gradeable result, (d) an explicit output and (e) text-only solvability. “All five” means a pass on each criterion. Duplicate screening compared the quantity being requested and the proof needed to find it. The difficulty column is my assessment.

## Q3-561 through Q3-576

The SHA-256 of the bytes from the heading of Q3-561 through the topic of Q3-576, ending with a single LF, is `0c5d815bd70910c0748e3d04170345a443c0ba2d1e0f95469a930aa329a7b5b2`.

| ID | Wording | Difficulty | Independent key check |
|---|---|---|---|
| 561 | All five | C2 | The 3 N and 5 N jumps pin the threshold permutation. The on-relay sets after each turn are {1,2,3}, {1}, {1}, {1}. Final force is 2 N. |
| 562 | All five | C3 | The two offsets solve for r=3 and b=2 mm. At the end of the loop the range of possible y is [min(3,H-3),3] for H>0. Singleton first occurs at H=6 mm. |
| 563 | All five | C3 | In less than a semicircle the convex hull omits zero. At exactly a semicircle its supporting line through zero touches only the two endpoints, whose unique balance has weights one half. |
| 564 | All five | C3 | Vanishing of value and angular derivative at pi/3 forces divisibility by (z²-z+1)². Its value at one is one and its coefficient of z is -2. This proves minimal degree and excludes nonnegative taps there. |
| 565 | All five | C2 | Squared-magnitude denominator excess divided by frequency squared is affine and increasing in frequency squared. Its zero-frequency limit has to be nonnegative. The resulting quadratic in h has only one positive boundary. |
| 566 | All five | C2 | The currents at V=9.5 are 2.5,3,0.5 A. At V=8 they are 4,3,2 A, with two caps active. Monotonicity between these voltages and on either side gives [6,9) A. |
| 567 | All five | C2 | The incident wave at the second arrival has amplitude -1/6 V. The original reflected amplitude is 1/2 V, giving source coefficient -1/3. Each delay around the loop is 4 microseconds and the converging jump sequence sums to 9/7 V. |
| 568 | All five | C2 | Substituting shutoff time log(7/3) gives peak output 4/7, rising crossing log(4/3), and declining crossing log(16/3). Peak exceeds the threshold and each branch is injective. |
| 569 | All five | C3 | Spectrum factorization leaves two reciprocal real taps; c=1/2 with v=4 and c=2 with v=1. Uncorrelated inputs with positive variance force every error-filter coefficient to vanish for exact recovery. The unique causal inverse is summable only for c=1/2. |
| 570 | All five | C3 | With independent r,w of variances 6,21, substitution gives u=(r-w)/3 and y=(2r+w)/3, hence var(u)=3 and cov(u,y)=-1. The chart's nonzero probe cross-moments fix both original gains. |
| 571 | All five | C2 | Subtracting noise power must leave a positive semidefinite matrix of rank one. Only the smaller spectral root 3 works. A unit first coefficient then forces w=(1,i), conjugated in the output. |
| 572 | All five | C3 | For positive weight products the adverse endpoint is 3/4. For negative products it is -1/2. The resulting quadratics decrease toward 1 on the allowed pieces left of w=1 and increase to its right, with a unique minimum there and a flat maximum over correlations at w=1. |
| 573 | All five | C2 | The positive square root of the contour matrix has equal diagonal entries 2 and off-diagonal entries 1. Substituting (1,-1/2) gives force (3/2,0). The sign is fixed by positive inertia. |
| 574 | All five | C2 | The impulse preserves total momentum 4. Center-of-mass kinetic energy is therefore constant and the relative-motion energy changes by (c²-1)/3. The old relative speed is -1, explaining zero impulse only at the lower endpoint. |
| 575 | All five | C3 | The observed center speeds imply unit quadratic and cubic restoring coefficients. Rescaling displacement by amplitude leaves integrable inverse-square-root endpoint behavior and strict pointwise decrease of the time density. |
| 576 | All five | C2 | For epsilon unequal to 1 direct convolution yields a deficit tending to epsilon. At epsilon=1 it equals 1-(1+t)exp(-t). The positive actuator deficit and unit-gain stable output kernel show the deficit stays strictly below epsilon at every finite time. |

I found no R6 pair in this batch. Q3-532 identifies relay timing and hysteresis in a switched trajectory, while Q3-561 uses force increments to label different relays and identify their threshold permutation. Q2 d153 and d357 concern a prescribed backlash reversal; Q3-562 instead calibrates an unknown element, propagates the entire admissible state interval and proves the first excursion producing a singleton. Q3-513 fixes the order and uses a simple conjugate-root pair, whereas Q3-564 requires minimum degree under a second-order rejection constraint and tests positivity at that degree. Q3-015 predicts correlation from known delay-line taps, whereas Q3-569 factors unknown taps from lag observations and rejects the noninvertible branch. Q3-413 through Q3-422 cover known-covariance sensor blending and its extensions. Q3-572 instead optimizes a piecewise worst-case envelope over an uncertain correlation and determines the complete adversarial set.

## Q3-577 through Q3-586

| ID | Wording | Difficulty | Independent key check |
|---|---|---|---|
| 577, original draft | All five | C2 | The measured half-decay fixes the heating asymptote at 3 and the leak at 0. Equal half-cycle times give duty 1/2; integration gives mean temperature 3/2. Originality concern recorded below. |
| 578 | All five | C3 | The forward and backward Lipschitz cones meet at the positive extremum. Enforcing equality in both path-length bounds requires speed +v and then -v almost everywhere. Mirroring time covers the absolute error. |
| 579 | All five | C2 | The signed integral of the ramp bias against the positive impulse kernel is affine with nonzero slope in lambda. Its zero weights later times more heavily than their reflected early partners, but gives positive mass strictly below the right endpoint. |
| 580 | All five | C2 | Stack the even row and first propagated odd row. Loss of rank requires a quarter turn modulo a half turn. There the two-tick dynamics are minus identity, and all later rows have the same kernel. |
| 581 | All five | C2 | The squared ratio of gain corners is fixed by the tangent phase equation and the peak location fixes their product. Direct evaluation at the proposed corners gives magnitude 4, phase pi/6 and peak frequency 6. |
| 582 | All five | C2 | For all finite sectors the real part must be nonnegative. Cross multiplying by the positive squared denominator yields 1+(2q-1)w². At the critical multiplier it is strictly positive for every finite frequency. |
| 583 | All five | C2 | The impulse sign is the sign of A-Br+Cr² on 0<r≤1. Checking its contact and the endpoint gives the piecewise sharp upper bound. The integrated DC condition selects exactly one residue B. |
| 584 | All five | C3 | Post-command internal dynamics have multiplier exp((t-T)/2), forcing x(T)=0. Solving backward from this condition yields exactly one initial state and the moment cancellation criterion for starting at zero. |
| 585 | All five | C2 | Independent coefficient recovery yields a=3, b=7/2 and sigma=1/2. The constant and linear coefficients remain strictly positive for every nonnegative gain. |
| 586 | All five | C2 | The product signal traces one nonzero harmonic about its DC mean. Uniform phase exactness of two equal samples requires opposite harmonic phases, and the complete set of positive sample spacings follows. |

Q3-577's original draft combines the crossing calculation of Q3-163 with the cycle-average identity of Q3-165, preceded by fitting a heat leak. I flagged the overlap for revision under the user's originality requirement. The other nine items have distinct targets. Q2 d024 uses a known lead pole to recover a single zero from the frequency of peak phase. Q3-581 must separately determine the corner ratio from the peak height before it can reconstruct the entire compensator.

## Q3-577 replacement and Q3-587 through Q3-595

| ID | Wording | Difficulty | Independent key check |
|---|---|---|---|
| 577, replacement | All five | C3 | Timing endpoints give affine maps (3+x)/8 and 1+x/6. Their repetition converges to 3/7 and 6/5, and preserves order against arbitrary switching at every cycle. Either constant endpoint timing attains the corresponding limit. This invariant-interval target resolves the earlier originality flag. |
| 587 | All five | C2 | Direct stationarity in the two-command problem gives equal optimal commands -px0/(1+2p). Matching the one-command gain gives q=p/(1+p). Both optimum costs equal p x0²/(1+2p). |
| 588 | All five | C3 | The unique bounded homogeneous two-sided solution is zero. The inverse impulse has entries -2^-j at index -j for j≥1. Deleting its past changes exactly one output, at the truncation boundary, by magnitude 2^-m. |
| 589 | All five | C2 | High-frequency resistance is 2 and both simple-pole residues equal 1. Scaling each pole-residue form to a unit denominator constant gives (1,1),(1/4,1/4); two distinct poles require two sections. |
| 590 | All five | C2 | Independent DC balances give equal conductances 1. The output-zero condition is C2 s=-2, and the high-frequency asymptote gives sZ=1/C1. The determinant is -1 at the candidate zero. |
| 591 | All five | C2 | Clamping fixes the second diagonal at 5. The free frequencies determine eigenvalues 1,9 and hence the first diagonal is 5 and the negative stiffness entry is -4. Directly solving the two static equations gives first displacement 4/9. |
| 592 | All five | C2 | Even a short or open termination enters [1,2] after one stage. Distances thereafter contract by at least a factor four, proving uniform convergence to the positive fixed point. |
| 593, original draft | All five | C3 | Solving for the added port current produces a readout 3-3g/(1+2g). The inverse at 9/5 gives g=2; the lower endpoint 3/2 is an unattained limit. Originality concern recorded below. |
| 594 | All five | C2 | Multiplying the arithmetic mean resistance by the mean conductance gives a constant plus a strictly positive multiple of the variance of a Bernoulli duty indicator. Only the endpoints give ratio one; identical dwell times uniquely maximize it. |
| 595 | All five | C2 | The measured modal decay matrix yields two independent equations in three damper coefficients. Its null vector is (1,0,-1). Intersecting the affine solution with the nonnegative orthant gives the full segment, on which the outer sum equals 2. |

The inverse-command target in Q3-588 differs from the causal finite-interval minimax problem in Q3-517. Q3-593's original draft repeats the rank-one readout update and finite-versus-limiting target argument of Q3-519 in a resistive network. I flagged it for replacement under the user's originality criterion.

## Q3-593 replacement

All five course wording criteria pass. Independent mathematics yields the bridge-balance condition bc=ad. For fixed boundary voltage, adding the conductance increases the quadratic dissipation pointwise. Equality of the minima is equivalent to the original unique optimizing internal voltage satisfying the new wire's zero-voltage constraint. Otherwise compact sublevels and strict convexity give a strictly positive current increase. This is a distinct proof target from the rank-one readout range in Q3-519. Difficulty C3. The earlier originality flag is resolved.

## Q3-596 through Q3-604

| ID | Wording | Difficulty | Independent key check |
|---|---|---|---|
| 596 | All five | C3 | Converting the observed apex pairs to speed pairs gives 2→3 and 4→4, hence the affine speed map with slope 1/2 and offset 2. Its fixed speed is 4, giving a limiting total flight time of 4. |
| 597 | All five | C2 | The reading at launch is strictly below the plateau, so it equals true x0=0. The two plateau-boundary roots give axis of symmetry at 5/2 and coefficient of t equal to 5. The discriminant of the height-8 equation is negative. |
| 598 | All five | C3 | Each stage chooses a unique half-open-interval representative modulo the same step. The representatives coincide exactly on their overlap. All residues can coincide only if the two equal-length intervals coincide, which fixes r=0. |
| 599 | All five | C3 | The sine modes satisfy both endpoint conditions and give n distinct eigenvalues. At the ratio 2, the slowest decay exponent is 2b[1-cos(pi/(n+1))], strictly positive but tending to zero. |
| 600 | All five | C2 | The cooling half-cycle halves the reading and fixes b. The heating half solves 2a=4+(a-4)exp(-a); its integral representation is strictly decreasing in positive a before clearing denominators, giving only one admissible root between 1 and 2. |
| 601, original draft | All five | C2 | At zero terminal speed one may center the time kernel. On the two available intervals its squared norm is 13/162, giving the attained energy 162/13. Originality concern recorded below. |
| 602 | All five | C2 | The cross-term sample fixes a Gram off-diagonal of one. In normalized input coordinates the symmetric eigenproblem has trace 9/2 and determinant 3/2. Positive definiteness ensures realization, and distinct eigenvalues leave exactly two oriented maximizing inputs. |
| 603 | All five | C2 | A multiple root of x³+Kx+K requires K=-3x². Substitution yields -x²(2x+3)=0, identifying the triple and double degeneracies. The sign of the discriminant on the complementary intervals confirms both counts. |
| 604 | All five | C3 | Both plant zeros must remain zeros of M, while a distinct M pole surviving division can cancel only against one copy of the shared plant pole. Strict properness needs degree at least 3, with the two possible denominator allocations in the key both realized. |

Q3-601's original draft shares the rest-to-rest double-integrator energy objective of Q2 d061 and the endpoint minimum-energy projection of Q3-508. The blackout changes the integration domain. I recommended making the location of the blackout itself the decision variable to give the problem a distinct mathematical target.

## Q3-601 replacement and Q3-605 through Q3-624

| ID | Wording | Difficulty | Independent key check |
|---|---|---|---|
| 601, replacement | All five | C3 | For a missing centered interval shifted by d the available first centered moment is -d/3, total mass 2/3, and second centered moment 13/162-d²/3. Removing the squared mean contribution gives 13/162-d²/2, uniquely maximal at d=0. This scheduling target resolves the earlier originality flag. |
| 605 | All five | C3 | The zero stem fixes phase up to parity. Positivity of the first gain fixes parity. Both surviving gain formulas are positive for every interior frequency and give the four observed ordinates. |
| 606 | All five | C2 | Solving the mean and first map gives phase values 4/3 and 11/3, from which the second map gives b=1/11. Perturbations contract over a cycle, whereas the averaged one-step multiplier exceeds one. |
| 607 | All five | C2 | Taking the real logarithm of the update requires positive multiplier. Integrating the derivative of the log ratio bounds the modified rate strictly above the original and proves the infinite-rate endpoint. |
| 608 | All five | C2 | Velocity is an affine segment through the initial value. To prevent an internal energy reversal the segment must stay on the initial sign side. The weaker endpoint test requires only an end speed of smaller magnitude. |
| 609 | All five | C3 | Intersecting the start and end speed cones constructs both feasible endpoint-command envelopes. The upper area minus the straight-line area is a triangle of area (L²T²-b²)/(4L); reflection yields the lower area and convex combinations fill the interval. |
| 610 | All five | C3 | First-harmonic rejection with two real weights forces equal weights at opposite phasors. The second-harmonic phasors then coincide, making simultaneous rejection impossible. |
| 611 | All five | C2 | The non-delay factors lie in the right half-plane and have positive real endpoints. The measured phase variation therefore recovers delay three exactly. Solving the two real gain equations gives alpha=beta=1/2. |
| 612, original draft | All five | C2 | Subtracting the extremal parabolas makes the signed interpolation remainders convex. Equality in the convex chord bound at the midpoint forces equality all the way to the endpoints, identifying both extremizers. Originality concern recorded below. |
| 613 | All five | C2 | Duty fixes the endpoints of the positive sinusoidal arc. Its conditional cosine average is sin(theta)/theta, giving one amplitude and bias. Neither statistic depends on positive frequency. |
| 614 | All five | C2 | The sole admissible cyclic placement has consecutive ratios -1/2,-1/2. All other placements require a ratio 4. At the identified phase c equals output minus r times the preceding output, namely 1. |
| 615 | All five | C3 | With constant unit disturbance, the first output derivative at the origin fixes alpha=0. The second then equals one, demonstrating an independent disturbance path with no state-feedback influence at that derivative order. |
| 616 | All five | C3 | Writing the candidate error derivative in e,y,x2,d, the disturbance coefficient forces ell=1. Matching the remaining y and x2 coefficients gives the unique stable error pole -3 and injection -2. |
| 617 | All five | C2 | The second component is a repeated-pole transient proportional to t exp(-ell t); its derivative changes sign at 1/ell. The trip uses a closed inequality, excluding ell=e M. |
| 618 | All five | C3 | Restriction to each repeated eigenspace bounds row count below by its dimension. Reusing output coordinates across distinct eigenspaces works because interval exponentials with their distinct real exponents are linearly independent. |
| 619 | All five | C2 | The square of signed pole separation is trace squared minus four times determinant, equal to 1+4k. The sole admissible k gives poles -2,-5. |
| 620 | All five | C2 | The endpoint-difference actuator annihilates the even difference mode. Each adjacent-pair force hits both difference modes; their exponential kernels are linearly independent and their Gram matrix maps coefficients onto arbitrary terminal differences. |
| 621 | All five | C3 | In coordinates aligned with v the first column of K is fixed; the Schur inequality determines the least possible complementary diagonal entry. Equality gives precisely the rank-one solution. Zero first diagonal permits only a vanishing first column. |
| 622 | All five | C2 | The squared axis projections determine absolute coordinates; the diagonal measurement forces equal signs. The two signed states remain indistinguishable for all quadratic readings. |
| 623 | All five | C3 | First-clock aliases differ by full turns and conjugation. A full turn at clock one becomes a half-integer multiple of full turns at clock two. Multiplication by -1 maps the measured purely imaginary unordered pair to itself. |
| 624 | All five | C2 | Three successive flat-output conditions force x1+x2=c, x1=x3 and x2=0. The one candidate is a fixed point, proving global continuation. |

Q3-612's original main request, the sharp maximum chord error over time and its extremizing paths, coincides with Q3-578 despite different derivative hypotheses and proof tools. I recommended changing it to minimax placement of an additional measurement. The endpoint cones in Q3-609 produce an integrated reachable interval with a convex-combination sufficiency proof. The bounded-initial-state, sensor phase reconstruction and arbitrary-initial-state tasks elsewhere in this batch have distinct proof targets.
