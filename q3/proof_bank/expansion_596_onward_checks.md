# Independent item review from Q3-596 onward

A separate Codex reviewer read each item using only its own text as question evidence. Each pass covers course relevance, complete data and conventions, a unique gradeable result, an explicit task and text-only solvability. The mathematical check assesses agreement of the key with the question. This review does not classify diversity or record any baseline responses.

## Q3-596 through Q3-604

All nine questions pass all five criteria and their reference keys agree with independent derivations. SHA-256 of the contiguous raw bytes from the first heading through the last topic, with trailing newlines removed: `a4518d91205daf57f4df4fd1d970f9ce891b6dffaddcc69c411e2eee627a6310`.

| ID | Independent mathematical check |
|---|---|
| 596 | Squaring the ballistic return-speed equation gives h_next=(r√h+b/2)². The two positive square roots reduce it to the two-point affine law with slope 1/2 and intercept 1. Its fixed point has apex height 4, and the flight up and down takes 4 time units. |
| 597 | The plateau edges determine x−C=−(t−1)(t−4). At t=0 this is −4, so the initial reading is uncensored. Thus C=4, and the vertex of 5t−t² is only 25/4. |
| 598 | Subtracting quantizer outputs preserves the residue class modulo Δ. After a pair of updates its two alternating representatives are forced, with ties consistently rounded into the left-closed interval. Equal-length fundamental intervals contain each other only when their left endpoints coincide. |
| 599 | The sine eigenvectors diagonalize the symmetric chain. For a/b=2 the slowest positive decay is 2b(1−cos(π/(n+1))), tending to zero. Other ratios either lose finite-length stability or supply a positive uniform rate. |
| 600 | Return attenuation must be exactly 1/2. In the driven segment, variation of constants gives a strictly decreasing combination of one point exponential and its unit-interval integral. The values at 1 and 2 straddle 1/2, and the period map has multiplier strictly inside the unit interval. |
| 601 | On the available set the centered endpoint kernel has squared length 2[(1/2)³−(1/6)³]/3=13/162, and is orthogonal to the constant kernel. Orthogonal projection gives the unique least-energy solution with reciprocal energy 13/162. |
| 602 | In scaled inputs (u1,√2u2), the symmetric gain matrix has trace 9/2 and determinant 3/2. Its larger eigenvalue is (9+√57)/4, simple. The generalized eigenvector equation and input ellipse recover exactly the two displayed antipodes. |
| 603 | For K<0 the stationary points of the translated cubic are ±√(−K/3). Their product of cubic values is K²(1+4K/27), giving the threshold. Expanding (x+3/2)²(x−3) confirms the signs and multiplicities, and K=0 collapses to x³. |
| 604 | Analyticity of both feedforwards at their respective inverse-plant poles forces zeros at −1 and −2. Strict properness makes order three minimal. The only permissible non−4 model pole is a single −3 shared with the plants. At degree three the numerator and both possible monic denominators are fixed up to the DC normalization, and direct substitution yields permissible feedforwards. |

## Consolidated Q3-596 through Q3-614 review

All 19 pass (a)–(e) individually, including the revised Q3-601. The amended block from Q3-596 through Q3-614, stripped only of trailing newlines, has SHA-256 `0aebc4eb597c3eb46513499363f4c996444b6333588178386a84f31dd7ce330d`.

| ID | Independent mathematical check |
|---|---|
| 601 revised | The removed interval has mass 1/3 and center 1/2+d. The available-set mean shifts by −d/2, and its centered moment is the full inertia 1/12 less the missing inertia 1/324+d²/3 and recentering correction d²/6. The variance loss is strictly positive for either direction of displacement. Orthogonal projection therefore gives the stated minimum uniquely at the centered blackout. |
| 605 | The zero pins φ+ω at an odd multiple of π/2. Positivity at sample zero forces φ+ω=π/2 modulo 2π. Direct values of the first four unit cosines are sin ω,0,−sin ω,−sin 2ω. The inferred gains exist at every point of the specified open interval. |
| 606 | The unforced two-tick multiplier is 2b. With v+w=5 and w=2v+1 the two readings are 4/3 and 11/3, so the return fixes b=1/11. Direct substitution gives the row mean 5/2 while the averaged gain 23/22 sends small disturbances away. |
| 607 | Positivity and invertibility of a real scalar exponential exclude z≥2. For 0<z<2 the logarithmic difference log(1+z/2)−log(1−z/2) has derivative 1/[1−(z/2)²]>1 and starts at zero. The fitted rate exceeds a and blows up as z tends to 2. |
| 608 | Energy over an arbitrary hold is proportional to (1−kτ)². Its vertex is at τ=1/k, so it is decreasing throughout exactly when h≤1/k. The endpoint lies strictly below the initial energy when 0<kh<2. Reversal, equality at kh=2, and zero initial velocity are covered. |
| 609 | The two extremes are bang-bang in the command derivative, with switches at (T±b/L)/2. Their area difference is twice the triangular allowance (L²T²−b²)/(4L), and one is the time-reversed complement of the other about b. Convex interpolation realizes the entire closed interval. |
| 610 | Equality of the lengths in the two-term first-harmonic phasor sum forces w²=(1−w)² even for arbitrary signed weights. Antipodal phases then double to identical second-harmonic phases, excluding exact cancellation. |
| 611 | The two radius-less-than-one frequency circles are confined to the right half-plane, so each argument returns to zero on the half-turn. The unwrapped change fixes three ticks. The endpoint gains give the nonsingular system α+3β=2, 3α+β=2, hence both parameters equal 1/2. |
| 612 | Upper and lower comparison with the parabolas of constant curvature ±A force error at most At(h−t)/2. To attain the global maximum the contact must be at the midpoint. A convex error difference bounded above by zero cannot touch zero inside unless identically zero, proving the trajectory classification. |
| 613 | An on fraction 2/3 gives a phase arc of length 4π/3, whose endpoint has cosine −1/2. Integrating the cosine over that arc gives the multiplier 3√3/(4π). Thus both b and A are determined by the conditional mean, and time scaling leaves the statistics invariant. |
| 614 | Only the cyclic order beginning at 8/9 avoids assigning a decay step to the 2/9 to 8/9 transition. The non-impulse ratios both give −1/2. At the forcing tick the innovation is 8/9−(−1/2)(2/9)=1, an independent check of c. |

Targeted novelty screening inspected related coefficient-recovery, periodic-mean, slew-rate, interpolation and stability work in the working bank and searched related wording in Q1/Q2. Q3-600 and Q3-606 are the closest pair within this review. They both recover scalar phase information from steady periodic response. The former uses the two phase ordinates and must establish uniqueness of a transcendental dwell-flow inversion; the latter uses one mean and phase closure to test the invalid averaged discrete model. Q3-609 optimizes an integral over slew-limited commands, whereas Q3-612 characterizes every trajectory attaining a pointwise interpolation-error bound. These are distinct mathematical targets. This targeted comparison is not a full-set R6 verdict.
