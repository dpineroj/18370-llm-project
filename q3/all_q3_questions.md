## Question 3

### Q3-001

**Question:**
Two sensors used in feedback read $y_1=x+b$ and $y_2=\alpha x+b$ for an unknown drift $b(t)$ common to both. For known $\alpha\ne1$, design the unique constant weights $(w_1,w_2)$ such that $w_1y_1+w_2y_2=x$ for every $x,b$.

**Correct Answer:**
$(1/(1-\alpha),-1/(1-\alpha))$

**Topic:**
Parallel sensor bias rejection

### Q3-002

**Question:**
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{30(s+0.5)(s+4)(s+5)(s+6)}{(s-0.5)(s-5)(s^{2}+0.08s+4)(s^{2}+0.4s+100)}
$$
The table lists $L(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0000 | 1.8000 | 0.0000 |
| 0.6000 | -1.2258 | 1.6020 |
| 0.8400 | -2.0745 | 0.9230 |
| 1.1046 | -2.7645 | 0.0000 |
| 1.4000 | -3.6525 | -1.3970 |
| 1.9759 | -47.5924 | 0.0000 |
| 2.1000 | 0.8704 | 20.3223 |
| 2.9000 | -0.6191 | 2.3621 |
| 4.1000 | -0.9616 | 0.6686 |
| 5.4676 | -0.9082 | 0.0000 |
| 6.1000 | -0.8749 | -0.1985 |
| 8.6000 | -1.1240 | -1.1717 |
| 9.9199 | -9.2129 | 0.0000 |
| 14.0000 | -0.0696 | 0.3536 |
| 21.0000 | -0.0544 | 0.0766 |
| 30.0000 | -0.0302 | 0.0242 |

Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by $L(j\omega)$ as $\omega$ increases from $-\infty$ to $+\infty$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

**Correct Answer:**
$4$

**Topic:**
Nyquist criterion with two unstable open-loop poles

### Q3-003

**Question:**
A continuous-time serial chain has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0\\1 & 0 & 0\\0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & -1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) Find the least state dimension realizing the same scalar transfer. Prove a lower bound and attainability, accounting for hidden modes.

(b) Determine the least nonnegative integer $j$ such that $cN^j x_0=0$ for every initial state $x_0$.

**Correct Answer:**
(a) Since $N^3=0$, $((s+1)I-N)^{-1}=\sum_{j=0}^{2}N^j/(s+1)^{j+1}$. Multiplication gives $(cN^jb)_{j=0}^{2}=\left( 0, \  1, \  -1\right)$. The highest nonzero pole power is $3$. A dimension-$d$ realization has denominator dividing its degree-$d$ characteristic polynomial. Conversely a chain of $3$ first-order filters $1/(s+1)$ with output taps weighted by the listed moments realizes the expansion.

(b) This requires $cN^j=0$ as an entire row. At $j=2$ the row is $\left(\begin{matrix}-1 & 0 & 0\end{matrix}\right)$ and its next product is zero. Earlier vanishing is impossible by multiplication.

**Topic:**
Minimal input-output realization order

### Q3-004

**Question:**
A continuous-time branching sensor has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0\\1 & 0 & 0\\-1 & 0 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}1 & 1 & -1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) Give any basis (equivalent bases are accepted) for the subspace of states reachable from rest in one unit of time by real square-integrable inputs. Prove every combination of your basis is attainable.

(b) If the decay matrix changes from $-I+N$ to $-2I+N$, derive the new DC output for unit constant input and explain the change of weighting of path lengths.

**Correct Answer:**
(a) The basis consists of the columns of $\left(\begin{matrix}1 & 0\\0 & 1\\0 & -1\end{matrix}\right)$. The endpoint map integrates $e^{(-I+N)t}b$ against a time-reversed input. Its Gramian quadratic form integrates $e^{-2t}|w^T\sum_j N^jbt^j/j!|^2$. This vanishes precisely when every polynomial coefficient vanishes. Thus the endpoint map and the Krylov matrix $[b,Nb,\ldots]$ have equal range, by taking orthogonal complements. Column reduction gives the displayed basis.

(b) DC is $c(2I-N)^{-1}b=1$. Expanding the finite geometric sum weights a length-$j$ walk by $2^{-(j+1)}$, so the result need not halve when longer paths contribute.

**Topic:**
Reachable terminal states

### Q3-005

**Question:**
A continuous-time merging actuators has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0\\0 & 0 & 0\\1 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\1\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) With zero input, find all initial states giving zero output on the first unit interval. Prove whether indefinite observation shrinks this set.

(b) Find the free initial state whose entire vector trajectory reproduces the deviation from equilibrium after a unit step from rest.

**Correct Answer:**
(a) The set is the column span of $\left(\begin{matrix}-1\\1\\0\end{matrix}\right)$. Multiplying the output by $e^t$ gives the polynomial $\sum_j cN^jx(0)t^j/j!$. Vanishing on an interval forces every coefficient to vanish. Stacking those rows gives $\left(\begin{matrix}0 & 0 & 1\\1 & 1 & 0\\0 & 0 & 0\end{matrix}\right)$, whose nullspace is the answer. The same polynomial therefore vanishes forever.

(b) The forced deviation starts at $-x_*=\left(\begin{matrix}-1\\-1\\-2\end{matrix}\right)$ and obeys the homogeneous equation. Uniqueness gives the claimed trajectory, and equality at time zero forces exactly this initial state.

**Topic:**
Invisible initial states

### Q3-006

**Question:**
A continuous-time coherent diamond has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 1 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) Derive the positive-time impulse response and its first nonzero Taylor term at the origin. Explain the role of signed signal paths.

(b) Find the signed first time moment of the output impulse and establish convergence.

**Correct Answer:**
(a) Multiplication gives $(cN^jb)_{j=0}^{3}=\left( 0, \  0, \  2, \  0\right)$. The matrix exponential terminates after removing the common decay, giving $g(t)=e^{-t}(t^{2})$. Each moment sums the signed weights of length-$j$ walks from input to sensor. The first surviving term is $t^{2}$, unchanged by multiplication by a factor with constant term one.

(b) Every term is a polynomial times $e^{-t}$, hence absolutely integrable after multiplication by $t$. Differentiating the resolvent at zero yields $\int_0^\infty t g(t)dt=-G'(0)=6$.

**Topic:**
Impulse propagation

### Q3-007

**Question:**
A continuous-time cancelling diamond has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 1 & -1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) Derive the equilibrium vector for arbitrary constant input $U$ and the limiting output. Establish convergence from every initial state.

(b) For a unit impulse, find the total squared output integrated over positive time. Give an exact computation that includes interfering path terms.

**Correct Answer:**
(a) Solving $(I-N)x=bU$ yields $x_*=\left(\begin{matrix}1\\1\\1\\0\end{matrix}\right)U$ and $y_*=1U$. Invertibility follows from the terminating geometric series. Each state deviation is a sum of terms $e^{-t}t^jN^j(x(0)-x_*)/j!$. Each tends to zero, proving convergence.

(b) The impulse is $e^{-t}p(t)$ with $p=t$. Expand $p^2=\sum a_jt^j$. Integration gives $\sum a_j j!/2^{j+1}=\frac{1}{4}$; squaring before integrating includes cross terms.

**Topic:**
Equilibrium under constant forcing

### Q3-008

**Question:**
A continuous-time chain with bypass has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 1 & 0 & 0\\-1 & 0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) Define $h_j=cN^jb$. Determine the rank of $H=(h_{i+j})_{0\le i,j<4}$. Exhibit a nonsingular minor and determine whether the rank changes for any larger square Hankel matrix built from the same sequence.

(b) Reverse the signs of every second state coordinate (starting with coordinate 2). Find the transformed input and output arrays and prove the transfer is invariant if the dynamics are transformed too.

**Correct Answer:**
(a) Multiplication gives $(cN^jb)_{j=0}^{3}=\left( 0, \  -1, \  0, \  1\right)$. The final nonzero moment is $h_{3}=1$. The leading $4$ square block becomes triangular after column reversal, with that moment on the diagonal. All rows of higher index vanish even after extending the matrix. The rank is therefore $4$.

(b) With alternating sign matrix $J$, $J^2=I$. The arrays are $Jb=\left(\begin{matrix}1\\0\\0\\0\end{matrix}\right)$ and $cJ=\left(\begin{matrix}0 & 0 & 0 & -1\end{matrix}\right)$. Since the new resolvent is $J(sI-A)^{-1}J$, the factors cancel in the transfer.

**Topic:**
Hankel rank from shifted moments

### Q3-009

**Question:**
A continuous-time unequal parallel chains has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0 & 0\\1 & 0 & 0 & 0 & 0\\0 & 0 & 0 & 0 & 0\\0 & 0 & 1 & 0 & 0\\0 & 0 & 0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\1\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & 0 & 0 & -1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) From rest apply a unit step. Find the lowest order of one-sided output derivative with a jump at zero and its signed jump. Justify why all lower derivatives match.

(b) Suppose an additional sensor feedthrough $u$ is added at the output. Derive the distributional impulse response and decide whether its regular part changes.

**Correct Answer:**
(a) Multiplication gives $(cN^jb)_{j=0}^{4}=\left( 0, \  1, \  -1, \  0, \  0\right)$. For $t>0$, $y'(t)=e^{-t}\sum_j h_jt^j/j!$. Its first nonzero Taylor coefficient occurs at degree $1$. Integration gives first nonzero derivative $y^{(2)}(0^+)=1$, while the prehistory is identically zero.

(b) A direct input term adds a unit Dirac mass. The state equation is identical and therefore the result is $\delta(t)+e^{-t}(- \frac{t^{2}}{2} + t)$ on the causal half-line, with the same regular part.

**Topic:**
Derivative jump at step onset

### Q3-010

**Question:**
A continuous-time nested bypasses has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0 & 0\\1 & 0 & 0 & 0 & 0\\-1 & 1 & 0 & 0 & 0\\0 & 0 & 1 & 0 & 0\\0 & 1 & 0 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 1 & 0 & 1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) For spacing $T>0$ derive both matrices of the exact sample update under a constant hold. Prove every continuous constant-input equilibrium survives sampling.

(b) Determine whether two identical copies in parallel driven by the same input can reach arbitrary antisymmetric states from rest.

**Correct Answer:**
(a) Set $F=e^{-T}\sum_{j=0}^{4}N^jT^j/j!$ and $B_d=(I-F)\left(\begin{matrix}1\\1\\0\\0\\1\end{matrix}\right)$. Variation of constants gives $x_{k+1}=Fx_k+B_du_k$ since the exponential integral times $b$ is $(I-F)(I-N)^{-1}b$. Substitution of $x_k=\left(\begin{matrix}1\\1\\0\\0\\1\end{matrix}\right)U$ and $u_k=U$ returns the same state.

(b) Subtracting their equations gives $\dot\delta=A\delta$ with zero initial difference, hence $\delta=0$. For example the antisymmetric pair $(b,-b)$ cannot be reached since $b=\left(\begin{matrix}1\\0\\0\\0\\0\end{matrix}\right)\ne0$.

**Topic:**
Exact held-input update

### Q3-011

**Question:**
A continuous-time fork plus isolated driven mode has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0\\1 & 0 & 0 & 0\\1 & 0 & 0 & 0\\0 & 0 & 0 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\0\\0\\1\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 1 & 1 & -1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) Determine the unique nonnegative integer $p$ making $e^t g(t)/t^p$ converge to a finite nonzero limit as $t\to+\infty$, where $g$ is the impulse response. Compute that limit and prove uniqueness.

(b) For an independent free-response experiment from $x(0)=b$, derive the Laplace transform of the output and identify its relation to the impulse experiment.

**Correct Answer:**
(a) Multiplication gives $(cN^jb)_{j=0}^{3}=\left( -1, \  2, \  0, \  0\right)$. Removing the exponential leaves $2 t - 1$. Its degree is $1$ and its leading coefficient is $2$. Higher exponents give zero; lower ones give unbounded magnitude. This proves uniqueness.

(b) Unilateral transformation gives $Y=c(sI-A)^{-1}b=- \frac{s - 1}{\left(s + 1\right)^{2}}$. The impulse experiment creates the same state jump $b$, after which both motions are unforced.

**Topic:**
Normalized late impulse response

### Q3-012

**Question:**
A continuous-time merge and downstream tap has $\dot x=(-I+N)x+bu$, $y=cx$, where $A=-I+N$ is the dynamics matrix and $N=A+I$ its shifted matrix, with $N=\left(\begin{matrix}0 & 0 & 0 & 0 & 0\\0 & 0 & 0 & 0 & 0\\1 & -1 & 0 & 0 & 0\\0 & 0 & 1 & 0 & 0\\0 & 0 & -1 & 1 & 0\end{matrix}\right)$, $b=\left(\begin{matrix}1\\-1\\0\\0\\0\end{matrix}\right)$ and $c=\left(\begin{matrix}0 & 0 & 0 & 1 & 1\end{matrix}\right)$. Use zero initial state for forced responses.

(a) For smooth inputs derive a monic constant-coefficient differential input-output law of least output order. Prove that permitting more input derivatives cannot lower that order.

(b) Determine the smallest number of successive applications of the shifted dynamics matrix to the input vector that produces zero.

**Correct Answer:**
(a) Since $N^5=0$, $((s+1)I-N)^{-1}=\sum_{j=0}^{4}N^j/(s+1)^{j+1}$. Multiplication gives $(cN^jb)_{j=0}^{4}=\left( 0, \  0, \  0, \  2, \  0\right)$. Reduction gives $G(s)=\frac{2}{\left(s + 1\right)^{4}}$. With $D=d/dt$ the law is $(D+1)^{4}y=P(D)u$ with $P(s)=2$. The highest pole coefficient is nonzero, so $P(-1)\ne0$. Any polynomial identity for all test inputs must give the same rational ratio, forcing its output polynomial to contain the whole reduced denominator.

(b) The least power is $4$: $N^{3}b=\left(\begin{matrix}0\\0\\0\\0\\2\end{matrix}\right)\ne0$ but the next product vanishes. Earlier disappearance would force the displayed vector to vanish too.

**Topic:**
Least-order input-output law

### Q3-013

**Question:**
A physical tapped delay line (cascaded backward differences) sums scaled copies of a scalar input delayed by $0,1,\ldots,3$ sample periods. In increasing delay order its gains are $\left( 1, \  -3, \  3, \  -1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) For polynomial inputs applied for all integer time, determine the greatest degree through which every polynomial is annihilated (use $-1$ if constants survive). Compute the output to the first surviving monomial and prove the threshold is sharp.

(b) Determine whether reversing all taps reproduces the original output, its negative, or neither, for every input.

**Correct Answer:**
(a) With $q$ denoting one sample of delay the tap polynomial factors as $P(q)=- \left(q - 1\right)^{3}$. Write $M_j=\sum_i h_i i^j$. The first nonzero moment occurs at $j=3$, with $M_j=-6$. Expanding $\sum_i h_i(k-i)^r$ by the binomial theorem eliminates all terms for $r<3$. For $r=3$ only the constant $6$ survives. The greatest degree is $2$.

(b) The reversed polynomial is $q^{3} - 3 q^{2} + 3 q - 1$. Coefficient comparison with $P$ and $-P$ gives its negative. An impulse distinguishes any unequal coefficient arrays.

**Topic:**
Polynomial disturbance rejection

### Q3-014

**Question:**
A physical tapped delay line (averager followed by a two-sample comb) sums scaled copies of a scalar input delayed by $0,1,\ldots,3$ sample periods. In increasing delay order its gains are $\left( 1, \  1, \  1, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) For all two-sided real inputs bounded in magnitude by one, find the largest attainable magnitude of the output at sample zero. Exhibit a maximizing history and prove global optimality.

(b) Feed the line the alternating sequence with value one at even indices. Here the sequence takes value minus one at odd indices. Determine its exact output and justify the phase.

**Correct Answer:**
(a) The triangle inequality bounds the output by $\sum |h_i|=4$. Choose the values $(u[-i])_{i=0}^{3}=\left( 1, \  1, \  1, \  1\right)$ and zero elsewhere. Each product now equals the magnitude of its tap. Zero taps impose no restriction, so this feasible history attains the bound exactly.

(b) Delaying $(-1)^k$ by $i$ multiplies it by $(-1)^i$. The signed factor is $P(-1)=0$, so $y[k]=(0)(-1)^k$, including the possibility of complete cancellation.

**Topic:**
Sharp bounded-input peak

### Q3-015

**Question:**
A physical tapped delay line (alternating three-tap notch) sums scaled copies of a scalar input delayed by $0,1,\ldots,2$ sample periods. In increasing delay order its gains are $\left( 1, \  -1, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Drive the line by independent zero-mean inputs of unit variance at every integer. Derive the normalized lag-one output correlation. Identify precisely which pairs survive the expectation.

(b) For the unit input ramp $u[k]=k$ applied for all integer time, determine the exact output as an affine function of sample index.

**Correct Answer:**
(a) The output variance is $\sum h_i^2=3$. In $E[y[k]y[k-1]]$ cross terms vanish unless $k-i=k-1-j$, or $i=j+1$. Thus the covariance is $\sum h_{j+1}h_j=-2$. Stationarity gives the same variance at both times, so the correlation is $- \frac{2}{3}$.

(b) Expanding $\sum h_i(k-i)$ gives $(1)k-(1)$ for the unit ramp $u[k]=k$.

**Topic:**
Adjacent noise correlation

### Q3-016

**Question:**
A physical tapped delay line (difference across unequal delay paths) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  0, \  -1, \  1, \  -1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Decide whether an exact causal BIBO-stable rational inverse exists for all inputs with zero prehistory. Justify the location criterion using the delay variable, including unit-modulus roots.

(b) For the two-sided complex input $e^{j\pi k/2}$, determine the exact complex gain. Explain what the result implies for the real cosine input.

**Correct Answer:**
(a) With $q$ denoting one sample of delay the tap polynomial factors as $P(q)=- \left(q - 1\right) \left(q^{3} + q + 1\right)$. The inverse does not exist. Since the first tap is nonzero the unique causal formal inverse is $1/P(q)$. A rational causal impulse series is absolutely summable precisely when its uncancelled poles in the delay variable lie strictly outside the unit disk: partial fractions give geometric sequences times polynomials. The root $q=1$ has modulus at most one, violating this condition.

(b) Each unit delay contributes $-j$. Thus the gain is $P(-j)=1 + i$. Real coefficients imply the cosine output is the real part of this gain times the complex exponential.

**Topic:**
Causal stable reconstruction

### Q3-017

**Question:**
A physical tapped delay line (two cascaded alternating averagers) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  1, \  0, \  1, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Design the unique causal equalizer with taps indexed $0$ through $4$ whose cascade has unit impulse output at zero and zero output at the next $4$ samples. Prove uniqueness without assuming the infinite inverse is stable.

(b) If every delay element doubles its delay while all gains stay fixed, derive the resulting transfer in the delay variable and the new last possible nonzero impulse index.

**Correct Answer:**
(a) With $q$ denoting one sample of delay the tap polynomial factors as $P(q)=\left(q + 1\right)^{2} \left(q^{2} - q + 1\right)$. The equalizer polynomial is $E(q)=2 q^{4} - 2 q^{3} + q^{2} - q + 1$. Matching coefficients of $P E=1\bmod q^{5}$ yields $e_0=1/h_0$ and $e_k=-\sum_{i=1}^k h_i e_{k-i}/h_0$. Its nonzero diagonal fixes each tap in order. The identity only concerns a finite prefix.

(b) Each path originally delayed by $i$ now delays by $2i$, so the new polynomial is $P(q^2)=q^{8} + q^{6} + q^{2} + 1$. Its nonzero leading coefficient remains $1$ and the last index is $8$.

**Topic:**
Finite-horizon equalizer design

### Q3-018

**Question:**
A physical tapped delay line (sparse echo canceller) sums scaled copies of a scalar input delayed by $0,1,\ldots,3$ sample periods. In increasing delay order its gains are $\left( 1, \  0, \  0, \  -2\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Switch a unit input on at sample zero after zero prehistory. Find the first nonnegative sample from which the output equals its final value forever. Prove minimality even if the output visits that value earlier.

(b) For every finite-support input, find the constant $c$ such that $\sum_{k\in\mathbb Z}y[k]=c\sum_{k\in\mathbb Z}u[k]$. Prove the identity.

**Correct Answer:**
(a) Before sample $3$ the successive partial sums are $\left( 1, \  1, \  1\right)$; thereafter every tap sees one and the output is $-1$. At sample $2$ the last tap $-2$ is still missing, so that output differs from the final value. Therefore the earliest permanent settling index is $3$.

(b) Interchanging the finite tap sum and the sample sum gives $\sum_k y[k]=(\sum_i h_i)\sum_k u[k]=-1\sum_k u[k]$. Every shifted complete record has the same signed sum.

**Topic:**
Exact settling of a held step

### Q3-019

**Question:**
A physical tapped delay line (positive binomial smoother) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  4, \  6, \  4, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Design the unique history $(u[-i])_{i=0}^{4}$ of least squared Euclidean norm producing $y[0]=1$. Take other samples zero. Derive both the history and its energy, proving uniqueness.

(b) Only even-indexed input samples may be nonzero. Set $v[n]=u[2n]$ and $w[n]=y[2n+1]$. Derive the transfer from $v$ to $w$, with $qv[n]=v[n-1]$.

**Correct Answer:**
(a) The constraint is $h^Tu=1$. Cauchy-Schwarz gives $\|u\|^2\ge 1/(h^Th)=\frac{1}{70}$, with equality only for a multiple of $h$. Normalization forces $u=h/(h^Th)=\left( \frac{1}{70}, \  \frac{2}{35}, \  \frac{3}{35}, \  \frac{2}{35}, \  \frac{1}{70}\right)$. Substitution attains the target, proving both feasibility and uniqueness.

(b) At $k=2m+1$ only odd delay taps survive, giving $y[2m+1]=\sum_j h_{2j+1}u[2(m-j)]$. Thus the compressed transfer is $4 q + 4$.

**Topic:**
Least-energy pulse synthesis

### Q3-020

**Question:**
A physical tapped delay line (mixed causal and anticausal inverse factors) sums scaled copies of a scalar input delayed by $0,1,\ldots,2$ sample periods. In increasing delay order its gains are $\left( 1, \  - \frac{7}{3}, \  \frac{2}{3}\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Two unknown input values repeat alternately for all integer time. Decide whether the two output phases uniquely determine both input values. Give the rank of the observation map and prove it.

(b) Compute the direct feedthrough and prove whether deleting the undelayed path can leave the operator unchanged on all inputs.

**Correct Answer:**
(a) Grouping even and odd delays gives phase map $\begin{pmatrix}\frac{5}{3}&- \frac{7}{3}\\- \frac{7}{3}&\frac{5}{3}\end{pmatrix}$. Its constant and alternating eigenvectors have eigenvalues $- \frac{2}{3}$ and $4$. Hence rank is $2$, determinant $- \frac{8}{3}$, and unique recovery is possible. Any zero eigenvalue hides that phase component completely.

(b) The feedthrough is $h_0=1$. A unit impulse applied now produces this value before any delay returns. Removing the path changes that sample, regardless of the later taps.

**Topic:**
Distinguishability of periodic commands

### Q3-021

**Question:**
A physical tapped delay line (four-sample differencer with repeated Nyquist zero) sums scaled copies of a scalar input delayed by $0,1,\ldots,6$ sample periods. In increasing delay order its gains are $\left( 1, \  2, \  1, \  0, \  -1, \  -2, \  -1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Derive a real cosine-polynomial expression for squared frequency gain at normalized angular frequency $\omega$. Prove that reversing the tap order leaves that expression invariant.

(b) If two identical lines are cascaded, determine the first and last nonzero impulse samples, their values, and whether intermediate cancellations can shorten the support.

**Correct Answer:**
(a) On the unit circle the product $P(q)P(q^{-1})$ groups equal and opposite lags. The constant is $\sum h_i^2$; lag $r>0$ contributes $2\sum_j h_jh_{j+r}\cos(r\omega)$. This gives $16 \cos{\left(\omega \right)} + 2 \cos{\left(2 \omega \right)} - 8 \cos{\left(3 \omega \right)} - 12 \cos{\left(4 \omega \right)} - 8 \cos{\left(5 \omega \right)} - 2 \cos{\left(6 \omega \right)} + 12$. For the reversed line $P_R(q)=q^{6}P(q^{-1})$, so the same product results identically.

(b) The product polynomial has constant $1$ and degree $12$ coefficient $1$. Both endpoints have a single contributing product and are nonzero. Internal cancellations cannot remove either endpoint.

**Topic:**
Frequency power and phase loss

### Q3-022

**Question:**
A physical tapped delay line (reciprocal real echo pair) sums scaled copies of a scalar input delayed by $0,1,\ldots,4$ sample periods. In increasing delay order its gains are $\left( 1, \  - \frac{5}{2}, \  2, \  - \frac{5}{2}, \  1\right)$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics.

(a) Determine the minimum dimension of a causal finite-dimensional discrete-time LTI state realization, allowing direct feedthrough. Prove a lower bound and construct a realization that achieves it.

(b) For arbitrary two-sided inputs, decide whether moving the backward differencer $v[k]\mapsto v[k]-v[k-1]$ from the input to the output preserves all output samples. Give the equivalent tap polynomial.

**Correct Answer:**
(a) Using the advance variable $z$, the transfer equals $z^{-4}\sum_{i=0}^{4}h_i z^{4-i}$. The numerator has constant term $1\ne0$, so the denominator has exact degree $4$. Any $n$-state realization has denominator dividing $\det(zI-A)$. Storing the previous $4$ input samples in a shift register realizes the sum, including the current tap as feedthrough, so the bound is attained.

(b) Delay commutes with itself and distribution over sums gives $(1-q)P(q)=P(q)(1-q)=- q^{5} + \frac{7 q^{4}}{2} - \frac{9 q^{3}}{2} + \frac{9 q^{2}}{2} - \frac{7 q}{2} + 1$. This argument uses consistent two-sided histories on both sides.

**Topic:**
Minimum delay memory

### Q3-023

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s + 1$ and $D(s)=s \left(s + 2\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) As positive gain tends to zero, determine the full set of leading coefficients and the common exponent of the characteristic roots issuing from the origin. Justify that every coefficient corresponds to a branch.

(b) Determine whether the root multisets at two distinct real gains can intersect at any finite location. Include complex locations in the proof.

**Correct Answer:**
(a) Write $m=1$. The first nonzero term of $D$ is $2s^m$, while $N(0)=1$. Set $s=K^{1/m}u$ and divide by $K$. The limiting equation is $u^m=- \frac{1}{2}$. Every root is simple and persists by the implicit function theorem in $K^{1/m}$. Thus each such $u$ is a leading coefficient with exponent $1/1$, and continuity of polynomial roots accounts for the whole origin cluster.

(b) Subtracting the two characteristic equations at a common location gives $(K_1-K_2)N=0$. The location would then annihilate both $N=s + 1$ and $D=s \left(s + 2\right)$, which have no common factor. No finite intersection exists.

**Topic:**
Branches departing an integrator

### Q3-024

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s - 1$ and $D(s)=s \left(s + 1\right)^{2}$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) Find every real location that is a closed-loop root for some finite strictly positive gain. Give the union of intervals, account for repeated factors, and justify all excluded endpoints.

(b) For unit positive gain find the high-frequency leading coefficient and exponent of the complementary sensitivity. Prove feedback preserves that leading term.

**Correct Answer:**
(a) At any point with $N\ne0$ the unique gain is $-D/N=- \frac{s \left(s + 1\right)^{2}}{s - 1}$. Its sign is constant between real roots and poles and changes across odd multiplicities only. Testing each interval gives $(0,1)$. A zero of $D$ requires zero gain and a zero of $N$ cannot solve the pencil because the polynomials are coprime.

(b) At infinity $P$ has leading term $s^{-2}$ because both polynomials are monic. Since $P\to0$, division by $1+P$ changes only higher-order terms. The leading coefficient remains one.

**Topic:**
Positive-gain real-axis locus

### Q3-025

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s + 2$ and $D(s)=s^{2} \left(s + 3\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) Derive the common constant displacement and all leading directions in the large-gain expansion $s=c+K^{1/(\deg D-\deg N)}u+o(1)$ of the unbounded branches as $K\to+\infty$. Give the constant $c$ and every possible $u$, and justify the remainder $o(1)$.

(b) Reverse the sign convention at the feedback junction. Identify the exact gain transformation that preserves the original characteristic polynomial and justify uniqueness.

**Correct Answer:**
(a) At infinity $D/N=s^{2}(1+(1)/s+O(s^{-2}))$. In $D/N=-K$ set $s=K^{1/2}u+c+o(1)$. Leading balance gives $u^{2}=-1$, hence angles $(2j+1)\pi/2$ for $0\le j<2$. The next coefficient forces $c=- \frac{1}{2}$. The scaled roots are simple, so the expansions follow locally for all these directions.

(b) The positive-feedback pencil becomes $D-K' N$. Equality with $D+KN$ for every $s$ demands $(K'+K)N=0$. Since $N=s + 2$ is a nonzero polynomial, exactly $K'=-K$ works.

**Topic:**
Unbounded root-locus branches

### Q3-026

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s - 2$ and $D(s)=s \left(s^{2} + 2 s + 5\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) Allow either sign of gain. At the gain placing a root at $s=-1/2$, compute the signed derivative $ds/dK$ of that branch. Prove the branch is locally unique and the derivative finite.

(b) Determine the signed gain required to force a pole at the real location five. Decide whether strictly positive gain suffices there.

**Correct Answer:**
(a) The location forces $K=- \frac{17}{20}$ by $K=-D/N$. At that pair $D'+KN'=\frac{29}{10}\ne0$. Implicit differentiation of the characteristic equation gives $ds/dK=-N/(D'+KN')=\frac{25}{29}$. The nonzero denominator gives local existence and uniqueness by the implicit function theorem.

(b) Substitution yields exactly $K=-D(5)/N(5)=- \frac{200}{3}$ because $N(5)\ne0$. Its negative sign excludes strictly positive gain.

**Topic:**
Pole sensitivity at a prescribed point

### Q3-027

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s + 1\right)^{2}$ and $D(s)=s \left(s - 1\right) \left(s + 3\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) Focus on roots converging to $a=-1$ as $K\to+\infty$. Determine their number, convergence exponent and complete set of leading displacement coefficients. Explain why other branches cannot enter this cluster.

(b) Determine the set of real gains for which the characteristic polynomial evaluated at minus four is strictly positive.

**Correct Answer:**
(a) The zero has multiplicity $m=2$ and first Taylor coefficient $1$ in $N$. Divide by $K$ and put $s=a+K^{-1/m}u$. Multiplying by $K$ gives at leading order $u^m=-4$. Its $m$ distinct roots yield the coefficients and exponent $1/m$ by simple-root continuation. On a small circle enclosing only $a$, $D/K$ converges uniformly to zero and $N$ stays bounded away from zero; the root count there remains $m$.

(b) The condition is $-20+(9)K>0$. Its nonzero slope gives $K>\frac{20}{9}$; the endpoint makes the evaluation zero and is excluded.

**Topic:**
Finite high-gain cluster

### Q3-028

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=s + 1$ and $D(s)=s^{2} \left(s^{2} + 4\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) Replace the scalar gain by a formal PD law $k_p+k_d s$ with unrestricted real coefficients. Choose the unique pair that makes $-1/2$ a root of multiplicity at least two of the resulting polynomial. Verify both conditions.

(b) Compute the plant slope $P'(3)$ and explain the additional term that appears when differentiating a rational plant compared with differentiating its numerator alone.

**Correct Answer:**
(a) Near $a=-1/2$, $N(a)\ne0$. Dividing by $N$ reduces the two conditions to value and slope matching for $D/N+k_p+k_ds$. Thus $k_d=-(D/N)'(a)=\frac{53}{4}$ and $k_p=-(D/N)(a)-ak_d=\frac{9}{2}$. Substitution sets both Taylor coefficients to zero. The slope equation fixes $k_d$ and then the value fixes $k_p$ uniquely.

(b) The quotient rule yields $(N'D-ND')/D^2$. Since $D(3)=117\ne0$, evaluation gives $P'(3)=- \frac{137}{4563}$. The term involving $D'$ captures motion of the denominator.

**Topic:**
Derivative feedback interpolation

### Q3-029

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s - 1\right) \left(s + 1\right)$ and $D(s)=s \left(s + 2\right)^{3}$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) At $\omega=3$ rad/s choose $K\ge0$ minimizing the Nyquist distance $|1+KP(j\omega)|$. Find both the minimizing gain and the exact distance and prove global uniqueness.

(b) Suppose a unity-gain sensor is replaced by a sensor of gain two, with controller gain held fixed. Derive the new command transfer for unit scalar controller gain and distinguish its denominator from its numerator.

**Correct Answer:**
(a) At this frequency $P(3j)=\frac{30}{2197} - \frac{460 i}{6591}$. Squaring the distance gives $1+2(\frac{30}{2197})K+(\frac{100}{19773})K^2$. Its leading coefficient is positive, so projecting the unconstrained minimizer onto the nonnegative axis gives $K_*=0$. Substitution gives distance $1$. Strict convexity of the square proves uniqueness.

(b) With $u=r-2y$ and $y=Pu$, rearrangement gives $y/r=P/(1+2P)=\frac{\left(s - 1\right) \left(s + 1\right)}{s^{4} + 6 s^{3} + 14 s^{2} + 8 s - 2}$. Only the loop denominator acquires the sensor factor because the command enters before the feedback subtraction.

**Topic:**
Nearest critical-point approach at fixed frequency

### Q3-030

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s - 2\right)^{2}$ and $D(s)=s \left(s + 1\right) \left(s^{2} + 4 s + 8\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) For every strictly negative gain, decide whether the closed loop must have a strictly positive real pole. Prove your decision using the polynomial and explain whether pole-zero cancellation can hide that root in $KP/(1+KP)$.

(b) Determine exactly which real gains preserve an origin pole and prove whether any nonzero gain can leave that pole hidden in an unreduced expression.

**Correct Answer:**
(a) The constant term is $K N(0)=K(4)<0$. On the positive real axis the monic polynomial tends to positive infinity. Continuity forces a positive real root. A common zero with the closed-loop numerator $KN$ would also have to annihilate $D$, impossible by coprimeness and $K\ne0$. The unstable mode is visible.

(b) At zero the pencil is $K N(0)=(4)K$, so only $K=0$ works. For nonzero gain the polynomial itself is nonzero at zero, ruling out even a hidden origin root.

**Topic:**
Positive real instability witness

### Q3-031

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s + 3\right) \left(s^{2} + 1\right)$ and $D(s)=s^{3} \left(s - 2\right) \left(s + 1\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) Derive the arithmetic mean of all closed-loop poles as a function of gain. Decide whether moving the gain can move this mean, and explain why complex pole pairs cause no ambiguity.

(b) Compute the product of all closed-loop pole locations as a function of gain. Explain how to interpret it when a pole is zero.

**Correct Answer:**
(a) The monic characteristic polynomial has degree $5$ at every finite gain. Its next coefficient is $-1+(0)K$. Vieta therefore gives mean $-(-1+(0)K)/5$; the mean is invariant. All roots are counted with multiplicity and nonreal roots occur in conjugate pairs, so the mean is real.

(b) The polynomial is monic of degree $5$, so its constant coefficient equals the product times $(-1)^{5}$. The product is $- 3 K$, valid at zero roots by the same polynomial identity.

**Topic:**
Centroid of the complete pole multiset

### Q3-032

**Question:**
A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)=\left(s - 1\right) \left(s + 1\right)$ and $D(s)=s \left(s^{2} + 1\right) \left(s^{2} + 4\right)$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity.

(a) The gain may take any real value in $[-r,r]$. Find all $r\ge0$ guaranteeing $s=4$ is excluded as a pole for every admissible gain. Establish sharpness at the endpoint.

(b) Derive the signed sum of squared closed-loop poles, counting algebraic multiplicity and using squares without complex conjugation.

**Correct Answer:**
(a) At the target point $N(4)=15$ is nonzero, so exactly one gain gives this pole: $K=-D(4)/N(4)=- \frac{272}{3}$. A symmetric closed uncertainty interval avoids that gain precisely for $0\le r<\frac{272}{3}$. At equality the offending gain is included; for larger radii it remains admissible.

(b) For monic coefficients $a_1,a_2$ immediately after the leading term, Newton's identity gives $p_2=a_1^2-2a_2=-10$. This sums algebraic squares and remains valid at repeated roots.

**Topic:**
Robust exclusion of a prescribed pole

### Q3-033

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right) \left(x + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Find every unforced equilibrium and classify its potential as a strict local minimum, strict local maximum or neither. Prove the classification even at roots with zero slope.

(b) Derive the trace and determinant of the state Jacobian at the second-rightmost equilibrium and decide whether the linearization has a zero eigenvalue.

**Correct Answer:**
(a) At equilibrium velocity is zero and $f(x)=0$, giving positions $\left( -1, \  0, \  1\right)$. Since $V'=f$, the signs immediately on both sides decide the type. At $-1$ the first nonzero Taylor term of $f$ is $2(x-(-1))^{1}$, giving a strict minimum. At $0$ the first nonzero Taylor term of $f$ is $-1(x-(0))^{1}$, giving a strict maximum. At $1$ the first nonzero Taylor term of $f$ is $2(x-(1))^{1}$, giving a strict minimum.

(b) Using position and velocity as states gives rows $(0,1)$ and $(-f'(0),-2)$. Trace is $-2$ and determinant $-1$. A zero eigenvalue is absent since its presence is equivalent to a zero determinant.

**Topic:**
Stationary configurations and energy landscape

### Q3-034

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right)^{3} \left(x + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Linearize about the resting equilibrium at $x=1$, with input perturbation as force and output perturbation as position. Derive the zero-state transfer and decide whether its DC gain is finite.

(b) Determine the unique constant force holding the position halfway between the two rightmost equilibria. Prove that velocity damping does not enter this static result.

**Correct Answer:**
(a) Write $x=1+\xi$. The constant force vanishes and the linear stiffness is $f'(1)=0$. Ignoring terms of order at least two gives $\ddot\xi+2\dot\xi+(0)\xi=\delta u$. Thus $G(s)=1/(s^2+2s+0)$. The origin is a pole, so the linearized DC gain is unbounded.

(b) The midpoint is $x_m=\frac{1}{2}$. Both time derivatives vanish there, so force balance requires exactly $u=f(x_m)=- \frac{3}{32}$. The damper exerts zero force at rest.

**Topic:**
Small-signal compliance

### Q3-035

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x^{3} \left(x - 1\right) \left(x + 1\right)^{3}$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Normalize potential by $V(1)=0$. Starting at $x=1$, find the open interval of velocities satisfying the strict energy test $E(0)<V(0)$. Prove that each certified trajectory converges to $(1,0)$.

(b) Decide whether a nonconstant periodic unforced orbit can exist anywhere in the phase plane. Give an argument that also covers trajectories spanning several wells.

**Correct Answer:**
(a) Integrating the force gives $V(x)=\frac{x^{8}}{8} + \frac{2 x^{7}}{7} - \frac{2 x^{5}}{5} - \frac{x^{4}}{4} + \frac{67}{280}$ and barrier $V(0)=\frac{67}{280}$. The interval is $|\dot x(0)|<\frac{\sqrt{2345}}{70}$. Energy $E=\dot x^2/2+V$ obeys $\dot E=-2\dot x^2$, preventing passage through $0$. The component of the closed sublevel $E\le E(0)$ containing the initial condition is compact by coercivity; its only equilibrium is $(1,0)$. On $\dot E=0$ a trajectory can remain at rest only at a force zero. The invariance principle gives convergence. The endpoints have equality in the specified test.

(b) Integrating $\dot E=-2\dot x^2$ over a period gives zero on the left by periodicity. Continuity forces velocity identically zero, so every periodic motion is constant. The argument does not depend on which wells the orbit visits.

**Topic:**
Energy certificate for capture in a well

### Q3-036

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 2\right) \left(x - 1\right) \left(x + 1\right) \left(x + 2\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) An actuator supplies the exact force needed to move the mass from $x=2$ to $x=1$. Compute the limiting signed actuator work and prove the viscous loss vanishes for a fixed smooth rest-to-rest position profile stretched to duration $T\to\infty$.

(b) If the mass is doubled with the spring and damper unchanged, derive the resulting small-signal characteristic polynomial at the rightmost equilibrium and decide whether the trace doubles.

**Correct Answer:**
(a) Multiplying the force law by velocity gives $W=\Delta(\dot x^2/2+V)+2\int\dot x^2dt$. The kinetic endpoint term is zero. For $x(t)=X(t/T)$, the viscous term is $(2/T)\int_0^1(X')^2d\tau$, which vanishes. The remaining signed work is $\int_{2}^{1} f(x)dx=\frac{9}{4}$.

(b) The normalized linear equation is $\ddot\xi+\dot\xi+(12)\xi=0$, obtained by dividing the force balance by two. The trace is now $-1$, half its old value, and the monic characteristic polynomial is $s^2+s+12$.

**Topic:**
Work for reversible displacement

### Q3-037

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right) \left(x + 1\right) \left(x^{2} + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Find the unique force law depending on current position, velocity and a twice differentiable reference and its first two derivatives that enforces $\ddot e+5\dot e+6e=0$ identically, where $e=x-r$. Prove global tracking for arbitrary finite initial errors.

(b) For large positive displacement identify the leading growth of the potential and use it to justify bounded positions on a fixed finite energy sublevel.

**Correct Answer:**
(a) Solving the plant equation for the input gives $u=x \left(x - 1\right) \left(x + 1\right) \left(x^{2} + 1\right)+2\dot x+\ddot r-5(\dot x-\dot r)-6(x-r)$. Each term follows by requiring the prescribed acceleration at every state; the input coefficient is one, so the value is unique. Substitution yields the homogeneous error equation with roots $-2,-3$. Both transients decay, independently of the reference.

(b) The spring is monic of odd degree $5$, so its primitive grows as $x^{6}/6$ at both ends. Kinetic energy is nonnegative, hence any fixed finite mechanical-energy sublevel bounds position.

**Topic:**
Exact nonlinear tracking feedback

### Q3-038

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right) \left(x + 1\right)^{2} \left(x + 2\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Apply a constant positive bias $u=\epsilon$ tending to zero. For the equilibrium immediately to the right of $x=1$, derive the leading displacement including its coefficient. Prove local existence and explain whether finite linear compliance predicts it.

(b) At zero velocity derive the locus in the position-force plane where initial acceleration vanishes and decide whether a point on it stays at rest under constant input.

**Correct Answer:**
(a) Near $a=1$ one has $f(a+h)=12h^{1}+O(h^{2})$. The force is strictly increasing for sufficiently small positive $h$, from zero, so the local solution exists uniquely. Inversion gives $h\sim(\epsilon/12)^{1/1}$. Here the nonzero tangent stiffness predicts the same compliance.

(b) Zero acceleration gives exactly $u=f(x)=x \left(x - 1\right) \left(x + 1\right)^{2} \left(x + 2\right)$. Holding that value constant admits the constant trajectory through the point; the polynomial dynamics are locally Lipschitz, so uniqueness forces that trajectory.

**Topic:**
Equilibrium shift under a small bias

### Q3-039

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 1\right)^{5} \left(x + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Release the unforced mass at $x=1$ with positive speed $\sqrt{V(0)}$, where $V'=f$ and $V(1)=0$. Evaluate $\int_0^\infty \dot x(t)^2dt$ exactly. Justify the terminal state used in the energy balance.

(b) Starting at the rightmost equilibrium with zero velocity, apply constant force one at time zero. Give the first nonzero right Taylor term of displacement relative to the initial position and justify it.

**Correct Answer:**
(a) The barrier height is $B=\int_{1}^{0}f(x)dx=\frac{5}{168}$. Initial energy is $B/2<B$, so the orbit is confined to the compact right well by $\dot E=-2\dot x^2$. The only invariant motion with zero velocity in this component is the equilibrium $x=1$. Thus final energy is zero and integration gives $\int\dot x^2dt=B/4=\frac{5}{672}$.

(b) Immediately after switching, $f(1)=0$ and the damping force is zero. Thus $\ddot x(0^+)=1$, while the initial velocity is zero. Taylor expansion gives $x(t)-1=t^2/2+O(t^3)$.

**Topic:**
Dissipated energy after release

### Q3-040

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x \left(x - 2\right)^{3} \left(x - 1\right) \left(x + 1\right) \left(x + 2\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Use additional feedback $u=-k(x-2)$ with real $k$. Find exactly the gains for which the equilibrium $(2,0)$ has an exponentially stable linearization. Prove necessity, including the boundary.

(b) At the rightmost equilibrium, replace the damper with a negative damper of coefficient minus two. Decide exponential stability of the resulting linearization.

**Correct Answer:**
(a) The linearized polynomial is $s^2+2s+(0+k)$. A monic real quadratic with positive linear coefficient is Hurwitz precisely for positive constant term (sum and product of roots, or the quadratic criterion). Thus $k>0$. Equality leaves a zero eigenvalue; below the threshold the real roots have opposite signs.

(b) The polynomial is $s^2-2s+0$. Its roots have sum $2$, so at least one root has strictly positive real part, including when stiffness vanishes.

**Topic:**
Local proportional stabilization

### Q3-041

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x^{3} \left(x - 1\right)^{3} \left(x + 1\right) \left(x^{2} + 1\right)$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) Restrict the actuator to a position-only force. Design it so the closed-loop mechanical potential, normalized to vanish at $x=1$, is exactly $(x-1)^4/4$. Prove uniqueness and global asymptotic stability, including the flat minimum.

(b) Determine the instantaneous rate of mechanical energy change at the rightmost equilibrium position with velocity one, force input zero.

**Correct Answer:**
(a) The target restoring force is the potential derivative $(x-1)^3$, forcing $u=x^{3} \left(x - 1\right)^{3} \left(x + 1\right) \left(x^{2} + 1\right)-(x-1)^3$ pointwise. This establishes uniqueness. The target energy plus kinetic energy is positive definite and radially unbounded about the desired equilibrium, and its derivative is $-2\dot x^2$. The only invariant trajectory in the zero-derivative set has zero velocity and zero cubic force. Compact sublevels and invariance imply global asymptotic stability.

(b) The energy balance is $\dot E=\dot x(u-2\dot x)$, so its instantaneous value is $-2$. Potential-force cancellation is exact even away from equilibrium.

**Topic:**
Lossless feedback potential shaping

### Q3-042

**Question:**
A unit mass on a line satisfies $\ddot x+2\dot x+f(x)=u$ with nonlinear restoring force $f(x)=x^{3} \left(x - 1\right) \left(x + 1\right)^{2} \left(x + 2\right)^{3}$. Position, time, force and velocity are in normalized units. Unless a force law or input is specified in a part, use $u=0$. Write $V'=f$ and $E=\dot x^2/2+V(x)$.

(a) For force input and velocity output, prove passivity using a nonnegative mechanical storage. Determine the smallest additive offset that makes the potential primitive with value zero at the rightmost equilibrium globally nonnegative.

(b) If only the velocity output is measured in an unforced experiment, decide whether a permanently zero output identifies a unique resting position.

**Correct Answer:**
(a) The normalized primitive is $V(x)=\frac{x^{10}}{10} + \frac{7 x^{9}}{9} + \frac{17 x^{8}}{8} + \frac{13 x^{7}}{7} - \frac{5 x^{6}}{3} - 4 x^{5} - 2 x^{4} + \frac{7073}{2520}$. It grows to positive infinity in both directions, so its minimum occurs among the force zeros $\left( -2, \  -1, \  0, \  1\right)$. In that order their values are $\left( \frac{729}{280}, \  \frac{172}{63}, \  \frac{7073}{2520}, \  0\right)$. The required offset is $0$, sharp at a minimizer. Adding kinetic energy gives storage with derivative $u\dot x-2\dot x^2\le u\dot x$, which integrates to the passivity inequality.

(b) A trajectory with permanently zero velocity must have constant position and $f(x)=0$. Both $1$ and $0$ are force zeros, giving distinct indistinguishable rest states. Thus identification fails.

**Topic:**
Passivity and the storage offset

### Q3-043

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{1}{s + 1}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Design the unique proper controller yielding command map $y/r=P(s)/(1+s)$ with other inputs zero. Prove internal stability using all four standard internal maps, including the actuator response.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. For simultaneous identical command and sensor-noise waveforms with zero disturbance, decide whether the plant or actuator can respond from rest.

**Correct Answer:**
(a) Set $Q=C/(1+PC)$. Then $T=PQ$, $S=1-PQ$, and $C=Q/(1-PQ)$. Matching forces $Q=1/(1+s)$ and $C=\frac{s + 1}{s \left(s + 2\right)}$. It is proper since $PQ$ tends to zero at infinity. The four maps are $S=1-PQ$, $T=PQ$, $CS=Q$ and $PS=P(1-PQ)$. Each is stable and proper because $P,Q$ are. The interconnection is well posed since $P$ is strictly proper. Solving the rational identity fixes the controller uniquely as a transfer function.

(b) The controller sees only $r-n-y$. If $r=n$ the exogenous forcing cancels. The stable zero-state interconnection gives identically zero actuator and plant response for every common waveform.

**Topic:**
Exact command-model matching

### Q3-044

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{1}{\left(s + 1\right)^{2}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Choose the loop so $C/(1+PC)=1/(1+s)$. For a unit command step with other inputs zero, find the signed area $\int_0^\infty(r-y)\,dt$. Prove convergence and explain why sign changes in the error do not invalidate the result.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. If a disturbance is added after the plant instead of before it, derive its transfer to the actual disturbed output and compare the DC result with the plant-input disturbance.

**Correct Answer:**
(a) Set $Q=C/(1+PC)$. Then $T=PQ$, $S=1-PQ$, and $C=Q/(1-PQ)$. Here $PQ(0)=1$, so the transform $E(s)=(1-PQ)/s$ has a removable origin singularity; all other poles lie strictly left. The transient is integrable and its signed area is $E(0)=-(PQ)'(0)=1-P'(0)=3$. Evaluation of the transform at zero integrates the signed signal regardless of zero crossings.

(b) Writing $y=Pu+d_o$ gives $y/d_o=S=\frac{s \left(s^{2} + 3 s + 3\right)}{\left(s + 1\right)^{3}}$. The plant-input map is $PS$. Both have zero DC gain because $S(0)=0$, although their full transfers differ.

**Topic:**
Signed area of tracking error

### Q3-045

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{4}{s^{2} + 2 s + 4}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Restrict $C/(1+PC)=1/(1+\tau s)$ to $\tau>0$. Determine exactly the possible values of $M=\int_0^\infty t\,g(t)dt$ for the command impulse response $g$. Prove every claimed value is attained by an internally stabilizing controller.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Compare two unit steps from rest: one applied directly to the plant input with the loop open, the other to the command with the nominal loop closed. Compute the open-loop final output minus the closed-loop final output.

**Correct Answer:**
(a) Set $Q=C/(1+PC)$. Then $T=PQ$, $S=1-PQ$, and $C=Q/(1-PQ)$. Stability gives $M=-T'(0)=\tau-P'(0)=\tau-(- \frac{1}{2})$ by differentiating the Laplace integral. Thus the exact open interval is $(\frac{1}{2},\infty)$. For each such $M$ choose $\tau=M+P'(0)>0$ and $C=Q/(1-PQ)$. All four internal maps are products or sums of the stable proper $P,Q$. The endpoint would require zero time constant outside the class.

(b) Both plant and closed-loop command map are stable with DC gains $P(0)=T(0)=1$. The final-value theorem therefore gives difference zero, without asserting identical transients.

**Topic:**
Achievable first command moment

### Q3-046

**Question:**
The normalized continuous-time SISO plant is $P(s)=- \frac{s - 1}{\left(s + 1\right)^{2}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Fix $C/(1+PC)=1/(1+s)$. Apply a command prefilter $F=(1+a s)/(1+s)$ only to $r$. Find the unique real $a$ making the signed unit-step tracking-error area zero for the original command. Prove the prefilter preserves internal stability.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Add a unit sensor bias at time zero with zero command. Derive the final true output and final measured output separately.

**Correct Answer:**
(a) The filtered command map is $H=FP/(1+s)$ with unit DC gain. The error transform $(1-H)/s$ is stable and its value at zero is $-H'(0)$. Logarithmic differentiation at zero gives $H'(0)=a+P'(0)-2$, hence $a=5$ uniquely. The proper prefilter has only the stable pole $-1$; cascading it on the exogenous command multiplies stable internal maps by another stable map.

(b) The true output tends to $-T(0)=-1$. Adding the unit measurement bias gives measured output zero. Stability of $T$ justifies taking the step limit.

**Topic:**
Reference prefilter for moment matching

### Q3-047

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{5 \left(s + 1\right)}{s^{2} + 2 s + 5}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Can a stable proper feedforward block $F$ satisfy $PF=(1+s)^{-m}$ for some nonnegative integer $m$? Give the least such integer if it exists, or prove impossibility for all orders. Disable feedback in part (a).

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Determine the DC gain and high-frequency limit from command to tracking error, explaining any direct passage of a command jump.

**Correct Answer:**
(a) The rational identity forces $F=1/[P(s)(1+s)^m]$. At infinity properness requires $m\ge 1$, the plant relative degree. At finite points the zeros of reduced $P$ become inverse poles; the target has no finite zeros to cancel any nonstable one. Factoring $P$ as in the question gives the classification. The zeros are all strictly stable (including the case of no zeros), so the minimum is $m=1$.

(b) The error map is $S=\frac{s \left(s + 2\right)}{s^{2} + 2 s + 5}$. Its DC gain is zero by normalization, and its high-frequency limit is one because $P/(1+s)$ is strictly proper. A command jump therefore passes immediately to error.

**Topic:**
Stable inversion with roll-off

### Q3-048

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{8 \left(s - 1\right)^{2}}{\left(s + 2\right)^{3}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) For $C/(1+PC)=1/(1+s)$ derive the leading high-frequency term of the noise-to-output map and its asymptotic Bode magnitude slope in dB per decade. Explain the sign of the transfer directly from the summing convention.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. For a unit command impulse, determine the total absolute actuator effort integrated over positive time. Prove why a signed integral gives the same number in this experiment.

**Correct Answer:**
(a) Solving with $r=d=0$ gives $y/n=-PC/(1+PC)=-P/(1+s)$. Since $P(s)\sim (8)s^{-1}$, the leading term at $s=j\omega$ is $-(8)(j\omega)^{-2}$. Taking $20\log_{10}$ of the magnitude gives slope $-40$ dB/decade. The minus sign comes from subtracting the sensor noise in the actuator law.

(b) The actuator impulse response is $e^{-t}$ because the actuator map is $1/(1+s)$. It is nonnegative at every positive time; signed and absolute integrals both equal one.

**Topic:**
Measurement-noise onset

### Q3-049

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{s^{2} + 4}{4 \left(s + 1\right)^{3}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Use $C/(1+PC)=1/(1+s)$. Apply a unit-slope ramp plant-input disturbance from rest, with zero command and noise. Determine the limiting output and justify application of the final-value theorem despite the double pole of the input.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Replace only the command by its time derivative, interpreted for smooth compactly supported commands starting from rest. Derive the transfer from the original command to plant output $y$ and decide its properness.

**Correct Answer:**
(a) The disturbance map is $PS=P(1-P/(1+s))$, giving $Y=PS/s^2$. Since $P(0)=1$, $PS$ vanishes at zero. Thus $sY$ has only stable poles after cancellation and its origin value equals $(PS)'(0)=1-P'(0)=4$. The ramp alone has a double pole, but the closed-loop zero supplies precisely the cancellation required for this limit (or more if the derivative vanishes).

(b) Differentiation multiplies by $s$, giving $sT=\frac{s \left(s^{2} + 4\right)}{4 \left(s + 1\right)^{4}}$. The original $T=P/(1+s)$ has relative degree at least two; multiplying by $s$ leaves a strictly proper map.

**Topic:**
Input-disturbance ramp residual

### Q3-050

**Question:**
The normalized continuous-time SISO plant is $P(s)=- \frac{\left(s - 1\right) \left(s + 2\right)}{\left(s + 1\right) \left(s^{2} + 2 s + 2\right)}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) With $C/(1+PC)=1/(1+s)$, derive the exact coefficient of $\omega^2$ in $|y(j\omega)/r(j\omega)|^2$ near zero, other inputs zero. Explain why the linear term vanishes and how both plant derivatives enter the coefficient.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Find the final actuator value for a unit command step and prove it exists.

**Correct Answer:**
(a) Write $T=1+a s+b_2 s^2/2+O(s^3)$. Here $a=P'(0)-1=- \frac{7}{2}$ and $b_2=P''(0)-2P'(0)+2=13$. Multiplication at $s=\pm j\omega$ cancels all odd powers by real coefficients. The requested coefficient is $a^2-b_2=- \frac{3}{4}$; dropping either the curvature or the squared slope would generally change it.

(b) The command-to-actuator map is $Q=1/(1+s)$. Its step response is $1-e^{-t}$, so the unique limiting actuator value is one.

**Topic:**
Low-frequency command curvature

### Q3-051

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{s^{2} + 2 s + 3}{\left(s + 1\right)^{2} \left(s + 3\right)}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) With $C/(1+PC)=1/(1+s)$, decide whether a stable causal rational equalizer can recover an arbitrary command from its tracking error exactly. Compute the multiplicity of any origin obstruction and prove your conclusion.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Determine the complete transfer from sensor noise to the measured quantity (plant output plus noise), including its instantaneous term.

**Correct Answer:**
(a) The error transfer is $S=\frac{s \left(s^{3} + 6 s^{2} + 11 s + 8\right)}{\left(s + 1\right)^{3} \left(s + 3\right)}$. Its reduced numerator has an origin zero of order $1$, while its reduced denominator is nonzero there. Recovery for all inputs forces the equalizer to be $1/S$. Its uncancelled origin pole prevents BIBO stability, so exact stable recovery is impossible.

(b) Plant response to noise is $-T$, hence the measured signal has map $1-T=\frac{s \left(s^{3} + 6 s^{2} + 11 s + 8\right)}{\left(s + 1\right)^{3} \left(s + 3\right)}$. Since $T$ is strictly proper, direct feedthrough equals one.

**Topic:**
Stable inverse of the sensitivity

### Q3-052

**Question:**
The normalized continuous-time SISO plant is $P(s)=- \frac{20 \left(s - 1\right) \left(s^{2} + 1\right)}{\left(s + 2\right)^{2} \left(s^{2} + 2 s + 5\right)}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Choose $C/(1+PC)=1/(1+s)$ nominally and hold that controller fixed. At $\omega=2$ find the magnitude of the relative first-order change of the command transfer per unit relative plant gain perturbation, using its continuous frequency limit if the nominal transfer vanishes. Derive the limit from the perturbed rational map.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. For a unit step input disturbance, derive the steady actuator correction. Explain how it balances the injected disturbance.

**Correct Answer:**
(a) Scaling the plant by $1+\epsilon$ yields $T_\epsilon=(1+\epsilon)T/(1+\epsilon T)$. Dividing its derivative at zero by $T$ gives $1-T$ wherever $T\ne0$, extending continuously to any zero. At $s=2j$, $T=- \frac{12}{17} - \frac{57 i}{34}$, giving $|1-T|=\frac{\sqrt{6613}}{34}$. The perturbation is applied with fixed controller; redesign under the perturbation would give a different derivative.

(b) The disturbance-to-actuator map is $-QP=-T=\frac{20 \left(s - 1\right) \left(s^{2} + 1\right)}{\left(s + 1\right) \left(s + 2\right)^{2} \left(s^{2} + 2 s + 5\right)}$. All poles are stable and $T(0)=1$. Thus the steady correction is $-1$, cancelling the injected unit before the plant.

**Topic:**
Sensitivity under multiplicative gain error

### Q3-053

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

Derive the unique allocation minimizing $u^TWu$ for symmetric positive definite $W$. Prove the matrix inverse in the solution exists.

**Correct Answer:**
Stationarity gives $u=W^{-1}B^T(BW^{-1}B^T)^{-1}f$. The middle Gram matrix is positive definite by full row rank. Strict convexity and feasibility prove uniqueness.

**Topic:**
Redundant actuators and force allocation

### Q3-054

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

Characterize every force-preserving redistribution around a feasible command and derive its dimension.

**Correct Answer:**
A change $v$ preserves force iff $Bv=0$. Thus the redistribution space is $\ker B$ of dimension $n-m$; the entire feasible set is any one allocation plus this space.

**Topic:**
Redundant actuators and force allocation

### Q3-055

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

Does the least Euclidean-norm allocation necessarily minimize the largest absolute individual actuator command? Decide with a two-actuator example.

**Correct Answer:**
For $B=(1,2),f=1$ the Euclidean minimizer is $(1,2)/5$ with peak $2/5$. The pair $(1/3,1/3)$ achieves peak $1/3$, which is minimal since $1\le3\|u\|_\infty$.

**Topic:**
Redundant actuators and force allocation

### Q3-056

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

After one specified actuator fails at zero command, characterize when every generalized force remains achievable and describe the achievable set when it does not.

**Correct Answer:**
Remove that column to form $B_r$. The achievable set is exactly its column space, equal to all force space iff $\operatorname{rank}B_r=m$.

**Topic:**
Redundant actuators and force allocation

### Q3-057

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

Prove that adding one unrestricted actuator cannot increase minimum Euclidean effort for a fixed target. Derive the precise condition for no improvement, using its new column $b$.

**Correct Answer:**
With $G=BB^T$, old cost is $f^TG^{-1}f$. Sherman-Morrison subtracts $(b^TG^{-1}f)^2/(1+b^TG^{-1}b)$ after adding the column. Equality holds iff the numerator vanishes.

**Topic:**
Redundant actuators and force allocation

### Q3-058

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

An actuator allocation uses $u=(3,4)^T$ and the actual actuator map is $B+E$, with $E=(0.02,-0.01)$. Compute the signed error in delivered force, actual minus nominal.

**Correct Answer:**
The actual force is $(B+E)u$, so its excess over $Bu$ is $Eu=0.06-0.04=0.02$.

**Topic:**
Redundant actuators and force allocation

### Q3-059

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

Among exact allocations choose the command closest in Euclidean norm to a preferred preload $u_0$. Determine when simply using $u_0$ is optimal.

**Correct Answer:**
Apply least norm to the residual force: $u=u_0+B^T(BB^T)^{-1}(f-Bu_0)$. It equals $u_0$ exactly when the preload already achieves the target.

**Topic:**
Redundant actuators and force allocation

### Q3-060

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

With independent symmetric limits $|u_i|\le U_i$, derive the maximum achievable component of generalized force along a specified unit direction $d$. Prove the bound is attainable.

**Correct Answer:**
The component is $\sum_i(d^Tb_i)u_i$. Each term is maximized independently at its matching signed limit, giving $\sum_i U_i|d^Tb_i|$.

**Topic:**
Redundant actuators and force allocation

### Q3-061

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

Can a nonzero self-equilibrating preload exist if one additionally requires it to belong to the row space of $B$? Prove the answer.

**Correct Answer:**
A self-equilibrating preload lies in $\ker B$, the orthogonal complement of its row space. Their intersection contains only zero.

**Topic:**
Redundant actuators and force allocation

### Q3-062

**Question:**
A static actuator map produces generalized force $f=Bu$ with known real full-row-rank $B\in\mathbb R^{m\times n}$, $n>m$. Unless stated otherwise commands are unrestricted and the required force is exact.

Suppose a different generalized-force coordinate system uses nonsingular $S$ so the map and target become $SB,Sf$. Prove whether this changes the exact allocation minimizing $u^TWu$ for a fixed symmetric positive definite $W$.

**Correct Answer:**
The constraint sets are identical because $S$ is invertible. The objective is unchanged and strictly convex, hence the unique minimizing actuator vector is identical even when the coordinates are rescaled unequally.

**Topic:**
Redundant actuators and force allocation

### Q3-063

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

Initially all tracer mass $M>0$ is dissolved in tank one. Find the first time the concentration difference has fallen to one tenth of its initial value.

**Correct Answer:**
Subtracting concentration balances gives $\dot d=-q(1/V_1+1/V_2)d$. The required time is $\log(10)/[q(1/V_1+1/V_2)]$; the initial mass cancels.

**Topic:**
Mass balance with a recirculating tracer

### Q3-064

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

A mass pulse may be divided between tanks. Find the unique split of a fixed positive total mass producing no mixing transient when both tanks start tracer-free.

**Correct Answer:**
Equal post-pulse concentrations require $M_1/V_1=M_2/V_2$. Together with $M_1+M_2=M$ this gives $M_i=MV_i/(V_1+V_2)$. Any other split excites the difference mode.

**Topic:**
Mass balance with a recirculating tracer

### Q3-065

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

With a mass injection rate input $u$ into tank one only, derive the zero-state transfer from that rate to the concentration in tank two. Show which pole expresses conservation.

**Correct Answer:**
Laplace balances give $C_2/U=q/[s(V_1V_2s+q(V_1+V_2))]$. The origin pole represents accumulation of total tracer introduced to the closed loop.

**Topic:**
Mass balance with a recirculating tracer

### Q3-066

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

A tracer pulse of mass $12$ g is added to initially tracer-free tanks of volumes $2$ L and $4$ L. Compute the uniform concentration in g/L at equilibrium.

**Correct Answer:**
Conservation at equal concentrations gives $(2+4)c=12$, hence $c=2$ g/L.

**Topic:**
Mass balance with a recirculating tracer

### Q3-067

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

If each tank additionally loses tracer mass at rate $\ell V_i c_i$ with the same $\ell>0$, determine when the concentration ratio tends to one for every initial distribution of a fixed positive total mass.

**Correct Answer:**
Rescale concentrations by $e^{\ell t}$. They follow the original mixing equations and approach the same positive mass-weighted mean because $q>0$ and volumes are positive. Thus the ratio tends to one for every allowed $\ell$, even as both concentrations vanish.

**Topic:**
Mass balance with a recirculating tracer

### Q3-068

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

For initially unequal concentrations prove neither concentration crosses the final common value in finite time. Include the ordering when tank one starts more concentrated.

**Correct Answer:**
Each concentration equals the conserved weighted mean plus a fixed signed multiple of $d(0)e^{-q(1/V_1+1/V_2)t}$. Its deviation keeps its sign; tank one stays above and tank two below the mean in the stated ordering.

**Topic:**
Mass balance with a recirculating tracer

### Q3-069

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

Derive the time-dependent tracer mass in tank two after an instantaneous dose $M$ into tank one from an initially tracer-free condition. Verify both initial slope and ultimate partition.

**Correct Answer:**
With $k=q(1/V_1+1/V_2)$, the mass is $MV_2(1-e^{-kt})/(V_1+V_2)$. Its initial slope is $qM/V_1$ from inflow, and its limit is the tank-two volume share of the total mass.

**Topic:**
Mass balance with a recirculating tracer

### Q3-070

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

With known volumes choose the unique recirculation rate giving a prescribed half-mixing time $H>0$, defined by halving any nonzero concentration difference.

**Correct Answer:**
Solve $e^{-q(1/V_1+1/V_2)H}=1/2$ to obtain $q=\log2/[H(1/V_1+1/V_2)]$. Monotone dependence on positive flow proves uniqueness.

**Topic:**
Mass balance with a recirculating tracer

### Q3-071

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

If the flow direction labels on both recirculation pipes are exchanged while the common rate remains equal, can a concentration experiment distinguish that relabeling? Justify using the two mass balances.

**Correct Answer:**
Each tank still receives $q$ times the other concentration and loses $q$ times its own. Both balances and all concentration trajectories remain identical, so relabeling is unobservable.

**Topic:**
Mass balance with a recirculating tracer

### Q3-072

**Question:**
Two well-mixed tanks have volumes $V_1,V_2>0$. Liquid circulates between them at constant volumetric rate $q>0$ in each direction. With concentrations $c_1,c_2$ the rates of tracer mass change are $q(c_2-c_1)$ and $q(c_1-c_2)$. No tracer enters or leaves unless specified.

A proportional sink in tank one removes tracer at mass rate $h c_1$ with $h>0$. Determine whether all initial concentration deviations decay to zero and show how the former conservation pole moves off the origin.

**Correct Answer:**
The characteristic polynomial becomes $V_1V_2s^2+[q(V_1+V_2)+hV_2]s+hq$. All coefficients are positive, hence both roots have negative real part. The constant term $hq$ eliminates the former origin pole for every $h>0$.

**Topic:**
Mass balance with a recirculating tracer

### Q3-073

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

Choose the unique real gains for unit DC tracking and prescribed closed-loop pole $-p$, $p>0$. Explain which constraint fixes each gain.

**Correct Answer:**
The pole is $-(a+k_y)$, forcing $k_y=p-a$. The command gain at DC is $k_r/p$, forcing $k_r=p$.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-074

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

Suppose $k_r$ is fixed and the feedback coefficient must satisfy $k_y\ge0$. Determine all desired positive DC command gains $g$ that can be obtained with a strictly stable pole, treating either sign of $k_r$.

**Correct Answer:**
$g=k_r/(a+k_y)$ with denominator at least $a$. For $k_r>0$ the range is $0<g\le k_r/a$, realized by $k_y=k_r/g-a$. For $k_r\le0$ it is empty.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-075

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

If a constant disturbance enters before the plant, derive the steady-state disturbance-to-actuator and disturbance-to-output gains for a strictly stable loop. Explain their force balance.

**Correct Answer:**
Solving gives $y/d=1/(s+a+k_y)$ and $u/d=-k_y/(s+a+k_y)$. At DC $a y=u+d$ holds, giving gains $1/(a+k_y)$ and $-k_y/(a+k_y)$.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-076

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

Can real constant gains enforce exact command tracking at a nonzero sinusoidal frequency, with equality of both phase and magnitude, while keeping the pole stable?

**Correct Answer:**
Exact tracking requires $k_r=a+k_y+jw$ at $w>0$. Its imaginary part cannot vanish for real gains. The DC solution does not extend to a nonzero frequency.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-077

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

Allow the reference path $k_r+k_d s$ only for differentiable references starting at zero. Design this path for identically zero tracking error at all times with a specified stabilizing $k_y$. Prove uniqueness.

**Correct Answer:**
The command transfer is $(k_r+k_ds)/(s+a+k_y)$. Equating numerator and denominator as polynomials gives $k_d=1,k_r=a+k_y$. This feedforward differentiator explains the reference regularity.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-078

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

For a unit step with $k_r=a+k_y>0$ compute the integral of squared tracking error. Explain how requiring nonnegative $k_y$ bounds the attainable integral.

**Correct Answer:**
Error is $e^{-(a+k_y)t}$, giving integral $1/[2(a+k_y)]$. With $k_y\ge0$ it lies in $(0,1/(2a)]$, with equality at zero gain.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-079

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

Set $a=2$ and $k_y=3$. Choose $k_r$ so that a constant command of 2 produces a steady output of 6.

**Correct Answer:**
At equilibrium $(2+3)6=2k_r$, so the unique command gain is 15. The closed-loop pole is $-5$.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-080

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

Prove that a change of command gain alone can move no disturbance-response pole and cannot alter the free response to a nonzero initial plant-state displacement at zero command.

**Correct Answer:**
With $r=0$ the equation becomes $\dot y=-(a+k_y)y+d$, independent of $k_r$. Its homogeneous motion and disturbance impulse kernel are fixed.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-081

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

If noiseless measurements give only the closed-loop command transfer, with both plant parameter and feedback gain unknown, decide whether $a$ and $k_y$ are separately identifiable when $k_r\ne0$.

**Correct Answer:**
The denominator identifies only their sum. Keeping that sum fixed while changing $a>0$ and compensating with $k_y$ preserves the transfer. Numerator identification of $k_r$ does not resolve the ambiguity.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-082

**Question:**
The plant is $P(s)=1/(s+a)$ with $a>0$. Use $u=k_r r-k_y y$ unless a part explicitly adds a path. Use zero initial conditions unless a different initialization is specified.

Add a reference ramp with unit slope and choose stabilizing gains giving unit DC tracking. Derive the persistent ramp lag and relate it to the first moment of the command impulse response.

**Correct Answer:**
Write $p=a+k_y=k_r>0$. Error transform is $1/[s(s+p)]$ and the limit is $1/p$. The impulse $pe^{-pt}$ has first moment $1/p$, verifying the lag relation.

**Topic:**
Tracking with a two-degree-of-freedom servo

### Q3-083

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

Starting with $v_0>0$, characterize the distances to a wall for which maximum braking can prevent penetration, allowing contact at zero speed. Assume forward motion until stopping.

**Correct Answer:**
Under $u=-A$ the shortest stopping time is $v_0/A$ and distance $v_0^2/(2A)$. Every feasible velocity before that time is at least $v_0-At$. Thus every distance at least this bound works and smaller distances fail.

**Topic:**
Brake-limited motion planning

### Q3-084

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

For a rest-to-rest displacement $D>0$ in minimum time, derive the switching instant and prove global optimality without assuming bang-bang control in advance.

**Correct Answer:**
In any time $T$, $v(t)\le A\min(t,T-t)$ from endpoint rest. Integrating yields $D\le AT^2/4$. Equality requires accelerating until $T/2$ and braking thereafter. Thus $T=2\sqrt{D/A}$ and the switch is at $\sqrt{D/A}$.

**Topic:**
Brake-limited motion planning

### Q3-085

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

At fixed horizon $T$ starting at rest and imposing final signed velocity $V=AT$, determine the only feasible position displacement and explain why the velocity constraint removes all freedom.

**Correct Answer:**
Reaching $AT$ requires $\int_0^T u=AT$, possible under the upper bound only with $u=A$ almost everywhere. Integration gives displacement $AT^2/2$.

**Topic:**
Brake-limited motion planning

### Q3-086

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

Starting from zero position and velocity, at a fixed horizon $T>0$ derive the support function of the endpoint set in direction $(p,q)$. Exhibit a maximizing acceleration for every real direction.

**Correct Answer:**
The linear score is $\int_0^T[p(T-t)+q]u(t)dt$. Its supremum is $A\int_0^T|p(T-t)+q|dt$, attained by the pointwise sign control times $A$. Values at zeros have no effect.

**Topic:**
Brake-limited motion planning

### Q3-087

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

Prove the fixed-time endpoint set from rest is centrally symmetric and convex even when the control can switch arbitrarily often. Explain separately which input property gives each conclusion.

**Correct Answer:**
The endpoint is linear in the input. Negating a feasible acceleration stays feasible and negates the endpoint. Convex combinations of feasible inputs stay within the interval and produce the corresponding convex combinations of endpoints.

**Topic:**
Brake-limited motion planning

### Q3-088

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

The cart starts at rest with $A=3$. It accelerates at $+A$ for two seconds and then coasts for one second. Find the displacement during the coasting interval, taking position in meters and time in seconds.

**Correct Answer:**
Two seconds of acceleration give speed 6. Coasting holds that speed for one second, so the displacement is $6$ m.

**Topic:**
Brake-limited motion planning

### Q3-089

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

Ignoring a terminal position constraint, design the unique constant acceleration reaching prescribed signed velocity $V$ from $v_0$ in fixed time $T>0$. Determine when this also minimizes $\int_0^T u(t)^2\,dt$ among all feasible inputs.

**Correct Answer:**
It is $u=(V-v_0)/T$ and is feasible iff its magnitude is at most $A$. Cauchy-Schwarz gives $\int u^2\ge(V-v_0)^2/T$ with equality only for that constant almost everywhere.

**Topic:**
Brake-limited motion planning

### Q3-090

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

For which time scales $h>0$ is exact tracking from compatible initial conditions possible for the rescaled trajectory $x_d(t)=X(t/h)$ of a fixed twice continuously differentiable rest-to-rest path? Give a necessary and sufficient condition using $M=\sup|X''|<\infty$.

**Correct Answer:**
Tracking forces $u=X''(t/h)/h^2$ pointwise almost everywhere. For a twice continuously differentiable profile the condition is $h^2\ge M/A$; when it holds, the forced control provides tracking.

**Topic:**
Brake-limited motion planning

### Q3-091

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

A known constant opposing acceleration $d$ is added so $\dot v=u-d$. Derive the translation of the entire fixed-time endpoint set from initial rest relative to the nominal set.

**Correct Answer:**
The same admissible command produces velocity difference $-dT$ and position difference $-dT^2/2$, independent of the command. Thus every nominal endpoint is translated by this vector and the map is bijective.

**Topic:**
Brake-limited motion planning

### Q3-092

**Question:**
A unit-mass cart obeys $\dot x=v,\dot v=u$. Its acceleration satisfies $|u|\le A$ with $A>0$. Time is continuous and controls are measurable.

Starting at rest prove that returning to the original position with nonnegative velocity throughout forces the stationary trajectory, even if the final speed was unspecified.

**Correct Answer:**
Zero displacement is the integral of a continuous nonnegative velocity. It must vanish everywhere, implying constant position and acceleration zero almost everywhere.

**Topic:**
Brake-limited motion planning

### Q3-093

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

Derive the autonomous scalar estimation-error equation using $e=h-x$. For $l>a$ compute the exact limiting bias in the estimate.

**Correct Answer:**
Subtraction gives $\dot e=(a-l)e+ld$. Its stable equilibrium is $ld/(l-a)$ and the transient is $e^{(a-l)t}$ times the initial deviation.

**Topic:**
Observer feedback with sensor bias

### Q3-094

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

Determine all real $k,l$ yielding exponential decay of every bias-free plant and observer initial condition. Prove necessity even when the two assigned rates coincide.

**Correct Answer:**
In $(x,e)$ coordinates the matrix is triangular with diagonal $a-bk,a-l$. Both must be negative, and a repeated negative eigenvalue still yields exponential decay.

**Topic:**
Observer feedback with sensor bias

### Q3-095

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

Assign desired error decay $p>0$ and state-feedback decay $q>0$, then derive the unique gains and decide when the observer injection vanishes.

**Correct Answer:**
Set $a-l=-p,a-bk=-q$, giving $l=a+p,k=(a+q)/b$. Injection vanishes exactly when the open-loop plant already has error pole $-p$.

**Topic:**
Observer feedback with sensor bias

### Q3-096

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

With known input and exact continuous measurement, is the constant bias observable as an augmented state? Characterize precisely the exceptional plant parameter.

**Correct Answer:**
Augmented dynamics have matrix $\operatorname{diag}(a,0)$ and row $(1,1)$. Stacking it with $(a,0)$ gives determinant $-a$. The augmented state is observable iff $a\ne0$.

**Topic:**
Observer feedback with sensor bias

### Q3-097

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

For this run set $d=0$ and use stable gains. Let $e_0=h(0)-x(0)$ be nonzero. Derive the forced component of plant state when both diagonal rates equal $-p$. Explain the polynomial factor.

**Correct Answer:**
The error is $e_0e^{-pt}$. Its forcing on the plant is $-bk e$, producing $-bk e_0te^{-pt}$ by convolution of two identical exponentials. If the coupling vanishes so does this term.

**Topic:**
Observer feedback with sensor bias

### Q3-098

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

Prove that the closed-loop bias-free pole assignment depends on the sign of the estimation-error convention only through an off-diagonal sign.

**Correct Answer:**
Replacing $e$ by $-e$ is an invertible diagonal similarity of the triangular state matrix. Its two diagonal entries are unaffected; the coupling changes sign and the characteristic polynomial stays fixed.

**Topic:**
Observer feedback with sensor bias

### Q3-099

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

Let $x(0)=h(0)=0$, $l=4$ and $d=-2$. What is the initial rate of change of the observer state?

**Correct Answer:**
Initially the control and model terms vanish. The innovation is $-2$, so $\dot h(0)=4(-2)=-8$.

**Topic:**
Observer feedback with sensor bias

### Q3-100

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

When the initial estimate equals the true state and a sensor bias steps from zero to $d$, compute the instantaneous right derivative of estimation error $h-x$ and determine whether a state jump occurs.

**Correct Answer:**
The error is continuous because a finite input enters a first-order ODE. The right derivative at zero error is $ld$; no direct measurement feedthrough jumps the observer state.

**Topic:**
Observer feedback with sensor bias

### Q3-101

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

Add a known bias estimate $\hat d$ to the observer by replacing the innovation with $y-h-\hat d$. Assume $l>a$ and $l\ne0$. For a given bias $d$, determine which $\hat d$ eliminates the steady estimation error $h-x$, and derive that error for a calibration excess $\delta=\hat d-d$.

**Correct Answer:**
The forcing becomes $l(d-\hat d)$, so the only exact correction is $\hat d=d$. With $l>a$, a calibration excess $\delta=\hat d-d$ gives steady error $-l\delta/(l-a)$.

**Topic:**
Observer feedback with sensor bias

### Q3-102

**Question:**
The scalar plant is $\dot x=ax+bu$ with $b\ne0$, measurement $y=x+d$, and constant unknown bias $d$. Use observer $\dot h=ah+bu+l(y-h)$ and control $u=-kh$.

If the input channel used by the observer is omitted while the true plant receives a known constant nonzero command, is the bias-free error guaranteed to decay to zero even for $l>a$? Replace the feedback control law by the stated open-loop constant command for this experiment.

**Correct Answer:**
With $d=0$ and no observer input the error obeys $\dot e=(a-l)e-bu$. The limiting error is $-bu/(l-a)\ne0$. Stability of the homogeneous error equation alone is insufficient.

**Topic:**
Observer feedback with sensor bias

### Q3-103

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

Derive the leading low-frequency discrepancy from an ideal delay of $\alpha$ samples. Include the first nonzero order and coefficient in the interpolator transfer minus the ideal-delay transfer, using $z=e^{j\omega}$.

**Correct Answer:**
Expand $1-\alpha+\alpha e^{-j\omega}$ and $e^{-j\alpha\omega}$. Their constant and linear terms agree; the discrepancy is $-\alpha(1-\alpha)\omega^2/2+O(\omega^3)$.

**Topic:**
Fractional-sample interpolation

### Q3-104

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

For which interpolation weights is the inverse causal and BIBO stable? Distinguish the borderline from an unstable causal inverse.

**Correct Answer:**
The zero in the advance variable is $-\alpha/(1-\alpha)$. Its modulus is below one iff $\alpha<1/2$. Equality puts an inverse pole on the unit circle, while larger weights put it outside.

**Topic:**
Fractional-sample interpolation

### Q3-105

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

Prove that complementary weights $\alpha$ and $1-\alpha$ have identical magnitude response but possibly different phase. Establish when the two full transfers agree.

**Correct Answer:**
Their tap orders are reversed, so multiplication by the reversed polynomial leaves equal magnitude squares. Equality of both coefficients requires $\alpha=1/2$. Otherwise the direct terms already differ.

**Topic:**
Fractional-sample interpolation

### Q3-106

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

Determine the minimum magnitude of the transfer over all frequencies and the unique weight producing a complete notch.

**Correct Answer:**
Squared magnitude is $1-4\alpha(1-\alpha)\sin^2(\omega/2)$, minimized at Nyquist. Minimum amplitude is $|1-2\alpha|$; zero occurs only at $1/2$.

**Topic:**
Fractional-sample interpolation

### Q3-107

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

Design two identical cascaded interpolation stages giving prescribed low-frequency total group delay $d$. State feasible $d$ and compare their Nyquist magnitude with a perfect delay.

**Correct Answer:**
The stage phase derivative at DC is $-\alpha$. Cascading gives $d=2\alpha$, hence $0<d<2$ and unique $\alpha=d/2$. Its Nyquist magnitude is $(1-d)^2$, unlike the unit amplitude of an ideal delay.

**Topic:**
Fractional-sample interpolation

### Q3-108

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

For a two-sided affine input $u_k=mk+b$, is the output identical to evaluating that affine function at $k-\alpha$? Does the same hold for $u_k=k^2$?

**Correct Answer:**
Linearity gives $m(k-\alpha)+b$ exactly. For the quadratic, output is $k^2-2\alpha k+\alpha$, exceeding $(k-\alpha)^2$ by $\alpha(1-\alpha)>0$.

**Topic:**
Fractional-sample interpolation

### Q3-109

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

Derive the explicit impulse sequence of $n$ cascaded stages for any positive integer $n$. Identify its temporal centroid and variance.

**Correct Answer:**
Binomial expansion gives taps $\binom nj\alpha^j(1-\alpha)^{n-j}$ on $j=0,\ldots,n$. Their generating polynomial is $(1-\alpha+\alpha t)^n$; differentiating at one yields centroid $n\alpha$ and variance $n\alpha(1-\alpha)$.

**Topic:**
Fractional-sample interpolation

### Q3-110

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

Choose the interpolation weight so that the older sample contributes three times the coefficient of the current sample.

**Correct Answer:**
The coefficient condition is $\alpha=3(1-\alpha)$, whose unique solution is $3/4$.

**Topic:**
Fractional-sample interpolation

### Q3-111

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

If the input is an arbitrary monotonically nondecreasing two-sided sequence, can the interpolated output exceed the current input or fall below the previous sample? Prove both bounds.

**Correct Answer:**
The output is a convex combination of the ordered pair, so $u_{k-1}\le y_k\le u_k$. This also bounds the output increment through the corresponding adjacent intervals.

**Topic:**
Fractional-sample interpolation

### Q3-112

**Question:**
Two adjacent samples enter the causal interpolator $y_k=(1-\alpha)u_k+\alpha u_{k-1}$ with real $0<\alpha<1$. The sampling period is normalized to one.

Add a parallel one-step first-difference path $d(u_k-u_{k-1})$. Find the unique $d$ that makes the composite map a pure one-sample delay for every input.

**Correct Answer:**
Matching the current coefficient gives $1-\alpha+d=0$, hence $d=\alpha-1$. The old-sample coefficient then equals one. An impulse proves the coefficients are necessary.

**Topic:**
Fractional-sample interpolation

### Q3-113

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Given a known initial state $v$, characterize the earliest nonnegative sample when its free state has vanished forever. Distinguish it from the nilpotency index of the matrix.

**Correct Answer:**
It is $\min\{k\ge0:F^k v=0\}$. Subsequent powers then vanish; the worst value over all states equals the nilpotency index, though individual states can vanish earlier.

**Topic:**
Deadbeat structure

### Q3-114

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Derive the complete forced-state expression at sample $k\ge n$ and decide how many past inputs can influence it.

**Correct Answer:**
Iteration gives $x_k=\sum_{j=0}^{n-1}F^jB u_{k-1-j}$. All earlier inputs and the initial state multiply vanishing powers. The bound can shorten if a Krylov input column vanishes sooner.

**Topic:**
Deadbeat structure

### Q3-115

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

For zero commanded input and any initial state, show that adding the constant vector $d$ to the state update each step yields an exactly attained constant equilibrium after finitely many steps, not just asymptotic convergence.

**Correct Answer:**
With zero commanded input, $x_*=(I-F)^{-1}d=\sum_{j=0}^{n-1}F^jd$. The deviation after $n$ steps is $F^n(x_0-x_*)=0$ for every initial state.

**Topic:**
Deadbeat structure

### Q3-116

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Can every deadbeat discrete realization be obtained by exact zero-order-hold sampling of a real finite-dimensional continuous realization of the same dimension with identical full-state sample update?

**Correct Answer:**
No. A matrix exponential $e^{AT}$ is always invertible with inverse $e^{-AT}$, whereas a positive-dimensional nilpotent matrix is singular. The input hold cannot change the free update.

**Topic:**
Deadbeat structure

### Q3-117

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Derive the exact number of nonzero eigenvalues of $I+F$ counted with algebraic multiplicity and compute its determinant for dimension $m$.

**Correct Answer:**
Every eigenvalue of $F$ is zero. Shifting by identity gives $m$ copies of one, so there are $m$ nonzero eigenvalues and determinant one, independently of Jordan blocks.

**Topic:**
Deadbeat structure

### Q3-118

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Suppose an implementation adds a scalar state leakage $\epsilon I$. Characterize strict Schur stability and exact finite settling separately for real $\epsilon$.

**Correct Answer:**
Every eigenvalue of $F+\epsilon I$ equals $\epsilon$. Schur stability needs $|\epsilon|<1$. Finite settling for all states requires nilpotence and therefore $\epsilon=0$, which is sufficient.

**Topic:**
Deadbeat structure

### Q3-119

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Derive the accumulated quadratic state cost for free motion with symmetric $Q\succeq0$ as a finite matrix expression. Prove uniqueness of the corresponding discrete Lyapunov solution.

**Correct Answer:**
$P=\sum_{j=0}^{n-1}(F^j)^TQF^j$ gives cost $x_0^TPx_0$ and satisfies $P-F^TPF=Q$. A homogeneous difference iterated $n$ times vanishes, proving uniqueness.

**Topic:**
Deadbeat structure

### Q3-120

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

If only the output becomes zero after one sample for every free initial condition, must the full state be dead after one sample? Give an explicit observable or unobservable witness as appropriate.

**Correct Answer:**
No. Let $F=E_{12}$ and $C=(0,1)$. Then $CF=0$ but $Fe_2=e_1\ne0$. The surviving state is unobservable.

**Topic:**
Deadbeat structure

### Q3-121

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Could a nonzero state be a fixed point of the unforced update $x_{k+1}=Fx_k$? Justify your decision using $F^n=0$.

**Correct Answer:**
If $Fv=v$, iteration gives $v=F^nv=0$. Only the zero state is fixed.

**Topic:**
Deadbeat structure

### Q3-122

**Question:**
Let a real discrete closed-loop state matrix $F$ satisfy $F^n=0$ for a fixed integer $n\ge2$. Use $x_{k+1}=Fx_k+Bu_k,y_k=Cx_k$ and specify zero state for forced responses.

Prove that any polynomial in $F$ with nonzero constant coefficient is invertible. Give a finite computational formula requiring no eigenvectors.

**Correct Answer:**
Write it as $cI+N$ with $N=FQ(F)$ nilpotent. Its inverse is $c^{-1}\sum_{j=0}^{n-1}(-N/c)^j$, verified by the terminating geometric identity.

**Topic:**
Deadbeat structure

### Q3-123

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

Prove the reciprocal pairing of roots with multiplicity and decide whether a finite gain can place a pole at zero.

**Correct Answer:**
$z^4p_K(1/z)=p_K(z)$, so inversion preserves the multiset. The constant term equals one for all gains and excludes zero.

**Topic:**
Root-locus reciprocal symmetry

### Q3-124

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

Can any gain make this fourth-order system strictly Schur stable? Give a proof that also covers repeated roots.

**Correct Answer:**
Vieta gives product of all four roots equal to one. Four moduli strictly below one would give product modulus below one, a contradiction for every gain.

**Topic:**
Root-locus reciprocal symmetry

### Q3-125

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

Reduce the root-locus equation to a quadratic in $w=z+1/z$ and derive a reconstruction of the complete four-root multiset.

**Correct Answer:**
Divide by $z^2$ and use $z^2+z^{-2}=w^2-2$ to get $w^2+aw+K-2=0$. For each of its two roots solve $z^2-wz+1=0$, counting repeated roots.

**Topic:**
Root-locus reciprocal symmetry

### Q3-126

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

Characterize all gains for which every pole lies on the unit circle, allowing multiplicity. State the criterion using the two roots of the quadratic obtained by setting $w=z+1/z$.

**Correct Answer:**
The inverse image of real $w\in[-2,2]$ consists of unit-modulus roots, and every unit root gives such a real $w$. Thus require $a^2-4(K-2)\ge0$ and both $(-a\pm\sqrt{a^2-4(K-2)})/2$ in the closed interval.

**Topic:**
Root-locus reciprocal symmetry

### Q3-127

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

Choose a gain placing a pole at $z=-1$ and determine the multiplicity of this pole as a function of $a$.

**Correct Answer:**
Substitution gives $K=2a-2$ and factorization $(z+1)^2(z^2+(a-2)z+1)$. Multiplicity is four at $a=4$ and two otherwise.

**Topic:**
Root-locus reciprocal symmetry

### Q3-128

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

Take $a=1$. At what gain is $z=-2$ a closed-loop pole? Verify by substitution.

**Correct Answer:**
Evaluating the polynomial at $-2$ gives $16-8+4K-2+1=7+4K$. It vanishes precisely at $K=-7/4$.

**Topic:**
Root-locus reciprocal symmetry

### Q3-129

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

A single measured positive real pole exceeds one. Must there be a positive real pole inside the unit circle at the same gain? Prove your answer and determine it from the measurement.

**Correct Answer:**
Reciprocity supplies $1/z$ at the same gain with equal multiplicity. For a real measurement above one its reciprocal lies strictly between zero and one.

**Topic:**
Root-locus reciprocal symmetry

### Q3-130

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

At a simple root away from $z=\pm1$, derive $dz/dK$ using $w=z+1/z$ and $w^2+aw+K-2=0$. Identify both algebraic mechanisms by which the sensitivity formula becomes singular.

**Correct Answer:**
Differentiate to get $dw/dK=-1/(2w+a)$ and $dw/dz=1-z^{-2}$. Thus $dz/dK=-1/[(2w+a)(1-z^{-2})]$. Singularity occurs at an auxiliary repeated root or a fold at $z=\pm1$.

**Topic:**
Root-locus reciprocal symmetry

### Q3-131

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

For fixed $a=0$ characterize gains giving four distinct purely imaginary poles, and show why the endpoints cannot be included.

**Correct Answer:**
Set $z=jy$ to get $y^4-Ky^2+1=0$. Its two squared roots are distinct and positive exactly when $K>2$. At two the imaginary pair is repeated; below two four distinct imaginary roots are impossible.

**Topic:**
Root-locus reciprocal symmetry

### Q3-132

**Question:**
Let $p_K(z)=z^4+a z^3+K z^2+a z+1$, with fixed real $a$ and tunable real $K$. Treat roots as discrete-time closed-loop poles.

Given a desired nonreal unit pole $z=e^{j\theta}$ and a specified second unit pole $e^{j\psi}$ with distinct cosines, design both $a,K$. Prove uniqueness.

**Correct Answer:**
The auxiliary roots must be $2\cos\theta,2\cos\psi$. Matching their sum and product gives $a=-2(\cos\theta+\cos\psi), K=2+4\cos\theta\cos\psi$. The quadratic then reconstructs both conjugate pairs.

**Topic:**
Root-locus reciprocal symmetry

### Q3-133

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

Find the damping range for which the largest frequency magnitude occurs strictly away from DC. Prove the equality case.

**Correct Answer:**
The inverse squared magnitude is $1+(4\zeta^2-2)\omega^2+\omega^4$. As a function of $\omega^2$ its minimum is interior iff $\zeta<1/\sqrt2$. At equality it increases strictly beyond zero.

**Topic:**
A resonant second-order sensor

### Q3-134

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

Derive the frequency of quadrature, meaning purely negative imaginary response, and explain why it is independent of damping.

**Correct Answer:**
The real part of the inverse is $1-\omega^2$; the imaginary part is positive. Thus $\omega=1$ uniquely and $G(j)=-j/(2\zeta)$.

**Topic:**
A resonant second-order sensor

### Q3-135

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

A measured magnitude at quadrature is $M$. Design the unique underdamped sensor matching it and give the exact feasible range of $M$.

**Correct Answer:**
$M=1/(2\zeta)$ fixes $\zeta=1/(2M)$. The condition $0<\zeta<1$ is exactly $M>1/2$.

**Topic:**
A resonant second-order sensor

### Q3-136

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

Derive the first nonconstant term of the unwrapped phase near DC and relate its coefficient to the zero-frequency group delay.

**Correct Answer:**
Near zero, $\arg G=-\arctan[2\zeta\omega/(1-\omega^2)]=-2\zeta\omega+O(\omega^3)$. The negative derivative is $2\zeta$.

**Topic:**
A resonant second-order sensor

### Q3-137

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

Show that the two squared frequencies giving a specified common gain have a sum independent of that gain, whenever two distinct positive solutions exist.

**Correct Answer:**
Setting the inverse squared magnitude to $M^{-2}$ yields a monic quadratic in $v=\omega^2$ with linear coefficient $4\zeta^2-2$. Vieta gives sum $2-4\zeta^2$.

**Topic:**
A resonant second-order sensor

### Q3-138

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

Does a nonmonotone magnitude necessarily imply a nonmonotone unwrapped phase for this family? Derive a phase derivative to decide.

**Correct Answer:**
The phase derivative is $-2\zeta(1+\omega^2)/[(1-\omega^2)^2+4\zeta^2\omega^2]<0$. With $\zeta<1/\sqrt2$ the magnitude has an interior peak, giving a counterexample.

**Topic:**
A resonant second-order sensor

### Q3-139

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

Derive the exact frequency at which magnitude first falls to half the DC magnitude, allowing a resonant peak before the crossing.

**Correct Answer:**
Setting the denominator squared to four gives $v^2+(4\zeta^2-2)v-3=0$. Its roots have opposite signs, hence the only admissible frequency is the square root of $[2-4\zeta^2+\sqrt{(4\zeta^2-2)^2+12}]/2$.

**Topic:**
A resonant second-order sensor

### Q3-140

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

With $\zeta=1/4$, find the magnitude at angular frequency one. Show the complex denominator at that frequency.

**Correct Answer:**
At $s=j$ the denominator is $j/2$, so the gain magnitude is 2.

**Topic:**
A resonant second-order sensor

### Q3-141

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

From a single exact complex response at a known frequency $w>0$, decide whether a candidate measured value $g\ne0$ is compatible with this family and whether damping is uniquely identified.

**Correct Answer:**
Require $\Re(1/g)=1-w^2$ and $0<\Im(1/g)<2w$. Then $\zeta=\Im(1/g)/(2w)$ uniquely. These conditions reconstruct the measured inverse exactly.

**Topic:**
A resonant second-order sensor

### Q3-142

**Question:**
Let $G(s)=1/(s^2+2\zeta s+1)$ with $0<\zeta<1$. All frequencies are angular and positive unless stated otherwise.

Prove the identity relating gain at reciprocal frequencies $w$ and $1/w$, and determine whether a finite positive frequency distinct from one can give equal gains.

**Correct Answer:**
Factoring $w^{-4}$ from the reciprocal squared denominator gives $|G(j/w)|=w^2|G(jw)|$. Magnitudes are strictly positive, so equality forces $w=1$.

**Topic:**
A resonant second-order sensor

### Q3-143

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Derive the unique angular frequency giving maximal phase lead, and prove it is not changed by the gain.

**Correct Answer:**
Differentiating $\arctan(\omega/z)-\arctan(\omega/p)$ gives zero exactly at $\omega^2=zp$ with derivative changing from positive to negative. The positive multiplier contributes no phase.

**Topic:**
Stable lead section with free normalization

### Q3-144

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Given a target peak frequency $w$ and peak phase $0<\phi<\pi/2$, choose the unique pole and zero locations.

**Correct Answer:**
With $r=p/z$ one has $\sin\phi=(r-1)/(r+1)$, from the phase at $\sqrt{zp}$. Thus $r=(1+\sin\phi)/(1-\sin\phi)$ and $z=w/\sqrt r,p=w\sqrt r$.

**Topic:**
Stable lead section with free normalization

### Q3-145

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Compute the magnitude at the peak-phase frequency and prove it is the geometric mean of the limiting magnitudes.

**Correct Answer:**
Substituting $\omega^2=zp$ yields $K\sqrt{p/z}$. The DC and infinite-frequency gains are $K$ and $Kp/z$, whose geometric mean matches.

**Topic:**
Stable lead section with free normalization

### Q3-146

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

For a target magnitude $m$ find the precise range in which a unique finite positive crossing occurs, and derive the crossing frequency.

**Correct Answer:**
Squared gain is strictly increasing in $\omega^2$. Thus $K<m<Kp/z$ and $\omega^2=(m^2-K^2)/(K^2/z^2-m^2/p^2)$. Endpoints occur only at DC or asymptotically.

**Topic:**
Stable lead section with free normalization

### Q3-147

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Set $z=2$ and $p=10$. Choose $K$ to make the high-frequency gain equal to one.

**Correct Answer:**
The high-frequency gain is the ratio of leading coefficients, $Kp/z=5K$. Thus $K=1/5$.

**Topic:**
Stable lead section with free normalization

### Q3-148

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Derive the direct feedthrough and the signed area of the strictly proper remainder of the impulse response.

**Correct Answer:**
The direct term is $D=Kp/z$. The remainder has DC value $K-D$, which equals its signed integral by stability. This is negative since $p>z$.

**Topic:**
Stable lead section with free normalization

### Q3-149

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Can a cascade of two identical such sections ever achieve a finite positive frequency at which the complex response lies on the strictly negative real axis? Prove the answer without a Nyquist plot.

**Correct Answer:**
Each phase is strictly between zero and $\pi/2$. The sum is strictly between zero and $\pi$, never equal to $\pi$; the magnitude is nonzero.

**Topic:**
Stable lead section with free normalization

### Q3-150

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Normalize the gain so the maximum absolute logarithmic magnitude deviation from unity over all frequencies is minimized. Prove uniqueness.

**Correct Answer:**
The logarithmic gain ranges from $\log K$ to $\log K+\log(p/z)$. The maximum absolute deviation is minimized when the endpoints are opposites, so $K=\sqrt{z/p}$ uniquely.

**Topic:**
Stable lead section with free normalization

### Q3-151

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Determine the set of frequencies with phase at least half its peak, expressed as roots of a quadratic interval. Explain why both roots are positive.

**Correct Answer:**
Put $h=\tan(\phi_{\max}/2)>0$. The inequality is $h\omega^2-(p-z)\omega+h zp\le0$. The peak strictly exceeds the threshold and both endpoints of the frequency axis fall below it; the two positive roots delimit the closed interval.

**Topic:**
Stable lead section with free normalization

### Q3-152

**Question:**
Consider $F(s)=K(1+s/z)/(1+s/p)$ with $0<z<p$ and $K>0$. Use unwrapped phase zero at DC.

Prove that interchanging the pole and zero, with unchanged gain, reverses the phase and preserves the product of the old and new magnitudes at every frequency.

**Correct Answer:**
The exchanged section is $K^2/F(s)$. Its phase is the negative and the product of magnitudes is $K^2$ at every frequency because neither factor vanishes on the axis.

**Topic:**
Stable lead section with free normalization

### Q3-153

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

Derive exact real parts and imaginary parts of both sensitivity values and prove their imaginary parts cancel.

**Correct Answer:**
Since $1+L=1-e^{j\phi}$, $S=1/2+(j/2)\cot(\phi/2)$. As $T=1-S$ its real part is also one half and its imaginary part is the negative of that of $S$.

**Topic:**
Complex loop geometry at crossover

### Q3-154

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

Find every phase margin giving $|S|\le M$ for a prescribed $M>0$. Treat infeasible endpoint cases.

**Correct Answer:**
$|S|=1/[2\sin(\phi/2)]$. The admissible set is empty for $M\le1/2$ since $\phi<\pi$. Otherwise it is $[2\arcsin(1/(2M)),\pi)$.

**Topic:**
Complex loop geometry at crossover

### Q3-155

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

Design the smallest additive complex loop perturbation in magnitude that makes the return difference zero. Give its direction, magnitude and uniqueness.

**Correct Answer:**
The equation $1+L+\delta=0$ forces $\delta=-1-L$, of magnitude $2\sin(\phi/2)$. There is exactly one such vector, so it also minimizes magnitude.

**Topic:**
Complex loop geometry at crossover

### Q3-156

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

If only $|S|=|T|$ is measured at an arbitrary finite loop value with nonzero return difference, does that certify unit loop magnitude? Explain any possible zero exception.

**Correct Answer:**
$T=LS$ and $S$ is finite and nonzero at every finite nonsingular loop value. Taking magnitudes therefore forces $|L|=1$; there is no zero exception.

**Topic:**
Complex loop geometry at crossover

### Q3-157

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

For an additional real positive loop multiplier $k$ derive the value minimizing $|1+kL|$ over $k\ge0$, allowing the endpoint.

**Correct Answer:**
The square is $1-2k\cos\phi+k^2$, strictly convex. Projection of its unconstrained minimizer gives $k_*=\max(0,\cos\phi)$.

**Topic:**
Complex loop geometry at crossover

### Q3-158

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

Prove that a lower bound on the distance at this single crossover does not bound the peak sensitivity over all frequencies using crossover information alone. Allow proper real-rational loops whose closed-loop internal maps are stable. The open-loop transfer may have unstable poles.

**Correct Answer:**
The datum fixes only $S(jw)$. Starting with a stable sensitivity with nonzero high-frequency limit, take $S'=S+h(s^2+w^2)/(s+a)^3$ with constant real $h$ and $a>0$. It stays stable and proper, agrees at the crossover, and grows arbitrarily at any other nonzero evaluation where the added term is nonzero. With unit plant and controller $(1-S')/S'$, internal maps are stable and well posed when $S'(\infty)\ne0$.

**Topic:**
Complex loop geometry at crossover

### Q3-159

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

A multiplicative uncertainty obeys $|\Delta|\le r$. Find all nonnegative radii guaranteeing the perturbed point $L(1+\Delta)$ never equals minus one, and exhibit the boundary perturbation.

**Correct Answer:**
Failure requires $\Delta=-1-1/L$, whose magnitude is $|1+L|$ because $|L|=1$. Thus $0\le r<2\sin(\phi/2)$, and the required perturbation lies on the boundary at equality.

**Topic:**
Complex loop geometry at crossover

### Q3-160

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

Determine the signed derivative at $k=1$ of $\log|kL/(1+kL)|$ with respect to $\log k$. Explain its independence of phase margin.

**Correct Answer:**
Logarithmic differentiation gives $\Re[1/(1+kL)]$. At unit magnitude the real part of sensitivity is one half, so the derivative equals $1/2$.

**Topic:**
Complex loop geometry at crossover

### Q3-161

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

Can the arguments of $S$ and $T$ be equal at this crossover? Decide for the stated range of $\phi$ using a branch-independent criterion.

**Correct Answer:**
Equality modulo $2\pi$ requires the ratio $T/S=L$ to be positive real. Its argument lies strictly between $-\pi$ and zero, excluding this possibility.

**Topic:**
Complex loop geometry at crossover

### Q3-162

**Question:**
At a specified frequency of a stable unity negative-feedback system the nominal loop value is $L=e^{j(-\pi+\phi)}$ with $0<\phi<\pi$. Define $S=1/(1+L),T=L/(1+L)$. All perturbations below concern this one frequency.

At $\phi=\pi/2$, insert a phase-only actuator factor $e^{j\beta}$. Find the smallest nonnegative $\beta$ that puts the modified loop value on the positive real axis.

**Correct Answer:**
The loop starts at $-j$. Its new argument is $-\pi/2+\beta$, so the least nonnegative rotation to argument zero is $\pi/2$.

**Topic:**
Complex loop geometry at crossover

### Q3-163

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

Derive the exact on-time and off-time of a cycle and prove both crossings occur in finite time.

**Correct Answer:**
The flows are exponential toward their respective equilibria. Solving at the thresholds gives $t_h=a^{-1}\log[(X_H-L)/(X_H-H)]$ and $t_c=a^{-1}\log[(H-X_L)/(L-X_L)]$. Both ratios exceed one and are finite.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-164

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

Holding the upper threshold fixed, find the admissible lower thresholds giving duty cycle one half. Establish existence or absence from the parameter inequalities.

**Correct Answer:**
Equal durations require $(X_H-L)(L-X_L)=(X_H-H)(H-X_L)$. The roots are $L=H$ and $L=X_H+X_L-H$. Only the second is admissible, precisely when $H>(X_H+X_L)/2$ (with the stated bounds).

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-165

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

Derive a balance identity for the time-average temperature in terms of duty cycle and the two equilibria. Prove it without integrating either exponential explicitly.

**Correct Answer:**
Integrating the ODE over a full cycle gives zero net change, so $\bar x=dX_H+(1-d)X_L$ with $d=t_h/(t_h+t_c)$. The common coefficient $a$ makes this identity exact.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-166

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

If both equilibrium temperatures and both thresholds are shifted by the same constant, can threshold crossing times identify that shift? Determine which signals change.

**Correct Answer:**
The transformed variable $x'=x+c$ obeys the shifted equations, with identical event times and relay states. Absolute temperature readings change by $c$, while timings and differences remain identical.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-167

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

Derive the period sensitivity to the upper threshold with the lower threshold and equilibria fixed. Determine its sign and its behavior near the upper heating equilibrium.

**Correct Answer:**
Differentiate the two logarithms to obtain $a^{-1}[(X_H-H)^{-1}+(H-X_L)^{-1}]>0$. It diverges as $H\uparrow X_H$ because the heating flow slows near equilibrium.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-168

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

Design the upper threshold to achieve a prescribed heating time $\tau>0$ with lower threshold fixed. Prove uniqueness and feasibility.

**Correct Answer:**
Solving the heating flow gives $H=X_H-(X_H-L)e^{-a\tau}$. This lies strictly between $L$ and $X_H$ and strict monotonicity of the flow fixes it uniquely.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-169

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

Take $a=2$, $X_H=9$, and $L=5$. Compute the temperature slope immediately after the heater switches on at the lower threshold.

**Correct Answer:**
The on-state equation gives $\dot x(0^+)=-2(5-9)=8$.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-170

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

If the upper threshold is moved exactly to $X_H$, does the relay complete another cycle in finite time? Analyze the first event rather than extrapolating the finite-band period formula.

**Correct Answer:**
Starting below $X_H$, the heating solution approaches $X_H$ exponentially without reaching it at any finite time. The first off event never occurs.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-171

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

With a common additive temperature-sensor bias $b$, the physical thresholds become $L-b,H-b$. Find the exact biases preserving finite cycling in both directions.

**Correct Answer:**
Require $X_L<L-b$ and $H-b<X_H$, giving $H-X_H<b<L-X_L$. At either equality a leg reaches its target only asymptotically.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-172

**Question:**
Temperature obeys $\dot x=-a(x-X_H)$ with heater on and $\dot x=-a(x-X_L)$ with heater off, $a>0$. The relay switches off at $x=H$ and on at $x=L$, where $X_L<L<H<X_H$. Begin at the lower threshold immediately after switching on.

Prove that changing only the common rate $a$ rescales the period but leaves the duty cycle and the cycle-average temperature unchanged.

**Correct Answer:**
Both event times scale as $1/a$. Their normalized ratio stays fixed, as does the average from the integrated balance. The orbit traverses the same two thresholds on a different time scale.

**Topic:**
A relay with hysteresis in a first-order thermal plant

### Q3-173

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

Derive the spacing of consecutive displacement zeros and show why it identifies the damped frequency independently of phase.

**Correct Answer:**
The response is $Re^{-\sigma t}\cos(\omega t-\theta)$ with $R>0$. Consecutive cosine zeros differ by $\pi/\omega$, so their spacing yields $\omega$.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-174

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

Given two successive positive local maxima at times separated by $T$ and amplitudes $A_1>A_2>0$, reconstruct both physical ODE coefficients uniquely.

**Correct Answer:**
Extrema of the same sign repeat after $2\pi/\omega$; their ratio is $e^{\sigma T}$. Hence $\omega=2\pi/T,\sigma=\log(A_1/A_2)/T$, giving coefficients $2\sigma,\sigma^2+\omega^2$.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-175

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

If only the zero-crossing times for all future time are available and the initial state is unknown, is the damping rate identifiable? Provide a family of indistinguishable motions.

**Correct Answer:**
For any positive $\sigma'$ take $x'(t)=R e^{-\sigma't}\cos(\omega t-\theta)$. It has identical zeros and solves the corresponding equation with a suitable initial state. Therefore damping is unidentifiable.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-176

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

Derive the amplitude envelope constant $R$ from $x(0),\dot x(0)$ and identify the phase-space quadratic whose square root is $R$.

**Correct Answer:**
The cosine coefficient is $x_0$ and the sine coefficient is $(v_0+\sigma x_0)/\omega$. Thus $R^2=x_0^2+(v_0+\sigma x_0)^2/\omega^2$ by combining sine and cosine.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-177

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

Show that the quadratic $W=x^2+(\dot x+\sigma x)^2/\omega^2$ decays exactly exponentially rather than merely monotonically. Give its rate.

**Correct Answer:**
In coordinates $u=x,v=(\dot x+\sigma x)/\omega$, the dynamics are damped rotation. Cross terms cancel in $\dot W=-2\sigma W$, hence $W(t)=W(0)e^{-2\sigma t}$.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-178

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

A trajectory starts at $x(0)=0,\dot x(0)>0$. Find the first positive maximum time and compare it with one quarter of the damped oscillation period.

**Correct Answer:**
Differentiating $e^{-\sigma t}\sin(\omega t)$ gives $\tan(\omega t)=\omega/\sigma$ at the first maximum. Thus $t=\arctan(\omega/\sigma)/\omega<\pi/(2\omega)$.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-179

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

Find all positive observation times $T$ for which displacement depends only on initial displacement and is independent of initial velocity.

**Correct Answer:**
The initial-velocity coefficient is $e^{-\sigma T}\sin(\omega T)/\omega$. Its positive zeros are $T=k\pi/\omega$ for positive integers $k$, and at each the displacement is $(-1)^ke^{-\sigma T}x_0$.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-180

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

If a trajectory has nonzero displacement and zero acceleration at a time instant, determine whether its velocity must have the same sign as its displacement. Prove the decision.

**Correct Answer:**
The equation gives $\dot x=-(\sigma^2+\omega^2)x/(2\sigma)$ at that instant. Since the multiplier is strictly negative, the signs are opposite.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-181

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

Take $\sigma=2,\omega=3,x(0)=1$ and $\dot x(0)=-1$. Find the initial acceleration.

**Correct Answer:**
The free-motion equation gives $\ddot x(0)=-4(-1)-(4+9)=-9$.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-182

**Question:**
A real displacement satisfies $\ddot x+2\sigma\dot x+(\sigma^2+\omega^2)x=0$ with $\sigma,\omega>0$. The initial state is nonzero. All observations specified below are exact.

Choose the unique initial velocity producing zero displacement at a prescribed $T>0$ from given $x_0$, assuming $\sin\omega T\ne0$. Determine the formula and explain the exclusion.

**Correct Answer:**
Solving the displacement formula gives $v_0=-\sigma x_0-\omega x_0\cot(\omega T)$. The excluded times eliminate all dependence on initial velocity.

**Topic:**
Identifying a damped oscillator from free motion

### Q3-183

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Give the exact condition for uniqueness of all entries of $[A\ B]$ assuming a consistent record. Prove necessity constructively.

**Correct Answer:**
With $Z=[X^T,U^T]^T$, the data say $X_+=[A\ B]Z$. Full row rank gives a right inverse. Otherwise add any nonzero matrix with rows in the left nullspace of $Z$; it changes the model but preserves all samples.

**Topic:**
Identifying state dynamics from experiments

### Q3-184

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Derive a data consistency test that applies even when uniqueness fails. Express it as a condition on linear relations among the observed experiments.

**Correct Answer:**
Every relation $Zv=0$ must give $X_+v=0$. Conversely this defines a linear map on the column span of $Z$ sending its columns to successors; extend to the whole domain to obtain a model.

**Topic:**
Identifying state dynamics from experiments

### Q3-185

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Only closed-loop data under a fixed known gain $u=Kx$ are collected. Even if the observed states span the whole state space, can they separate $A$ from $B$?

**Correct Answer:**
They identify only $A+BK$. For any perturbation $D$ of compatible size, $B'=B+D,A'=A-DK$ have the same closed-loop map. Thus independent excitation is needed for separation.

**Topic:**
Identifying state dynamics from experiments

### Q3-186

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

If arbitrary initial states and inputs may be chosen independently for one-step experiments, find the minimum number of experiments needed to identify $A,B$ of dimensions $n\times n,n\times m$. Give one design attaining that number and prove minimality.

**Correct Answer:**
Use the $n+m$ standard basis vectors of the concatenated state-input space. Successors read off the columns. Fewer vectors cannot span this space, so identification is impossible in general.

**Topic:**
Identifying state dynamics from experiments

### Q3-187

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Even when the complete model is ambiguous, characterize the new state-input pairs whose successor the data fix uniquely. Give the prediction rule.

**Correct Answer:**
A pair $z$ is predictable iff $z\in\operatorname{im}Z$. For $z=Zv$ its successor is $X_+v$, well defined by consistency. Outside the span a linear perturbation vanishing on all data can alter the prediction.

**Topic:**
Identifying state dynamics from experiments

### Q3-188

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

With state dimension $n$ and stacked data matrix of rank $r$, compute the dimension of the affine family of compatible models, for input dimension $m$.

**Correct Answer:**
Each of the $n$ rows has $n+m-r$ free directions in the left nullspace. Consistency supplies a particular solution, giving dimension $n(n+m-r)$.

**Topic:**
Identifying state dynamics from experiments

### Q3-189

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Prove that reordering experiments or multiplying the experiment columns on the right by an invertible mixing matrix preserves the entire model solution set.

**Correct Answer:**
Multiplying both sides of $X_+=MZ$ by the same invertible matrix preserves equivalence in both directions. Hence the compatible linear maps, not merely their ranks, are identical.

**Topic:**
Identifying state dynamics from experiments

### Q3-190

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Suppose $Z$ is square invertible and only the measured successor matrix is perturbed from $X_+$ to $X_++E$. Derive a sharp bound for the induced matrix 2-norm of the identification error when $\|E\|_2\le\epsilon$.

**Correct Answer:**
The error is $EZ^{-1}$, so its norm is at most $\epsilon\|Z^{-1}\|_2$. A rank-one $E$ aligned with a top left singular vector of $Z^{-1}$ attains this bound, proving sharpness.

**Topic:**
Identifying state dynamics from experiments

### Q3-191

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

With noiseless full-row-rank data, does duplicating one experiment change either the exact identified model or its consistency? Prove it without counting equations only.

**Correct Answer:**
The extra column repeats an equality already imposed. Every prior solution satisfies it and conversely dropping it recovers the old constraints, so the unique model and consistency are unchanged.

**Topic:**
Identifying state dynamics from experiments

### Q3-192

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

In a scalar experiment every applied input is zero. Can the records identify the scalar input coefficient $B$, even when $A$ is known?

**Correct Answer:**
Each recorded successor is $Ax_k+B\cdot0=Ax_k$. Every value of $B$ produces exactly the same records.

**Topic:**
Identifying state dynamics from experiments

### Q3-193

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

Can a causal compensator make the output equal an undelayed first-order target $1/(s+b)$ for every command, $b>0$? Prove the answer from the support of a step response.

**Correct Answer:**
From rest every causal plant output vanishes before $\tau$ for a step at zero. The target step is positive immediately. Equivalently the forced inverse contains a time advance $e^{\tau s}$.

**Topic:**
A stable model-reference compensator with a delay

### Q3-194

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

Design the exact stable proper compensator to realize target $e^{-Ds}/(s+b)$ with $D\ge\tau,b>0$. Prove uniqueness as a transfer.

**Correct Answer:**
Rational and delay cancellation gives $F=e^{-(D-\tau)s}(s+a)/(s+b)$, causal and stable with proper rational factor. The nonzero plant uniquely determines the quotient.

**Topic:**
A stable model-reference compensator with a delay

### Q3-195

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

A command is available $h$ seconds in advance. Find the least preview horizon permitting exact tracking of the undelayed command transfer $1/(s+b)$ for a given $b>0$; justify necessity for arbitrary future commands.

**Correct Answer:**
The required inverse is $e^{\tau s}(s+a)/(s+b)$. Horizon $\tau$ suffices. With less preview, two commands identical up to the latest available time can differ before the plant can respond, precluding equality; the direct term of the rational factor is one.

**Topic:**
A stable model-reference compensator with a delay

### Q3-196

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

A compensator designed for assumed delay $\hat\tau$ realizes a target delay $D\ge\hat\tau$ on the nominal plant. Derive the actual command delay and the unwrapped actual-minus-target phase error at angular frequency $w$, taking zero error at DC, if only the true delay differs.

**Correct Answer:**
Multiplication gives delay $D+\tau-\hat\tau$. The ratio to target is $e^{-(\tau-\hat\tau)s}$, so unwrapped phase error is $-w(\tau-\hat\tau)$ with unchanged magnitude.

**Topic:**
A stable model-reference compensator with a delay

### Q3-197

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

Prove that no single fixed nonzero feedforward transfer can realize the same nonzero command map for two distinct plant delays, even if the common target may include arbitrarily large delay.

**Correct Answer:**
Equality for both plants implies $[e^{-\tau_1s}-e^{-\tau_2s}]F/(s+a)=0$ throughout a right half-plane. At positive real $s$ the bracket is nonzero, forcing $F$ identically zero by analytic continuation.

**Topic:**
A stable model-reference compensator with a delay

### Q3-198

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

For an uncompensated unit step, compute the unique time at which the output reaches fraction $q\in(0,1)$ of its final value. Separate transport and dynamic contributions.

**Correct Answer:**
Before $\tau$ the output is zero; afterwards the normalized response is $1-e^{-a(t-\tau)}$. Solving gives $t=\tau-a^{-1}\log(1-q)$.

**Topic:**
A stable model-reference compensator with a delay

### Q3-199

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

For the uncompensated plant derive the phase delay and group delay separately at $w>0$ using unwrapped phase. Explain their distinct high-frequency corrections.

**Correct Answer:**
Phase is $-\tau w-\arctan(w/a)$, giving phase delay $\tau+\arctan(w/a)/w$ and group delay $\tau+a/(a^2+w^2)$. Corrections decay as $1/w$ and $1/w^2$ respectively.

**Topic:**
A stable model-reference compensator with a delay

### Q3-200

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

A design tolerates at most $\epsilon$ radians of unwrapped phase error over $0\le w\le W$ with $W>0$. Find the full admissible interval for delay estimation error and prove sharpness.

**Correct Answer:**
Error magnitude is $w|\tau-\hat\tau|$, maximized at $W$. The exact interval is $|\tau-\hat\tau|\le\epsilon/W$, intersected with any stipulated physical domain for the delays.

**Topic:**
A stable model-reference compensator with a delay

### Q3-201

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

Does exact knowledge of the entire plant frequency magnitude suffice to distinguish a pure transport delay from additional stable lag in this specified first-order family? Determine exactly what can be identified.

**Correct Answer:**
Here $|P(jw)|=1/\sqrt{a^2+w^2}$. DC gain fixes $a$ and thus the rational lag, while every positive $\tau$ gives the identical magnitude. The transport delay remains undetermined.

**Topic:**
A stable model-reference compensator with a delay

### Q3-202

**Question:**
Let a stable scalar plant be $P(s)=e^{-\tau s}/(s+a)$ with $a,\tau>0$. Use causal linear time-invariant feedforward compensation from command to plant input. No feedback is present unless specified.

Take $a=4$. A unit step is applied directly to the resting plant. Find the output one second after the transport delay has elapsed.

**Correct Answer:**
After the delay the step drives a first-order lag for one second, so $y(\tau+1)=(1-e^{-4})/4$.

**Topic:**
A stable model-reference compensator with a delay

### Q3-203

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Derive the transfer from measured signal to reported signal and determine what portion of an instantaneous jump appears at the output.

**Correct Answer:**
$H/Y=1/(Ts+1)$, hence $Z/Y=Ts/(Ts+1)$. The state is continuous across a finite jump, so the full jump passes directly to $z$.

**Topic:**
Washout feedback on a biased sensor

### Q3-204

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Can an unknown constant measurement offset be separated from an unknown constant physical signal using only the steady reported signal? Prove the decision for all offset magnitudes.

**Correct Answer:**
Both constants enter as their sum and the filter output tends to zero for every constant sum. Distinct physical-offset pairs therefore give the same observation.

**Topic:**
Washout feedback on a biased sensor

### Q3-205

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Starting from $h(0)=0$, for a step at zero of unknown amplitude $|A|\le M$, determine all $T>0$ guaranteeing $|z(t)|\le\delta$ for every $t\ge t_0>0$, assuming $0<\delta<M$.

**Correct Answer:**
The worst output is $Me^{-t_0/T}$ at the earliest allowed time. The requirement is $0<T\le t_0/\log(M/\delta)$, sharp for a full-amplitude step.

**Topic:**
Washout feedback on a biased sensor

### Q3-206

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Choose the unique initialization of $h$ that eliminates the startup pulse when the sensor already reads a known constant $Y$. Explain why the zero-state convention would generally fail.

**Correct Answer:**
Require $z(0)=Y-h(0)=0$, fixing $h(0)=Y$. This is the equilibrium, so output stays zero. A zero state would produce a pulse unless $Y=0$.

**Topic:**
Washout feedback on a biased sensor

### Q3-207

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Prove that with a differentiable sensor signal the filter can be interpreted as a low-pass estimator of its derivative, including the necessary initial condition for exact equivalence.

**Correct Answer:**
Differentiation gives $T\dot z+z=T\dot y$. Thus $z/T$ solves a unit-DC low-pass equation driven by $\dot y$ with initial value $(y(0)-h(0))/T$. Ignoring that value can add a decaying transient.

**Topic:**
Washout feedback on a biased sensor

### Q3-208

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

For a permanent ramp $y(t)=mt$ from zero determine the eventual washout output and compare it with the response to a permanent bias.

**Correct Answer:**
Solving $T\dot z+z=Tm$ gives $z=Tm(1-e^{-t/T})$, tending to $Tm$. A constant bias has zero derivative and yields a vanishing output.

**Topic:**
Washout feedback on a biased sensor

### Q3-209

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Show that the signed integral of the reported signal over any finite interval can be computed exactly from just the two filter-state endpoints. Explain when the integral is zero.

**Correct Answer:**
The original state law implies $z=T\dot h$. Thus $\int_{t_1}^{t_2}z=T[h(t_2)-h(t_1)]$ and it vanishes exactly for equal endpoint states.

**Topic:**
Washout feedback on a biased sensor

### Q3-210

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Can an exact stable proper filter driven by $z$ reconstruct every zero-state sensor input $y$? Establish the obstruction using both the transfer and a step experiment.

**Correct Answer:**
The forced inverse is $(Ts+1)/(Ts)$, with a pole at zero. An input bias produces a vanishing report in steady state although its reconstruction must retain a nonzero constant; exact inversion requires memory with an integrator.

**Topic:**
Washout feedback on a biased sensor

### Q3-211

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Combine the raw sensor and the reported signal as $w=y-kz$. Determine the unique $k$ that eliminates direct feedthrough and derive the resulting transfer.

**Correct Answer:**
At high frequency $z/y\to1$, so $k=1$ is forced. Then $w=h$ and $W/Y=1/(Ts+1)$ is strictly proper.

**Topic:**
Washout feedback on a biased sensor

### Q3-212

**Question:**
A calibration channel satisfies $T\dot h=y-h$, $T>0$, and reports $z=y-h$. The sensor signal $y$ is an arbitrary real input. Take $h(0)=0$ for zero-state transfer calculations.

Starting at $h(0)=0$, apply a constant sensor reading of 8. What does the washout channel report after one time constant?

**Correct Answer:**
The filter state is $8(1-e^{-t/T})$, so the reported difference at $t=T$ is $8/e$.

**Topic:**
Washout feedback on a biased sensor

### Q3-213

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

Derive the exact power balance and prove Lyapunov stability of the origin for arbitrary skew interconnection.

**Correct Answer:**
$x^TJx=0$, so $\dot V=-x^TRx\le0$. Every initial trajectory stays inside its initial norm ball, giving Lyapunov stability.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-214

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

Give a necessary and sufficient condition for convergence of every state to the origin when $R$ is singular, expressed through the largest $J$-invariant subspace in $\ker R$.

**Correct Answer:**
On the zero-dissipation set $Rx=0$ the dynamics are $Jx$. Invariance on compact energy balls implies convergence to zero iff the only invariant subspace there is zero. A nonzero invariant trajectory retains its norm and proves necessity.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-215

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

If $R\succeq rI$ with $r>0$, give the sharp norm-decay bound uniform over every compatible $J,R$ and show attainability.

**Correct Answer:**
$\dot V\le-2rV$ gives $\|x(t)\|\le e^{-rt}\|x(0)\|$. Choosing $R=rI$ with any skew $J$ yields a rotation times this decay and attains equality.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-216

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

Does a zero eigenvalue of $R$ by itself imply a zero or imaginary-axis pole of $J-R$? Provide a two-state counterexample.

**Correct Answer:**
Set $R=\operatorname{diag}(1,0)$ and $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The polynomial is $s^2+s+1$, strictly Hurwitz because the skew coupling transports energy into the damped coordinate.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-217

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

For a complex eigenpair $(J-R)v=\lambda v$ derive an exact expression for $\Re\lambda$ and show that any imaginary-axis eigenvector is annihilated by $R$.

**Correct Answer:**
Left multiply by $v^*$ and take real parts. Then $\Re\lambda=-v^*Rv/(v^*v)$. For positive semidefinite $R$ the numerator vanishes exactly if $Rv=0$.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-218

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

Add isotropic damping $u=-dx$ with $d\ge0$ to guarantee $\dot V\le-2\alpha V$ for every state and prescribed $\alpha>0$. Find the least such $d$ for known $R$.

**Correct Answer:**
The condition is $R+dI\succeq\alpha I$, hence $d_{\min}=\max(0,\alpha-\lambda_{\min}(R))$. A minimum-eigenvalue direction shows necessity.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-219

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

Derive the volume contraction factor for the linear flow from time zero to $t$ and decide whether the skew term affects it.

**Correct Answer:**
The determinant of the exponential is $\exp[t\operatorname{tr}(J-R)]=e^{-t\operatorname{tr}R}$ because skew matrices have zero trace. This is the factor for every full-dimensional volume.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-220

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

At an instant when $x=(1,2)^T$ and $R=\operatorname{diag}(3,1)$, find the instantaneous energy dissipation rate $-\dot V$.

**Correct Answer:**
Skew symmetry gives $x^TJx=0$. The loss is $x^TRx=3+4=7$.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-221

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

Is the Euclidean norm of the free flow monotone for every state even if $J$ and $R$ do not commute? Decide without factoring the exponential.

**Correct Answer:**
Yes. The power identity uses only skew symmetry and positivity at each state, so norm cannot increase. Commutation would matter for factoring exponentials but not for this conclusion.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-222

**Question:**
Consider $\dot x=(J-R)x$ with real $J^T=-J$ and symmetric $R\succeq0$. Use Euclidean energy $V=x^Tx/2$ and finite-dimensional real state space.

Characterize the initial states for which no energy is dissipated at any time using a finite stack of matrix equations, for state dimension $n$.

**Correct Answer:**
Require $RJ^k x_0=0$ for $k=0,\ldots,n-1$. Cayley-Hamilton extends these identities to all powers, giving $Re^{Jt}x_0=0$; the trajectory is then the lossless skew flow. Conversely a lossless trajectory lies in the kernel throughout and successive derivatives give these equations.

**Topic:**
A quadratic certificate for uncertain dissipation

### Q3-223

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

At a real right-half-plane plant zero $z$ prove the interpolation conditions for both $S$ and $T$. Explain why internal stability prevents engineering around them by a controller pole there.

**Correct Answer:**
Without unstable cancellation $PC(z)=0$, hence $T(z)=0,S(z)=1$. A controller pole cancelling that zero would leave an unstable internal channel and violates the stipulated assumptions.

**Topic:**
Interpolation limits of feedback

### Q3-224

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

At a real unstable plant pole $p$ derive $T(p)$ and the order of the zero in $S$ when the controller is finite and nonzero there.

**Correct Answer:**
The loop has a simple pole, so its reciprocal vanishes linearly. Since $S=(PC)^{-1}/[1+(PC)^{-1}]$ it has a simple zero; $T(p)=1$.

**Topic:**
Interpolation limits of feedback

### Q3-225

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

Can a stable closed loop with a positive real plant zero have a nonzero command impulse response that is everywhere nonnegative? Assume $T$ is strictly proper.

**Correct Answer:**
At that zero the Laplace integral of the impulse with strictly positive weight must be zero. A nonzero continuous nonnegative causal response would give a positive integral. Thus the impulse changes sign if nonzero.

**Topic:**
Interpolation limits of feedback

### Q3-226

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

Let the closed-loop command step settle at one. With a positive real plant zero $z$, prove that the command step itself must become negative somewhere if it is continuous.

**Correct Answer:**
Its Laplace transform is $T(s)/s$ and vanishes at $z$. It is positive for sufficiently large time, so its exponentially weighted integral cannot vanish unless it takes negative values.

**Topic:**
Interpolation limits of feedback

### Q3-227

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

A candidate stable rational target $F$ is prescribed for the command map. Give the necessary finite-point tests at each real right-half-plane plant pole and zero, and show by a relative-degree counterexample that such tests alone need not suffice for a proper controller.

**Correct Answer:**
Require $F(p)=1,F(z)=0$. For $P=1/(s+1)^2$ there are no such tests, but $F=1/(s+1)$ would require $C=F/[P(1-F)]=(s+1)^2/s$, improper.

**Topic:**
Interpolation limits of feedback

### Q3-228

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

For positive distinct real $p,z$ and chosen $a>0$, find the unique target of form $F(s)=k(s-z)/(s+a)^2$ satisfying the unstable-pole interpolation condition at $p$. Determine the sign of its gain coefficient.

**Correct Answer:**
Enforcing $F(p)=1$ gives $k=(p+a)^2/(p-z)$; its sign is that of $p-z$. The prescribed zero and stable poles already hold.

**Topic:**
Interpolation limits of feedback

### Q3-229

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

A stable sensitivity has $S(z)=1$ for real $z>0$. Give a sharp universal lower bound on $\sup_\omega |S(j\omega)|$ using only that interpolation and bounded rationality.

**Correct Answer:**
By the maximum-modulus bound for the right half-plane, the boundary norm dominates $|S(z)|=1$. The constant transfer $S=1$ achieves the bound, so the interpolation alone gives no larger universal value.

**Topic:**
Interpolation limits of feedback

### Q3-230

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

A loop has $P(0)C(0)=19$. For a resting unit command step, compute the steady tracking error in unity feedback.

**Correct Answer:**
Internal stability permits the final-value theorem. The error is $S(0)=1/(1+19)=1/20$.

**Topic:**
Interpolation limits of feedback

### Q3-231

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

If a strictly proper plant has a finite controller gain at infinity, can the complementary sensitivity approach a nonzero constant at arbitrarily high frequencies? Prove the high-frequency pair of limits.

**Correct Answer:**
Proper controller times strictly proper plant tends to zero. Therefore $T\to0$ and $S\to1$, independent of the finite controller limit.

**Topic:**
Interpolation limits of feedback

### Q3-232

**Question:**
Consider a well-posed internally stable scalar negative-feedback loop with plant $P$ and proper controller $C$. Write $S=1/(1+PC),T=1-S$. Assume real-rational transfers, a strictly proper plant and no unstable pole-zero cancellations in the loop product. All unstable poles and zeros mentioned below are simple.

For this hypothetical, drop the assumptions of internal stability and no unstable cancellations. Suppose a controller zero cancels an unstable plant pole in the loop product. Derive the transfer from an additive plant-input disturbance to the plant output and decide whether that pole survives. Assume the remaining return difference is finite and nonzero there.

**Correct Answer:**
The disturbance map is $PS=P/(1+PC)$. At the cancelled loop pole the denominator stays finite and nonzero by hypothesis, so $PS$ retains the plant pole even if the command transfer appears stable.

**Topic:**
Interpolation limits of feedback

### Q3-233

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Derive the transfer and show that its apparent origin pole is removable. Derive its first-order low-frequency approximation.

**Correct Answer:**
The kernel is rectangular on $[0,T]$, giving $H(s)=(1-e^{-sT})/(sT)=1-sT/2+O(s^2)$ by Taylor expansion. Hence the DC gain is one.

**Topic:**
Uniform distributed delay

### Q3-234

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Find every positive angular frequency completely rejected and decide whether the harmonic at zero frequency belongs to the same null set.

**Correct Answer:**
For $w>0$ require $e^{-jwT}=1$, giving $w=2\pi k/T$ for positive integers $k$. The removable DC value is one, excluding zero.

**Topic:**
Uniform distributed delay

### Q3-235

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Derive the earliest time at which the resting step reaches exactly its final value and remains there. Explain why an exponential approximation cannot give this exact finite settling time.

**Correct Answer:**
The step response is the fraction of the window after switch-on, $\min(t/T,1)$ for $t\ge0$. It first reaches one at $t=T$. A nonconstant first-order exponential approaches its limit only asymptotically.

**Topic:**
Uniform distributed delay

### Q3-236

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Can the complete two-sided input be recovered from this sensor even if nonlinear offline reconstruction is allowed and the input is merely assumed bounded? Exhibit indistinguishable bounded inputs.

**Correct Answer:**
Zero and any sinusoid at $2\pi/T$ give the identical output for all time. No algorithm using only this output can distinguish them.

**Topic:**
Uniform distributed delay

### Q3-237

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Derive the impulse response of two identical moving-average sensors cascaded and locate its peak. Give its support and normalization.

**Correct Answer:**
Convolution equals overlap length divided by $T^2$: $t/T^2$ on $[0,T]$ and $(2T-t)/T^2$ on $[T,2T]$, zero elsewhere. Peak is $1/T$ at $T$ and triangle area is one.

**Topic:**
Uniform distributed delay

### Q3-238

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Choose the smallest window length rejecting two specified sinusoidal frequencies $w_1,w_2>0$ with ratio $w_1/w_2=m/n$ in lowest positive integers. Prove minimality.

**Correct Answer:**
Require $w_iT/(2\pi)$ positive integers with ratio $m/n$. The smallest pair is $m,n$, giving $T=2\pi m/w_1=2\pi n/w_2$.

**Topic:**
Uniform distributed delay

### Q3-239

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

A two-sided ramp has $u(t)=2t+1$. For window length $T=4$, what reading does the moving-average sensor return at $t=5$?

**Correct Answer:**
The window runs from 1 to 5. The mean of this affine signal equals its midpoint value $u(3)=7$.

**Topic:**
Uniform distributed delay

### Q3-240

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

For real inputs with Lipschitz constant at most $L$, find the sharp upper bound on the instantaneous error between the raw input and the sensor average.

**Correct Answer:**
Integrate $|u(t)-u(t-h)|\le Lh$ over the window to obtain $LT/2$. A linear ramp with absolute slope $L$ attains the bound.

**Topic:**
Uniform distributed delay

### Q3-241

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Derive an exact differential equation for the output involving only the current and delayed inputs. Explain the extra initial datum required if that differential equation is used as a realization.

**Correct Answer:**
Differentiating gives $T\dot y=u(t)-u(t-T)$ for continuous input. The initial output must equal the average of the initial window; otherwise an arbitrary constant offset remains.

**Topic:**
Uniform distributed delay

### Q3-242

**Question:**
A moving-average sensor reports $y(t)=T^{-1}\int_{t-T}^{t}u(v)\,dv$ with $T>0$. Use zero prehistory for switch-on experiments and two-sided signals for steady sinusoidal experiments.

Can an exactly rectangular pulse of width $T$ at the input produce an exactly rectangular pulse at the output of one such sensor? For a positive pulse from rest derive the shape and decide.

**Correct Answer:**
The output is amplitude times the fraction of overlap of two equal windows. Overlap grows linearly then shrinks linearly, giving a triangular pulse rather than an abrupt nonzero plateau.

**Topic:**
Uniform distributed delay

### Q3-243

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

Derive the characteristic polynomial of $A_k$ in terms of the original characteristic polynomial and an adjugate, valid even at eigenvalues of $A$.

**Correct Answer:**
By multilinearity or the determinant lemma, $\det(sI-A_k)=\det(sI-A)-k c^T\operatorname{adj}(sI-A)b$. It holds where the resolvent exists and hence everywhere by polynomial identity.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-244

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

If a right eigenvector $v$ of $A$ is invisible to the sensor, can any gain move that particular eigenpair? Prove the precise invariant statement.

**Correct Answer:**
Since $c^Tv=0$, $A_kv=Av$ for every $k$. The same vector and eigenvalue persist, regardless of how other generalized modes change.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-245

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

For a prescribed real $s_0$ outside the spectrum of $A$, determine exactly when a real gain makes $s_0$ a closed-loop eigenvalue. Derive every such gain.

**Correct Answer:**
Put $g=c^T(s_0I-A)^{-1}b$. Determinant factorization yields $1-kg=0$. If $g=0$ no gain works; otherwise the unique real gain is $1/g$.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-246

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

Compute the exact slope of the sum of all eigenvalues with respect to $k$, counting multiplicity. Explain why individual crossings do not affect it.

**Correct Answer:**
The sum is the trace $\operatorname{tr}A+k c^Tb$. Its derivative is $c^Tb$, a polynomial identity valid through crossings and regardless of diagonalizability.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-247

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

For a simple eigenvalue $\lambda$ with left vector $w^*$ and right vector $v$, derive its derivative at zero gain. Identify when the first-order shift vanishes.

**Correct Answer:**
Differentiate the eigenvalue equation and left-multiply by $w^*$ to obtain $\lambda'(0)=(w^*b)(c^Tv)/(w^*v)$. The denominator is nonzero for a simple eigenvalue; either zero projection kills the first-order shift.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-248

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

Assume $A$ invertible and $g=c^TA^{-1}b\ne0$. Choose the unique gain making $A_k$ singular and construct a corresponding nonzero eigenvector.

**Correct Answer:**
$\det A_k=\det A(1+kg)$ gives $k=-1/g$. Then $A_k A^{-1}b=b(1+kg)=0$; $A^{-1}b\ne0$ follows from $g\ne0$.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-249

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

If $A$ is symmetric and $c=b$, prove the largest eigenvalue is a convex nondecreasing function of $k$. Explain why this proof does not assume simple eigenvalues.

**Correct Answer:**
Rayleigh maximization writes it as the supremum over unit $v$ of $v^TAv+k(b^Tv)^2$. These are affine functions with nonnegative slopes; their supremum is convex and nondecreasing even at eigenvalue ties.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-250

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

In the symmetric case $c=b\ne0$ with $A$ negative definite, determine exactly which gains preserve negative definiteness.

**Correct Answer:**
Congruence by $(-A)^{-1/2}$ reduces the problem to $-I+kdd^T$ with $d=(-A)^{-1/2}b$. The exceptional eigenvalue is $-1+k\|d\|^2$, so require $k<1/[b^T(-A)^{-1}b]$.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-251

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

For two gains $k_1,k_2$ and a complex $s$ outside both spectra, factor the difference of their resolvents. Use this to bound its rank.

**Correct Answer:**
The resolvent identity gives $R_2-R_1=(k_2-k_1)R_2bc^TR_1$. It is an outer product times a scalar, hence has rank at most one.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-252

**Question:**
Let a real continuous plant have state matrix $A\in\mathbb R^{n\times n}$, input column $b$ and sensor column $c$ with output $c^Tx$. Static output injection updates the matrix to $A_k=A+kbc^T$ for real $k$.

In two dimensions let $b=(1,0)^T$ and $c=(0,1)^T$. Which entries of $A$ can this static output injection change?

**Correct Answer:**
The outer product $bc^T$ has its only nonzero entry in row one, column two. Exactly that entry receives the increment $k$.

**Topic:**
A rank-one perturbation of a state matrix

### Q3-253

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

Find the zero positions for which a nonzero gain can produce a repeated real pole. Distinguish an isolated tangency from crossing at a fixed pole.

**Correct Answer:**
The discriminant is $K^2+4(1-z)K+4$. Positive real solutions exist iff $z\ge2$, at $K=2(z-1)\pm2\sqrt{z(z-2)}$. At $z=2$ the pencil factors as $(s+2)(s+K)$ and the moving pole meets the fixed pole.

**Topic:**
Positive gain with a real zero

### Q3-254

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

For $z>2$ derive the exact circle containing the nonreal part of the locus and give its center and radius.

**Correct Answer:**
For conjugate poles $s=x+jy$, Vieta gives $K=-2x-2$ and $x^2+y^2=Kz$. Completing the square gives $(x+z)^2+y^2=z(z-2)$, center $-z$, radius $\sqrt{z(z-2)}$.

**Topic:**
Positive gain with a real zero

### Q3-255

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

Choose $K,z>0$ uniquely to realize the specified poles $-\sigma\pm j\omega$ for given $\sigma,\omega>0$, or prove infeasibility.

**Correct Answer:**
Coefficient matching gives $K=2\sigma-2$ and $z=(\sigma^2+\omega^2)/K$. Both are positive exactly when $\sigma>1$. This fixes both coefficients uniquely.

**Topic:**
Positive gain with a real zero

### Q3-256

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

For $0<z<2$ prove that increasing gain can never create an underdamped pair, even if the damping-ratio minimum occurs at finite gain. Find the minimum ratio.

**Correct Answer:**
For $K>0$ the ratio is $(K+2)/(2\sqrt{Kz})$. AM-GM minimizes it at $K=2$ with value $\sqrt{2/z}>1$. Hence both poles remain real.

**Topic:**
Positive gain with a real zero

### Q3-257

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

For $z\ne2$ derive the leading displacement about the finite high-gain limiting pole and decide from which real side it is approached.

**Correct Answer:**
Divide by $K$ and solve near $s=-z$. The displacement is $-z(z-2)/K+O(K^{-2})$ by simple-root continuation. It approaches from the left when $z>2$ and from the right when $z<2$.

**Topic:**
Positive gain with a real zero

### Q3-258

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

For which value of $z$ can a pole remain fixed for every nonnegative gain, and which common factor cancels in the positive-gain command map $K(s+z)/[s(s+2)+K(s+z)]$?

**Correct Answer:**
A fixed pole must satisfy both $s(s+2)=0$ and $s+z=0$. Since $z>0$ this requires $z=2,s=-2$. It then cancels from the input-output transfer with numerator $K(s+2)$ for positive gain.

**Topic:**
Positive gain with a real zero

### Q3-259

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

Set $z=3$ and $K=4$. Find the sum of the two closed-loop poles, counting multiplicity.

**Correct Answer:**
Expanding gives $s^2+6s+12$. Vieta's formula gives pole sum $-6$.

**Topic:**
Positive gain with a real zero

### Q3-260

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

At gain zero compute the signed initial velocities of both root branches. Establish when they start by moving in the same direction.

**Correct Answer:**
Implicit differentiation at $0,-2$ gives $-z/2$ and $(z-2)/2$ respectively. Both are negative exactly for $0<z<2$; the latter is stationary at equality.

**Topic:**
Positive gain with a real zero

### Q3-261

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

If only an unordered pair of measured poles at one known positive gain is available, prove a necessary and sufficient test of consistency with a real positive $z$ and recover it.

**Correct Answer:**
The sum must be $-2-K$ and the product must be real and strictly positive. Those conditions give $z=s_1s_2/K$ and force both coefficients of the monic polynomial, proving sufficiency as well.

**Topic:**
Positive gain with a real zero

### Q3-262

**Question:**
Consider the characteristic pencil $s(s+2)+K(s+z)$ with $K\ge0$ and real $z>0$. Count all polynomial roots, including any hidden in a reduced command map.

Suppose the zero location fluctuates slightly at fixed gain. Derive the sensitivity of each simple pole to $z$ and explain why the sum of these sensitivities vanishes.

**Correct Answer:**
For a simple pole $r$, $dr/dz=-K/(2r+2+K)$. The two denominator values have opposite signs as algebraic quantities; equivalently the pole sum is independent of $z$.

**Topic:**
Positive gain with a real zero

### Q3-263

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Derive the exact locus of every branch and prove each branch is a straight ray at all finite positive gains.

**Correct Answer:**
All roots are $-a+K^{1/n}e^{j(2m+1)\pi/n}$ for $m=0,\ldots,n-1$. Their arguments about $-a$ are constant and their radii increase continuously from zero to infinity.

**Topic:**
Binomial pole cloud

### Q3-264

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Find the full stability interval and the first crossing frequency. Justify which pair reaches the imaginary axis first.

**Correct Answer:**
The maximal real part is $-a+K^{1/n}\cos(\pi/n)$. Thus $0<K<(a/\cos(\pi/n))^n$ and at equality the extremal pair has imaginary magnitude $a\tan(\pi/n)$.

**Topic:**
Binomial pole cloud

### Q3-265

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Can two different positive gains give the same damping angle as measured from the origin for a fixed nonreal branch? Prove the answer, disregarding only the choice of continuous phase branch.

**Correct Answer:**
Two distinct points on a line not passing through the origin cannot be on the same ray from the origin. The branch line passes through $-a$ and has nonzero imaginary direction, so it cannot also pass through zero.

**Topic:**
Binomial pole cloud

### Q3-266

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Compute the minimum distance between distinct poles and prove which pairs attain it for every gain.

**Correct Answer:**
The poles are a regular $n$-gon of radius $K^{1/n}$. The chord for index separation $m$ is $2K^{1/n}|\sin(m\pi/n)|$, minimized by adjacent vertices at $2K^{1/n}\sin(\pi/n)$.

**Topic:**
Binomial pole cloud

### Q3-267

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Choose the unique gain maximizing separation between nearest poles subject to every real part being at most $-\eta$, where $0<\eta<a$.

**Correct Answer:**
Separation increases strictly with gain, so the extremal real part must saturate. The unique gain is $[(a-\eta)/\cos(\pi/n)]^n$, feasible by the maximal-real-part formula.

**Topic:**
Binomial pole cloud

### Q3-268

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Derive the exact sum of the centered pole powers $\sum_m(s_m+a)^q$ for all positive integers $q$. Identify the role of divisibility.

**Correct Answer:**
The geometric sum over rotational phases is zero unless $n$ divides $q$. If $q=nj$ each centered power is $(-K)^j$, giving $n(-K)^j$.

**Topic:**
Binomial pole cloud

### Q3-269

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Can a positive gain give a repeated root or a pole exactly at the center of the cloud? Prove both decisions directly from the polynomial.

**Correct Answer:**
A repeated root must also annihilate $n(s+a)^{n-1}$, forcing $s=-a$. But the characteristic polynomial there is $K>0$. Both possibilities are excluded.

**Topic:**
Binomial pole cloud

### Q3-270

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

A gain is known only within the closed interval $[K_1,K_2]$ with $0<K_1\le K_2$. Give an exact test for all possible poles to lie inside the disk $|s+a|<R$ and to remain strictly stable.

**Correct Answer:**
Both worst cases occur at $K_2$. Require $K_2^{1/n}<R$ and $K_2^{1/n}\cos(\pi/n)<a$. Strictness is necessary because the endpoint is admissible.

**Topic:**
Binomial pole cloud

### Q3-271

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

For $n=3$ and $K=8$, find the distance of every pole from the point $-a$ in the complex plane.

**Correct Answer:**
The equation gives $|s+a|^3=8$, so each distance is 2.

**Topic:**
Binomial pole cloud

### Q3-272

**Question:**
A scalar feedback characteristic polynomial is $(s+a)^n+K$ with $a>0$, integer $n\ge3$ and real $K>0$. Study polynomial poles with multiplicity.

Show that a measured distance to the center identifies gain but cannot identify branch index, and determine the extra angular datum required.

**Correct Answer:**
Every distance is $r=K^{1/n}$, giving $K=r^n$. The phase about $-a$ is $(2m+1)\pi/n\bmod 2\pi$, which uniquely determines $m$ modulo $n$.

**Topic:**
Binomial pole cloud

### Q3-273

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

Derive the entire internal pole multiset and identify which modes have zero residue in the reduced command transfer regardless of gain. Treat coincident poles by comparing multiplicities.

**Correct Answer:**
The polynomial factors as $(s+c)(s^2+2as+b+K)$. The command map is $K/(s^2+2as+b+K)$. One copy of the pole at $-c$ is hidden; any further copies contributed by the quadratic survive.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-274

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

Determine all gains at which a moving pole meets the fixed pole and classify when this meeting can be triple.

**Correct Answer:**
At $s=-c$ the required gain is $2ac-c^2-b$, admitted only if positive. Triple coincidence additionally needs the quadratic derivative $2(a-c)=0$, hence $c=a,K=a^2-b>0$.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-275

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

Can the reduced command step response distinguish two different positive values of $c$ at one or many positive gains? Prove the conclusion for all inputs applied from rest.

**Correct Answer:**
The full zero-state command map has no dependence on $c$ after reduction. Identical input histories thus give identical responses at every gain, so the hidden parameter is unidentifiable by that experiment.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-276

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

For prescribed decay margin $\alpha>0$ find every positive gain ensuring that all internal modes have real part below $-\alpha$. Identify all necessary restrictions independent of gain.

**Correct Answer:**
Require $c>\alpha$. Shifting the quadratic yields linear coefficient $2(a-\alpha)$ and constant $b+K-2a\alpha+\alpha^2$, both strictly positive. These conditions with $K>0$ are necessary and sufficient.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-277

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

Find the positive-gain interval producing two distinct negative real moving poles and derive the boundary gain separating repeated from nonreal moving poles, if such a positive boundary exists.

**Correct Answer:**
The quadratic has discriminant $4(a^2-b-K)$ and positive coefficients. Distinct real poles require $0<K<a^2-b$. A positive boundary exists iff $a^2>b$, at $K=a^2-b$.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-278

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

For desired oscillation frequency $w>0$ choose the unique positive gain producing moving poles with imaginary parts $\pm w$, or establish infeasibility.

**Correct Answer:**
The moving poles are $-a\pm j\sqrt{b+K-a^2}$. Matching gives $K=a^2+w^2-b$, admitted precisely when positive. The fixed pole does not enter this equality.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-279

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

Show that the sum of the reciprocals of all internal poles differs from that for the command poles by an invariant offset, and derive both expressions.

**Correct Answer:**
The quadratic pair has reciprocal sum $-2a/(b+K)$ by Vieta. Including the fixed mode subtracts $1/c$. Products never vanish, so the identity also holds at coincidence.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-280

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

Compute the static closed-loop command gain and its derivative with respect to gain. Decide whether its limiting value is ever achieved at finite positive gain.

**Correct Answer:**
At zero frequency the command gain is $K/(b+K)$ and its derivative is $b/(b+K)^2>0$. It approaches one but remains strictly below it at finite gain.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-281

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

Suppose the fixed mode is excited by an initial condition and is measured through an auxiliary output independently of the commanded channel. Will a transfer-only minimal realization necessarily reproduce that output experiment? Justify the decision.

**Correct Answer:**
No. A reduced command realization omits one independent mode at $-c$. The full model can have zero command yet nonzero auxiliary response proportional to $e^{-ct}$; the zero-state command map contains no information about its amplitude.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-282

**Question:**
For unity negative feedback use $L_K(s)=K(s+c)/[(s+c)(s^2+2as+b)]$ with $a,b,c>0$ and $K>0$. The implemented interconnection retains the factor $s+c$ in its internal characteristic polynomial; the reduced command map cancels it.

For $a=1,b=5,K=4,c=2$, a unit command step is applied from rest. Find the initial right-hand output acceleration.

**Correct Answer:**
The reduced map gives $\ddot y+2\dot y+9y=4r$. From rest $y(0^+)=\dot y(0^+)=0$, so $\ddot y(0^+)=4$.

**Topic:**
Gain moving a complex pair and a fixed real pole

### Q3-283

**Question:**
Two insulated bodies have heat capacities $c_1,c_2>0$ and exchange heat at rate $k(T_1-T_2)$, $k>0$, from body 1 to body 2. A heater supplies power $u$ to body 1. All temperatures are deviations from a common reference.

Derive an exact scalar model for the capacity-weighted mean temperature, and prove whether the internal conductance can enter this model.

**Correct Answer:**
Adding $c_1\dot T_1=u-k(T_1-T_2)$ and $c_2\dot T_2=k(T_1-T_2)$ gives $(c_1+c_2)\dot{\bar T}=u$. The exchange is internal and cancels for every state.

**Topic:**
Coupled thermal reservoirs

### Q3-284

**Question:**
Two insulated bodies have heat capacities $c_1,c_2>0$ and exchange heat at rate $k(T_1-T_2)$, $k>0$, from body 1 to body 2. A heater supplies power $u$ to body 1. All temperatures are deviations from a common reference.

Characterize all linear combinations of the two temperatures that remain constant for every unforced initial condition.

**Correct Answer:**
Differentiating $aT_1+bT_2$ gives $k(T_1-T_2)(-a/c_1+b/c_2)$. It vanishes for all differences exactly when $(a,b)=\lambda(c_1,c_2)$.

**Topic:**
Coupled thermal reservoirs

### Q3-285

**Question:**
Two insulated bodies have heat capacities $c_1,c_2>0$ and exchange heat at rate $k(T_1-T_2)$, $k>0$, from body 1 to body 2. A heater supplies power $u$ to body 1. All temperatures are deviations from a common reference.

With unknown initial temperatures and no heater input, decide whether observing only the difference for all positive time identifies the initial stored heat.

**Correct Answer:**
Adding the same constant to both initial temperatures changes stored heat by that constant times $c_1+c_2$. The difference obeys the same autonomous decay equation. Hence the experiment cannot identify stored heat.

**Topic:**
Coupled thermal reservoirs

### Q3-286

**Question:**
Two insulated bodies have heat capacities $c_1,c_2>0$ and exchange heat at rate $k(T_1-T_2)$, $k>0$, from body 1 to body 2. A heater supplies power $u$ to body 1. All temperatures are deviations from a common reference.

For a constant positive heater power, derive the long-time temperature difference and the common asymptotic warming rate.

**Correct Answer:**
The difference obeys $\dot d=u/c_1-k(1/c_1+1/c_2)d$, so $d\to u c_2/[k(c_1+c_2)]$. Substituting in either balance gives warming rate $u/(c_1+c_2)$.

**Topic:**
Coupled thermal reservoirs

### Q3-287

**Question:**
Two insulated bodies have heat capacities $c_1,c_2>0$ and exchange heat at rate $k(T_1-T_2)$, $k>0$, from body 1 to body 2. A heater supplies power $u$ to body 1. All temperatures are deviations from a common reference.

A second heater may apply signed power to body 2. Find the unique pair of powers enforcing a prescribed rates $v=d[(c_1T_1+c_2T_2)/(c_1+c_2)]/dt$ and $w=d(T_1-T_2)/dt$ at a given temperature pair.

**Correct Answer:**
The desired temperature rates are $v+c_2w/(c_1+c_2)$ and $v-c_1w/(c_1+c_2)$. Multiply by the capacities and add $k(T_1-T_2)$ to the first power and subtract it from the second. The invertible mean/difference transformation gives uniqueness.

**Topic:**
Coupled thermal reservoirs

### Q3-288

**Question:**
A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.

Derive the small-signal time constant as a function of a positive steady inflow and show how it scales when that inflow doubles.

**Correct Answer:**
At inflow $q_0$, $h_0=(q_0/b)^2$. The linearized damping coefficient is $b/(2\sqrt{h_0})$, giving $\tau=2Aq_0/b^2$. Doubling inflow doubles the time constant.

**Topic:**
Tank with an outlet and a level transducer

### Q3-289

**Question:**
A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.

With known $A$ but unknown $b,\alpha$, decide whether the entire steady sensor-versus-flow curve identifies both unknowns. Prove the decision by characterizing the ambiguity.

**Correct Answer:**
The curve is $y=(\alpha/b^2)q^2$. Every transformation $(b,\alpha)\mapsto(\lambda b,\lambda^2\alpha)$ with positive $\lambda$ preserves it, and equality of curves forces that ratio.

**Topic:**
Tank with an outlet and a level transducer

### Q3-290

**Question:**
A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.

Design the unique positive inflow for steady sensor reading $Y>0$, and establish local asymptotic stability with this inflow held fixed.

**Correct Answer:**
The target fixes $h=Y/\alpha$, so $q=b\sqrt{Y/\alpha}$. The derivative of the level vector field is strictly negative there, giving local exponential convergence.

**Topic:**
Tank with an outlet and a level transducer

### Q3-291

**Question:**
A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.

Starting from $h_0>0$ and shutting off the inflow, find the first time the tank reaches zero. Explain why extrapolating the positive-level solution beyond this time is invalid.

**Correct Answer:**
For positive level, $d\sqrt h/dt=-b/(2A)$. The first zero is $2A\sqrt{h_0}/b$. Continuing the squared affine formula past that time reverses the sign of its derivative, contradicting the original draining law.

**Topic:**
Tank with an outlet and a level transducer

### Q3-292

**Question:**
A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.

Prove that scaling the height coordinate by a positive factor preserves the input-output model if the parameters transform appropriately. Determine all parameter changes induced by $h'=\lambda h$ with the same physical inflow and sensor reading.

**Correct Answer:**
Substitution gives $(A/\lambda)\dot h'=q-(b/\sqrt\lambda)\sqrt{h'}$ and $y=(\alpha/\lambda)h'$. Equality of the derivative, outlet and sensor coefficients forces all three changes.

**Topic:**
Tank with an outlet and a level transducer

### Q3-293

**Question:**
A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.

From rest derive the load-torque-to-current transfer at fixed zero voltage and justify the sign of its DC gain.

**Correct Answer:**
Elimination gives $I/\tau=k_e/[(Ls+R)(Js+b)+k_ek_t]$. A resisting load reduces speed and back EMF, increasing current, so the DC gain is positive.

**Topic:**
Motor with back electromotive force

### Q3-294

**Question:**
A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.

For unforced motion characterize all positive weights $a,d$ making the cross term vanish from the derivative of $(aLi^2+dJ\omega^2)/2$. Use the result to establish stability.

**Correct Answer:**
Differentiation leaves cross coefficient $dk_t-ak_e$, hence $d/a=k_e/k_t$. With that ratio the derivative is $-aRi^2-db\omega^2$, negative definite.

**Topic:**
Motor with back electromotive force

### Q3-295

**Question:**
A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.

Does neglecting armature inductance preserve the exact stationary torque-speed relation for every constant voltage and load? Derive that relation and decide.

**Correct Answer:**
At equilibrium $i=(v-k_e\omega)/R$ independent of $L$. Thus $(Rb+k_ek_t)\omega=k_tv-R\tau$ in both models; all specified constants yield a unique equilibrium.

**Topic:**
Motor with back electromotive force

### Q3-296

**Question:**
A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.

With constant load $\tau_0$, design the unique open-loop voltage yielding a prescribed twice differentiable speed trajectory, assuming compatible initial conditions. Explain the regularity requirement.

**Correct Answer:**
The mechanical balance fixes $i=(J\dot\omega+b\omega+\tau_0)/k_t$. Then $v=L(J\ddot\omega+b\dot\omega)/k_t+Ri+k_e\omega$. The current derivative requires a second speed derivative; the balances fix both signals.

**Topic:**
Motor with back electromotive force

### Q3-297

**Question:**
A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.

At a constant-voltage step from an initially resting unpowered motor with zero load, derive the first nonzero speed Taylor term for step amplitude $V\ne0$.

**Correct Answer:**
Current and speed are continuous, so $\dot\omega(0^+)=0$ while $\dot i(0^+)=V/L$. Differentiating the mechanical balance yields $\ddot\omega(0^+)=k_tV/(JL)$ and hence the term $k_tVt^2/(2JL)$.

**Topic:**
Motor with back electromotive force

### Q3-298

**Question:**
Masses $m_1,m_2>0$ with positions $x_1,x_2$ are connected only by a spring of stiffness $k>0$ and a viscous element of coefficient $b>0$ in parallel. The positions are displacements from an unstretched reference configuration. External forces $u_1,u_2$ act in the positive coordinate direction on the respective masses.

Determine the unique force split that accelerates the center of mass at prescribed rate $a$ while contributing zero external forcing to the relative-acceleration equation.

**Correct Answer:**
The constraints are $u_1+u_2=(m_1+m_2)a$ and $u_1/m_1-u_2/m_2=0$. Solving gives $u_i=m_i a$. Internal forces cancel only in the center-of-mass balance.

**Topic:**
Relative motion of two translating masses

### Q3-299

**Question:**
Masses $m_1,m_2>0$ with positions $x_1,x_2$ are connected only by a spring of stiffness $k>0$ and a viscous element of coefficient $b>0$ in parallel. The positions are displacements from an unstretched reference configuration. External forces $u_1,u_2$ act in the positive coordinate direction on the respective masses.

For equal and opposite external forces $u_1=f,u_2=-f$, derive the zero-state relative compliance $(X_1-X_2)/F$ and identify its static limit.

**Correct Answer:**
Subtraction and multiplication by reduced mass $\mu=m_1m_2/(m_1+m_2)$ gives $\mu\ddot d+b\dot d+kd=f$. Compliance is $1/(\mu s^2+bs+k)$ with static limit $1/k$.

**Topic:**
Relative motion of two translating masses

### Q3-300

**Question:**
Masses $m_1,m_2>0$ with positions $x_1,x_2$ are connected only by a spring of stiffness $k>0$ and a viscous element of coefficient $b>0$ in parallel. The positions are displacements from an unstretched reference configuration. External forces $u_1,u_2$ act in the positive coordinate direction on the respective masses.

Do all unforced initial conditions approach a pair of finite positions? Determine the necessary and sufficient condition on the initial velocities.

**Correct Answer:**
Relative displacement and velocity decay since their quadratic is Hurwitz. Total momentum is constant; the center position converges exactly if $m_1\dot x_1(0)+m_2\dot x_2(0)=0$. Otherwise it drifts linearly.

**Topic:**
Relative motion of two translating masses

### Q3-301

**Question:**
Masses $m_1,m_2>0$ with positions $x_1,x_2$ are connected only by a spring of stiffness $k>0$ and a viscous element of coefficient $b>0$ in parallel. The positions are displacements from an unstretched reference configuration. External forces $u_1,u_2$ act in the positive coordinate direction on the respective masses.

Derive the total viscous energy loss from unforced initial positions and velocities after subtracting all kinetic energy that remains indefinitely.

**Correct Answer:**
The conserved translation carries energy $p^2/[2(m_1+m_2)]$. Relative energy $(\mu(\dot x_1-\dot x_2)^2+k(x_1-x_2)^2)/2$ decays to zero with derivative $-b(\dot x_1-\dot x_2)^2$. Its initial value is the total loss.

**Topic:**
Relative motion of two translating masses

### Q3-302

**Question:**
Masses $m_1,m_2>0$ with positions $x_1,x_2$ are connected only by a spring of stiffness $k>0$ and a viscous element of coefficient $b>0$ in parallel. The positions are displacements from an unstretched reference configuration. External forces $u_1,u_2$ act in the positive coordinate direction on the respective masses.

Show how two force sensors measuring only equal-and-opposite spring and damper reactions together can recover relative velocity and displacement if the two elements are instrumented separately. State the ambiguity for absolute positions.

**Correct Answer:**
From one end, orient both readings as $k(x_1-x_2)$ and $b(\dot x_1-\dot x_2)$. Division gives the two relative quantities. Adding the same translation to both positions leaves all readings invariant.

**Topic:**
Relative motion of two translating masses

### Q3-303

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Determine the unique positive frequency of smallest gain and its exact value. Prove global minimality.

**Correct Answer:**
The squared magnitude is $(v^2+4\eta^2)/(v^2+4\zeta^2)$ with $v=\omega/w-w/\omega$. It increases strictly with $v^2$, so the minimum is $\eta/\zeta$ at $\omega=w$.

**Topic:**
A notch filter with separate damping ratios

### Q3-304

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

For $\eta/\zeta<m<1$ determine the product of the two frequencies at which magnitude equals $m$. Explain why two distinct frequencies exist.

**Correct Answer:**
The condition fixes $v^2=4(m^2\zeta^2-\eta^2)/(1-m^2)>0$. The mapping from positive frequency to $v$ is increasing onto the real line and changes sign under $\omega\mapsto w^2/\omega$. Thus the product is $w^2$.

**Topic:**
A notch filter with separate damping ratios

### Q3-305

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Derive the exact width between the two crossings of a specified magnitude $m$ satisfying $\eta/\zeta<m<1$, in rad/s rather than logarithmic units.

**Correct Answer:**
The crossing values satisfy $v=\pm d$, $d=2\sqrt{(m^2\zeta^2-\eta^2)/(1-m^2)}$. Solving the two reciprocal quadratics gives frequencies $w(\sqrt{d^2+4}\pm d)/2$, separated by $wd$.

**Topic:**
A notch filter with separate damping ratios

### Q3-306

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Given center frequency $w$, center magnitude $h=|H(jw)|\in(0,1)$ and the difference $W>0$ in rad/s between the two positive frequencies at magnitude $m$, where $h<m<1$, determine the unique damping pair.

**Correct Answer:**
The depth fixes $\eta=h\zeta$. The width equation gives $\zeta=(W/2w)\sqrt{(1-m^2)/(m^2-h^2)}$, then $\eta=h\zeta$. All factors are positive.

**Topic:**
A notch filter with separate damping ratios

### Q3-307

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Prove that the response at the notch center is real and positive and that its phase changes sign through that point.

**Correct Answer:**
Multiplying numerator and conjugate denominator shows the imaginary part has sign $(\eta-\zeta)(w^2-\omega^2)$ for positive frequency. At $w$ the reactive terms vanish and $H=\eta/\zeta>0$.

**Topic:**
A notch filter with separate damping ratios

### Q3-308

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Can this stable filter exactly eliminate a nonzero sustained sinusoid anywhere on the real frequency axis? Compare a positive-depth notch to a complete transmission zero.

**Correct Answer:**
The real and imaginary numerator parts can vanish together only if $w^2-\omega^2=0$ and $2\eta w\omega=0$. With all factors positive at $\omega=w$ this is impossible. Exact rejection requires a different zero placement.

**Topic:**
A notch filter with separate damping ratios

### Q3-309

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Derive the signed impulse area of the strictly proper part after removing the direct term. Explain why it vanishes despite nonzero transient response.

**Correct Answer:**
Feedthrough is one and $H-1=2(\eta-\zeta)ws/(s^2+2\zeta ws+w^2)$ has zero DC gain. Its stable impulse integrates to zero but its numerator is nonzero.

**Topic:**
A notch filter with separate damping ratios

### Q3-310

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

For which parameter choices does the rational inverse remain stable, and can it be realized properly without adding poles? Derive its peak gain.

**Correct Answer:**
Every allowed $\eta>0$ makes the numerator Hurwitz. Exchanging numerator and denominator gives a proper stable inverse. Its peak is the reciprocal of the notch minimum, $\zeta/\eta$.

**Topic:**
A notch filter with separate damping ratios

### Q3-311

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Design a postfilter of the same notch form, permitting positive damping ratios in either order, to remove all frequency distortion exactly. Find the unique inverse transfer.

**Correct Answer:**
Exact restoration for all inputs requires multiplication by $1/H$. Interchanging damping coefficients with the same $w$ realizes it. Coprime polynomials follow since a common root would satisfy $s=0$, which is impossible.

**Topic:**
A notch filter with separate damping ratios

### Q3-312

**Question:**
Let $H(s)=(s^2+2\eta w s+w^2)/(s^2+2\zeta w s+w^2)$ with $w>0$ and $0<\eta<\zeta$. Use angular frequency $\omega$ and unit gain at DC.

Set $\eta=0.1,\zeta=0.5$. Express the magnitude at the notch center in decibels.

**Correct Answer:**
At $s=jw$ only the damping terms survive, so the magnitude is $0.1/0.5=0.2$. In decibels it is $20\log_{10}(0.2)$, about $-13.98$ dB.

**Topic:**
A notch filter with separate damping ratios

### Q3-313

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

Derive a partial-fraction representation of $J$ and determine how repeated roots appear in it.

**Correct Answer:**
Differentiating products gives $J=\sum_i1/(s-z_i)-\sum_j1/(s-p_j)$. Repetitions add their signed multiplicities to residues; poles of $J$ remain simple.

**Topic:**
The transfer logarithmic derivative

### Q3-314

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

Derive the high-frequency limit of $sJ(s)$ and determine exactly which plant degree information that one scalar identifies.

**Correct Answer:**
Each simple term contributes its signed multiplicity, hence the limit is numerator degree minus denominator degree. It identifies relative degree with reversed sign, not the two absolute degrees individually.

**Topic:**
The transfer logarithmic derivative

### Q3-315

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

If two nonzero reduced plants have identical $J$, must they have the same transfer? Characterize all ambiguity and prove sufficiency.

**Correct Answer:**
The derivative of their rational quotient vanishes, so that quotient is a nonzero constant. Conversely constant scaling leaves $J$ unchanged. One nonzero transfer measurement fixes the missing factor.

**Topic:**
The transfer logarithmic derivative

### Q3-316

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

A candidate $J$ is strictly proper rational with simple poles and no polynomial part. Give necessary and sufficient residue conditions for it to arise from some real-rational plant, assuming conjugate-symmetric pole data.

**Correct Answer:**
Every residue must be a nonzero integer and equal at conjugate poles. Construct the plant by placing positive residues as zero multiplicities and negative ones as pole multiplicities. A real nonzero scalar completes the realization.

**Topic:**
The transfer logarithmic derivative

### Q3-317

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

Show how series connection combines the two logarithmic derivatives even when an exact pole-zero cancellation occurs between factors.

**Correct Answer:**
$(G_1G_2)'/(G_1G_2)=J_1+J_2$ on the common regular set, hence as a rational identity. Equal and opposite residues at a cancelled root vanish in the sum.

**Topic:**
The transfer logarithmic derivative

### Q3-318

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

Derive the local magnitude slope $d\log|G(j\omega)|/d\log\omega$ using $J$, excluding axis poles and zeros. Justify the real-part operation.

**Correct Answer:**
Differentiation of the local complex logarithm gives $d\log G(j\omega)/d\omega=jJ(j\omega)$. Its real part differentiates log magnitude, so the requested slope is $\Re[j\omega J(j\omega)]$.

**Topic:**
The transfer logarithmic derivative

### Q3-319

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

At a real point $x$ where $G(x)\ne0$ is finite, derive the fractional first-order change in gain from a small real shift $x\mapsto x+h$. Explain when the linear term cancels.

**Correct Answer:**
Taylor division gives $[G(x+h)-G(x)]/G(x)=hJ(x)+O(h^2)$. Cancellation occurs exactly when the signed sum of inverse distances to poles and zeros vanishes.

**Topic:**
The transfer logarithmic derivative

### Q3-320

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

Attach one real zero $-a$ with $a>0$ and no added poles to make $J_{\rm new}(0)=0$. Assume the original plant has no pole or zero at zero. Determine exact feasibility and uniqueness.

**Correct Answer:**
The new value is $J(0)+1/a$, real for the stated plant. It vanishes for a positive finite $a$ exactly when $J(0)<0$, giving uniquely $a=-1/J(0)$.

**Topic:**
The transfer logarithmic derivative

### Q3-321

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

If a measured pole of $J$ has residue minus two, decide whether the underlying reduced plant could have only a simple pole there. Explain why a cancelled factor in an unreduced model cannot alter the answer.

**Correct Answer:**
The signed net order is minus two, so the reduced plant has a double pole. Unreduced common factors contribute zero net order and cannot change the residue.

**Topic:**
The transfer logarithmic derivative

### Q3-322

**Question:**
Let $G(s)=k\prod_i(s-z_i)/\prod_j(s-p_j)$ be a nonzero reduced real-rational transfer, with finite roots listed with multiplicity and $k\ne0$. Define $J(s)=G'(s)/G(s)$ where $G$ is finite and nonzero, then continue rationally.

Does multiplying $G$ by the nonzero calibration factor $-2$ change its logarithmic derivative at any point where $J$ is defined?

**Correct Answer:**
Differentiation gives $(-2G)'/(-2G)=G'/G$, so the calibration leaves $J$ unchanged.

**Topic:**
The transfer logarithmic derivative

### Q3-323

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

Prove that every nonnegative input produces nonnegative states and output. Supply a matrix-exponential argument.

**Correct Answer:**
Choose $h$ making $A+hI$ entrywise nonnegative. Its exponential has a nonnegative power series and $e^{At}=e^{-ht}e^{(A+hI)t}\ge0$ entrywise. Variation of constants then preserves nonnegativity.

**Topic:**
Positive compartment dynamics

### Q3-324

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

Determine the sharp induced bounded-input peak gain using only the static response. Explain how a constant input approaches the bound.

**Correct Answer:**
The impulse $g=c^Te^{At}b$ is nonnegative, hence its absolute integral equals $-c^TA^{-1}b$. Convolution bounds the peak by that value and a sustained unit input approaches it.

**Topic:**
Positive compartment dynamics

### Q3-325

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

Can the output overshoot its own final value after a positive unit step? Decide even if some state coordinates have oscillatory internal modes.

**Correct Answer:**
Step output is $\int_0^t g(v)dv$ with nonnegative integrand, so it increases monotonically to its full integral. Hidden or subdominant modes do not change the conclusion.

**Topic:**
Positive compartment dynamics

### Q3-326

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

Derive the second raw impulse moment in terms of $A^{-1}$, and prove the sign of the resulting scalar despite alternating signs in the matrix formula.

**Correct Answer:**
Twice differentiating $c^T(sI-A)^{-1}b$ gives $M_2=-2c^TA^{-3}b$. It is nonnegative because it equals the integral of $t^2g(t)$; convergence follows from the Hurwitz condition.

**Topic:**
Positive compartment dynamics

### Q3-327

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

Give a graph-walk condition for the impulse response to be identically zero, using the directed graph of positive off-diagonal entries and allowing length-zero paths.

**Correct Answer:**
It vanishes iff no path joins any positive component of $b$ to any positive component of $c$. After shifting $A$ by a sufficiently large diagonal, powers count nonnegative weighted walks. Any such path produces a positive Taylor coefficient and hence a positive-time response.

**Topic:**
Positive compartment dynamics

### Q3-328

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

Prove that increasing one off-diagonal transfer rate while preserving Hurwitz stability and holding all other entries fixed cannot decrease the DC input-output gain.

**Correct Answer:**
With nonnegative perturbation $E$, the resolvent identity gives $(-(A+E))^{-1}-(-A)^{-1}=(-(A+E))^{-1}E(-A)^{-1}$. Both inverses are integrals of nonnegative exponentials, so the sandwich with $c,b$ is nonnegative.

**Topic:**
Positive compartment dynamics

### Q3-329

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

A diagonal measurement scaling $y_{\rm new}=\alpha y$ is to give unit step limit. Characterize feasibility with finite positive $\alpha$ and derive the unique value when feasible.

**Correct Answer:**
The original limit is $m=-c^TA^{-1}b\ge0$. The necessary and sufficient condition is $m>0$ and the unique scale is $1/m$.

**Topic:**
Positive compartment dynamics

### Q3-330

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

If $0\le u(t)\le U$ and the initial state is zero, find the smallest componentwise constant upper bound valid for every state at every time.

**Correct Answer:**
Nonnegative convolution bounds the vector by $-A^{-1}bU$. Constant input $U$ approaches this same vector asymptotically component by component, proving no coordinate bound can be reduced.

**Topic:**
Positive compartment dynamics

### Q3-331

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

With $b=(2,1)^T$, $c=(1,3)^T$ and a unit input step from rest, compute the initial right derivative of the output.

**Correct Answer:**
At $0^+$ the state is zero and $\dot x=b$. Hence $\dot y(0^+)=c^Tb=2+3=5$.

**Topic:**
Positive compartment dynamics

### Q3-332

**Question:**
Let $\dot x=Ax+bu,y=c^Tx$, where $A$ is real Hurwitz with nonnegative off-diagonal entries and $b,c$ are entrywise nonnegative. Assume zero initial state in forced experiments.

After a zero-order hold with interval $T>0$ derive the sampled state and input matrices and prove the resulting discrete model remains positive and stable.

**Correct Answer:**
$F=e^{AT}\ge0$ and $B_d=\int_0^Te^{A\tau}b\,d\tau\ge0$ by the positive flow. Eigenvalues of $F$ have modulus below one by spectral mapping, yielding discrete stability.

**Topic:**
Positive compartment dynamics

### Q3-333

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Characterize the length-$m$ output records consistent with some initial state and give a residual test using the Moore-Penrose inverse.

**Correct Answer:**
Stacking gives $Y=O_m x_0$. Consistency is equivalent to membership in its column space, hence to $(I-O_mO_m^\dagger)Y=0$ by orthogonal projection.

**Topic:**
Observable image and finite data

### Q3-334

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Derive the entire affine set of initial states compatible with a consistent record; identify its unique minimum-norm element.

**Correct Answer:**
The set is $O_m^\dagger Y+\ker O_m$. The first term belongs to the row space, orthogonal to the kernel, so adding any nonzero kernel element increases squared norm.

**Topic:**
Observable image and finite data

### Q3-335

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

For a given row $l$ determine when $lx_0$ can be reconstructed uniquely even though $x_0$ may be ambiguous. Construct a reconstruction when possible.

**Correct Answer:**
Two solutions differ by any kernel vector, so uniqueness is equivalent to $l$ annihilating the kernel, or $l=w^TO_m$. Then $w^TY$ gives the value independently of the chosen weights.

**Topic:**
Observable image and finite data

### Q3-336

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Prove that if $\ker O_m=\ker O_{m+1}$ with $m\ge1$, all subsequent observation horizons have the same kernel.

**Correct Answer:**
For $v$ in that kernel, $CA^jAv=0$ for $0\le j<m$ by the extra row. Thus the kernel is $A$-invariant and lies in $\ker C$; no later row can remove a vector.

**Topic:**
Observable image and finite data

### Q3-337

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Does multiplying every measurement by a known invertible output calibration change which initial states are distinguishable? Prove your answer for every horizon.

**Correct Answer:**
The stacked matrix is left-multiplied by an invertible block diagonal calibration. Its kernel is unchanged, and two states are distinguishable exactly when their difference is outside it.

**Topic:**
Observable image and finite data

### Q3-338

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Suppose $O_m$ has full column rank and additive measurement noise has known positive definite covariance $R$. Derive the matrix mapping each stacked measurement $Y$ to the minimizer of $(Y-O_m x)^T R^{-1}(Y-O_m x)$.

**Correct Answer:**
The strictly convex objective $(Y-O_mx)^TR^{-1}(Y-O_mx)$ has normal equation $O_m^TR^{-1}O_mx=O_m^TR^{-1}Y$. Its coefficient is positive definite; inversion gives the unique weighted least-squares map. The map is

$$
M=(O_m^TR^{-1}O_m)^{-1}O_m^TR^{-1},\qquad \hat x=MY.
$$

**Topic:**
Observable image and finite data

### Q3-339

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Must observability of $(C,A)$ imply observability after keeping only even samples? Give a two-state counterexample or prove the implication.

**Correct Answer:**
No. With $A=\operatorname{diag}(1,-1), C=(1,1)$ the two original rows are independent. But $A^2=I$ so all even-sample rows equal $C$ and the difference state is hidden.

**Topic:**
Observable image and finite data

### Q3-340

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

With measurements available only at indices in a finite specified set $J$, derive the necessary and sufficient condition to predict the output $CA^p x_0$ at a specified future index $p>\max J$ exactly for every state.

**Correct Answer:**
Stack $CA^j$ for $j\in J$ into $M$. Prediction exists iff $\ker M\subseteq\ker CA^p$; equivalently there is $W$ with $WM=CA^p$, making $WY$ the prediction.

**Topic:**
Observable image and finite data

### Q3-341

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Prove that full observability over a horizon implies a strictly positive lower bound for the total output energy on the unit state sphere, and give the sharp bound.

**Correct Answer:**
Energy is $x^TO_m^TO_mx$. Injectivity makes the Gram matrix positive definite. The Rayleigh quotient attains its minimum $\lambda_{\min}(O_m^TO_m)$ on a corresponding unit eigenvector.

**Topic:**
Observable image and finite data

### Q3-342

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

To distinguish two specified states $x_a,x_b$ using one scalar projection of their full records, choose a unit row maximizing the projected record of $x_a$ minus the projected record of $x_b$. Assume the records differ.

**Correct Answer:**
Their difference is $d=O_m(x_a-x_b)\ne0$. Cauchy-Schwarz gives maximum $\|d\|$ attained uniquely with row $d^T/\|d\|$.

**Topic:**
Observable image and finite data

### Q3-343

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

With one input column $b$, find the exact condition on its entries for controllability. Identify a triangular matrix certifying it.

**Correct Answer:**
The spans of powers of $A$ and $N$ acting on $b$ agree by binomial expansion. The reversed Krylov columns form an upper triangular matrix with diagonal $b_n$. Full rank is equivalent to $b_n\ne0$.

**Topic:**
A repeated mode with an actuator chain

### Q3-344

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

With the actuator at coordinate $j$, find the reachable subspace for any positive time and determine its dimension.

**Correct Answer:**
The iterates $N^k e_j=e_{j-k}$ until they vanish. The continuous-time reachable subspace is their span, namely the first $j$ axes, of dimension $j$.

**Topic:**
A repeated mode with an actuator chain

### Q3-345

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

For initial condition $e_n$ and no input, compute the leading coefficient of the first-coordinate response after removing $e^{\lambda t}$. Explain why lower powers vanish there.

**Correct Answer:**
The first coordinate sees only $N^{n-1}e_n=e_1$ in the exponential series. Its polynomial is exactly $t^{n-1}/(n-1)!$, with leading coefficient $1/(n-1)!$.

**Topic:**
A repeated mode with an actuator chain

### Q3-346

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

If an input is injected at the first coordinate only, can full-state feedback move all eigenvalues simultaneously to a distinct prescribed point? Prove your answer.

**Correct Answer:**
Feedback changes only the first row of $A$. The lower right chain of size $n-1$ evolves autonomously with eigenvalue $\lambda$; it remains in the characteristic polynomial for every gain.

**Topic:**
A repeated mode with an actuator chain

### Q3-347

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

With input at the last coordinate, design a row $K$ so $u=-Kx$ moves the characteristic polynomial to $(s-\lambda)^n+c$ for given real $c$. Show uniqueness.

**Correct Answer:**
In the shifted variable $z=s-\lambda$ the closed-loop chain has polynomial $z^n+K_n z^{n-1}+\cdots+K_1$. Coefficient comparison forces $K_1=c$ and all remaining entries zero.

**Topic:**
A repeated mode with an actuator chain

### Q3-348

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

Prove that no diagonal change of coordinates can remove every superdiagonal coupling, even when the repeated eigenvalue is negative.

**Correct Answer:**
For invertible diagonal $S$ each new superdiagonal is the nonzero ratio $S_{ii}/S_{i+1,i+1}$. Its size can change, but it cannot vanish. The eigenvalue sign has no effect on this obstruction.

**Topic:**
A repeated mode with an actuator chain

### Q3-349

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

Which output rows $c$ have transfer $c(sI-A)^{-1}e_n$ of relative degree exactly $r$, for prescribed $1\le r\le n$?

**Correct Answer:**
The expansion has terms $c_{n-j}/(s-\lambda)^{j+1}$. Require $c_n,\ldots,c_{n-r+2}=0$ and $c_{n-r+1}\ne0$, with an empty zero list for $r=1$.

**Topic:**
A repeated mode with an actuator chain

### Q3-350

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

With $n=3$, $\lambda=-2$, and no input, start at the third coordinate vector. Find the initial derivative of the second coordinate.

**Correct Answer:**
Row two of $A$ is $(0,-2,1)$, so $\dot x_2(0)=1$.

**Topic:**
A repeated mode with an actuator chain

### Q3-351

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

Can the matrix be orthogonally diagonalized over the reals? Decide using an invariant that distinguishes it from any diagonal matrix with the same spectrum.

**Correct Answer:**
Such a diagonal matrix would be $\lambda I$, whose similarity class is a singleton. Since $N\ne0$, the claimed diagonalization is impossible even by arbitrary invertible similarity.

**Topic:**
A repeated mode with an actuator chain

### Q3-352

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

For an impulse at the last coordinate and measurement at coordinate $i$, derive the ratio of consecutive sensor impulses $g_i(t)/g_{i+1}(t)$ for $i<n,t>0$.

**Correct Answer:**
The impulse at $i$ is $e^{\lambda t}t^{n-i}/(n-i)!$. Dividing by the adjacent expression cancels the exponential and gives $t/(n-i)$.

**Topic:**
A repeated mode with an actuator chain

### Q3-353

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

Derive both Gramian transformation laws from their defining integrals and decide whether their traces must individually be invariant.

**Correct Answer:**
Exponential similarity gives $W_c'=SW_cS^T$ and $W_o'=S^{-T}W_oS^{-1}$. Scaling $S=aI$ scales the traces in opposite directions; neither is generally invariant.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-354

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

Prove the eigenvalues of $W_cW_o$ are positive real and invariant under any similarity of the state realization.

**Correct Answer:**
The product transforms to $S W_cW_o S^{-1}$. It is similar to $W_c^{1/2}W_oW_c^{1/2}$, symmetric positive definite. Hence all eigenvalues are positive and coordinate independent.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-355

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

Among changes of coordinates constrained to use the symmetric positive definite inverse square root of a Gramian, whiten the controllability Gramian. Derive the resulting observability Gramian in those coordinates.

**Correct Answer:**
Taking $S=W_c^{-1/2}$ gives $W_c'=I$ and $W_o'=W_c^{1/2}W_oW_c^{1/2}$. Positive definite roots are unique. Here the requested observability matrix is the infinite-horizon observability Gramian.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-356

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

If $W_o=\operatorname{diag}(2,5)$, compute the total free-output energy from $x(0)=(1,-2)^T$.

**Correct Answer:**
By the definition of the observability Gramian the energy is $x(0)^TW_ox(0)=2+5\cdot4=22$.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-357

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

Can a stable minimal realization have $\det W_c$ made arbitrarily small by a coordinate change while keeping the transfer fixed? Explain why this does not establish physical loss of controllability.

**Correct Answer:**
With $S=\epsilon I$ the determinant scales by $\epsilon^{2n}$. Each positive $\epsilon$ gives an invertible similarity and the same transfer; full rank is maintained although the coordinate volume shrinks.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-358

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

Suppose a coordinate change keeps both $W_c=I$ and the state inner product Euclidean. Characterize all such changes and show why they preserve the observability eigenvalues.

**Correct Answer:**
$SS^T=I$ is exactly orthogonality. It also preserves the inner product. The new observability Gramian is then orthogonally similar to the old one.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-359

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

For a free state from a random zero-mean ensemble with covariance $W_c$, derive the expected output energy and prove coordinate independence.

**Correct Answer:**
Expectation of $x^TW_ox$ is $\operatorname{tr}(W_oW_c)$. Cyclic invariance of trace or similarity of the product proves the result does not depend on the state coordinates.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-360

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

Prove that reciprocal actuator and sensor scalings $B\mapsto aB,C\mapsto C/a$ for nonzero real $a$ preserve both the transfer and the Gramian product, without changing $A$.

**Correct Answer:**
The scalar factors cancel in $C(sI-A)^{-1}B$. The Gramian integrals scale by $a^2$ and $a^{-2}$, respectively, hence their product is identical.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-361

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

Can a nonzero state yield zero free-output energy yet require positive reachability energy in this minimal realization? Identify exactly which assumption forbids it.

**Correct Answer:**
Observability makes $W_o$ positive definite, so energy cannot vanish at a nonzero state. Reachability makes $W_c^{-1}$ exist but does not by itself exclude invisible states.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-362

**Question:**
A real continuous-time stable minimal realization $(A,B,C)$ has positive definite infinite-horizon controllability and observability Gramians $W_c,W_o$. Use the coordinate convention $z=Sx$ for real nonsingular $S$.

If all time constants are stretched by $h>0$ through $A'=A/h,B'=B/h,C'=C$, derive the new Gramians and the fate of their product.

**Correct Answer:**
Substituting $t=h\tau$ in the integrals gives $W_c'=W_c/h$ and $W_o'=hW_o$. Their product is unchanged although the experiment runs on a different clock.

**Topic:**
Coordinate-invariant Gramian quantities

### Q3-363

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

Decompose the impulse into fast and slow exponentials and determine from their coefficients which mode fixes the ultimate sign.

**Correct Answer:**
The residues are $A=(z-a)/(b-a)$ and $B=(b-z)/(b-a)$ at $-a,-b$. The late sign is that of $A$ unless $A=0$, when only the positive fast term remains.

**Topic:**
Competing real modes in a step response

### Q3-364

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

Find exactly the zero locations for which the resting unit-step response is monotone nondecreasing. Explain why nonnegative residues are sufficient but unnecessary.

**Correct Answer:**
Its derivative is $e^{-at}[A+B e^{-(b-a)t}]$. The bracket interpolates between one and $A$, so it is nonnegative for all time iff $z\ge a$. For $z>b$ the fast residue is negative yet monotonicity holds.

**Topic:**
Competing real modes in a step response

### Q3-365

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

For $z<a$ derive the time of the sole step extremum and identify whether it is a maximum or minimum.

**Correct Answer:**
The derivative begins at one and ends negative. Its sole zero solves $e^{-(b-a)t}=(a-z)/(b-z)$, hence $t_*=\log[(b-z)/(a-z)]/(b-a)$, a maximum.

**Topic:**
Competing real modes in a step response

### Q3-366

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

For $z=0$ does a unit step produce zero output at every time, or a nontrivial pulse with zero terminal value? Prove the decision and determine its signed area.

**Correct Answer:**
The step transform reduces to $1/[(s+a)(s+b)]$. Its positive-time response is $(e^{-at}-e^{-bt})/(b-a)>0$ and tends to zero. Its integral is the transform at zero, $1/(ab)$.

**Topic:**
Competing real modes in a step response

### Q3-367

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

Choose $z$ to make the right derivative of the ordinary impulse response vanish at $t=0^+$. Determine whether the resulting impulse is locally flat to second order as well.

**Correct Answer:**
The large-$s$ expansion is $1/s+(z-a-b)/s^2+\cdots$, forcing $z=a+b$. The impulse ODE then gives $g''(0^+)=-abg(0^+)=-ab\ne0$.

**Topic:**
Competing real modes in a step response

### Q3-368

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

For $z\ne0$ derive the signed mean delay, defined as the first impulse moment divided by the signed zeroth moment. Find when it is negative for positive $z$.

**Correct Answer:**
The ratio is $-G'(0)/G(0)=1/a+1/b-1/z$ by logarithmic differentiation. For positive $z$ it is negative iff $z<ab/(a+b)$. A signed moment need not be positive.

**Topic:**
Competing real modes in a step response

### Q3-369

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

Prove that changing $z$ while holding the poles fixed shifts the full step trajectory pointwise in the same direction at every positive time.

**Correct Answer:**
Differentiating the step transfer in $z$ gives $1/[s(s+a)(s+b)]$. Its response is the integral of $(e^{-at}-e^{-bt})/(b-a)>0$, hence the dependence is strictly increasing at each positive time.

**Topic:**
Competing real modes in a step response

### Q3-370

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

For a rectangular unit input of duration $H>0$, characterize all $z$ for which the free output after switch-off has no slow exponential component.

**Correct Answer:**
The slow component at switch-off is $A(1-e^{-aH})/a$. The factor multiplying $A$ is positive, so disappearance requires $A=0$ or $z=a$.

**Topic:**
Competing real modes in a step response

### Q3-371

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

With known poles and an unknown nonzero input step amplitude, decide whether the first two right derivatives of the output at zero identify both the amplitude and $z$.

**Correct Answer:**
For amplitude $U$ the derivatives are $U$ and $U(z-a-b)$. The first recovers $U$ and the second divided by it recovers $z-a-b$. Nonzero amplitude is necessary.

**Topic:**
Competing real modes in a step response

### Q3-372

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

At $z=b$ compute the time at which the step reaches a fraction $0<q<1$ of its terminal value. Explain why the nominal second pole does not enter.

**Correct Answer:**
Cancelling $s+b$ leaves $1/(s+a)$. Thus $1-e^{-at}=q$ and $t=-\log(1-q)/a$ uniquely; the removed mode has zero input-output residue.

**Topic:**
Competing real modes in a step response

### Q3-373

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

Under constant input $U$ derive the exact post-reset scalar map and its affine offset. Distinguish flow before reset from reset before flow.

**Correct Answer:**
Put $p=e^{-aT},q=U(1-p)/a$. The flow ends at $pX_k+q$ and the reset gives $X_{k+1}=rpX_k+rq+d$. Reversing the order would multiply the offsets differently.

**Topic:**
Repeated resets of a leaky store

### Q3-374

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

Determine when a unique globally attracting periodic motion exists for every constant input and reset bias, including cases with negative $r$.

**Correct Answer:**
The difference of two post-reset states evolves by $r e^{-aT}$. Attraction for all initial conditions holds iff $|r|e^{-aT}<1$; then the affine map has a unique fixed point and the within-cycle flow reconstructs the orbit.

**Topic:**
Repeated resets of a leaky store

### Q3-375

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

At $r=e^{aT}$ classify periodic motion versus secular drift for constant $U,d$. Prove whether a unique cycle can occur.

**Correct Answer:**
The map is $X_{k+1}=X_k+c$ with $c=rU(1-p)/a+d$. For $c=0$ every state is a fixed point; otherwise the state drifts by $c$ each cycle. Uniqueness is impossible.

**Topic:**
Repeated resets of a leaky store

### Q3-376

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

For a periodic motion with one jump per period, given desired post-reset level $X_*$ and pre-reset level $Y_*$, design the unique pair of constant flow input and additive reset bias with fixed multiplier $r$.

**Correct Answer:**
The flow condition gives $U=a(Y_*-pX_*)/(1-p)$; the jump gives $d=X_*-rY_*$. Both divisions are valid for positive $a,T$.

**Topic:**
Repeated resets of a leaky store

### Q3-377

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

For a periodic orbit with post-reset value $X_*$, derive its average over one interval under constant $U$. Explain why the jump does not directly add to the average integral.

**Correct Answer:**
The flow is $U/a+(X_*-U/a)e^{-at}$. Its average is $U/a+(X_*-U/a)(1-p)/(aT)$. Isolated jump instants have measure zero.

**Topic:**
Repeated resets of a leaky store

### Q3-378

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

With constant flow input $U$, prove that post-reset sampling can show a constant sequence while the physical trajectory varies within every cycle. Characterize exactly when a fixed-point orbit is constant in continuous time.

**Correct Answer:**
Flow is constant iff $X_*=U/a$. Then the reset must preserve this value, so $d=(1-r)U/a$. Any other fixed-point orbit varies between resets despite the constant sampled sequence.

**Topic:**
Repeated resets of a leaky store

### Q3-379

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

For zero flow input and bias, derive the decay exponent per unit time of post-reset magnitudes when $r\ne0$. Determine how it combines flow and reset effects.

**Correct Answer:**
$|X_k|=|r|^k e^{-akT}|X_0|$, so the logarithmic rate for nonzero initial value is $-a+\log|r|/T$. The two contributions add in log scale.

**Topic:**
Repeated resets of a leaky store

### Q3-380

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

Suppose each reset multiplier may vary arbitrarily in $[-R,R]$ with zero input and bias. Find the condition for uniform exponential convergence for every switching sequence.

**Correct Answer:**
Every product is bounded by $(R e^{-aT})^k$, giving uniform convergence when strictly below one. The constant choice $r=R$ rules out convergence otherwise.

**Topic:**
Repeated resets of a leaky store

### Q3-381

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

A reset must erase all dependence on the pre-reset state after exactly one jump and leave prescribed value $H$. Find the unique affine reset with this property.

**Correct Answer:**
Equality $rx+d=H$ for every real pre-reset value forces $r=0,d=H$. This choice works even when the preceding flow history is unknown.

**Topic:**
Repeated resets of a leaky store

### Q3-382

**Question:**
Between resets a store satisfies $\dot x=-a x+u$ with $a>0$. At times $kT$, $T>0$, apply $x^+=r x^-+d$ with fixed real $r,d$. Write $X_k=x(kT^+)$.

At a reset the pre-jump state is 5 and the fixed multiplier is $r=0.4$. Choose $d$ to put the post-jump state at $-1$.

**Correct Answer:**
The reset requires $0.4(5)+d=-1$, giving the unique bias $d=-3$.

**Topic:**
Repeated resets of a leaky store

### Q3-383

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Derive the zeroth and first moments of a cascade of two such impulse responses in terms of the individual moments. State why the integration order may be changed.

**Correct Answer:**
Absolute integrability with the stated weights permits Fubini. Substitution $t=u+v$ gives $M_0(g*h)=g_0h_0$ and $M_1(g*h)=g_1h_0+g_0h_1$, where subscripts denote moments.

**Topic:**
Inputs with known temporal moments

### Q3-384

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

For two nonnegative unit-area stages prove that temporal variances add in cascade. Identify the term that would be missed by simply adding second moments.

**Correct Answer:**
Binomial expansion gives $M_2(g*h)=g_2+h_2+2g_1h_1$. The centroid is $g_1+h_1$. Subtracting its square cancels the cross term, yielding the two variances.

**Topic:**
Inputs with known temporal moments

### Q3-385

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Can a signed unit-area impulse response have zero temporal variance while being an ordinary spread-out function? Give an explicit stable strictly proper example or prove impossibility.

**Correct Answer:**
Use $G(s)=(1+cs)/(1+s)^2$ with $c=\sqrt2$. Its area is one and its second cumulant is $(\log G)''(0)=2-c^2=0$. Its inverse transform is a signed ordinary combination of $e^{-t},te^{-t}$.

**Topic:**
Inputs with known temporal moments

### Q3-386

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Let a pulse with nonzero area pass through a zero-DC stage $g$. Determine the exact condition for its output also to have zero first moment, independent of pulse shape.

**Correct Answer:**
The cascade first moment reduces to $M_1(g)M_0(u)$ because $M_0(g)=0$. With nonzero input area it vanishes iff $M_1(g)=0$.

**Topic:**
Inputs with known temporal moments

### Q3-387

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Derive the change in all three moments when a pure delay $D\ge0$ is added to the output and explain which moment detects delay first if the pulse area is zero.

**Correct Answer:**
Translation gives new moments $M_0,M_1+DM_0,M_2+2DM_1+D^2M_0$. At zero area the first moment is unchanged; for $D>0$ the second detects delay iff $M_1\ne0$.

**Topic:**
Inputs with known temporal moments

### Q3-388

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Let $M_0(g)=1$ and $M_1(g)=m$. Combine its output with a copy delayed by $D>0$ using real weights to retain unit DC gain and cancel the first moment. Derive the unique weights.

**Correct Answer:**
For weights $v,w$ require $v+w=1$ and $m(v+w)+Dw=0$. Thus $w=-m/D,v=1+m/D$. The delay supplies the independent second constraint.

**Topic:**
Inputs with known temporal moments

### Q3-389

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

For the causal impulse $g(t)=ae^{-at}$ on $t\ge0$, with $a>0$, and a positive unit-area pulse with centroid $c$, compute the output centroid and decide whether either $a$ or $c$ is individually identifiable from that observation when both are unknown.

**Correct Answer:**
Unit areas imply centroid $c+1/a$. One measured sum does not separate the pulse centroid and stage time constant; any admissible pair giving that sum has the same observation.

**Topic:**
Inputs with known temporal moments

### Q3-390

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Suppose a normalized nonnegative impulse has mean $m>0$. Bound its total mass after $H>m$ solely from these two facts. Show the bound is sharp as a supremum over ordinary nonnegative causal pulses.

**Correct Answer:**
Since $t\ge H$ in the tail, its mass is at most $m/H$. Narrow unit-area pulses centered just above zero and just above $H$ with weights matching mean $m$ approach this bound as both centers approach the endpoints.

**Topic:**
Inputs with known temporal moments

### Q3-391

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Derive the relation between $M_0,M_1,M_2$ and the first three right-side Taylor coefficients of the Laplace transform at zero real frequency. Justify differentiation.

**Correct Answer:**
On the nonnegative real axis the differentiated integrands are bounded by $t^j|g(t)|$. Dominated convergence gives $G(s)=M_0-sM_1+s^2M_2/2+o(s^2)$ as $s\downarrow0$.

**Topic:**
Inputs with known temporal moments

### Q3-392

**Question:**
Let $g$ be a real causal stable impulse response of a strictly proper system, with finite absolute moments through order two. Write $M_j(g)=\int_0^\infty t^j g(t)dt$; input pulses used below also have finite absolute moments through order two.

Do the first three temporal moments identify an arbitrary stable strictly proper rational transfer uniquely? Exhibit a rational perturbation invisible to those measurements.

**Correct Answer:**
Adding $\epsilon s^3/(s+1)^4$, $\epsilon\ne0$, preserves the first three Taylor coefficients at zero while changing the transfer. The perturbation is stable, strictly proper and has all required finite moments.

**Topic:**
Inputs with known temporal moments

### Q3-393

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Give necessary and sufficient conditions for the whole ellipse to be strictly Hurwitz. Explain why testing just the center is insufficient.

**Correct Answer:**
A monic real quadratic is Hurwitz iff both coefficients are positive. The separate minima over the ellipse are $d_0-D,k_0-K$. Both must be strictly positive; each is attained at an axial endpoint.

**Topic:**
Uncertain second-order denominator

### Q3-394

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Derive the least possible value over the ellipse of the constant coefficient after the pole shift $s=w-\alpha$ for prescribed $\alpha>0$.

**Correct Answer:**
The shifted constant is $k-\alpha d+\alpha^2$. Minimizing its linear part over the unit disk gives $k_0-\alpha d_0+\alpha^2-\sqrt{K^2+\alpha^2D^2}$ by Cauchy-Schwarz.

**Topic:**
Uncertain second-order denominator

### Q3-395

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Derive an exact criterion for every uncertain pole to satisfy $\Re s<-\alpha$. Explain why one physical point need not simultaneously be worst in both inequalities.

**Correct Answer:**
Shifted linear coefficient is $d-2\alpha$, with minimum $d_0-D-2\alpha$. The constant minimum is $k_0-\alpha d_0+\alpha^2-\sqrt{K^2+\alpha^2D^2}$. Both minima must be positive; robust conjunction checks them individually.

**Topic:**
Uncertain second-order denominator

### Q3-396

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Add a constant damper increment $u$ by replacing $d$ by $d+u$. Find the infimum nonnegative increment giving strict robust stability and whether it is attained. Assume $k_0>K$.

**Correct Answer:**
Need $u>D-d_0$ and $u\ge0$. The infimum is $\max(0,D-d_0)$; it is attained exactly if $d_0>D$.

**Topic:**
Uncertain second-order denominator

### Q3-397

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

If two ellipses are joined by taking the convex hull of their union and both original ellipses are strictly Hurwitz, is the hull strictly Hurwitz? Prove the answer.

**Correct Answer:**
Every hull point is a convex combination of positive coefficient pairs, hence still has positive $d,k$. This uses the exact quadratic criterion and need not generalize to arbitrary polynomial families.

**Topic:**
Uncertain second-order denominator

### Q3-398

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

If the center is Hurwitz, compute the supremal uniform dilation of both semiaxes preserving strict stability. State whether the critical dilated closed ellipse qualifies.

**Correct Answer:**
For dilation $r$ require $r<d_0/D$ and $r<k_0/K$. The supremum is their minimum; at equality at least one axial endpoint has a zero coefficient, so strictness fails.

**Topic:**
Uncertain second-order denominator

### Q3-399

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Can an imaginary-axis crossing at strictly positive frequency occur on the uncertain family when the entire ellipse lies in $d>0$? Distinguish an origin crossing.

**Correct Answer:**
Substitution $s=jw$ yields $dw=0$ and $k=w^2$. Strictly positive damping excludes nonzero $w$. An origin crossing remains possible exactly if the ellipse meets $k=0$.

**Topic:**
Uncertain second-order denominator

### Q3-400

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Derive the set of all possible sums of the two poles and prove that each intermediate value is achieved even under the coupled ellipse constraint.

**Correct Answer:**
By Vieta it is $[-d_0-D,-d_0+D]$. Taking $k=k_0$ and varying $d$ across its full axis realizes every value.

**Topic:**
Uncertain second-order denominator

### Q3-401

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Set $d_0=3$, $D=1/2$. Find the largest damping coefficient represented anywhere in the uncertainty ellipse.

**Correct Answer:**
The ellipse implies $d\le d_0+D=3.5$. At $k=k_0$ this endpoint is attained.

**Topic:**
Uncertain second-order denominator

### Q3-402

**Question:**
Consider the family $p(s)=s^2+ds+k$ where $(d,k)$ ranges over the closed ellipse $((d-d_0)/D)^2+((k-k_0)/K)^2\le1$ with $D,K>0$. All coefficients are real.

Prove that evaluating the constant coefficient of $p(w-\alpha)$ only at the four axial endpoints can overestimate its minimum for every $\alpha>0$. Quantify the overestimate.

**Correct Answer:**
Endpoint subtraction from its center is at most $\max(K,\alpha D)$, while the exact subtraction is $\sqrt{K^2+\alpha^2D^2}$. Their difference is strictly positive because both components are nonzero.

**Topic:**
Uncertain second-order denominator

### Q3-403

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

For the disk $|\delta|\le r<|q|$ derive the largest sensitivity magnitude and the unique perturbation attaining it when $r>0$.

**Correct Answer:**
The smallest denominator modulus is $|q|-r$ by the reverse triangle inequality. Equality requires $\delta=-rq/|q|$, giving maximum $1/(|q|-r)$.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-404

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

If uncertainty is restricted to real $\delta\in[-r,r]$, characterize when sensitivity can actually become singular. Explain why intersecting the complex uncertainty disk is insufficient.

**Correct Answer:**
Singularity requires $\delta=-q$ to be real and admissible, i.e. $\Im q=0$ and $|\Re q|\le r$. A nonzero imaginary return component cannot be removed by any real error.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-405

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

For real $\delta\in[-r,r]$ with $r\ge0$, derive the minimum possible denominator modulus for an arbitrary complex $q$.

**Correct Answer:**
Squaring gives $(\Re q+\delta)^2+(\Im q)^2$. Project $-\Re q$ onto the interval; the minimum modulus is $\sqrt{(\Im q)^2+\max(|\Re q|-r,0)^2}$.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-406

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

Under uncertainty restricted to the circle $|\delta|=r$ rather than its interior, can arbitrarily large radii guarantee that a singular point is attainable? Prove the exact criterion.

**Correct Answer:**
The only singular error is $-q$. It lies on the circle iff $r=|q|$, so larger radii do not attain it when the interior is excluded.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-407

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

A corrective bias phasor $c$ of fixed magnitude $b>0$ may be added before an adversarial disk error $|\delta|\le r$, with $r<|q|+b$. Choose $c$ to maximize the minimum return magnitude.

**Correct Answer:**
The post-correction margin is $\max(|q+c|-r,0)$. Since the best margin is positive, maximizing $|q+c|$ is necessary and sufficient, giving uniquely $c=bq/|q|$.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-408

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

For $r<|q|$ derive the exact circle traced by sensitivity as $\delta$ ranges over $|\delta|=r$. Find its center and radius in the complex plane.

**Correct Answer:**
Writing $w=1/(q+\delta)$ gives $|1-qw|=r|w|$. Completing the square gives center $\overline q/(|q|^2-r^2)$ and radius $r/(|q|^2-r^2)$.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-409

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

Prove that two independent complex disk errors of radii $r_1,r_2$ have exactly the same attainable sum as a single disk of radius $r_1+r_2$. Use this to give the singularity test.

**Correct Answer:**
Triangle inequality gives containment. Any desired sum inside the larger disk can be split in proportion to the two radii, or as zero if both vanish. Singularity is attainable iff $|q|\le r_1+r_2$.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-410

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

Let $q=x+jy$ and let the error vary over the rectangle $|\Re\delta|\le u,|\Im\delta|\le v$. Characterize precisely when every allowed sensitivity has magnitude at most $M>0$.

**Correct Answer:**
The nearest point to $-q$ in the rectangle is obtained by independent coordinate projections. Thus require $\max(|x|-u,0)^2+\max(|y|-v,0)^2\ge M^{-2}$, including equality.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-411

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

For a one-dimensional error $\delta=t e^{j\theta}$ with unrestricted real $t$, find the minimum distance from $q+\delta$ to zero and identify the real minimizer.

**Correct Answer:**
Rotate by $e^{-j\theta}$. The imaginary coordinate stays fixed; cancel the real coordinate with $t=-\Re(qe^{-j\theta})$. The residual is $|\Im(qe^{-j\theta})|$.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-412

**Question:**
At a fixed angular frequency write the nominal return difference as $q=1+L\ne0$. Additive loop uncertainty is a complex scalar $\delta$, giving perturbed sensitivity $1/(q+\delta)$. Each part specifies its uncertainty set.

With nominal return difference $q=1+j$, choose an additive error that makes the perturbed sensitivity equal to one.

**Correct Answer:**
Its denominator must equal one. Therefore $\delta=1-q=-j$, which indeed yields unit sensitivity.

**Topic:**
Return-difference uncertainty at a single frequency

### Q3-413

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

Derive the unique minimum-variance unbiased weight without a nonnegativity constraint. Explain why the denominator cannot vanish.

**Correct Answer:**
The variance is $(a+b-2c)w^2+2(c-b)w+b$. Its leading coefficient is the positive variance of $n_1-n_2$, so the minimizer is $(b-c)/(a+b-2c)$.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-414

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

Determine exactly when the unconstrained optimum uses a negative weight on one sensor. Give the constrained optimum if both weights must be nonnegative.

**Correct Answer:**
The optimum lies below zero iff $c>b$ and above one iff $c>a$. For a convex combination project the unconstrained optimum onto $[0,1]$, since the objective is a strictly convex quadratic.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-415

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

Compute the minimum achievable noise variance and compare it with using only either sensor, identifying the equality cases.

**Correct Answer:**
Completing the square gives $(ab-c^2)/(a+b-2c)$. The excesses for sensors one and two are $(a-c)^2/(a+b-2c)$ and $(b-c)^2/(a+b-2c)$. Equality requires the respective numerator zero.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-416

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

With equal sensor variances, does changing noise correlation alter the optimal weight or only the resulting variance? Prove the distinction.

**Correct Answer:**
For $a=b$ strict positive definiteness forces $c<a$. The optimum simplifies to $1/2$ and the fused variance becomes $(a+c)/2$. Only the latter changes.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-417

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

Suppose the weight is implemented with additive error $\epsilon$ about the unconstrained optimum. Derive the exact excess variance for every real error, not only to leading order.

**Correct Answer:**
Completing the quadratic around its minimizer gives excess $(a+b-2c)\epsilon^2$ exactly. Its first-order term vanishes because the nominal derivative is zero.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-418

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

Show that at the optimal weight the fused estimation error is uncorrelated with the sensor disagreement. Explain why this property characterizes the optimum uniquely.

**Correct Answer:**
The covariance is $w(a+b-2c)+c-b$, half the derivative of the variance. Its unique zero is the optimum because the disagreement variance is positive.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-419

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

A deterministic calibration offset $d\ne0$ affects only sensor one. Keeping the two weights constrained to sum to one, choose the weight minimizing total mean squared error including this offset.

**Correct Answer:**
The squared bias adds $w^2d^2$ to the noise variance. The unique minimum is $w=(b-c)/(a+b-2c+d^2)$. Unit sum of the sensor weights still passes the true signal with gain one.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-420

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

For $a=4,b=9,c=0$ the instruments are averaged with equal weights. Compute the variance of the estimate.

**Correct Answer:**
Each noise enters with weight $1/2$ and the covariance is zero. The variance is $(4+9)/4=13/4$.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-421

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

If both sensors acquire the same unknown additive bias, can any constant unity-sum fusion eliminate it identically for arbitrary $x$ and bias? Prove the answer.

**Correct Answer:**
The fused bias is $wd+(1-w)d=d$. Preserving the common true signal also preserves an indistinguishable common offset, so elimination is impossible.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-422

**Question:**
Two calibrated feedback sensors measure a common scalar $x$ as $y_i=x+n_i$. The noise is zero mean with covariance matrix $\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ positive definite. Form $\hat x=w y_1+(1-w)y_2$ with real constant $w$. An optimal weight minimizes the fused noise variance unless another cost is specified.

Close a stable discrete-time SISO loop whose transfer from additive sensor noise to true output is $H(z)$. For jointly temporally white sensor samples (all nonzero-lag cross-covariances vanish) with the stated covariance, derive the output-noise spectrum and show when the same constant weight minimizes it at each frequency.

**Correct Answer:**
White noise has constant fused spectral density $V(w)$, the quadratic variance. The output spectrum is $|H(e^{j\omega})|^2 V(w)$. At each nonzero gain the original unique variance minimizer applies; at zeros all weights tie.

**Topic:**
Designing convex sensor fusion for feedback

### Q3-423

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

Derive the minimal scalar recurrence satisfied by all sampled output trajectories. Include the exceptional periods at which its order drops.

**Correct Answer:**
The eigenvalues of the update are $\rho e^{\pm j\theta}$, $\rho=e^{-aT},\theta=\omega T$. The recurrence has polynomial $z^2-2\rho\cos\theta\,z+\rho^2$ unless $\sin\theta=0$; then $F=\rho\cos\theta I$ and one step suffices. Otherwise the two output rows are independent.

**Topic:**
Exact sampling of a rotating mode

### Q3-424

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

Find the sampling periods at which the two columns of the two-sample observation matrix are orthogonal and both nonzero.

**Correct Answer:**
The columns are $(1,\rho\cos\theta)^T,(0,-\rho\sin\theta)^T$. Their dot product vanishes with nonzero second column precisely at $\omega T=\pi/2+k\pi$ for nonnegative integer $k$.

**Topic:**
Exact sampling of a rotating mode

### Q3-425

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

Assuming $\sin(\omega T)\ne0$, design the two-tap formula recovering the initial second coordinate from $y[0],y[1]$. Prove uniqueness among linear reconstructors.

**Correct Answer:**
Solving the second observation gives $x_2(0)=(\rho\cos\theta\,y[0]-y[1])/(\rho\sin\theta)$. The two-row observation matrix is invertible, fixing the reconstruction weights.

**Topic:**
Exact sampling of a rotating mode

### Q3-426

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

With the exact full-state update matrix known at a given sampling period, can positive angular frequency be identified uniquely if no frequency band is supplied? Derive the entire ambiguity class for the full update.

**Correct Answer:**
Equality of rotations requires angles differing by $2\pi k$. Thus $\omega'= \omega+2\pi k/T>0$ gives precisely the indistinguishable frequencies; the update norm determines the decay independently.

**Topic:**
Exact sampling of a rotating mode

### Q3-427

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

Derive the spectral norm and determinant of the exact sampled update and recover $a$ from the determinant alone.

**Correct Answer:**
The update is a rotation times $e^{-aT}$, so its norm is $e^{-aT}$ and determinant $e^{-2aT}$. Taking the real logarithm gives $a=-\log(\det F)/(2T)$.

**Topic:**
Exact sampling of a rotating mode

### Q3-428

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

For forward Euler rather than exact sampling, characterize the step sizes that preserve bounded norm for every initial state, including the boundary that gives constant norm.

**Correct Answer:**
The update scales norm by $\sqrt{(1-aT)^2+\omega^2T^2}$. This is at most one exactly for $0<T\le 2a/(a^2+\omega^2)$. Equality gives an orthogonal update despite physical damping.

**Topic:**
Exact sampling of a rotating mode

### Q3-429

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

Add a held input with direction $e_1$. Derive a matrix expression for its exact sampled input column and prove it cannot vanish at any positive period when $a>0$.

**Correct Answer:**
Integration gives $B_d=A^{-1}(F-I)e_1$. Both factors are invertible: $\det A=a^2+\omega^2$ and every eigenvalue of $F$ has modulus below one. Therefore the column is nonzero.

**Topic:**
Exact sampling of a rotating mode

### Q3-430

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

For an initial state of Euclidean norm 6, sample at $T=(\log 2)/a$. Find the norm at the first sample.

**Correct Answer:**
The flow rotates the state and multiplies its norm by $e^{-aT}=1/2$. Its first sampled norm is 3.

**Topic:**
Exact sampling of a rotating mode

### Q3-431

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

Suppose the sample update is a negative scalar times the identity. Prove there is no real scalar continuous-time first-order generator whose sampled scalar output dynamics reproduce that multiplier.

**Correct Answer:**
Every real scalar generator produces $e^{\lambda T}>0$. A negative scalar results here from a half rotation, which a real one-state autonomous continuous model cannot realize.

**Topic:**
Exact sampling of a rotating mode

### Q3-432

**Question:**
The unforced system has $A=\left(\begin{smallmatrix}-a&-\omega\\\omega&-a\end{smallmatrix}\right)$, $a>0,\omega>0$, measured output $y=x_1$ and sampling period $T>0$.

Attach a linear output $c^Tx$ of unit sensor norm. For known nonzero initial state choose the sensor maximizing signed output at a specified physical time $t_0>0$.

**Correct Answer:**
The state is $v=e^{At_0}x_0\ne0$. The maximum is $\|v\|=e^{-at_0}\|x_0\|$ with unique sensor $c=v/\|v\|$ by Cauchy-Schwarz.

**Topic:**
Exact sampling of a rotating mode

### Q3-433

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

Derive the two-interval lifted update using two independently chosen held values. Identify which command has more endpoint authority and why.

**Correct Answer:**
Composition gives $x_{k+2}=p^2x_k+g(pu_k+u_{k+1})$. Since $0<p<1$ the later command has the larger coefficient, as the earlier contribution decays one extra period.

**Topic:**
Two-rate hold and a scalar plant

### Q3-434

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

From rest design a pair of held commands producing endpoint $X$ with zero sum of the two command values. Derive both signs for $X>0$.

**Correct Answer:**
Zero sum forces $u_1=-u_0$, so $X=g(p-1)u_0$. Thus $u_0=X/[g(p-1)]<0$ and $u_1=-u_0>0$. The nonzero coefficient ensures uniqueness.

**Topic:**
Two-rate hold and a scalar plant

### Q3-435

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

Starting at $x_0$ with each command bounded by $U>0$, characterize the exact two-step reachable interval, proving all interior points are attainable.

**Correct Answer:**
The disturbance part $g(pu_0+u_1)$ ranges over $[-g(p+1)U,g(p+1)U]$. Adding $p^2x_0$ shifts it. Equal commands spanning their common interval already fill the whole result.

**Topic:**
Two-rate hold and a scalar plant

### Q3-436

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

When only every other state is observed and two commands are always equal, can an experiment distinguish a two-interval hold from a single hold lasting $2T$ on this plant?

**Correct Answer:**
No. The lifted input coefficient is $g(1+p)=b(1-e^{-2aT})/a$ and the free multiplier is $e^{-2aT}$. Both representations coincide for all initial states and commands.

**Topic:**
Two-rate hold and a scalar plant

### Q3-437

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

From rest, apply $U$ for one hold interval and then zero forever. Compute the ratio of total output area after the switch to area during the initial hold, taking output $y=x$ and $U>0$.

**Correct Answer:**
The tail area is $bU(1-p)/a^2$. The hold area is $bU[aT-(1-p)]/a^2$. Division gives $(1-p)/(aT-1+p)$, with positive denominator since $1-e^{-aT}<aT$.

**Topic:**
Two-rate hold and a scalar plant

### Q3-438

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

For a bounded alternating hold $u_k=(-1)^k U$ derive the unique periodic steady sample trajectory and prove attraction from arbitrary initial state.

**Correct Answer:**
Substitution of $x_k=(-1)^k X$ gives $-X=pX+gU$, so $X=-gU/(1+p)$. Any difference from this solution evolves under $p$ and decays.

**Topic:**
Two-rate hold and a scalar plant

### Q3-439

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

For sampled feedback $u_k=-Kx_k$ find gains giving monotone decay to zero in magnitude with no sign reversals, allowing deadbeat convergence.

**Correct Answer:**
The multiplier is $p-gK$. Require $0\le p-gK<1$, hence $(p-1)/g<K\le p/g$. The right endpoint annihilates the sampled state after one step.

**Topic:**
Two-rate hold and a scalar plant

### Q3-440

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

Suppose $p=1/2$, $g=2$ and $x_k=4$. Choose a held command that makes $x_{k+1}=3$.

**Correct Answer:**
The one-step update gives $3=(1/2)4+2u_k$, so $u_k=1/2$.

**Topic:**
Two-rate hold and a scalar plant

### Q3-441

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

Show that zero-order-hold discretization preserves the static gain, and derive its relative error if the input column alone is replaced by the rectangle approximation $bT$.

**Correct Answer:**
The true DC gain is $g/(1-p)=b/a$. The approximation gives $bT/(1-p)$, a relative excess $aT/(1-e^{-aT})-1>0$.

**Topic:**
Two-rate hold and a scalar plant

### Q3-442

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

An unknown constant command is held forever, but only two successive noiseless samples and the known $a,b,T$ are available. Decide whether both that command and its limiting equilibrium are identifiable.

**Correct Answer:**
$u=(x_{k+1}-p x_k)/g$ uniquely since $g>0$. The constant-input equilibrium is $bu/a$. This conclusion needs no knowledge of earlier samples.

**Topic:**
Two-rate hold and a scalar plant

### Q3-443

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Derive its complete impulse sequence, including the direct term, and prove its signed sum vanishes.

**Correct Answer:**
Expansion gives $h_0=1$ and $h_k=(r-1)r^{k-1}$ for $k\ge1$. The absolutely convergent tail sums to $-1$, cancelling feedthrough.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-444

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Find the exact total squared impulse energy and explain how the sign of $r$ affects it.

**Correct Answer:**
Sum $1+(1-r)^2/(1-r^2)=2/(1+r)$. It decreases with $r$; a negative pole produces a larger energy than its positive counterpart of equal magnitude.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-445

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

For which $r$ is the resting unit-step output nonnegative at every sample and strictly decreasing until it first reaches zero or tends to zero?

**Correct Answer:**
The step response is $r^k$. This has the stated pattern exactly for $0\le r<1$, including the single jump to zero at $r=0$. Negative $r$ gives an immediate sign reversal.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-446

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Design $r$ such that the gain for a two-sided alternating input is a specified real $M>1$. Prove the design lies in the stability interval.

**Correct Answer:**
At $z=-1$ the gain is $2/(1+r)$. Thus $r=2/M-1$, which lies strictly between minus one and one for every finite $M>1$.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-447

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Determine whether a bounded two-sided constant input can be inferred uniquely from the steady output and whether a resting step amplitude can be inferred from its first sample. Resolve both decisions.

**Correct Answer:**
Every two-sided constant maps to zero because $H(1)=0$. For a resting step the direct term makes $y_0$ equal its amplitude. Distinct prehistories account for the different identifiability.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-448

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

With a resting unit ramp $u_k=k$ for $k\ge0$, derive the final output and prove convergence directly by a recurrence.

**Correct Answer:**
The difference input is one for $k\ge1$ and zero initially. Hence $y_0=0$, $y_k=(1-r^k)/(1-r)$ for $k\ge1$, converging to $1/(1-r)$.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-449

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Prove that a stable causal inverse is impossible even if it is allowed a finite pure reconstruction delay.

**Correct Answer:**
The delayed inverse must be $z^{-m}(1-rz^{-1})/(1-z^{-1})$. Its numerator is nonzero at $z=1$ because $r\ne1$. Any finite delay leaves the unit-circle pole uncancelled.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-450

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Derive the peak frequency gain on the unit circle and locate every maximizing frequency in one period.

**Correct Answer:**
With $c=\cos\omega$ the squared gain is $2(1-c)/(1+r^2-2rc)$. Its derivative is $-2(1-r)^2/(1+r^2-2rc)^2<0$. Thus the peak is $2/(1+r)$ at $\omega=\pi\bmod 2\pi$.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-451

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Derive the output variance for independent input samples of variance $\sigma^2$ and prove when that variance exceeds the input variance. Use the stationary two-sided response.

**Correct Answer:**
Off-diagonal products vanish after centering. Variance is $\sigma^2\sum h_k^2=2\sigma^2/(1+r)$, strictly above input variance when $\sigma^2>0$ since $r<1$, and equal when it is zero.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-452

**Question:**
Use the causal discrete filter $H(z)=(1-z^{-1})/(1-rz^{-1})$ for real $|r|<1$, with zero prehistory unless a two-sided input is explicitly specified.

Add a real constant direct path $d$ in parallel with $H$ so the new filter has a zero at a given real $z_0>1$. Derive the unique gain and decide whether it also preserves the old DC zero.

**Correct Answer:**
Cancellation requires $d=-(z_0-1)/(z_0-r)$ uniquely. This is nonzero, so at DC the modified filter has gain $d$ and cannot retain the old zero.

**Topic:**
Unilateral differences and unit-circle behavior

### Q3-453

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

Derive the complete strict stability region in the parameter plane and decide which segments of the coordinate axes it touches at finite points.

**Correct Answer:**
The cubic Hurwitz conditions reduce to $a>0,b>0,ab>1$. Approaching either axis forces the other coordinate to infinity; neither axis belongs to the finite closure.

**Topic:**
A two-parameter cubic

### Q3-454

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

Where $ab=1,a>0$, factor the polynomial and obtain the crossing frequency. Show the real root remains strictly stable there.

**Correct Answer:**
$p=(s+a)(s^2+b)$ gives $s=-a$ and $s=\pm j\sqrt b$. Since $b=1/a>0$ the crossing frequency is $1/\sqrt a$.

**Topic:**
A two-parameter cubic

### Q3-455

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

Choose nonnegative $a,b$ minimizing $a+b$ subject to $ab\ge 1+\epsilon$ with fixed $\epsilon>0$. Show the unique solution guarantees strict stability.

**Correct Answer:**
AM-GM yields $a+b\ge2\sqrt{1+\epsilon}$, attained only at $a=b=\sqrt{1+\epsilon}$. Positive coefficients and product above one give strict stability.

**Topic:**
A two-parameter cubic

### Q3-456

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

Is the strict stability region convex in the original coordinates? Justify the answer without sampling points.

**Correct Answer:**
In $a>0$ it is the strict epigraph of $1/a$, a convex function as its second derivative is $2/a^3>0$. Hence the region is convex.

**Topic:**
A two-parameter cubic

### Q3-457

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

For $a=3,b=4$ evaluate the characteristic polynomial at $s=-1$ and decide whether $-1$ is a pole.

**Correct Answer:**
Substitution gives $-1+3-4+1=-1$. Because this value is nonzero, $-1$ is not a pole.

**Topic:**
A two-parameter cubic

### Q3-458

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

If independent fabrication intervals are $a\in[A_-,A_+], b\in[B_-,B_+]$, find a necessary and sufficient robust Hurwitz test using as few corner checks as possible.

**Correct Answer:**
The lower-left corner must itself be stable. If $A_->0,B_->0,A_-B_->1$, both coefficients and their product only increase in the rectangle, proving sufficiency of this single corner.

**Topic:**
A two-parameter cubic

### Q3-459

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

For a prescribed real pole $-r$ with $r>0$, parameterize every stable pair $(a,b)$ having that pole. Prove no feasible pair is omitted.

**Correct Answer:**
Write $p=(s+r)(s^2+cs+1/r)$. Then $a=c+r,b=1/r+cr$. The quadratic is Hurwitz exactly when $c>0$, giving every possibility by exact factor division.

**Topic:**
A two-parameter cubic

### Q3-460

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

Show a reversal of coefficient order exchanges $a$ and $b$ without changing strict stability. Explain why the absence of zero roots matters.

**Correct Answer:**
The reversed polynomial is $s^3p(1/s)$, with each root replaced by its reciprocal. The real part of $1/z$ has the sign of the real part of $z$ for $z\ne0$. Unit constant term excludes zero.

**Topic:**
A two-parameter cubic

### Q3-461

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

Find the unique parameter pair producing a triple pole, and prove the pole is real.

**Correct Answer:**
Real coefficients require nonreal roots to have conjugates, so a triple root in a cubic is real. From $p=(s-r)^3$, $-r^3=1$ gives $r=-1$ and then $a=b=3$.

**Topic:**
A two-parameter cubic

### Q3-462

**Question:**
A closed-loop characteristic polynomial is $p(s)=s^3+a s^2+b s+1$ with real $a,b$. Strict stability means every root has negative real part.

For positive $a,b$ with $ab<1$ count right-half-plane poles and decide whether any is real.

**Correct Answer:**
The Routh first column is $1,a,(ab-1)/a,1$, giving two sign changes. Positive coefficients exclude positive real roots, so these two are a nonreal conjugate pair.

**Topic:**
A two-parameter cubic

### Q3-463

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Derive the period matrix from the flow and prove it is symmetric positive definite for any dwell time.

**Correct Answer:**
Put $U=I+ch E_{12}$. The flows are $e^{-h}U,e^{-h}U^T$, hence $M=e^{-2h}U^TU$. Invertibility of $U$ gives positive definiteness.

**Topic:**
Switched triangular flows

### Q3-464

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Find the exact product of the Floquet multipliers and determine whether both can exceed one simultaneously.

**Correct Answer:**
Each shear has determinant one, so $\det M=e^{-4h}<1$. Both multipliers are positive; hence they cannot both exceed one.

**Topic:**
Switched triangular flows

### Q3-465

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Derive the exact condition for exponential stability of the specified periodic switching and express it in terms of $\sinh h$.

**Correct Answer:**
The larger singular value of $U$ is $(\sqrt{4+c^2h^2}+ch)/2$. Requiring it below $e^h$ is equivalent to $ch<2\sinh h$. Exponential decay of period iterates extends over each bounded within-period flow.

**Topic:**
Switched triangular flows

### Q3-466

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Does strict stability of each frozen matrix imply stability of this periodic system? Produce a finite counterexample with a justified dwell time.

**Correct Answer:**
Both frozen matrices have eigenvalue $-1$. For $c=4,h=1$ one has $ch>2\sinh h$ since $2\sinh1<3$. Thus the largest period multiplier exceeds one.

**Topic:**
Switched triangular flows

### Q3-467

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Find exactly the couplings for which Euclidean squared norm is nonincreasing in each mode at every state.

**Correct Answer:**
In either mode the derivative matrix $A_i+A_i^T$ has eigenvalues $-2\pm c$. Negative semidefiniteness is equivalent to $0<c\le2$.

**Topic:**
Switched triangular flows

### Q3-468

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Prove that reversing the switching order leaves the period spectrum unchanged, but determine whether it leaves the actual period map unchanged.

**Correct Answer:**
The reverse uses $UU^T$ in place of $U^TU$, related by similarity through $U$. Their diagonal entries are interchanged and unequal since $ch>0$, so the maps differ.

**Topic:**
Switched triangular flows

### Q3-469

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

For a single interval under $A_1$ starting at $(0,1)^T$, find the second state component at the end of the interval.

**Correct Answer:**
The lower row gives $\dot x_2=-x_2$. Therefore $x_2(h)=e^{-h}$ independently of the upper-row coupling.

**Topic:**
Switched triangular flows

### Q3-470

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Decide whether the Euclidean norm gain over one period is identical for all unit initial directions. Justify your conclusion.

**Correct Answer:**
Uniform gain requires $M^TM$ scalar. Since $M$ is positive definite this would force $M$ scalar. Its off-diagonal entry $e^{-2h}ch$ is positive, refuting the claim.

**Topic:**
Switched triangular flows

### Q3-471

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

For a known $c,h$ choose a unit initial direction maximizing end-of-period state norm. Give the entire set of maximizers up to sign.

**Correct Answer:**
Let $d=ch$ and $\lambda=(2+d^2+d\sqrt{4+d^2})/2$. The unit vectors parallel to $(d,\lambda-1)^T$ are the top eigenvectors of $U^TU$. Positive definiteness and distinct eigenvalues make them the only maximizing directions.

**Topic:**
Switched triangular flows

### Q3-472

**Question:**
A switched system alternates between $A_1=\left(\begin{smallmatrix}-1&c\\0&-1\end{smallmatrix}\right)$ and $A_2=A_1^T$ with real $c>0$. One period applies $A_1$ for $h>0$ then $A_2$ for the same time. Use $\dot x=A_i x$.

Prove that for $c>2$ a unique positive critical dwell time separates unstable fast switching from stable slow switching.

**Correct Answer:**
$2\sinh h/h$ increases continuously from two to infinity: its derivative has sign $h\cosh h-\sinh h$, whose derivative is $h\sinh h>0$. Equality with $c$ occurs once, and stability requires the ratio to exceed $c$.

**Topic:**
Switched triangular flows

### Q3-473

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

For $b<a$ prove delay-independent exclusion of the entire closed right half-plane using a magnitude argument.

**Correct Answer:**
A root with nonnegative real part would satisfy $|s+a|\ge a>b\ge b|e^{-sT}|$, contradicting the equation. This holds at every delay.

**Topic:**
Scalar retarded feedback

### Q3-474

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

Decide whether the boundary $a=b$ admits any imaginary-axis root at finite delay. Explain why the crude magnitude inequality alone is insufficient.

**Correct Answer:**
Equality of magnitudes requires $s=0$ for a root on the axis. But $a+b>0$ there. All other imaginary points have $|s+a|>a$, so none is a root.

**Topic:**
Scalar retarded feedback

### Q3-475

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

For $b>a$ derive every positive imaginary crossing frequency and all delays giving it.

**Correct Answer:**
With $s=jw$ the magnitude gives $w=\sqrt{b^2-a^2}$. The phase conditions are $\cos wT=-a/b,\sin wT=w/b$, hence $T=[\arccos(-a/b)+2\pi k]/w$ for integers $k\ge0$.

**Topic:**
Scalar retarded feedback

### Q3-476

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

At a positive imaginary crossing derive the sign of $d\,\operatorname{Re}s/dT$ for the crossing pole as delay increases.

**Correct Answer:**
Differentiation gives $(ds/dT)^{-1}=1/(bse^{-sT})-T/s$. At $s=jw$ use $be^{-sT}=-s-a$; its real part becomes $1/(w^2+a^2)>0$. A nonzero complex number and its reciprocal have the same real-part sign.

**Topic:**
Scalar retarded feedback

### Q3-477

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

For fixed $b>a$ characterize the full stability interval in delay. You may use continuity of roots and constancy of the number of unstable roots between crossings.

**Correct Answer:**
At zero delay the root is $-a-b$. Right-half-plane roots remain bounded by $|s+a|\le b$. The first crossing is $T_*=\arccos(-a/b)/\sqrt{b^2-a^2}$; all crossings point outward by implicit differentiation. Thus $0\le T<T_*$ exactly.

**Topic:**
Scalar retarded feedback

### Q3-478

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

For $b>a$, compute the spacing in delay between consecutive crossings by the positive-imaginary pole, and derive its asymptotic behavior as $b\downarrow a$ at fixed $a$.

**Correct Answer:**
The spacing is $2\pi/\sqrt{b^2-a^2}$, asymptotic to $2\pi/\sqrt{2a(b-a)}$ by factoring the difference of squares.

**Topic:**
Scalar retarded feedback

### Q3-479

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

Can a positive real root occur even at a delay for which the system is unstable? Prove the answer and interpret the type of instability.

**Correct Answer:**
For real $s\ge0$, all terms are positive. Hence instability, if present, is due to nonreal conjugate roots, and a real crossing through zero is impossible.

**Topic:**
Scalar retarded feedback

### Q3-480

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

Let $a=2,b=3$. At zero delay find the time constant of the free exponential mode.

**Correct Answer:**
With $T=0$ the mode solves $s+5=0$. Its time constant is $1/5$.

**Topic:**
Scalar retarded feedback

### Q3-481

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

Given a desired real pole $-r$ and a fixed positive $T$, design a positive gain $b$ that places it exactly, or prove infeasibility.

**Correct Answer:**
Substitution forces $b=(r-a)e^{-rT}$. This is positive exactly when $r>a$; the nonzero exponential gives unique placement whenever feasible.

**Topic:**
Scalar retarded feedback

### Q3-482

**Question:**
A scalar delay system has characteristic equation $s+a+b e^{-sT}=0$ with $a>0,b>0,T\ge0$. Strict stability refers to roots in the open left half-plane.

Prove that changing the time unit reduces the stability geometry to two dimensionless parameters and derive the inverse transformation for physical poles.

**Correct Answer:**
Set $z=s/a,\beta=b/a,\theta=aT$. The normalized equation is $z+1+\beta e^{-\theta z}=0$ and physical roots are $s=az$. Positive $a$ preserves the half-plane sign.

**Topic:**
Scalar retarded feedback

### Q3-483

**Question:**
Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.

Prove that exact magnitude measurements over the entire frequency axis cannot identify $a$. Determine whether adding one unwrapped phase measurement at a fixed $\omega_0>0$ resolves the ambiguity.

**Correct Answer:**
The multiplier has unit modulus and phase $-2\arctan(\omega/a)$ on the branch zero at DC. At fixed positive frequency this phase increases strictly from $-\pi$ to zero as $a$ increases, giving unique recovery from the phase difference.

**Topic:**
Rational all-pass ambiguity

### Q3-484

**Question:**
Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.

Derive the difference of the group delays of $H_a$ and $G$ at every finite frequency and compute its integral over the positive axis. Define group delay as minus the unwrapped phase derivative.

**Correct Answer:**
Differentiating the factor phase gives $2a/(a^2+\omega^2)$. Integration from zero to infinity gives $2[\arctan(\omega/a)]_0^\infty=\pi$ independently of $a$.

**Topic:**
Rational all-pass ambiguity

### Q3-485

**Question:**
Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.

Can any stable causal proper rational postfilter recover the output of $G$ exactly from the output of $H_a$ for every input? Prove your conclusion even when a stable factor cancels in the given product.

**Correct Answer:**
Equality forces the postfilter to equal $G/H_a=(a+s)/(a-s)$ as a rational identity. Its pole at $a$ survives for every $a>0$. Stable cancellations within the original product cannot change this forced ratio.

**Topic:**
Rational all-pass ambiguity

### Q3-486

**Question:**
Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.

Classify the values of $a$ at which the minimal order of $H_a$ changes and give the order in each case. Distinguish pole coincidence from actual cancellation.

**Correct Answer:**
Its denominator is $(s+3)^2(s+a)$. The only stable numerator zero is $-2$, cancelling exactly when $a=2$. Thus the order is two there and three elsewhere; at $a=3$ poles coincide without cancellation.

**Topic:**
Rational all-pass ambiguity

### Q3-487

**Question:**
Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.

Compute the DC gain of $H_a$ for any allowed $a$ and explain why it is independent of $a$.

**Correct Answer:**
The extra factor at DC is $a/a=1$, leaving $G(0)=2/9$.

**Topic:**
Rational all-pass ambiguity

### Q3-488

**Question:**
Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.

Derive the reduced denominator of the command map using a polynomial greatest common divisor. Prove that cross-cancellation can occur even when each component is individually coprime.

**Correct Answer:**
The denominator before reduction is $DB+NA$ and numerator $NB$. Divide both by their monic gcd. Taking $P=(s+2)/(s+1)^2,M=1/(s+2)$ yields common factor $s+2$ in numerator and denominator, establishing possibility.

**Topic:**
Coprime factors and hidden dynamics

### Q3-489

**Question:**
Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.

In the special case $M=1$, prove that feedback preserves all finite plant zeros with their multiplicities. Identify the polynomial fact that rules out exceptions.

**Correct Answer:**
The new numerator is $N$; $\gcd(N,D+N)=\gcd(N,D)=1$ by subtraction. Thus there is no reduction and the zeros, including their multiplicities, survive.

**Topic:**
Coprime factors and hidden dynamics

### Q3-490

**Question:**
Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.

Suppose instead the sensor is constant $m$. For a prescribed finite real $p$, determine every real $m$ that places a pole of the command map at $p$, including the case $N(p)=0$.

**Correct Answer:**
If $N(p)\ne0$, the unique choice is $-D(p)/N(p)$, with nonzero numerator at that location. If $N(p)=0$, coprimeness forces $D(p)\ne0$, so no finite gain works.

**Topic:**
Coprime factors and hidden dynamics

### Q3-491

**Question:**
Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.

If a second constant sensor gain gives exactly the same command transfer as a first gain, must the two gains coincide? Prove the statement under the given assumptions.

**Correct Answer:**
Equating $N/(D+m_1N)$ and $N/(D+m_2N)$ gives $(m_1-m_2)N^2=0$. A nonzero polynomial has a nonzero square, so the gains coincide regardless of isolated plant zeros.

**Topic:**
Coprime factors and hidden dynamics

### Q3-492

**Question:**
Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.

With the sensor retained, derive the transfer from additive sensor noise to the plant input when noise is added after the sensor and $r=0$. State its high-frequency limit.

**Correct Answer:**
With $u=-My-n$ and $y=Pu$, $u/n=-1/(1+MP)=-DB/(DB+NA)$. Strict properness of $P$ and properness of $M$ force the limit to be $-1$.

**Topic:**
Coprime factors and hidden dynamics

### Q3-493

**Question:**
Two independent filters have transfers $G_1(s)=1/(s+a)$ and $G_2(s)=1/(s+b)$ with $0<a<b$. Their inputs are identical; both start at rest.

Design unique constant signed output weights for a summed transfer with zero DC gain and leading high-frequency coefficient one in $1/s$.

**Correct Answer:**
For weights $v,w$ the constraints are $v/a+w/b=0$ and $v+w=1$. Their determinant is nonzero since $a\ne b$, giving $v=-a/(b-a),w=b/(b-a)$.

**Topic:**
Parallel poles and residues

### Q3-494

**Question:**
Two independent filters have transfers $G_1(s)=1/(s+a)$ and $G_2(s)=1/(s+b)$ with $0<a<b$. Their inputs are identical; both start at rest.

For the output $G_1-kG_2$, find all real $k$ producing a strictly positive finite zero and prove exclusion of the endpoint cases.

**Correct Answer:**
The numerator is $(1-k)s+b-ka$. A positive root requires $1<k<b/a$. At one the numerator is constant; at $b/a$ the zero is at the origin. Neither endpoint qualifies.

**Topic:**
Parallel poles and residues

### Q3-495

**Question:**
Two independent filters have transfers $G_1(s)=1/(s+a)$ and $G_2(s)=1/(s+b)$ with $0<a<b$. Their inputs are identical; both start at rest.

Prove that $(G_1-G_2)/(b-a)$ has a finite limit as $b\downarrow a$ both as a transfer and as an impulse response at each fixed positive time. Derive both limits.

**Correct Answer:**
The rational quotient is $1/[(s+a)(s+b)]$ and tends to $1/(s+a)^2$ away from the pole. Its impulse response is the divided difference $(e^{-at}-e^{-bt})/(b-a)$, whose limit is $te^{-at}$ by differentiation.

**Topic:**
Parallel poles and residues

### Q3-496

**Question:**
Two independent filters have transfers $G_1(s)=1/(s+a)$ and $G_2(s)=1/(s+b)$ with $0<a<b$. Their inputs are identical; both start at rest.

Find the time of the unique positive maximum of the impulse response of $G_1-G_2$ and prove no endpoint attains it.

**Correct Answer:**
Its derivative vanishes at $t=\log(b/a)/(b-a)$. The derivative changes from positive to negative because $be^{-(b-a)t}$ decreases through $a$. The response is zero at time zero and tends to zero at infinity.

**Topic:**
Parallel poles and residues

### Q3-497

**Question:**
Two independent filters have transfers $G_1(s)=1/(s+a)$ and $G_2(s)=1/(s+b)$ with $0<a<b$. Their inputs are identical; both start at rest.

Prove that no nontrivial constant weighted sum of the two impulse responses vanishes throughout an interval of positive length contained in $t>0$; explain why equality of the decay rates would invalidate the proof.

**Correct Answer:**
Factoring out $e^{-at}$ leaves $v+we^{-(b-a)t}$. A constant plus a strictly monotone exponential cannot be identically zero unless $w=v=0$. If $b=a$, the choice $v=-w\ne0$ instead vanishes identically.

**Topic:**
Parallel poles and residues

### Q3-498

**Question:**
With $T>0$, a causal echo path has transfer $P(s)=1+\gamma e^{-sT}$ for real $\gamma$. Interpret impulse responses as signed measures; BIBO stability requires finite total absolute mass.

Determine all real echo gains for which an exact causal BIBO-stable inverse exists. Prove necessity directly from the impulse coefficients.

**Correct Answer:**
Matching the direct impulse requires coefficient one at time zero; induction forces $(-\gamma)^k$ at $kT$ and no intervening support. Its total variation is finite exactly for $|\gamma|<1$. The resulting geometric impulse train then convolves with the plant to a unit impulse.

**Topic:**
Delay superposition and inversion

### Q3-499

**Question:**
With $T>0$, a causal echo path has transfer $P(s)=1+\gamma e^{-sT}$ for real $\gamma$. Interpret impulse responses as signed measures; BIBO stability requires finite total absolute mass.

Derive the exact smallest possible magnitude over all real frequencies, and specify the frequencies attaining it for $\gamma>0$ and $\gamma<0$.

**Correct Answer:**
The squared gain is $1+\gamma^2+2\gamma\cos(\omega T)$. Its minimum magnitude is $|1-|\gamma||$. It occurs at odd multiples of $\pi/T$ for positive gain and even multiples for negative gain.

**Topic:**
Delay superposition and inversion

### Q3-500

**Question:**
With $T>0$, a causal echo path has transfer $P(s)=1+\gamma e^{-sT}$ for real $\gamma$. Interpret impulse responses as signed measures; BIBO stability requires finite total absolute mass.

With $\gamma=-1$, derive the leading low-frequency error when the operator $P/T$ approximates the time derivative; give the first nonzero term of $P/T-s$ near the origin.

**Correct Answer:**
Taylor expansion of $e^{-sT}$ gives $(1-e^{-sT})/T=s-Ts^2/2+O(s^3)$. Thus the first error term is $-Ts^2/2$ and DC offsets vanish exactly.

**Topic:**
Delay superposition and inversion

### Q3-501

**Question:**
With $T>0$, a causal echo path has transfer $P(s)=1+\gamma e^{-sT}$ for real $\gamma$. Interpret impulse responses as signed measures; BIBO stability requires finite total absolute mass.

For $\gamma=1$ and zero prehistory, can a nonzero bounded input produce output identically zero at all nonnegative times? Reconcile the answer with a frequency notch.

**Correct Answer:**
On the first interval $y=u$ forces zero input. Induction on intervals of length $T$ forces it everywhere. A sinusoid at a notch cancels in a two-sided steady-state experiment, which supplies its own delayed prehistory.

**Topic:**
Delay superposition and inversion

### Q3-502

**Question:**
With $T>0$, a causal echo path has transfer $P(s)=1+\gamma e^{-sT}$ for real $\gamma$. Interpret impulse responses as signed measures; BIBO stability requires finite total absolute mass.

Design the unique finite compensator $F=\sum_{k=0}^{m}f_ke^{-ksT}$ for a fixed integer $m\ge1$ making $PF$ a direct unit path with no echoes at $T$ through $mT$. Derive the residual echo.

**Correct Answer:**
Coefficient matching gives $f_0=1$ and $f_k=-\gamma f_{k-1}$, hence $f_k=(-\gamma)^k$. Only the last delayed tap remains, of gain $\gamma(-\gamma)^m$ at $(m+1)T$. The triangular recurrence establishes uniqueness.

**Topic:**
Delay superposition and inversion

### Q3-503

**Question:**
A Smith predictor for the stable plant $P_\tau(s)=e^{-\tau s}/(s+1)$ uses controller $C(s)=3$, nominal delay $\hat\tau=0$, and effective return transfer $P_\tau+P_0-P_{\hat\tau}$. For $\tau\ge0$, find the first delay at which the closed loop loses exponential stability. Determine the crossing direction and justify that no earlier instability occurs. Next interchange the actual and nominal delays: the plant delay is zero and the predictor assumes $\hat\tau=\tau$. Does a finite delay margin still exist? All delay elements are retarded and the component models have no unstable hidden modes.

**Correct Answer:**
The characteristic equation is $s+1+3e^{-\tau s}=0$. At $s=j\omega$ it requires $\omega=\sqrt8$ and $\omega\tau=\arccos(-1/3)+2\pi k$. Thus the first boundary is $\tau_*=\arccos(-1/3)/\sqrt8$. At zero delay the pole is $-4$. In the closed right half-plane every candidate root satisfies $|s+1|\le3$, so no unstable root can arrive from infinity. The root count stays zero until the first axis crossing; zero is never a root. Implicit differentiation gives $(ds/d\tau)^{-1}=-1/[s(s+1)]-\tau/s$, whose real part at the crossing is $1/(1+\omega^2)>0$. The conjugate pair crosses to the right. Interchanging the delays gives the effective return transfer $(2-e^{-\tau s})/(s+1)$ and characteristic equation $s+7=3e^{-\tau s}$. For $\Re s\ge0$ the left modulus is at least seven and the right at most three. For each fixed finite delay the retarded loop is exponentially stable, so the reversed mismatch has infinite delay margin.

**Topic:**
Smith predictor with delay mismatch

### Q3-504

**Question:**
Two possible plants are $P_1(s)=1/(s-1)$ and $P_2(s)=(s-1)/(s+2)^2$. Each uses scalar unity negative feedback with the same PI controller $C(s)=k_p+k_i/s$, where $k_p,k_i$ are real and $k_i\ne0$. Is there any pair that internally stabilizes both? Use the unreduced characteristic polynomials and give a necessary-condition certificate.

**Correct Answer:**
No. The first polynomial is $s^2+(k_p-1)s+k_i$, so stability requires $k_i>0$. The second is $s(s+2)^2+(k_ps+k_i)(s-1)$, a monic cubic with constant coefficient $-k_i$. A real monic Hurwitz polynomial has positive constant coefficient, so the second requires $k_i<0$. No shared gains meet both conditions.

**Topic:**
Simultaneous stabilization with a shared PI controller

### Q3-505

**Question:**
A plant obeys $\dot x_1=x_2+u,\ \dot x_2=-x_1-2x_2,\ y=u-2x_1-4x_2$. For fixed $\omega>0$, seek real sinusoidal steady-state signals $x,u$ at that frequency giving $y(t)=\cos(\omega t)$. Derive the unique input phasor $U$ where feasible, using $\cos(\omega t)=\Re e^{j\omega t}$, and determine all infeasible frequencies. The actuator has no amplitude limit.

**Correct Answer:**
Writing $D=(s+1)^2$ gives $X_1/U=(s+2)/D$ and $X_2/U=-1/D$. The output map is therefore $(s^2+1)/D$. For $\omega>0$ with $\omega\ne1$ the unique input phasor is $U=(1+j\omega)^2/(1-\omega^2)$. The state resolvent exists for every such frequency. At $\omega=1$ it still exists, but the output phasor is zero for every input phasor. No sustained free sinusoid is available because both plant poles are $-1$. Thus $\omega=1$ is the only infeasible positive frequency.

**Topic:**
Output regulation at a resonant forcing frequency

### Q3-506

**Question:**
A scalar unstable plant obeys $\dot x=ax+u$ with $a>0$ and measurable input $|u(t)|\le U$, $U>0$. For arbitrary real $x_0=x(0)$ determine the minimum time to reach zero exactly, taking the time as $+\infty$ if impossible. Prove optimality and settle the boundary $|x_0|=U/a$.

**Correct Answer:**
At a finite hitting time $T$, variation of constants gives $x_0=-\int_0^T e^{-at}u(t)\,dt$, hence $|x_0|\le U(1-e^{-aT})/a<U/a$. For $0<|x_0|<U/a$ equality is attained by $u=-U\,\operatorname{sgn}x_0$, giving $T_{\min}=-a^{-1}\log(1-a|x_0|/U)$. At $x_0=0$ the time is zero. For $|x_0|\ge U/a$ no finite time suffices, including equality.

**Topic:**
Time-optimal control with an unstable mode

### Q3-507

**Question:**
An unstable scalar sampled plant satisfies $x_{k+1}=2x_k+w_k$ with process-noise variance one. An exact measurement of $x_k$ is available independently each step with probability $p$ and is otherwise absent. Noises are zero mean and independent across steps and of arrivals. Immediately after each successful measurement the estimation-error variance is zero; each prediction updates variance by $P\mapsto4P+1$. For $0<p\le1$ derive the stationary mean posterior variance, including the possibility of an infinite mean despite an almost surely finite posterior variance.

**Correct Answer:**
The number $J$ of consecutive missed measurements up to and including the current step has stationary probabilities $p(1-p)^j$, $j\ge0$. It is finite almost surely, and $P=(4^J-1)/3$. Its mean is finite exactly when $4(1-p)<1$. In that case $\mathbb E P=(1-p)/(4p-3)$, which also gives zero at $p=1$. For $0<p\le3/4$ the mean diverges, including the boundary.

**Topic:**
Random sensor dropout and observer covariance

### Q3-508

**Question:**
A continuous plant obeys $\dot x_1=u_1,\ \dot x_2=x_1+u_2$ on $[0,1]$, starting at zero. Its terminal sensor must report $x_2(1)-x_1(1)=1$. Find the unique minimum-energy real input pair in $L^2[0,1]$, up to equality almost everywhere, and its terminal state. Energy is $\int_0^1(u_1^2+u_2^2)\,dt$.

**Correct Answer:**
Integration gives the sensor functional $\int_0^1[-t u_1(t)+u_2(t)]\,dt$. Its representing vector $(-t,1)$ has squared norm $4/3$. Equality in Cauchy-Schwarz gives $u_1=-3t/4,\ u_2=3/4$, uniquely, with energy $3/4$. Integrating yields $x_1(1)=-3/8$ and $x_2(1)=5/8$, satisfying the specified difference.

**Topic:**
Two-input reachability after a sensor-imposed terminal constraint

### Q3-509

**Question:**
A two-input, two-output plant has transfer matrix $P(s)=(s+2)^{-1}\begin{pmatrix}s+1&2\\2&s+1\end{pmatrix}$. For stable proper feedforward $u=F(s)r$ with scalar $r$, find every real unit vector $v$ for which $P(s)F(s)=v/(s+3)$ is realized exactly. Give the unique $F$ for each feasible $v$ and prove necessity at the unstable transmission zero.

**Correct Answer:**
In the symmetric and antisymmetric directions the scalar channels are $(s+3)/(s+2)$ and $(s-1)/(s+2)$. At $s=1$ the antisymmetric output must vanish for stable $F$, forcing the antisymmetric component of $v$ to be zero. Thus $v=\pm(1,1)^T/\sqrt2$. For either choice $F=v(s+2)/(s+3)^2$ is stable and proper and realizes the target. Rational invertibility away from the isolated zeros fixes $F$ uniquely as a transfer column.

**Topic:**
A finite unstable zero in a square multivariable plant

### Q3-510

**Question:**
A unit-mass servo satisfies $\ddot x+d\dot x+kx=\varphi(x)$ with $d,k>0$. The static nonlinearity is locally Lipschitz, $\varphi(0)=0$, and $0\le x\varphi(x)\le Lx^2$ for every $x$, with $L\ge0$. Find all $L$ guaranteeing global asymptotic stability of the origin for every allowed nonlinearity. Prove sufficiency with a storage function and necessity with a single allowed linear law.

**Correct Answer:**
The range is $0\le L<k$. Let $V=\dot x^2/2+kx^2/2-\int_0^x\varphi(\xi)d\xi$. The integral lies between zero and $Lx^2/2$ for either sign of $x$, so $V$ is positive definite and radially unbounded for $L<k$. Its derivative is $-d\dot x^2$. A trajectory remaining in $\dot x=0$ needs $kx=\varphi(x)$, forcing $x=0$. Compact sublevels and invariance give global asymptotic stability. For any $L\ge k$, the allowed law $\varphi(x)=kx$ leaves a line of equilibria.

**Topic:**
Sector-bounded feedback with a sharp absolute stability threshold

### Q3-511

**Question:**
A plant $\dot x=ax+u$, $a>0$, uses the sampled control $u(t)=-Kx(t_k)$ held until $t_{k+1}$. Choose $K$ so a nominal interval $T>0$ gives a zero one-step multiplier. Actual intervals may independently take any value in $[T-\delta,T+\delta]$, $0\le\delta<T$. Determine the exact condition on $\delta$ for uniform exponential stability over all interval sequences. Show necessity as well as sufficiency.

**Correct Answer:**
At interval $h$, the multiplier is $m(h)=e^{ah}-K(e^{ah}-1)/a$. The nominal choice is $K=ae^{aT}/(e^{aT}-1)$, giving $m(h)=(e^{aT}-e^{ah})/(e^{aT}-1)$. The largest modulus occurs at $T+\delta$ since $e^{a\delta}-1\ge1-e^{-a\delta}$. Strict contraction is equivalent to $\delta<a^{-1}\log(2-e^{-aT})$. The multiplier bound implies decay uniform in physical time because intervals have a finite upper bound and within-interval gains are bounded. Repeating the longest interval rules out decay at or beyond equality.

**Topic:**
Sampling jitter under deadbeat feedback

### Q3-512

**Question:**
For the double integrator $\dot x_1=x_2,\ \dot x_2=u$, consider the infinite-horizon cost $\int_0^\infty(q_1x_1^2+q_2x_2^2+u^2)\,dt$, with $q_1>0,q_2\ge0$. Given $k_1,k_2>0$, determine exactly which gains $u=-k_1x_1-k_2x_2$ are optimal for a cost of this form. Recover the weights and verify that the Riccati solution is stabilizing.

**Correct Answer:**
With $P=\begin{pmatrix}p&k_1\\k_1&k_2\end{pmatrix}$, the stationarity condition is $B^TP=(k_1,k_2)$. The three independent continuous Riccati equations force $q_1=k_1^2,\ p=k_1k_2,\ q_2=k_2^2-2k_1$. Thus feasibility is exactly $k_2^2\ge2k_1$. Then $\det P=k_1(k_2^2-k_1)>0$ and $P$ is positive definite. The closed-loop polynomial $s^2+k_2s+k_1$ is Hurwitz; the plant is controllable and the positive position penalty detects both modes, so this stabilizing Riccati solution yields the optimum.

**Topic:**
Inverse optimality of a state-feedback gain

### Q3-513

**Question:**
A sampled actuator path is a one-step delay. A measured disturbance $d_k$ adds directly to the output, giving $y_k=u_{k-1}+d_k$. The feedforward law is $u_k=f_0d_k+f_1d_{k-1}$ with real constant taps. At a prescribed $0<\theta<\pi$, design taps that cancel every two-sided sinusoidal disturbance at frequency $\theta$, regardless of phase. With the taps fixed, compute the leading amplitude ratio $|Y/D|$ at frequency $\theta+\epsilon$ as $\epsilon\to0$.

**Correct Answer:**
With $z=e^{j\omega}$ the residual is $1+f_0z^{-1}+f_1z^{-2}$. Exact cancellation and real taps force the monic numerator to have conjugate roots $e^{\pm j\theta}$, so $f_0=-2\cos\theta,\ f_1=1$. The residual on the unit circle is $2e^{-j\omega}(\cos\omega-\cos\theta)$. Hence $|Y/D|=2\sin\theta\,|\epsilon|+O(\epsilon^2)$.

**Topic:**
Harmonic disturbance cancellation with a causal FIR compensator

### Q3-514

**Question:**
For the stable closed-loop state matrix $A=\begin{pmatrix}-1&c\\0&-1\end{pmatrix}$ with $c>0$, let $G(t)=\max_{\|x(0)\|_2=1}\|e^{At}x(0)\|_2$ for $t\ge0$. Determine the global maximizing time and peak gain, including the regime with no transient amplification. Establish uniqueness of the maximizing time.

**Correct Answer:**
The exponential is $e^{-t}\begin{pmatrix}1&ct\\0&1\end{pmatrix}$. Its largest singular value gives $\log G=-t+\operatorname{arsinh}(ct/2)$, whose derivative is $-1+c/\sqrt{4+c^2t^2}$ and decreases strictly for $t>0$. For $c\le2$ the unique maximum is $G(0)=1$. For $c>2$ the unique time is $t_*=\sqrt{c^2-4}/c$, and $G(t_*)=e^{-t_*}(c+\sqrt{c^2-4})/2$.

**Topic:**
A nonnormal closed loop with an exact transient peak

### Q3-515

**Question:**
A causal real three-tap sensor has $H(z)=a+bz^{-1}+cz^{-2}$, with $a>0$. A plot of squared gain (dimensionless) versus normalized frequency $\omega$ (radians/sample) has exact values $0,20,16$ at $0,\pi/2,\pi$, respectively. With a unit impulse at sample zero and zero prehistory, the cumulative output through sample one is strictly negative. Determine whether the trace and the cumulative-output observation can both come from this sensor. Classify all taps allowed by the trace alone before testing the sign observation.

**Correct Answer:**
The DC null gives $a+c=-b$. At Nyquist the squared gain is $4b^2=16$, so $b=\pm2$. At quadrature $(a-c)^2+b^2=20$, hence $a-c=\pm4$. Solving the sum and difference with $a>0$ leaves $(a,b,c)=(1,2,-3)$ or $(3,-2,-1)$. The cumulative output is $a+b=-c<0$, forcing $c>0$. Together with $a>0$ this would give $a+c=2$ and $|a-c|<2$, contradicting the quadrature data. Thus the observations are incompatible and no taps can be reconstructed.

**Topic:**
Phase ambiguity and feasibility of finite impulse response sensor data

### Q3-516

**Question:**
A scalar sensor records $y_k=u+v k+w k(k-1)/2$ in volts at integer seconds $k=0,\ldots,5$. The model is the free output of a discrete triple integrator. Exactly one reading was altered by a nonzero additive error. The plot of measured voltage versus time passes through the exact ordinates $(2,1,3,13,16,27)$ in chronological order. Recover the initial coefficients and the corrupted index and error, proving that the fault is uniquely isolable even if its magnitude and sign are unrestricted.

**Correct Answer:**
The first three points interpolate $u=2,v=-1,w=3$. They predict $2,1,3,8,16,27$, so index 3 has an additive error of $5$ volts. Two admissible polynomials would agree with the measured sequence except at at most two indices between them, hence would agree at four or more distinct times. A nonzero polynomial of degree at most two has at most two distinct roots. The polynomials therefore coincide, and their unique discrepancy from the measurements identifies the fault.

**Topic:**
Fault isolation from redundant free-response samples

### Q3-517

**Question:**
A zero-state discrete plant has $y_k=u_k-2u_{k-1}$, with $u_{-1}=0$. A command shaper may choose arbitrary real $u_0,\ldots,u_{N-1}$ and must set $u_k=0$ thereafter, where $N\ge1$. Desired output is a unit impulse at zero. Find the smallest possible peak absolute tracking error over all $k\ge0$ and characterize every shaper attaining it. Prove both the lower bound and realizability under the terminal constraint.

**Correct Answer:**
Write $e_k=y_k-\delta_{k0}$. Telescoping gives $\sum_{k=0}^N2^{-k}y_k=0$, hence the weighted error sum is $-1$. Positivity of every weight implies $\|e\|_\infty\ge m=(2-2^{-N})^{-1}$ with equality only for $e_k=-m$ throughout $0\le k\le N$. Set $u_k=2u_{k-1}+\delta_{k0}-m$ through index $N-1$. Extending the same recursion one more step gives $2^{-N}u_N=\sum_{k=0}^N2^{-k}(\delta_{k0}-m)=0$. Thus the imposed termination realizes the required last error and all later errors vanish. The recursion also proves uniqueness.

**Topic:**
Sharp finite-duration tracking limit at a nonminimum-phase zero

### Q3-518

**Question:**
A stable continuous-time two-state real plant has propagator $F(t)=e^{At}$. In a calibration with $x(0)=(1,0)^T$, an exact state-plane trace (both axes dimensionless, time in seconds) is at $(0,2)$ at $t=1$ and $(-1/4,0)$ at $t=2$. Find every real matrix $A$ consistent with these observations. Does knowing that the initial vertical velocity is positive select a unique generator? Justify completeness without assuming normality.

**Correct Answer:**
The semigroup law fixes both columns of $F(1)$ as $(0,2)^T$ and $(-1/8,0)^T$. Thus $F(1)=J/2$ with $J^2=-I$. Any generator commutes with $J$. Since $e_1,Je_1$ form a basis, specifying $Ae_1=a e_1+bJe_1$ forces $AJe_1=aJe_1-be_1$, so $A=aI+bJ$. Exponentiating gives $e^a(\cos b\,I+\sin b\,J)=J/2$, whence $a=-\log2$ and $b=\pi/2+2\pi n$ for any integer $n$ (in inverse seconds with the given time unit). All are stable and reproduce the observations. The initial vertical velocity is $4b$, selecting all $n\ge0$, still infinitely many.

**Topic:**
Continuous generator ambiguity in sampled state-plane calibration


### Q3-519

**Question:**
Two collocated displacement sensors on a reciprocal mechanical plant yield an exact static compliance contour: in normalized force coordinates $(p,q)$ the level of unit elastic work is $2p^2+2pq+3q^2=1$. Use the convention $W=f^TCf$ for symmetric compliance $C$. One adds a spring of normalized stiffness $k\ge0$ along displacement direction $v=(1,-1)^T$, so the new stiffness is $C^{-1}+kvv^T$. Determine whether any finite spring reverses the sign of the cross compliance. Find the full attainable range of that entry and decide which endpoints are attained.

**Correct Answer:**
The contour fixes $C=\begin{pmatrix}2&1\\1&3\end{pmatrix}$ by homogeneity. Thus $Cv=(1,-2)^T$ and $v^TCv=3$. Multiplication verifies that the inverse of the augmented stiffness is $C-k(Cv)(Cv)^T/(1+3k)$. Its off-diagonal entry is $1+2k/(1+3k)$, strictly increasing with derivative $2/(1+3k)^2$. It ranges over $[1,5/3)$ by continuity, so no reversal occurs; the lower endpoint requires no spring and the upper is a rigid constraint limit.

**Topic:**
Attainable cross compliance under directional stiffening

### Q3-520

**Question:**
The output of a thermal sensor after removal of a heat source is $y(t)=\sum_i c_i e^{-a_i t}$ with finitely many modes, $c_i>0$, $a_i>0$ and time in seconds. On a semilog plot of $\log(y/1\,\mathrm{K})$ versus $t$, the exact heights at $0,1,2$ seconds are $\log 8,\log 4,\log 2$. Decide whether two distinct cooling rates could be hidden between sample times. Then find the complete continuous trace, proving it is forced by the data even with unbounded model order.

**Correct Answer:**
Using kelvins as output units, put $r_i=e^{-a_i}$ and $p_i=c_i/8$. The first height normalizes these weights to sum to one. The next two give $\sum p_i r_i=1/2$ and $\sum p_i r_i^2=1/4$. Therefore $\sum p_i(r_i-1/2)^2=0$; positivity forces every $r_i=1/2$. Each rate is $\log2$ per second and the trace is $8\,2^{-t}$ kelvins for time measured in seconds. Any positive division of the total amplitude among identical rates realizes this trace.

**Topic:**
Identifiability of decay rates from equality in a sampled moment bound

### Q3-521

**Question:**
A dimensionless two-state plant switches between constant generators $A_1=\begin{pmatrix}-1&1\\0&-2\end{pmatrix}$ and $A_2=\begin{pmatrix}-2&0\\h&-1\end{pmatrix}$ (time in seconds). For which real $h$ is there a single inner product $\langle x,y\rangle=x^TPy$, with $P$ real symmetric positive definite, in which both generators are self-adjoint? Derive all such metrics up to positive scale and use them to certify an exponential norm bound with rate $1$ per second under arbitrary piecewise constant switching without finite-time accumulation.

**Correct Answer:**
Write $P=\begin{pmatrix}p&q\\q&r\end{pmatrix}$. Off-diagonal symmetry of $PA_1$ gives $p=q$, and symmetry of $PA_2$ gives $q=hr$. For $r>0$ the metric is $r\begin{pmatrix}h&h\\h&1\end{pmatrix}$ with determinant $r^2h(1-h)$, so existence is equivalent to $0<h<1$. The endpoints give singular forms. Both operators have eigenvalues $-1,-2$ and an orthonormal eigenbasis in this metric. Consequently each segment of length $\tau$ contracts the induced norm by at least the factor expressed by $\|e^{A_i\tau}\|_P\le e^{-\tau}$. Multiplying bounds across segments gives $\|x(t)\|_P\le e^{-t}\|x(0)\|_P$.

**Topic:**
Simultaneous self-adjointness of switched dynamics

### Q3-522

**Question:**
A temperature controller observes only threshold crossing times. During a heating test $\dot T=(H-T)/\tau$ with unknown $H>4$ degrees Celsius and $\tau>0$ seconds. With time zero defined by the upward crossing of $0$ degrees, the exact threshold plot (time in seconds, temperature in degrees Celsius) marks $(1,2)$ and $(3,4)$. Identify the asymptote and time constant uniquely, and infer the temperature one second before time zero assuming the same dynamics there. Reject any algebraic branch inconsistent with the original crossings.

**Correct Answer:**
Put $r=e^{-1/\tau}\in(0,1)$ with $\tau$ expressed in seconds. Successive increments obey $2=H(1-r)$ and $2=H(r-r^3)$, thus $r+r^2=1$. Only $r=(\sqrt5-1)/2$ belongs to $(0,1)$. The solution is $H=2/(1-r)=3+\sqrt5$ degrees and $\tau=-1/\log r$ seconds. At time $-1$ the trace is $H(1-r^{-1})=-2/r=-(1+\sqrt5)$ degrees. Substitution in $T(t)=H(1-r^t)$ reproduces both marks with strictly positive slope. The negative quadratic root cannot be an exponential multiplier.

**Topic:**
Backward temperature reconstruction from unequal threshold intervals


### Q3-523

**Question:**
A nonloading thermal probe measures $y(t)=x(t)+b$ with unknown constant bias. A calibrated heater makes $\dot x=-a x+u$ in normalized units with $a>0$ and time in seconds. On $0<t<1$ the input is zero and on $1<t<2$ it is a known constant $U>0$. A candidate calibration record claims exact values $y(0)=5,y(1)=3,y(2)=4$ and the right-minus-left slope jump at $1$ is $U=3\log2$ units per second. Decide whether the record uniquely determines $a$, and recover every compatible bias and initial state. Prove that the transcendental sample equation has no missed roots.

**Correct Answer:**
Put $r=e^{-a}$. Eliminating the bias by differencing gives $1=-2r+U(1-r)/a$, or $U=a(1+2r)/(1-r)$. To count roots write this as $f(a)=a+3a/(e^a-1)$. At $a=\log2$ this gives $4\log2$, not $3\log2$. In fact $f(a)>3\log2$ throughout: $f(a)=\frac32 a\coth(a/2)-a/2>3-a/2$ since $\tanh x<x$ for $x>0$. For $a\le 3/2$ this exceeds or equals $9/4>3\log2$. For $3/2<a\le 9/4$, use $a/(e^a-1)$ decreasing and $e^{9/4}<10$, giving $f(a)>3/2+3/4=9/4$. For $a>9/4$, $f(a)>a>3\log2$. The monotonicity used follows by differentiating, since $e^a(1-a)<1$ for $a>0$. Thus the reported trace is inconsistent and the compatible set of parameters is empty.

**Topic:**
Bias-independent feasibility of switched thermal calibration

### Q3-524

**Question:**
A frictionless unit-mass cart satisfies $\ddot x=u$, with $x(0)=\dot x(0)=0$. Time is in seconds, position in meters. A drive accepts three constant acceleration settings $u_0,u_1,u_2$ on consecutive one-second intervals. An exact position trace contains $(t,x)=(2,1)$ and $(3,2)$ but has no velocity marks. Among all compatible settings minimize $\max_{j=0,1}|u_{j+1}-u_j|$. Give the settings and prove uniqueness, allowing acceleration of either sign.

**Correct Answer:**
Integrating gives $3u_0+u_1=2$ and $5u_0+3u_1+u_2=4$. With $v=u_0$ this yields $u_1=2-3v$, $u_2=4v-2$. The jumps are $d_1=2-4v$ and $d_2=7v-4$, hence $7d_1+4d_2=-2$. The peak is at least $2/11$, with equality forcing both jumps to be $-2/11$ because both weights are positive. This gives $(6,4,2)/11$ in acceleration units, which satisfies both position equations. The peak is $2/11$ meters per second squared and the equality conditions determine the unique drive.

**Topic:**
Minimum acceleration jump under sparse position constraints

### Q3-525

**Question:**
A real rational stable transfer $G$ has no direct feedthrough and exactly two simple real poles. Its impulse response for $t>0$ is $g(t)=c_1e^{-a_1t}+c_2e^{-a_2t}$ with $0<a_1<a_2$. A plot with time in seconds and normalized output has exact tangent data $g(0^+)=0$, $g'(0^+)=6$, $g''(0^+)=-30$. The tangent is horizontal exactly at $t=\log(4)/3$ seconds. Determine both poles and the complete transfer, proving that the peak time selects a unique pole separation.

**Correct Answer:**
The zero initial ordinate forces $c_2=-c_1$. The initial derivatives then give $c_1(a_2-a_1)=6$ and $a_1+a_2=5$. With $d=a_2-a_1\in(0,5)$ the peak time is $\log((5+d)/(5-d))/d$. It equals $\int_{-1}^1(5+du)^{-1}\,du$, strictly increasing in $d$ because pairing $u$ and $-u$ gives $10/(25-d^2u^2)$. At $d=3$ it is $\log4/3$. Hence $a_1=1$, $a_2=4$, $c_1=2$ and $G(s)=6/((s+1)(s+4))$. The derivative changes from positive to negative at the single stated time.

**Topic:**
Pole separation from local curvature and peak timing


### Q3-526

**Question:**
A feedback sensor has memory $y_k=x_k+\alpha x_{k-1}$ with real $\alpha$ and a free plant obeys $x_{k+2}=p x_{k+1}+q x_k$ for all integer $k$, with unknown real $p,q$. Its normalized output plot for sample indices $0$ through $4$ shows exact ordinates $3,4,6,10,18$. A calibration fixes $x_0=1$. Find every triple $(p,q,\alpha)$ and corresponding $x_{-1}$ consistent with this record. Treat a sensor zero at either plant mode explicitly.

**Correct Answer:**
The output obeys the plant recurrence by linearity. The first two equations are $4p+3q=6$ and $6p+4q=10$, yielding $p=3,q=-2$ and next output $18$. Thus $x_k=A+B2^k$, and $y_k=A(1+\alpha)+B(1+\alpha/2)2^k$. The record has coefficients $2,1$ respectively, so $\alpha=-1,-2$ are impossible. The calibration requires $2/(1+\alpha)+2/(2+\alpha)=1$, giving $\alpha^2-\alpha-4=0$. Both $\alpha=(1\pm\sqrt{17})/2$ avoid the excluded values. In each case $x_{-1}=2/(1+\alpha)+1/(2+\alpha)$, and substitution gives $y_k=2+2^k$ at every sample.

**Topic:**
Joint identification of sensor memory and hidden initial state

### Q3-527

**Question:**
A continuous actuator obeys $\dot x=-x+u$ with time measured in seconds. Its command is periodic with period $2$ seconds, equal to $A$ for the first second of each period and $B$ for the second. The exact steady-cycle trace has average zero and upward slope $3$ at the instant immediately after the switch to $A$. Determine the signed area $\oint x\,du$ traced in the $(u,x)$ plane over one period. Treat each switch as a horizontal line at continuous $x$ and prove uniqueness without assuming the initial state.

**Correct Answer:**
Integration of the ODE over a period gives $B=-A$. The period map has slope $e^{-2}<1$, hence a unique periodic state; shifting it by one second and negating gives the same solution by uniqueness. With $r=e^{-1}$ and $x_0$ the switch-to-$A$ state, $-x_0=rx_0+(1-r)A$. Thus $x_0=-A(1-r)/(1+r)$ and the specified slope gives $A-x_0=2A/(1+r)=3$. The integral receives only jump contributions $2Ax_0+(-2A)(-x_0)=4Ax_0=-9(1-r^2)$. This uses the requested signed integral with $u$ on the horizontal axis.

**Topic:**
Signed area of a periodic actuator loop from one switching slope

### Q3-528

**Question:**
A real monic cubic characteristic polynomial depends on a scalar gain through $D(s,k)=s^3+(a+k)s^2+(b-2k)s+c$ with unknown real $a,b,c$. On a stability chart (horizontal axis dimensionless gain, vertical axis pole frequency in rad/s), exact imaginary pair crossings occur at $(1,3)$ and $(4,\sqrt3)$. All time units are seconds. Reconstruct the polynomial and find every gain yielding three strictly stable poles. Explain which constraints the two crossing frequencies impose independently and why the endpoints are excluded.

**Correct Answer:**
At a nonzero imaginary root $\omega^2=b-2k$ and $c=(a+k)\omega^2$. Both frequency data give $b=11$, so the second frequency equation supplies a consistency check only. The real-part equations give $9(a+1)=3(a+4)$, hence $a=1/2$, $c=27/2$. Strict cubic Hurwitz conditions require positive coefficients and $(a+k)(b-2k)>c$. Their difference is $-2(k-1)(k-4)$, positive precisely for $1<k<4$, where both variable coefficients are positive. At either endpoint the polynomial factors as $(s+a+k)(s^2+b-2k)$, exhibiting the marginal pair.

**Topic:**
Inverse cubic Routh chart from measured crossing coordinates


### Q3-529

**Question:**
A sampled actuator obeys $x_{k+1}=Ax_k+Bu_k$, $A=\operatorname{diag}(2,1)$, $B=(1,1)^T$, with scalar commands at successive samples. The normalized endpoint plot at $k=2$ shows only $x_{2,1}+x_{2,2}=5$; start at zero. The two commands must have the same sign (zero allowed) and rms amplitude at most $1$. Determine the full attainable interval of the unmeasured difference $x_{2,1}-x_{2,2}$, proving both endpoints feasible.

**Correct Answer:**
The endpoint is $(2u_0+u_1,u_0+u_1)$, so the difference is $u_0$ and the sensor requires $3u_0+2u_1=5$. The positive sum and common sign restrict $0\le u_0\le5/3$. Substitution into $u_0^2+u_1^2\le2$ gives $13u_0^2-30u_0+17\le0$ with roots $1,17/13$. This entire closed interval lies inside the sign bounds. At each point, including either endpoint, $u_1=(5-3u_0)/2$ realizes the reading and respects the rms cap.

**Topic:**
Reachable hidden endpoint contrast under command correlation and an rms bound

### Q3-530

**Question:**
A stable SISO plant is known to be a parallel combination $G(s)=c/(s+1)+d/(s+3)$ with real residues. The Nyquist plot, with real and imaginary axes in normalized gain units and frequency in rad/s, passes exactly through $1-j$ at an unknown positive frequency. Its DC intercept is $2$. Determine every compatible transfer, counting models with a vanishing residue as reduced transfers. Prove that the frequency label can or cannot be recovered uniquely.

**Correct Answer:**
Write $G=(ms+6)/((s+1)(s+3))$ since the DC gain fixes the constant. At $s=jw$, matching real parts after clearing the denominator yields $6=3-w^2+4w$, or $(w-1)(w-3)=0$. The imaginary equation is $mw=4w-3+w^2$, giving $m=2$ at $w=1$ and $m=6$ at $w=3$. The transfers reduce respectively to $2/(s+1)$ and $6/(s+3)$. Each passes through $1-j$ at its own corner and has DC gain two. These exhaust the positive possibilities; the unlabeled point cannot distinguish the speeds.

**Topic:**
Frequency-label ambiguity of a Nyquist calibration point

### Q3-531

**Question:**
A servo command $r(t)$ is a real quadratic in time (seconds) for all $t$. Its ideal derivative $r'(0)$ must be estimated from readings at times $-2,-1,0,1$ using a linear combination that is exact for every such quadratic. Each reading has an independent unknown additive error bounded by $1$ in absolute value, with every combination allowed. Find the smallest worst-case absolute derivative error, all optimal coefficient vectors in chronological order, and a witness showing that your bound is sharp.

**Correct Answer:**
Writing the earliest coefficient as $z$, matching the constant, linear and quadratic moments yields $(z,-1/2-3z,3z,1/2-z)$. The worst-case error equals the sum of absolute coefficients by choosing errors with their signs. Thus minimize $4|z|+3|z+1/6|+|z-1/2|$. Its slopes on the four open intervals partitioned by $-1/6,0,1/2$ are $-8,-2,6,8$, so the only minimum is at $z=0$. The unique coefficients are $(0,-1/2,0,1/2)$ and the peak error is $1$ in output units per second, attained by errors $-1$ at $-1$ and $+1$ at $1$.

**Topic:**
Minimax exact differentiator with an asymmetric sample window


### Q3-532

**Question:**
A calibrated relay drives $\dot x=u$ with unit slopes $u=\pm1$ in normalized units. It switches to $-1$ exactly $d$ seconds after an upward crossing of $h$, and to $+1$ exactly $d$ seconds after a downward crossing of $-h$, with $h,d>0$. Each triggering crossing schedules the very next switch, with no intervening switch. A periodic trace has period $12$ seconds between successive maxima; an independent event logger reports a $4$ second interval from an upward crossing of $h$ to the next downward crossing of the same $h$. Infer both parameters, then decide whether either parameter can be inferred uniquely if the logger instead measures the interval between successive downward crossings of $h$. Prove your identifiability claims.

**Correct Answer:**
The maximum is $h+d$ and minimum $-h-d$. Their distance at unit speed gives half-period $2(h+d)$, thus $h+d=3$. Returning to the same threshold after overshooting takes $2d$, so the original logger gives $d=2$ and $h=1$. Successive downward crossings of $h$ are a full cycle apart, hence a logger measuring that interval reads $12$ for every pair $(h,d)=(3-d,d)$ with $0<d<3$. Neither parameter is then identifiable. If a reading of $4$ were retained under that alternative event definition it would be inconsistent.

**Topic:**
Separating relay hysteresis from switching delay using event timing

### Q3-533

**Question:**
A stable strictly proper real plant has impulse response $g(t)=e^{-t}(a+bt+ct^2)$ for $t\ge0$ (time in seconds). Its unit-step response has exact horizontal tangents at $1$ and $3$ seconds, and settles to $1$ from zero initial state. Determine the largest input-output gain from bounded inputs to bounded outputs in the supremum norm. Prove sharpness in the sense of an induced norm over the half-line and decide whether the gain can occur at a finite time for an input bounded by one.

**Correct Answer:**
Step slopes force $g(t)=c e^{-t}(t-1)(t-3)$. Its integral is $c(2-4+3)=c$, hence $c=1$. Negativity occurs only on $(1,3)$. A primitive is $-e^{-t}(t-1)^2$, so the integral there is $-4e^{-3}$. The integral of the absolute response is $1+8e^{-3}$, a convolution upper bound. For any $T$ choose $u(\tau)=\operatorname{sgn}g(T-\tau)$ on $[0,T]$. At $T$ this gives the truncated absolute integral, tending to the bound as $T$ grows. Every finite truncation excludes a strictly positive absolute tail, so no finite time realizes the norm.

**Topic:**
Sharp induced gain from signed step-response lobes

### Q3-534

**Question:**
A two-state discrete plant satisfies $x_{k+1}=Ax_k$, where $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. At exactly one of the times $k=1,\ldots,N$ an observer measures position $x_{k,1}$ in addition to an initial position reading at $k=0$. Both readings have independent additive errors of magnitude at most one, with all sign pairs possible. For integers $M>N\ge1$ predict $x_{M,1}$. Choose the second measurement time to minimize the worst absolute error over all states and admissible errors, allowing any nonlinear predictor. Give the minimax value and prove a matching lower bound for that time and every alternative time.

**Correct Answer:**
True position is affine in $k$. For readings $z_0,z_k$, extrapolation gives $(1-M/k)z_0+(M/k)z_k$ with error at most $2M/k-1$. To prove optimality fix both readings to zero. The true positions at $0,k$ may independently be $+1,-1$ or $-1,+1$, because each pair defines a free trajectory and can be hidden by unit errors. Their final positions are opposite with magnitude $2M/k-1$, forcing at least this error for any common prediction. The bound decreases strictly in $k$; the unique optimal time is $N$ and the minimax error is $2M/N-1$.

**Topic:**
Optimal sensor timing for worst-case extrapolation


### Q3-535

**Question:**
The exact closed-loop step trace of a unity negative-feedback servo is $y(t)=1-(1+2t)e^{-2t}$ for $t\ge0$ in seconds, from rest. Its series controller and plant have forms $C(s)=K(s+z)/s$, $P(s)=1/((s+a)(s+b))$ with positive parameters and $a\le b$. Identify all parameter quadruples, allowing exact cancellation. For each compatible quadruple determine the transfer from an additive disturbance at the plant input to the output. Is the step trace alone enough to predict the disturbance response?

**Correct Answer:**
The complementary sensitivity is $T=4/(s+2)^2$, hence the return transfer is $T/(1-T)=4/[s(s+4)]$. Coefficient comparison gives $K=4$ and $(s+a)(s+b)=(s+z)(s+4)$. Thus $z>0$ is arbitrary and $(a,b)$ is the sorted pair $(4,z)$, including $z=4$. A plant-input disturbance sees $P(1-T)=s/[(s+z)(s+2)^2]$. This differs for distinct $z$, and every member has the specified reference response. The disturbance dynamics are therefore unidentifiable from this test.

**Topic:**
Disturbance-channel ambiguity after closed-loop step identification

### Q3-536

**Question:**
A rigid link rotates about a frictionless pivot with torque $u$ and inertia $J>0$, so $J\ddot\theta=u$. A calibration pulse is constant on $[0,T/2)$ and $[T/2,T]$, with values $A$ and $B$, respectively. An unknown constant load torque $d$ adds throughout the test. From rest at angle zero, two separate recordings give final angles $\theta_+$ with the pulse applied and $\theta_-$ with its sign reversed. The calibrated values satisfy $3A+B\ne0$, $T>0$. Derive the full region of possible pairs $(\theta_+,\theta_-)$ for $J>0$ and $|d|\le D$ ($D\ge0$), and prove each boundary point included in your region is attainable.

**Correct Answer:**
Angular displacement weights torque by $(T-t)/J$. Integrating on the half intervals gives weights $3T^2/(8J)$ and $T^2/(8J)$. Thus the difference $\Delta=\theta_+-\theta_-=(3A+B)T^2/(4J)$, and the sum $\Sigma=\theta_++\theta_-=dT^2/J$. Necessity is $\Delta(3A+B)>0$ and $|(3A+B)\Sigma|\le4D|\Delta|$. Conversely set $J=(3A+B)T^2/(4\Delta)$ and $d=(3A+B)\Sigma/(4\Delta)$. These are admissible and recover both readings. The equality rays occur for saturated loads, including their coincidence at $D=0$. The origin is excluded for every finite inertia.

**Topic:**
Exact calibration region for inertia under an unknown load

### Q3-537

**Question:**
A continuous-time servo has error signal $e(t)=Ae^{-t}+Be^{-2t}+Ce^{-3t}$ in volts, with $t$ in seconds. A signed-error chart gives exact total area zero and exact time-weighted area zero: $\int_0^\infty e(t)\,dt=\int_0^\infty t e(t)\,dt=0$. Its initial ordinate is $1$ volt. Determine the number, direction and exact times of all zero crossings on $t>0$, proving that the two zero-area statements alone would force at least two sign changes for any nonzero continuous exponentially decaying error with finitely many zeros.

**Correct Answer:**
The linear equations are $A+B+C=1$, $A+B/2+C/3=0$, $A+B/4+C/9=0$. Solving gives $A=1/2,B=-4,C=9/2$. In $r=e^{-t}$, $e=r(1-8r+9r^2)/2$, with simple roots $r_\pm=(4\pm\sqrt7)/9$ strictly between zero and one. Since $r$ decreases, the crossings are downward at $-\log r_+$ then upward at $-\log r_-$. For the general claim zero signed area precludes constant sign. If exactly one sign change occurred at $t_0$, $(t-t_0)e(t)$ would have one sign and would be strictly nonzero on an interval. Its integral cannot vanish, contradicting the two moment conditions.

**Topic:**
Oscillation constraints from signed tracking-error moments


### Q3-538

**Question:**
In a unity negative-feedback loop a periodic reference has fundamental angular frequency $1$ rad/s and a nonzero third harmonic. A real finite delay compensator $C(s)=\sum_{k=0}^m c_k e^{-kTs}$ is to preserve the fundamental exactly ($C(j)=1$), suppress the third harmonic ($C(3j)=0$), and satisfy $C(0)=0$. Set $T=\pi/4$ seconds. Find the least possible order $m$ and the unique coefficients at that order. Prove minimality taking real coefficients into account. The constraints are on the compensator response itself.

**Correct Answer:**
With $x=e^{-Ts}$ the polynomial must vanish at $1,e^{\pm3\pi j/4}$, hence contain $D(x)=(x-1)(x^2+\sqrt2x+1)$. At $x=e^{-\pi j/4}$ one has $x^2=\sqrt2x-1$, so $D(x)=2\sqrt2 x(x-1)=2\sqrt2[(\sqrt2-1)x-1]$, nonreal. A real constant multiple cannot equal one there. At degree four set $C=D(x)(a+bx)$. Since $x(x-1)$ is nonzero, its reciprocal is determined. Equivalently, put $v=\sqrt2-1$. The norm of $vx-1$ is squared magnitude $1-\sqrt2v+v^2=2-\sqrt2$. Its conjugate is $v(\sqrt2-x)-1$. Thus $(a,b)=(v\sqrt2-1,-v)/(2\sqrt2(2-\sqrt2))$. The coefficients $c_k$ are exactly the coefficients of the displayed factored polynomial $D(x)(a+bx)$ in ascending powers. Its leading coefficient is nonzero and the real linear representation in $1,x$ at this nonreal node is unique.

**Topic:**
Minimum finite-delay harmonic separator with DC rejection

### Q3-539

**Question:**
The plant $P(s)=1/(s+1)^2$ is in unity negative feedback with an ideal proportional-derivative controller $K_p+K_d s$. The normalized closed-loop poles must lie inside or on the disk $|s+3|\le1$ in the complex pole plane (coordinates in inverse seconds). Among all real gains meeting this requirement, minimize the DC sensitivity to additive output disturbances. Give all optimizing gains and prove no complex pair can do better than the best real pair.

**Correct Answer:**
The unreduced monic characteristic is $s^2+(2+K_d)s+1+K_p$. Each admissible pole has modulus at most four by the triangle inequality, with equality only at $-4$. Since admissible real poles are negative and a complex pair is conjugate, the product $1+K_p$ is positive and at most $16$. The DC sensitivity is $1/(1+K_p)$, minimized only when both moduli are four. The double pole at $-4$ gives $K_d=6,K_p=15$ and realizes $1/16$. Coefficient matching proves uniqueness.

**Topic:**
Sharp disturbance sensitivity under a pole-disk specification

### Q3-540

**Question:**
An unknown causal sampled plant has scalar transfer $G(z)=(b_0+b_1z^{-1})/(1-az^{-1})$ with $0<a<1$. A unit step from zero prehistory has exact even-sample readings $y_0=1,y_2=7/4,y_4=31/16$. A second logger labels its trace as the same step shifted by one sample but reports $y_1=5/4$. Decide whether any plant and either choice of logger origin (one sample early or one sample late) can explain that logger's reading labeled index $1$. Reconstruct the first logger's transfer before deciding. Both loggers use the same output units.

**Correct Answer:**
For $k\ge0$ the step trace is $L+(1-L)a^k$ with $b_0=1$. Ratios of consecutive even-index increments give $a^2=(31/16-7/4)/(7/4-1)=1/4$. Positivity fixes $a=1/2$. Then $L=2$ and $b_1=(1-a)L-b_0=0$. In the first logger's time base the second logger's index $1$ must correspond either to $0$ or to $2$. The possible outputs are therefore $1$ and $7/4$; neither is $5/4$. Thus the model is uniquely reconstructed as $1/(1-z^{-1}/2)$ and the timing explanation fails.

**Topic:**
Logger-offset consistency after decimated step identification


### Q3-541

**Question:**
A PD controller drives a unit-inertia position plant with opposing viscous torque $b\dot x$, where $1\le b\le3$. Under zero reference the closed-loop characteristic is $s^2+(b+k_d)s+k_p$. The slowest allowable pole decay is $2$ per second (both real parts must be at most $-2$), and the natural frequency may not exceed $3$ rad/s. Find the complete closed feasible region in $(k_d,k_p)$ for the whole damping interval and prove every point in the region meets the specification, including marginal cases in shifted coordinates.

**Correct Answer:**
Set $s=z-2$. The shifted monic quadratic has coefficients $b+k_d-4$ and $k_p-2(b+k_d)+4$. A real monic quadratic has both roots in the closed left half-plane exactly when both coefficients are nonnegative: for real roots use sum and product, for a conjugate pair use its common real part. The first coefficient is smallest at $b=1$, the second at $b=3$. Thus $k_d\ge3$, $k_p\ge2k_d+2$. Natural frequency gives $k_p\le9$. Equivalently $3\le k_d\le7/2$, $2k_d+2\le k_p\le9$. Zeros of either shifted coefficient produce allowed imaginary-axis or zero roots, so all edges are included.

**Topic:**
Robust shifted quadratic pole constraints with uncertain viscous drag

### Q3-542

**Question:**
A stable unity-feedback motor position loop with no feedforward has open-loop transfer $L(s)=K(1+Ts)/(s^2(1+as))$, with $K,a,T>0$ and $T>a$. In its steady tracking experiments the parabolic reference $t^2/2$ yields constant error $1/4$, and the cubic reference $t^3/6$ yields an error asymptotic to $t/4-1/2$ (time in seconds, normalized signals). Determine all identifiable parameter combinations and all compatible triples. Prove that varying the remaining parameter actually gives a stable loop with the same two experiments.

**Correct Answer:**
$S=1/(1+L)=s^2[1+(a-T)s+O(s^2)]/K$. Dividing by $s^3$ and $s^4$ respectively gives the steady value $1/K$ and polynomial asymptote $t/K+(a-T)/K$. The stable poles contribute decaying terms. Thus $K=4$ and $T-a=2$, with arbitrary $a>0$. Conversely the cubic characteristic $as^3+s^2+KTs+K$ is Hurwitz because all coefficients are positive and $KT>aK$. Every triple $(K,a,T)=(4,a,a+2)$ reproduces the observations, proving completeness of the identifiable information.

**Topic:**
Parameter combinations identified by polynomial tracking errors

### Q3-543

**Question:**
A cascade of three stable first-order lags has positive time constants and unit DC gain. On a normalized Bode magnitude plot the exact inverse squared magnitudes are $100$ at $1$ rad/s and $8500$ at $2$ rad/s. Independent measurement gives the product of time constants as $6$ seconds cubed. Recover the unordered time constants, or prove the measurements incompatible. Explain whether arbitrary ordering of a feasible triple could change either measurement.

**Correct Answer:**
Let $u=\omega^2$. The inverse squared magnitude is $\prod_i(1+u\tau_i^2)=1+e_1u+e_2u^2+36u^3$. The first ordinate gives $e_1+e_2=63$. At $u=4$, elimination gives $4e_1+16e_2=6195$, impossible with positive $e_1,e_2$ and their sum $63$ since the left side is at most $1008$. Thus no triple exists. Commutativity of the product makes ordering immaterial in any feasible cascade.

**Topic:**
Consistency of magnitude samples with a positive lag cascade

### Q3-544

**Question:**
A sampled controller uses an exponentially weighted estimate $x_{k+1}=a x_k+(1-a)u_k$, $0<a<1$. At equilibrium with $u=0$ a technician applies a unit rectangular pulse for an unknown positive integer $n$ samples. A plot versus integer sample index, with normalized vertical axis, gives the exact peak $7/8$ and the exact sum of all readings strictly after the peak as $7/8$. Identify $a,n$ and the total area in sample units under the complete sequence. Justify the peak location and convergence used in the reconstruction.

**Correct Answer:**
During the pulse the state increases as $1-a^k$ from zero, then decays as $(1-a^n)a^j$ after sample $n$. The post-peak sum divided by the peak is $a/(1-a)=1$, so $a=1/2$. The peak gives $a^n=1/8$ and hence $n=3$. The geometric tail converges since $a<1$. Summing the recurrence from zero to infinity and using the zero initial and limiting states gives $(1-a)\sum x_k=(1-a)\sum u_k$, hence total area $3$. Strict increase and subsequent strict decrease ensure that exactly one peak is used.

**Topic:**
Pulse width and memory inferred from the decay-tail area


### Q3-545

**Question:**
A normalized root-locus plot for $D(s,K)=s^3+as^2+bs+K$ marks a simple real pole at $s=-1$ when $K=4$ and gives its exact tangent $ds/dK=-1/2$ there. The gain axis increases from zero. Use these local data to find all positive gains at which a repeated pole occurs and classify each as a departure from or an arrival on the real axis as gain increases. Treat possible higher multiplicity explicitly.

**Correct Answer:**
Substitution gives $a-b=-3$ and implicit differentiation gives $3-2a+b=2$, so $a=4,b=7$. A repeated real root would require $3s^2+8s+7=0$, whose discriminant $64-84$ is negative. A repeated nonreal root of a real polynomial would require its conjugate also to repeat, impossible for a cubic. Thus there are no repeated poles at any real gain, including triple poles, and no real-axis arrivals or departures. The tangent and the marked gain together are needed to fix the derivative polynomial.

**Topic:**
Excluding real-axis breakpoints using one root-locus tangent

### Q3-546

**Question:**
A unity negative-feedback servo has strictly proper plant $P(s)=1/[s(s+1)]$ and proportional gain $K>0$. Its reference is a step with unknown positive amplitude $R$. An exact plot of command torque $u(t)=K(R-y(t))$ from rest shows initial ordinate $12$ and first zero crossing with downward slope at time $t_0>0$. At the first negative minimum the ordinate is $-12e^{-\pi/(2\sqrt{15})}$. Recover $K,R$ and give the predicted $t_0$, proving uniqueness even if an overdamped response was initially possible. Time is in seconds.

**Correct Answer:**
The torque is $12$ times the zero-input displacement of $\ddot v+\dot v+Kv=0$ with $v(0)=1,\dot v(0)=0$. For real negative distinct roots the derivative is a negative multiple of the difference of their exponentials for positive time, so the response decreases to zero and has no negative minimum; the repeated-root limit $(1+t/2)e^{-t/2}$ is positive. For $\beta=\sqrt{K-1/4}>0$ the trace is $12e^{-t/2}[\cos\beta t+\sin(\beta t)/(2\beta)]$. Its derivative is proportional to $-e^{-t/2}\sin\beta t$, giving first minimum at $\pi/\beta$. The observed depth forces $\beta=\sqrt{15}$ and $K=61/4$, $R=48/61$. The first crossing lies in quadrant two, so $t_0=(\pi-\arctan(2\sqrt{15}))/\sqrt{15}$.

**Topic:**
Recovering gain and reference amplitude from control-effort undershoot

### Q3-547

**Question:**
A continuous two-input LTI plant satisfies $\dot x=Ax+Bu$, $A=\operatorname{diag}(-1,-2)$ and $B=\begin{pmatrix}1&0\\1&1\end{pmatrix}$. The two commands are constrained to a fixed real direction $u=v r$ with $\|v\|_2=1$. The actuator team will choose $v$ to maximize the determinant of the infinite-horizon controllability Gramian for the scalar command $r$. Find the sharp maximum and every maximizing direction; include directions with a vanishing component in the optimization.

**Correct Answer:**
Write $v=(p,q)^T$. The Gramian entries are $p^2/2,p(p+q)/3,(p+q)^2/4$ by integrating exponentials, so its determinant is $p^2(p+q)^2/72$. Maximize the absolute quadratic form $p^2+pq$ on the unit circle. Its symmetric matrix has eigenvalues $(1\pm\sqrt2)/2$, and the positive eigenvalue has strictly larger modulus. Hence the maximum determinant is $(1+\sqrt2)^2/288$, attained precisely by the two unit vectors proportional to $(1,\sqrt2-1)$. The spectral bound applies on the entire circle including axial directions and zeros of either effective input component.

**Topic:**
Optimal actuator orientation for reachable ellipsoid volume

### Q3-548

**Question:**
Two thermometers in a thermal feedback experiment obey $\tau_i\dot y_i+y_i=T(t)$, $i=1,2$, with unknown positive constant response times. Their readings in degrees Celsius at two instants have exact tuples $(y_1,\dot y_1,y_2,\dot y_2)=(4,2,5,1)$ and $(7,1,5,2)$, where slopes are in degrees per second. Recover both time constants and the true temperature at each instant. Could the observed readings be generated by a single affine temperature history $T(t)=m t+b$ if both thermometers have been operating on that ramp in steady tracking for all preceding time? Prove the decision without assuming the time separation.

**Correct Answer:**
Eliminating the unknown temperature gives $2\tau_1-\tau_2=1$ and $\tau_1-2\tau_2=-2$. Thus $\tau_1=4/3$, $\tau_2=5/3$ seconds, and reconstructed temperatures are $20/3$ and $25/3$ degrees. For steady ramp tracking each output is $mt+b-m\tau_i$, since any homogeneous exponential would violate steady tracking on the entire past ramp. Both slopes must then equal $m$ at both times, contradicting even the first slope pair. The linear system has nonzero determinant, so no alternative time constants restore consistency with that hypothesis.

**Topic:**
Elimination of an unknown thermal input using paired slope measurements


### Q3-549

**Question:**
A stable second-order bandpass sensor is $G(s)=ks/(s^2+ds+c)$ with $k,d,c>0$. Its exact normalized magnitude trace has level $1$ at $2$ and $8$ rad/s, with an upward crossing at the lower frequency, and has peak height $2$. Determine the peak frequency, all three parameters and the exact frequency interval over which the magnitude exceeds $\sqrt2$. Derive the endpoints without approximating the peak by either crossing.

**Correct Answer:**
For positive $\omega$, $|G|^{-2}=[d^2+(\omega-c/\omega)^2]/k^2$. The detuning $\omega-c/\omega$ increases strictly and vanishes at $\sqrt c$. At equal-level crossings it takes opposite values, giving $c=2\cdot8=16$. The peak is at $4$ rad/s and $k=2d$. At $8$ the detuning is $6$, so $4d^2=d^2+36$, $d=2\sqrt3$, $k=4\sqrt3$. Above $\sqrt2$ the absolute detuning must be less than $d$. Solving the two endpoint quadratics gives the open interval $(\sqrt{19}-\sqrt3,\sqrt{19}+\sqrt3)$ rad/s. Monotonicity excludes further intervals.

**Topic:**
Reconstructing absolute bandwidth from two gain contours

### Q3-550

**Question:**
A causal plant $G(s)=(s+z)/(s+a)$, $a,z>0$, drives an ideal sampler. In a unit-amplitude calibration step from rest the sampler reports the mean of the output on each one-second interval, not the endpoint. Exact means for intervals $[0,1],[1,2],[2,3]$ are $1+L,1+2L,1+5L/2$, where $L>0$ is an unknown dimensionless scale. Determine $a,z,L$ or prove no such plant exists. Your conclusion must use the normalization of the direct path as well as the spacing of the means.

**Correct Answer:**
The continuous step is $H+(1-H)e^{-at}$ with $H=z/a$, giving means $m_k=H+D r^k$, $r=e^{-a}$, $D=(1-H)(1-r)/a$. The increment ratio gives $r=1/2$, hence $a=\log2$ and $D=-2L$, $H=1+3L$. Substituting $D$ into its expression gives $-2L=-3L/(2\log2)$, requiring $\log2=3/4$. This fails, for instance because the integral of $1/x$ from one to two lies strictly below the trapezoid area $3/4$ by strict convexity. The positive scale cannot repair the inconsistency.

**Topic:**
Consistency of interval-averaged step data with known feedthrough

### Q3-551

**Question:**
A sampled observer has error dynamics $e_{k+1}=(A-LC)e_k$, where $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $C=(1,0)$ and $L=(p,q)^T$. A hardware constraint limits $|q|\le1/4$. Find the smallest possible spectral radius and all gains attaining it. Prove global optimality over real $p,q$, including repeated and complex error poles.

**Correct Answer:**
If the poles are $\lambda_1,\lambda_2$, evaluation of their monic polynomial at $1$ gives $q=(1-\lambda_1)(1-\lambda_2)$. For radius $\rho<1$ each factor has modulus at least $1-\rho$, hence $1/4\ge |q|\ge(1-\rho)^2$ and $\rho\ge1/2$. Radii at least one cannot improve this. Equality requires each pole to be the positive real number $1/2$ by equality in the reverse triangle inequality. Trace then gives $p=1$ and $q=1/4$. These gains realize $(z-1/2)^2$, proving uniqueness and attainability.

**Topic:**
Fastest observer under a capped velocity injection gain

### Q3-552

**Question:**
A pulse actuator drives $\dot x=-x+u$ from zero on $0\le t\le2$ seconds. It is active at fixed normalized level one on a single contiguous interval of unknown duration $h>0$, and zero elsewhere. A log records the exact total input area $1$ and terminal state $e^{-1/2}-e^{-3/2}$. Without assuming the pulse is centered, determine its start time and the largest state attained on the horizon. Explain why the same two records could or could not arise from a pulse touching either end of the observation window.

**Correct Answer:**
Unit amplitude and the area give $h=1$. For start $b\in[0,1]$, $x(b+1)=1-e^{-1}$ and $x(2)=(1-e^{-1})e^{b-1}$. This terminal map is strictly increasing in $b$; the observed value is $(1-e^{-1})e^{-1/2}$, giving $b=1/2$ as its unique preimage. The state grows during the pulse and then decays, so the maximum is $1-e^{-1}$. Starts zero and one give strictly smaller and larger terminal values respectively.

**Topic:**
Locating a held actuator pulse from its area and residual state


### Q3-553

**Question:**
A stable continuous plant has transfer $G(s)=k/[(s+a)(s+b)]$, $0<a\le b$, $k>0$. A low-frequency phase plot in radians versus rad/s gives exact slope $-3/2$ seconds at the origin (continuous branch through zero). A high-frequency magnitude plot gives $\lim_{\omega\to\infty}\omega^2|G(j\omega)|=6$, and the DC magnitude is $3$. Determine the real frequency at which the in-phase component of the output to a unit sinusoid vanishes, and prove whether the two individual pole rates are uniquely determined.

**Correct Answer:**
The two magnitudes fix $k=6$ and $ab=2$. The phase slope gives $1/a+1/b=3/2$, hence $a+b=3$ and the ordered rates are $(1,2)$. The real component of the phasor is $k(ab-\omega^2)/[(ab-\omega^2)^2+(a+b)^2\omega^2]$. Its nonnegative zero is $\sqrt2$ rad/s (signed frequencies $\pm\sqrt2$). The positive sum and product determine exactly the two roots of the same quadratic, proving uniqueness under the given ordering.

**Topic:**
Pole identifiability from asymptotic magnitude and phase slope

### Q3-554

**Question:**
A scalar plant $\dot x=-ax+u$ in normalized units has unknown $a>0$. A controller uses impulsive resets $x^+=rx^-$ with unknown $0<r<1$. From $x(0)=0$ a unit input is held until $T>0$ and removed; the sole reset occurs immediately upon removal. A logger measures a positive state $m$ just after reset and $m/4$ exactly $T$ seconds later. Find the full region of $(T,m)$ compatible with a strict partial reset, and reconstruct the model on this region. Include limiting boundaries and their physical meaning for finite $T$.

**Correct Answer:**
Free decay after the reset gives $e^{-aT}=1/4$, hence $a=\log4/T$. Before the reset the state is $(1-e^{-aT})/a=3T/(4\log4)$. Therefore $r=4m\log4/(3T)$. The necessary and sufficient region is $T>0$, $0<m<3T/(4\log4)$; substituting the reconstructed parameters reproduces both samples. The upper edge is the no-reset limit $r=1$, the lower edge full erasure $r=0$. Exactly at full erasure both readings vanish and their ratio ceases to identify the decay rate.

**Topic:**
Calibration region for a partial reset in a decaying actuator

### Q3-555

**Question:**
A real second-order strictly proper transfer has denominator $s^2+2s+5$ and numerator $ms+n$. On its exact polar frequency plot the point for $1$ rad/s lies on the positive imaginary axis; the point for $3$ rad/s is in the open fourth quadrant and has modulus one. Determine the transfer or prove the plot cannot come from this denominator. In rejecting any candidate, distinguish a magnitude constraint from the required direction of the phasor.

**Correct Answer:**
At one rad/s write $n+jm=jh(4+2j)$ with $h>0$. Hence $n=-2h$ and $m=4h$. At three rad/s the phasor is $h(-2+12j)/(-4+6j)=h(80-36j)/52$. It lies in the required quadrant for every $h>0$. Unit modulus gives $h=\sqrt{52/148}=\sqrt{13/37}$. The positive imaginary direction fixes the sign that would be ambiguous from magnitude alone. The unique transfer is $\sqrt{13/37}(4s-2)/(s^2+2s+5)$.

**Topic:**
Inverse numerator identification using polar-axis and quadrant evidence

### Q3-556

**Question:**
A normalized actuator has dynamics $\dot x=-x+u$ and uses $u=-Kx+Kr$ with constant $K>0$. For a positive step $r$ from rest consider the error from the eventual output, $v(t)=x(\infty)-x(t)$. A technician varies $K$ while keeping $r=1$, and claims the area $\int_0^\infty v(t)\,dt$ uniquely identifies the feedback gain. Characterize the number of compatible gains for every real reported area, then derive the initial output slope and prove it resolves any two-gain ambiguity.

**Correct Answer:**
The eventual output is $K/(1+K)$ and $v(t)$ is this value times $e^{-(1+K)t}$. Hence area $A=K/(1+K)^2$. It increases on $(0,1)$ and decreases on $(1,\infty)$, tends to zero at both excluded limits, and equals $1/4$ at $K=1$. There are two gains for $0<A<1/4$, one for $A=1/4$ and none otherwise. The quadratic $AK^2+(2A-1)K+A=0$ shows that the two gains are reciprocals. The initial output slope is $K$ by the state equation and fixes the branch directly.

**Topic:**
Nonidentifiability of feedback gain from transient area


### Q3-557

**Question:**
A continuous real feedback characteristic is $p(s)=s^4+4s^3+bs^2+cs+1$. Calibration fixes exactly two poles to lie on the unit circle in the open left half-plane, as a nonreal conjugate pair, and the remaining poles must each be real and strictly negative. Derive the entire allowed locus of $(b,c)$ and decide which endpoints belong. Justify why an additional unit-circle pole cannot sneak into the real pair at an included point.

**Correct Answer:**
The prescribed pair contributes $s^2+u s+1$ with $0<u<2$. Constant and cubic coefficient matching forces the other quadratic to be $s^2+(4-u)s+1$. Its coefficient $4-u>2$ gives two distinct real negative roots, neither equal to $-1$. Thus $c=4$, $b=2+u(4-u)$, which increases strictly from $2$ to $6$ on $0<u<2$. The required locus is $2<b<6,c=4$. At the lower limit the pair is imaginary, and at the upper limit both factors give a double pole at $-1$. Conversely the continuous strictly increasing parameterization realizes every interior point.

**Topic:**
Coefficient locus for mixed real and unit-modulus continuous poles

### Q3-558

**Question:**
A linear sampled tracker updates $x_{k+1}=a x_k+b r_k$ for real $a,b$, $|a|<1$. It must track a constant reference with zero steady bias. In a test the tracker operates in its unique steady two-sample cycle for alternating reference $+1,-1$. The exact phase-plane plot of ordered pairs $(r_k,x_k)$ includes $(1,-3)$ (normalized units). Determine the gains and decide whether a unit step from rest can ever reach its final value exactly at a finite sample. Derive both claims from the stated indexing convention.

**Correct Answer:**
Unit DC gain gives $b=1-a$. Linearity and uniqueness of a steady cycle force the two states to be opposites, since shifting the cycle by one sample and negating reproduces the forcing. Thus the next state is $+3$, so $3=-3a+b$. Solving gives $a=-1/2$, $b=3/2$. For a unit step and $x_0=0$ the solution is $x_k=1-(-1/2)^k$, which alternates around one and never equals it for finite $k$. Stability guarantees that this oscillation decays.

**Topic:**
Recovering tracker memory from a signed alternating-reference cycle

### Q3-559

**Question:**
A homogeneous real continuous-time two-state LTI model with scalar linear output has distinct eigenvalues $-1$ and $-3$. With zero input, an exact plot of $y(t)$ in volts versus time in seconds shows a positive peak at $t=(\log3)/2$ and $y(0)=0$. The sensor later reports a total squared-output integral of $1$ volt squared second. Recover the peak height and initial slope uniquely. Could any negative peak have exactly the same energy and zero initial reading if the peak-direction annotation were lost?

**Correct Answer:**
For a two-state homogeneous LTI system with scalar linear output the trace is $A(e^{-t}-e^{-3t})$ by the initial reading. Its energy is $A^2(1/2-2/4+1/6)=A^2/6$, hence $|A|=\sqrt6$. The derivative vanishes only when $e^{2t}=3$. A positive peak selects $A=\sqrt6$, giving height $\sqrt6(1/\sqrt3-1/(3\sqrt3))=2\sqrt2/3$ volts and initial slope $2\sqrt6$ volts per second. The opposite sign gives exactly the same energy and initial reading, with a negative extremum at the same time.

**Topic:**
Signed output reconstruction from transient energy and peak direction

### Q3-560

**Question:**
A unit-mass undamped positioning stage obeys $\ddot x=u$ and starts from rest at zero. A pulse of acceleration $A>0$ lasts $h>0$, followed by a coast of duration $c\ge0$, then acceleration $-A$ for $h$. An exact velocity-time chart gives total travel $D>0$ (area) and total elapsed time $T>0$, with $A$ known. Determine all feasible pairs $(h,c)$ as functions of $D,T,A$, including the transition between positive and zero coast duration. Prove a second algebraic branch cannot yield an additional maneuver.

**Correct Answer:**
The trapezoidal velocity area is $D=Ah(h+c)=Ah(T-h)$ and $c=T-2h$ restricts $0<h\le T/2$. The area is strictly increasing on this interval and ranges through $(0,AT^2/4]$. Above the upper limit no maneuver exists. Otherwise $h=(T-\sqrt{T^2-4D/A})/2$ and $c=\sqrt{T^2-4D/A}$. The larger root exceeds $T/2$ when the discriminant is positive and coincides with the first at zero. At equality the coast disappears and the two triangular halves still give the required motion.

**Topic:**
Branch selection in acceleration-coast-brake motion planning

### Q3-561

**Question:**
A rate-independent actuator consists of three initially off relays with known switch-on thresholds $1,2,3$ V and unknown switch-off thresholds forming a permutation of $-1,-2,-3$ V. An on relay contributes its own constant positive force. Exact increasing voltage versus force stairs rise by $2,3,5$ N at the respective on thresholds. Starting with all off, a sweep to $2.5$ V and back down shows the first force drop at $-2$ V of size $3$ N. A fresh sweep to $3.5$ V and back shows a $5$ N drop at $-1$ V. Determine and prove the exact force after the successive turning voltages $3.5,-2.5,1.5,-1.5$ V starting all off.

**Correct Answer:**
Distinct step heights identify the relays: the $2$ V relay switches off at $-2$ V and the $3$ V relay at $-1$ V. The remaining $1$ V relay switches off at $-3$ V. After saturation the descent past $-1,-2$ V leaves only the $2$ N relay on. The next rise cannot reach either missing on threshold, and the final descent cannot reach $-3$ V. Thus the final force is $2$ N, independent of the rates along the monotone segments.

**Topic:**
Identification of a relay threshold distribution

### Q3-562

**Question:**
A play element of half-width $r>0$ obeys $y_{\rm end}=\max(y_{\rm start},u_{\rm end}-r)$ on increasing input and $\min(y_{\rm start},u_{\rm end}+r)$ on decreasing input. Its encoder plots $z=y+b$ against $u$ in mm. Two exact moving branches have equations $z=u-1$ on increasing input and $z=u+5$ on decreasing input. A run begins at $u=0$ with unknown admissible $y\in[-r,r]$. Find the infimum positive excursion $H$ for which $0\to H\to0$ erases the initial encoder uncertainty, whether it is attained, and the common final reading there.

**Correct Answer:**
On moving branches $b-r=-1,b+r=5$, hence $b=2,r=3$. The return map on initial $v\in[-3,3]$ is $\min(3,\max(v,H-3))$. For $0<H<6$ the endpoints map to $H-3$ and $3$, which differ. At $H=6$ and above both clamps give final $3$ for every initial value. The threshold $6$ mm is attained, with $z=5$ mm.

**Topic:**
Backlash width under an unknown encoder offset

### Q3-563

**Question:**
A flexible stage has a single undamped angular frequency $\omega>0$ rad/s. A monotone unit command is a finite collection of positive steps of sizes $a_j$ at times $0\le t_j\le T$ seconds, with $\sum a_j=1$. The residual vibration phasor is $\sum a_j e^{i\omega t_j}$. Determine the shortest possible window giving zero vibration and classify all optimal commands up to merging simultaneous steps.

**Correct Answer:**
Rotate by $e^{-i\omega T/2}$. For $T<\pi/\omega$ every real projection is strictly positive. At $T=\pi/\omega$ the projection is positive throughout the interior and zero at both ends, so all mass is at the ends. The two opposite phasors cancel precisely for equal mass. Two half steps attain the bound.

**Topic:**
Shortest positive vibration-cancelling command

### Q3-564

**Question:**
A sampled positioning stage has residual mode $e^{ik\theta}$ after $k$ ticks. A real causal command consists of increments $a_0,\ldots,a_n$ with sum one. The residual amplitude after shaping is $|P(e^{i\theta})|$, $P(z)=\sum_{k=0}^n a_k z^k$. Demand amplitude $O((\theta-\pi/3)^2)$ near nominal frequency. Find the least possible $n$, all coefficients there, and whether that minimum is still possible if each increment must be nonnegative.

**Correct Answer:**
Since the exponential has nonzero derivative there, the bound requires a double zero at $e^{i\pi/3}$. Reality doubles the conjugate root as well. Thus $n\ge4$ and at equality $P=c(z^2-z+1)^2$. Evaluation at one fixes $c=1$, giving $(1,-2,3,-2,1)$. This attains the unrestricted minimum and uniqueness excludes a nonnegative solution at that degree.

**Topic:**
Multiplicity of a sampled command notch

### Q3-565

**Question:**
In a vehicle chain the stable transfer between successive position deviations is $T(s)=(k+ds)/(s^2+(d+hk)s+k)$, where normalized units are used and $k,d>0$, $h\ge0$. Determine the least headway $h$ such that every sinusoidal deviation remains uniformly bounded in amplitude over arbitrarily many vehicles. Prove necessity even if amplification occurs only at very small positive frequencies.

**Correct Answer:**
After $m$ links the amplitude ratio is $|T(i\omega)|^m$. Hence boundedness requires and suffices that the magnitude never exceed one. Denominator magnitude squared minus numerator magnitude squared equals $\omega^2[\omega^2+(d+hk)^2-d^2-2k]$. A negative constant in brackets leaves an interval of amplifying frequencies. Otherwise the difference is nonnegative everywhere. Positivity of $d+hk$ selects $h_{\min}=(\sqrt{d^2+2k}-d)/k$, attained with strict attenuation for every $\omega>0$.

**Topic:**
Least headway for string attenuation

### Q3-566

**Question:**
Three parallel regulated sources supply a constant load current $I$ A at common voltage $V$. The exact static current-versus-voltage plots give $i_1=\min(4,(12-V)_+)$, $i_2=\min(3,2(11-V)_+)$ and $i_3=(10-V)_+$ in A with $V$ in volts and $x_+=\max(x,0)$. Find every $I>0$ for which the bus voltage is positive and unique and exactly one source is current-limited. Count equality at a finite cap as limited. Prove both endpoints of your range.

**Correct Answer:**
Source 2 first hits its cap at $9.5$ V, source 1 at $8$ V. Exactly one cap is active on $8<V\le9.5$. Across that interval all three sources conduct and total current is $(12-V)+3+(10-V)=25-2V$. Thus $6\le I<9$ A. For $V<12$ total current strictly increases as voltage falls because source 1 has a nonzero slope down to $8$ V and source 3 does below $10$ V. Above $12$ V the load is zero. No other equilibrium can give any load in the range.

**Topic:**
Voltage droop sharing with current limits

### Q3-567

**Question:**
A lossless line has one-way transit time $\tau$ and real voltage reflection coefficients $r_L,r_S\in(-1,1)$ at load and source. A known unit forward voltage step is launched at zero. At the load each arriving forward wave of amplitude $a$ increments measured voltage by $(1+r_L)a$, and reflects $r_La$ toward the source. The exact load-voltage staircase versus time in microseconds starts at zero, first jumps by $3/2$ V at $2$, and next jumps by $-1/4$ V at $6$. Derive the source reflection coefficient and the load voltage approached at late times, proving the time evidence is consistent with the inferred bounce sequence.

**Correct Answer:**
First arrival gives $\tau=2$ microseconds and $r_L=1/2$. The next forward arrival occurs after another $2\tau$, exactly at $6$. It has the original amplitude multiplied by $r_S r_L$ so $r_S r_L=(-1/4)/(3/2)=-1/6$, giving $r_S=-1/3$. All subsequent jumps have the same ratio since each performs another round trip. The geometric series converges to $(3/2)/(1+1/6)=9/7$ V.

**Topic:**
Reconstructing a line from reflection echoes

### Q3-568

**Question:**
A calibrated first-order temperature sensor satisfies $\dot y=-y+u$ in normalized units. Its input equals one on $[0,H]$ and zero thereafter, with $H>0$, and it starts at zero. The output plot has two crossings of level $1/4$, exactly $\log 4$ time units apart. Infer $H$ and both crossing times, proving the chosen branches actually ascend and descend respectively.

**Correct Answer:**
The rise $1-e^{-t}$ yields $t_1=\log(4/3)$. After shutoff the output is $(e^H-1)e^{-t}$, so $e^H-1=e^{t_1+\log4}/4=4/3$. Thus $H=\log(7/3)$ and $t_2=\log(16/3)$. The ordering $4/3<7/3<16/3$ validates the two distinct branches, which are strictly monotone. No other shutoff duration satisfies the falling-crossing equation.

**Topic:**
Endpoint ambiguity in sensor timestamp matching

### Q3-569

**Question:**
A sensor outputs $y_k=e_k+c e_{k-1}$ for real $c$, where zero-mean input samples are uncorrelated with common unknown variance $v>0$. An exact covariance stem plot in squared volts has height $5$ at lag zero, $2$ at lag one and zero for every larger positive lag. Determine all $(c,v)$ and decide which allow causal recovery of $e$ from $y$ by an absolutely summable linear filter. Prove both exclusion and sufficiency.

**Correct Answer:**
The two nonzero stems give $v(1+c^2)=5,vc=2$. Eliminating $v$ yields $2c^2-5c+2=0$. The pairs are $(1/2,4)$ and $(2,1)$, both reproducing every stem. Convolution with the forward taps must equal a unit impulse. Comparing successive coefficients forces inverse taps $1,-c,c^2,\ldots$, absolutely summable precisely for $|c|<1$. Only the first pair qualifies.

**Topic:**
Disambiguation of a moving-average sensor inverse

### Q3-570

**Question:**
A scalar plant obeys $y=gu+w$ and controller $u=r-ky$, with real unknown $g,k$ and $1+gk\ne0$. All variables have zero mean, and the probe $r$ and disturbance $w$ are uncorrelated. An exact covariance chart lists $\operatorname{var}r=6$, $\operatorname{cov}(r,u)=2$, $\operatorname{cov}(r,y)=4$, and $\operatorname{var}u=3$ in normalized units. Recover the disturbance variance and determine whether the open-loop least-squares slope $\operatorname{cov}(u,y)/\operatorname{var}u$ recovers the plant gain. Verify feasibility by constructing consistent second moments.

**Correct Answer:**
Correlating the plant and controller with $r$ gives $g=4/2=2$ and $k=(6-2)/4=1$. Then $3u=r-w$, so $9\cdot3=6+\operatorname{var}w$, giving $21$. Since $y=r-u$, $\operatorname{cov}(u,y)=2-3=-1$ and the slope is $-1/3$. Independent centered inputs with variances $6,21$ yield these moments by the same closed-loop equations, so the negative slope is feasible.

**Topic:**
Identification with a noisy feedback regressor

### Q3-571

**Question:**
Two sensors at a fixed angular frequency measure a scalar disturbance with complex response vector $v$, plus mutually uncorrelated additive noises of equal unknown power $n\ge0$ independent of the disturbance. Absorb disturbance power into $v$, so the exact cross-spectrum is $S=vv^*+nI=\begin{pmatrix}5&2i\\-2i&5\end{pmatrix}$ in normalized units. Determine $n$ and the unique complex linear combiner $w^*y$ with $w_1=1$ that rejects the disturbance. Prove the simultaneous rejection and normalization constraints determine the phase of the second coefficient.

**Correct Answer:**
The eigenvalues are $3,7$. Positivity and rank one of $S-nI$ require $n=3$, since $n=7$ leaves a negative eigenvalue. Rejection means $w^*v=0$, equivalently $(S-3I)w=0$. Its first row gives $w_2=i$ and the second row agrees. Thus the output is $y_1-i y_2$. A realization is $v=\sqrt 2(1,-i)^T$; changing its common phase preserves the conclusion.

**Topic:**
Noise-free directions in a two-sensor spectrum

### Q3-572

**Question:**
Two unbiased sensors have noise standard deviations $1,2$ V. Calibration bounds their correlation $\rho$ to $[-1/2,3/4]$. For unbiased output $w y_1+(1-w)y_2$ with any real $w$, minimize worst-case noise variance and determine every least-favorable correlation at the optimal weight. In particular account for the possibility of negative weights.

**Correct Answer:**
Variance is $w^2+4(1-w)^2+4\rho w(1-w)$. On $[0,1]$ its maximum is $2w^2-5w+4$, strictly decreasing there. Outside that interval its maximum is $7w^2-10w+4$, whose vertex lies inside $[0,1]$ and which exceeds one for $w>1$ or $w<0$. The unique optimum is $w=1$ with variance $1$ square volt. The cross term vanishes there so the entire allowed correlation interval is least favorable.

**Topic:**
Optimal blending under an unidentified sensor correlation

### Q3-573

**Question:**
In normalized planar stage coordinates $M a=f$, with constant symmetric positive definite mass $M$. Sweeping every unit force direction produces an exact acceleration contour $5a_1^2+8a_1a_2+5a_2^2=1$. A controller must apply a force along the positive first coordinate and achieve $a_1=1$. Find its magnitude and the induced transverse acceleration. Prove why the contour plus the physical hypothesis fixes the sign of the transverse acceleration.

**Correct Answer:**
The contour matrix equals $M^TM=M^2$ by homogeneity. Its unit diagonal and antidiagonal directions $(1,\pm1)/\sqrt2$ have eigenvalues $9,1$ respectively. Since $M$ commutes with its square it preserves these distinct eigenspaces and positivity selects eigenvalues $3,1$. Thus $M=\begin{pmatrix}2&1\\1&2\end{pmatrix}$. With $f_2=0$ one gets $a_2=-1/2$ and $f_1=3/2>0$. Other square-root sign choices violate positive definiteness.

**Topic:**
Inertial identification from a sampled acceleration ellipse

### Q3-574

**Question:**
A mechanism in normalized units has generalized velocity $v=(v_1,v_2)$, inertia $M=\mathrm{diag}(2,1)$ and pre-impact velocity $(1,2)$. A clutch imposes $v_1-v_2=c$ at impact by delivering only an impulse $J(1,-1)^T$. For which real belt speeds $c$ is kinetic energy after engagement strictly smaller than before? Derive the range by eliminating the impulse and account for both equality endpoints.

**Correct Answer:**
Momentum balance gives $v^+=(1+J/2,2-J)$ and hence $J=2(c+1)/3$. The energy change is $J(v_1^--v_2^-)+J^2(1/2+1)/2=-J+3J^2/4=(c^2-1)/3$. Thus strict loss requires $-1<c<1$. At $c=-1$ the clutch needs no impulse. At $c=1$ a nonzero impulse reverses the relative velocity at equal energy. Both velocities satisfy the imposed constraint.

**Topic:**
Impulse transmission through a moving constraint

### Q3-575

**Question:**
A conservative positioning axis obeys $\ddot x=-\alpha x-\beta x^3$ in normalized units. Exact velocity-versus-position plots on two closed orbits show $(x,\dot x)=(1,0),(0,\sqrt{3/2})$ on one and $(2,0),(0,\sqrt{12})$ on the other. Without evaluating an elliptic integral, prove whether the oscillation period strictly increases, strictly decreases or stays constant with positive turning amplitude $A$. Justify convergence at each turning point.

**Correct Answer:**
Energy conservation yields $\alpha+\beta/2=3/2$ and $4\alpha+8\beta=12$, giving $\alpha=\beta=1$. The quarter-period from $0$ to $A$ follows by separating energy and setting $x=Au$: it is $\int_0^1[(1-u^2)+(A^2/2)(1-u^4)]^{-1/2}du$. Reflection symmetry gives four such legs. The integrand is strictly decreasing with $A>0$ in the interior and bounded by $(1-u^2)^{-1/2}$, integrable at the endpoint. The period strictly decreases.

**Topic:**
Amplitude-dependent resonance from a phase portrait

### Q3-576

**Question:**
A normalized actuator obeys $\epsilon\dot x=-x+t$, $\dot y=-y+x$ with $x(0)=y(0)=0$ and $\epsilon>0$. A reduced controller model sets $x=t$ and predicts $y_r$ from the same output equation and initial state. Determine the sharp uniform absolute output error over $t\ge0$ for every $\epsilon$, including $\epsilon=1$, and decide whether finite time realizes it.

**Correct Answer:**
The actuator deficit $t-x=\epsilon(1-e^{-t/\epsilon})$ is strictly increasing from zero to $\epsilon$. The output deficit is its convolution with $e^{-t}$, so it is nonnegative and strictly below $\epsilon(1-e^{-t})$ at each $t>0$. For any fixed $T$, the part driven after $T$ is at least $\epsilon(1-e^{-T/\epsilon})(1-e^{-(t-T)})$. Sending $t$ and then $T$ to infinity proves convergence to $\epsilon$. The supremum is $\epsilon$, unattained, with the convolution argument also valid for coincident rates.

**Topic:**
Slow manifold error under a ramp command

### Q3-577

**Question:**
A heater with $\dot x=q-x$ in normalized units alternates $q=3$ for $h$ seconds and $q=0$ for $c$ seconds each cycle. An exact timing plot bounds the heating segment by $\log2\le h\le\log3$ and the cooling segment by $\log2\le c\le\log4$. Durations vary independently between cycles. Starting at any $x_0\in[0,3]$, sample the temperature at the beginning of heating. Find the smallest closed interval containing every possible subsequential limit of those samples and prove sharpness.

**Correct Answer:**
The one-cycle map is $F(x)=e^{-c}[3-(3-x)e^{-h}]$. On $[0,3]$ it increases with $x,h$ and decreases with $c$, and preserves that interval. Thus the extreme iterates are bounded below by repeated application of $L(x)=(3+x)/8$ and above by repeated application of $U(x)=1+x/6$ from the same start. Their fixed points are $3/7$ and $6/5$ and their slopes have absolute value below one. Iterating encloses every subsequential limit in $[3/7,6/5]$. Holding each corresponding timing pair fixed realizes its endpoint as a limit, proving minimality.

**Topic:**
Sharp temperature band under timing jitter

### Q3-578

**Question:**
A rotating shaft has unknown absolutely continuous angle $\theta(t)$ in radians with $|\dot\theta|\le v$ almost everywhere and known exact endpoint readings $\theta(0)=0,\theta(T)=D$, $0<D<vT$. A controller interpolates linearly between the endpoints. Find the largest possible absolute interpolation error over all admissible trajectories and times, and characterize the trajectories attaining a positive error of that size.

**Correct Answer:**
At time $t$, $\theta(t)\le\min(vt,D+v(T-t))$. Subtracting $Dt/T$ gives intersecting affine branches, strictly rising then falling, with maximum at $t=(T+D/v)/2$. The positive error there is $(v^2T^2-D^2)/(2vT)$. Time reversal $\tilde\theta(t)=D-\theta(T-t)$ interchanges positive and negative errors. Equality at the positive maximum saturates both integrated speed inequalities, forcing slopes $v,-v$ almost everywhere on the respective legs. This tent is admissible and proves sharpness.

**Topic:**
Worst timing error for a synchronized encoder

### Q3-579

**Question:**
A sampled regulator for $\dot x=-a x+u+t$, $a>0$, holds $u=-t_k-\lambda h$ on $[t_k,t_k+h)$ for a fixed sampling period $h>0$. Determine the unique fraction $\lambda$ that keeps $x(t_k)=0$ for every tick starting at zero. Prove that the fraction lies strictly between $1/2$ and $1$ for every positive $ah$.

**Correct Answer:**
Variation of constants gives a one-step forcing integral proportional to $\int_0^h e^{as}(s-\lambda h)\,ds$. The unique cancellation fraction is its weighted mean of $s/h$, namely $1/(1-e^{-ah})-1/(ah)$. It is strictly below one since positive weight lies in the interior. Pairing $s<h/2$ and $h-s$ shows the integral of $(s-h/2)e^{as}$ is strictly positive. Induction gives zero at every tick, and necessity follows already at the first.

**Topic:**
Midpoint hold versus exact cancellation of a ramp disturbance

### Q3-580

**Question:**
A discrete oscillator has $x_{k+1}=R(\theta)x_k$, where $R$ rotates the plane counterclockwise by $\theta$. Its scalar sensor reads the first coordinate on even ticks and the second on odd ticks, starting at zero index. Classify all angles modulo $2\pi$ for which even an infinite output sequence fails to determine $x_0$, and give the invisible initial subspace in each such case.

**Correct Answer:**
The first two measurement rows are $(1,0)$ and $(\sin\theta,\cos\theta)$. Unless $\cos\theta=0$ they recover both coordinates. At $\theta=\pi/2,3\pi/2$, $R^2=-I$; every pair of rows repeats up to alternating sign. Hence every later row annihilates precisely the same unmeasured direction, and the invisible space is $\operatorname{span}(0,1)^T$ in both cases.

**Topic:**
Periodic sensor blindness under alternating outputs

### Q3-581

**Question:**
A series lead element $C(s)=K(1+s/z)/(1+s/p)$ has $0<z<p$, $K>0$. Its exact phase-versus-log-frequency plot reaches a single maximum of $\pi/6$ rad at $6$ rad/s. The magnitude there is $4$. Find all three parameters and prove no alternative assignment of corner frequencies fits.

**Correct Answer:**
The tangent of phase is $\omega(p-z)/(pz+\omega^2)$, maximized only at $\sqrt{pz}=6$. There its value is $(p-z)/(2\sqrt{pz})=1/\sqrt3$, so $p-z=4\sqrt3$. The positive roots with product $36$ are $p=6\sqrt3,z=2\sqrt3$ (the other quadratic solution makes a frequency negative). At this frequency the magnitude is $K\sqrt{p/z}=K\sqrt3$, hence $K=4/\sqrt3$. The maximum lies in $(0,\pi/2)$, so tangent inversion adds no phase ambiguity.

**Topic:**
Lead network reconstruction from log-frequency symmetry

### Q3-582

**Question:**
In normalized units a nonlinear feedback test for a stable plant $G=1/(s+1)^2$ certifies a sector upper bound $k>0$ when some $q\ge0$ gives $\Re[(1+iq\omega)G(i\omega)]>-1/k$ for all real $\omega$. Determine the smallest $q$ that works simultaneously for every finite $k>0$, and show why any smaller $q$ fails for a finite sector.

**Correct Answer:**
Multiplication by $(1-i\omega)^2$ gives real numerator $1+(2q-1)\omega^2$ over $(1+\omega^2)^2$. To work for arbitrarily large $k$ the real part must be nonnegative everywhere. This holds for $q\ge1/2$, including equality even as the real part tends to zero. For any smaller $q$, choose $\omega^2>1/(1-2q)$; the resulting negative real value $-b$ fails the strict test at $k=1/b$. Thus $1/2$ is attained.

**Topic:**
Popov inequality as a sharp operating-sector certificate

### Q3-583

**Question:**
A normalized unity-DC stable transfer has impulse response $g(t)=A e^{-t}-B e^{-2t}+C e^{-3t}$ for $t\ge0$, with $A,C>0$, $B\ge0$. For a given $A,C$ first disregard DC normalization and derive the exact largest $B$ allowing a nondecreasing step response. Then specify the necessary and sufficient condition on $A,C$ for the unity-DC choice of $B$ to be admissible.

**Correct Answer:**
Set $r=e^{-t}$. Nonnegativity of the derivative of the step requires $B\le A/r+Cr$ for all $0<r\le1$. The derivative $C-A/r^2$ gives the sharp bound $M=2\sqrt{AC}$ if $A\le C$ and $M=A+C$ otherwise. The minimum occurs at $\sqrt{A/C}$ or $1$, so equality is allowed. DC integration fixes $B=2(A+C/3-1)$. Consequently admissibility is exactly $0\le2(A+C/3-1)\le M$; any violation either contradicts the residue condition or yields a negative derivative somewhere.

**Topic:**
Monotone closed-loop step despite a negative residue

### Q3-584

**Question:**
A causal continuous-time plant maps $u$ to $y$ by $\dot x=x+u,\ y=x+2u$, with $x(0)=0$, in normalized units. A controller demands an absolutely continuous bounded output $r$ vanishing after time $T$ and may preinitialize $x(0)$ only if necessary. Characterize the references achievable with bounded $x,u$ and zero initialization. For other references find the unique initialization that permits bounded tracking.

**Correct Answer:**
Eliminate $u=(r-x)/2$, giving $\dot x=(x+r)/2$. Thus $x(t)=e^{t/2}[x(0)+\frac12\int_0^t e^{-s/2}r(s)\,ds]$. After $T$ boundedness forces the bracket to vanish. From rest this is exactly the zero weighted moment condition; in general the unique initial state is minus half that integral through $T$. The reconstructed state and input are bounded on the compact interval and both vanish afterward. The algebraic output relation verifies exact tracking.

**Topic:**
Isolation of an unstable internal zero under inversion

### Q3-585

**Question:**
A positive-gain root-locus instrument obeys $s^2+(a+K)s+b+\sigma K=0$ with real unknown $a,b,\sigma$. Its exact coefficient-plane plot has a double pole at $s=-2$ when $K=1$ and one root at $s=-1$ when $K=3$. Infer whether arbitrarily increasing $K$ preserves asymptotic stability and, if it fails, determine the first nonnegative gain where it fails.

**Correct Answer:**
At $K=1$ the polynomial is $(s+2)^2$, giving $a=3,b+\sigma=4$. At $K=3$, substitution gives $1-6+b+3\sigma=0$, so $2\sigma=1,b=7/2$. For all $K\ge0$ both coefficients $3+K,7/2+K/2$ are strictly positive. A quadratic with these signs has either a negative real pair or a complex pair of negative real part. Thus arbitrary increase preserves stability and no such gain exists.

**Topic:**
Feedback sign calibration from a closed-loop pole contour

### Q3-586

**Question:**
An oscilloscope reports the exact steady trajectory $u=\cos t$, $y=3\cos t+4\sin t$ with $t$ in seconds and angular frequency $1$ rad/s, in normalized units. A controller estimates signed mean power by two equally weighted point samples of $uy$ separated by a tunable delay $h$. Determine all positive $h$ for which the estimate is exact regardless of initial phase, and prove that a single fixed-phase-independent sample cannot suffice.

**Correct Answer:**
The product is $3/2+(3/2)\cos 2t+2\sin 2t$. Its mean is $3/2$ and its oscillating coefficient is nonzero. Averaging two samples multiplies the complex second-harmonic coefficient by $(1+e^{2ih})/2$. Exactness for every start phase forces this factor to vanish, so $h=\pi/2+m\pi$ seconds for integers $m\ge0$. Each such delay cancels the oscillation. One sample leaves its amplitude unchanged and varies with phase.

**Topic:**
Frequency-weighted quadrature bias in power measurement

### Q3-587

**Question:**
A scalar integrator obeys $x_{k+1}=x_k+u_k$. A two-tick regulator minimizes $u_0^2+u_1^2+p x_2^2$, $p>0$. A cheaper implementation permits a command only on the first tick and then coasts, minimizing $u_0^2+q x_2^2$. Determine every $q\ge0$ giving identical first commands for all initial states and whether the minimized costs are then equal. Justify uniqueness without assuming equal terminal states.

**Correct Answer:**
For fixed $x_1$, completion of the square gives $u_1=-px_1/(1+p)$ and remaining minimum $p x_1^2/(1+p)$. Thus $q=p/(1+p)$ makes the two first-stage objectives identical, including their minima. The first command under a terminal penalty $q$ is $-q x_0/(1+q)$. The coefficient is strictly monotone, so matching on any nonzero $x_0$ forces the same $q$. Terminal states need not coincide.

**Topic:**
Terminal penalty equivalence across a missing control tick

### Q3-588

**Question:**
A sampled actuator obeys $y_k=u_k-2u_{k-1}$ on integer ticks. To reproduce a unit output only at tick zero, permit unrestricted prehistory but require bounded input on the whole integer line. Find its unique bounded command and, given $0<\delta<1/2$, determine the least integer $m\ge0$ for which discarding all commands at $k<-m$ introduces peak output error at most $\delta$. Commands at all retained ticks must equal the bounded solution.

**Correct Answer:**
For $k\ge1$ boundedness forces $u_0=0$. The impulse equation fixes $u_{-1}=-1/2$ and backward recursion gives $u_{-j}=-2^{-j}$ for $j\ge1$. This bounded solution is unique. Truncating before $-m$ removes the cancellation from its predecessor only at the first retained tick, with error magnitude $2|u_{-m-1}|=2^{-m}$, also at $m=0$ when all commands vanish. Earlier outputs are zero and later ones agree. The least integer is $\lceil\log_2(1/\delta)\rceil$.

**Topic:**
Least preview for a constrained inverse pulse

### Q3-589

**Question:**
A sensor bias network is modeled by series resistance $R_0\ge0$ and any finite number of series-connected parallel RC branches. Each branch contributes $r/(1+s\tau)$ with $r,\tau>0$ in normalized units. Its exact rational impedance is $(2s^2+12s+13)/(s^2+5s+4)$. Find the least number of parallel branches and their parameters up to permutation, or prove infeasibility. Explain why allowing repeated time constants cannot reduce that count.

**Correct Answer:**
Division gives $2+(2s+5)/[(s+1)(s+4)]$. Partial fractions yield $1/(s+1)+1/(s+4)$. Thus $R_0=2$ and the branch pairs $(r,\tau)$ are $(1,1),(1/4,1/4)$. Each distinct pole needs a distinct time constant, and equal-time branches add their positive resistances. With two branches there is one per pole and residues fix both uniquely. Their direct sum gives the stated impedance.

**Topic:**
Minimum resistor count for an impedance response

### Q3-590

**Question:**
A two-node thermal network satisfies $C_1\dot x=u-g(x-y)$ and $C_2\dot y=g(x-y)-hy$, with all parameters positive and initial temperatures zero. In normalized units an exact plot of the driving-point impedance $Z=X/U$ gives $Z(0)=2$, $\lim_{s\to+\infty}sZ(s)=1/3$, and its unique zero is $s=-4$. An independent steady plot gives $y/x=1/2$ under constant nonzero heating. Determine both capacitances and prove that the zero used for inference cannot be a cancelled pole.

**Correct Answer:**
At equilibrium $u=hy$ and $u=g(x-y)$; $y/x=1/2$ forces $g=h$, and $Z(0)=1/g+1/h=2$ gives $g=h=1$. Eliminating $y$ gives $Z=(C_2s+g+h)/[(C_1s+g)(C_2s+g+h)-g^2]$. At a numerator zero the denominator is $-g^2\ne0$. The high-frequency limit is $1/C_1$, so $C_1=3$, and the zero gives $C_2=(g+h)/4=1/2$. All values are positive and reproduce the observations.

**Topic:**
Identifying thermal capacitance behind a hidden node

### Q3-591

**Question:**
For a unit-mass two-coordinate stage $\ddot x=-Kx$ with $K=\begin{pmatrix}a&-c\\-c&b\end{pmatrix}$ and $c>0$, the free modal angular frequencies on an exact spectral plot are $1$ and $3$ rad/s. Clamping the first coordinate gives a single peak at $\sqrt5$ rad/s. Determine the compliance in the first coordinate under a unit static force applied in the second and prove why the coupling sign matters for this inference.

**Correct Answer:**
The clamped squared frequency gives $b=5$. The trace and determinant of $K$ are $10$ and $9$, so $a=5$ and $c^2=16$. Positivity selects $c=4$. The off-diagonal element of $K^{-1}$ is $c/9=4/9$, the requested displacement in normalized force/displacement units. The determinant and trace alone are invariant under $c\mapsto-c$ whereas the compliance reverses sign, so the sign hypothesis is essential.

**Topic:**
Recovering hidden coupling from free and clamped spectra

### Q3-592

**Question:**
A semi-infinite sensor ladder is defined as the limit of finite truncations. Each section places a unit series resistor before a unit shunt resistor in parallel with the rest. Resistances are in ohms. Allow any termination $0\le R\le\infty$ at depth $n$. Prove the input resistance converges to the same value uniformly in the termination, and find that value and an explicit geometric error bound for $n\ge1$.

**Correct Answer:**
One section transforms $R$ by $F(R)=1+R/(1+R)$, with $F(\infty)=2$. After one step all values lie in $[1,2]$. There $F'(R)\le1/4$, so each further step contracts distances by $1/4$. A fixed point solves $r^2-r-1=0$, with only $r=(1+\sqrt5)/2$ in the interval. Consequently $|F^n(R)-r|\le(1/4)^{n-1}$ for all terminations; this uniform bound proves convergence and excludes dependence on the far end.

**Topic:**
Equivalent conductance of an infinite passive ladder

### Q3-593

**Question:**
Two resistive dividers are connected in parallel across an ideal fixed unit supply. The left divider has positive resistances $a,b$ from supply to midpoint to ground, the right has $c,d>0$ in the same order. A wire of unknown positive conductance may connect the two midpoints. Using only exact supply-current measurements with the wire inserted and removed, characterize when *every* wire conductance is undetectable and prove that otherwise *each* positive conductance is detectable.

**Correct Answer:**
With open midpoints the voltages are $b/(a+b)$ and $d/(c+d)$, equal exactly when $bc=ad$. For fixed boundary voltages the actual internal voltages uniquely minimize total resistive dissipation: stationarity gives the two current-balance equations and the grounded quadratic part is positive definite. Adding the wire adds $\gamma(v_L-v_R)^2$. The minimum is unchanged precisely if the unique old minimizer has equal midpoint voltages (both nonnegative increments over the old minimum must vanish). Otherwise the attained minimum strictly rises for every $\gamma>0$. At unit voltage the dissipation equals supply current by summing nodal power balances. Thus equality of the products is the full invisibility condition.

**Topic:**
Detectability of a broken bridge wire

### Q3-594

**Question:**
A controller switches a resistive sensor between positive values $R_1<R_2$ at duty $\lambda\in[0,1]$. A nominal model predicts mean current at fixed positive voltage $V$ using the arithmetic mean resistance, while actual current is averaged over a period. Find the duty maximizing the ratio of actual to predicted mean current and obtain the sharp ratio. Use it to determine exactly when the nominal model is unbiased.

**Correct Answer:**
The ratio is $[\lambda/R_1+(1-\lambda)/R_2][\lambda R_1+(1-\lambda)R_2]=1+\lambda(1-\lambda)(R_2-R_1)^2/(R_1R_2)$. The positive coefficient makes equality with one possible only at the two endpoints. Completing the square gives the unique maximum at $\lambda=1/2$, with ratio $(R_1+R_2)^2/(4R_1R_2)$. Equal dwell times achieve it.

**Topic:**
Averaging bias in a switched parallel resistance

### Q3-595

**Question:**
A unit-mass three-cart model has orthonormal undamped mode shapes $(1,1,1)/\sqrt3$, $(1,0,-1)/\sqrt2$, $(1,-2,1)/\sqrt6$ and distinct positive natural frequencies. Weak grounded viscous dampers have coefficients $\epsilon d_i$ with $d_i\ge0$. For mode $v$ the leading decay rate divided by $\epsilon$ is $v^T\mathrm{diag}(d_i)v/2$. An exact decay-rate plot in mode order shows $1,1/2,3/2$ in normalized units. Determine every compatible damping distribution and the range of total damping on the two outer carts. Establish attainability.

**Correct Answer:**
The readings imply $d_1+d_2+d_3=6$, $d_1+d_3=2$, and $d_1+4d_2+d_3=18$. The first two yield $d_2=4$, and the third then holds. All solutions are $(t,4,2-t)$ for $0\le t\le2$, so outer damping is exactly $2$. Every member is physically nonnegative and substituting it reproduces each reading, including both endpoints.

**Topic:**
Damping location from first-order modal decay

### Q3-596

**Question:**
A hybrid actuator in normalized units starts each cycle at height $x>0$ with zero velocity, falls with acceleration $-2$, and upon hitting zero rebounds with upward speed $r$ times its impact speed plus $b$, where $0<r<1$ and $b>0$. An exact return plot of consecutive apex heights contains $(1,9/4)$ and $(4,4)$. Prove convergence from every positive initial apex and find the limiting time between successive impacts.

**Correct Answer:**
An impact speed is $2\sqrt{x}$, so the next apex has square root $r\sqrt{x}+b/2$. The plot gives $r+b/2=3/2$, $2r+b/2=2$, hence $r=1/2,b=2$. In square-root coordinates the affine iteration contracts to $2$. Launch speed thus tends to $4$, and upward and downward flight each take half the launch speed in time units. The limiting impact interval is $4$. Positivity ensures a flight occurs after every reset.

**Topic:**
Inferring a reset law from an event section

### Q3-597

**Question:**
A position recorder clips a free normalized ballistic trajectory $x(t)=x_0+vt-t^2$ at ceiling $C$, displaying $\min(C,x(t))$. An exact trace has a flat top from $t=1$ to $4$ seconds and displays $0$ at $t=0$. A safety cutout trips if the true height reaches $8$ at any time after launch. Determine whether it trips and the total time it stays at or above $8$, even though the peak is censored.

**Correct Answer:**
At both ends of the plateau $x=C$, so $x(t)-C=-(t-1)(t-4)$. Since $x_0=0$, $C=4$, $v=5$. The actual trajectory peaks at $25/4<8$, so the cutout never trips and the duration is zero. The inferred polynomial is below the ceiling outside the specified interval and above inside, which validates the clipping branch.

**Topic:**
Back-calculation of initial velocity from clipping intervals

### Q3-598

**Question:**
A scalar digital servo iterates $x_{k+1}=x_k-\Delta\lfloor x_k/\Delta+1/2\rfloor$ for $\Delta>0$. A second identical stage is then clocked repeatedly with the same law but an offset reference $r$; its update is $x\mapsto x-\Delta\lfloor(x-r)/\Delta+1/2\rfloor$. Starting from arbitrary $x_0$, alternate the first and second stages forever. Determine exactly which $r$ guarantee a constant trajectory after finitely many updates for every initial state and prove what happens to the other residue classes.

**Correct Answer:**
Each update preserves $x$ modulo $\Delta$ and picks its unique representative in $I_0=[-\Delta/2,\Delta/2)$ or $I_r=r+I_0$, respectively. After two updates the pattern repeats. A residue settles iff its two representatives coincide, namely iff its $I_0$ representative belongs to $I_r$. Every residue settles exactly when $I_0\subset I_r$, equivalent to $r=0$ as the half-open intervals have equal length. Other residues alternate between distinct representatives, including the exact ties as prescribed by the half-open intervals.

**Topic:**
Quantizer deadband and boundary tie breaking

### Q3-599

**Question:**
An $n$-stage normalized controller, $n\ge2$, has state matrix $A$ with diagonal $-a$, equal adjacent upper and lower entries $b>0$, and zeros elsewhere. Unknown $a>0$ is fixed, but the designer may choose the number of stages. Determine all ratios $a/b$ for which every finite chain is asymptotically stable but no uniform positive exponential decay rate works across lengths in the Euclidean norm.

**Correct Answer:**
The vector with components $\sin(jm\pi/(n+1))$, $1\le j\le n$, satisfies the zero endpoint recurrence and has eigenvalue $-a+2b\cos(m\pi/(n+1))$. The $n$ distinct eigenvalues exhaust the spectrum. The largest increases to $-a+2b$ from below, and symmetry gives $\|e^{At}\|_2=e^{t\lambda_{\max}}$. If $a<2b$ some long chain is unstable; if $a>2b$ the uniform rate $a-2b$ works. Exactly $a/b=2$ has the requested property, since each largest eigenvector rules out faster-than-modal decay.

**Topic:**
Pole stability from a symmetric tridiagonal pencil

### Q3-600

**Question:**
A scalar error obeys $\dot e=-ae+1$ for the first second of each two-second cycle and $\dot e=-be$ for the next second, with $a,b>0$. An exact steady ripple plot gives start and midpoint readings $1/4,1/2$. Find $b$ and prove that exactly one $a$ fits, giving a scalar equation and a rational isolating interval for it. Verify the ripple is uniquely attracting.

**Correct Answer:**
Return to $1/4$ from $1/2$ gives $b=\log 2$. At midpoint the value is $F(a)=e^{-a}/4+\int_0^1e^{-at}dt$. Both contributions strictly decrease continuously, from combined $5/4$ toward zero. At $a=1$, $F=1-3/(4e)>1/2$; at $a=2$, $F=1/2-e^{-2}/4<1/2$. Thus $F(a)=1/2$ has a unique solution in $(1,2)$. The full cycle map is affine with slope $e^{-a-b}<1$, so its realized fixed ripple attracts every initial condition.

**Topic:**
Recovering a periodic gain schedule from its ripple

### Q3-601

**Question:**
For $\dot x=v,\dot v=u$ starting at $(0,0)$ and ending at $(1,0)$ at time one, an actuator must be silent throughout one interval $[a,a+1/3]$, $0\le a\le2/3$. The scheduler chooses its position and a real square-integrable command. Find all optimal blackout positions minimizing $\int_0^1u^2dt$ and the attained minimum. Prove why moving the blackout either way from an optimum cannot improve the cost.

**Correct Answer:**
On the available times $E$, the velocity and position moments are $\int u=0$ and $-\int tu=1$. Subtracting the available-time mean $\mu$ from $t$ leaves the latter moment unchanged. Cauchy-Schwarz gives minimal energy $1/J$ with $J=\int_E(t-\mu)^2dt$, attained by $u=(\mu-t)/J$ on $E$, zero elsewhere. Write $d=a+1/6-1/2$ for the missing interval's center relative to $1/2$. Then $\int_E(t-1/2)^2dt=1/12-1/324-d^2/3$, and $\mu-1/2=-d/2$. Recentring subtracts $(2/3)d^2/4$, so $J=13/162-d^2/2$. It is strictly largest at $d=0$, forcing $a=1/3$ and energy $162/13$.

**Topic:**
Optimal location of an actuator blackout

### Q3-602

**Question:**
Two real static two-channel calibration models have unknown difference matrix $E$. An exact squared-error contour experiment measures $\|Eu\|^2$ as $4$ at $(1,0)$, $1$ at $(0,1)$ and $7$ at $(1,1)$. Inputs are constrained by $u_1^2+2u_2^2=1$. Determine the maximum output discrepancy and all maximizing input directions, without assuming the signs of individual output errors.

**Correct Answer:**
The three readings determine $E^TE=\begin{pmatrix}4&1\\1&1\end{pmatrix}$ by polarization, a positive definite matrix so the readings are feasible. The ellipsoidal Rayleigh quotient has eigenvalues from $(4-\lambda)(1-2\lambda)-1=0$, hence $(9\pm\sqrt{57})/4$. Converting by the positive square root of the constraint matrix reduces to an ordinary symmetric Rayleigh quotient. For the larger $\lambda$, the maximizing vectors satisfy $u_2=(\lambda-4)u_1$ and normalize to $\pm(1,\lambda-4)/\sqrt{1+2(\lambda-4)^2}$. The discrepancy is $\sqrt\lambda$.

**Topic:**
Direction of maximum discrepancy between plant models

### Q3-603

**Question:**
A real feedback pencil has characteristic polynomial $p_K(s)=(s+2)^3+K(s+2)+K$, with signed real adjustment $K$. Determine the number of distinct real poles for every $K$ and the multiplicity and positions of poles at all transitions. Establish the classification from an extremum test or discriminant with the degeneracies checked directly.

**Correct Answer:**
Shift $x=s+2$. The depressed cubic has discriminant $-4K^3-27K^2=-K^2(4K+27)$. For $K<-27/4$ this is positive and all three roots are real and distinct; for $K>-27/4$, $K\ne0$, it is negative and exactly one is real. At $K=0$ there is a triple pole $s=-2$. At $K=-27/4$ the factorization is $(x+3/2)^2(x-3)$, hence a double pole $s=-7/2$ and a simple pole $s=1$. These are all transition values.

**Topic:**
Critical gain at a cubic exceptional point

### Q3-604

**Question:**
Two stable SISO plants $P_1=(s+1)/(s+3)$ and $P_2=(s+2)/(s+3)$ may each receive a separate stable proper feedforward controller $F_i$ such that $P_iF_i=M$. Demand real rational strictly proper common $M$ of DC gain one and additionally require that $F_i$ have no poles except at $-4$. Find the least possible McMillan degree of $M$ and characterize all models at that degree. Count poles of $M$ after cancellation.

**Correct Answer:**
Because $F_i=M(s+3)/(s+i)$, each plant zero $-1,-2$ must be a zero of $M$. A strictly proper $M$ therefore needs at least three poles counted with multiplicity. Any pole away from $-4$ can survive in $M$ only at $-3$, with multiplicity at most one, since $s+3$ removes just one factor. Thus at degree three $M=c(s+1)(s+2)/[(s+3)^j(s+4)^{3-j}]$, $j=0,1$. DC gain fixes $c=3^j4^{3-j}/2$. Both choices give stable proper $F_i$ with only allowed poles, so both are attainable.

**Topic:**
Common reference prefilter for two shifting plant zeros

### Q3-605

**Question:**
A periodic two-channel sampler reports $z_k=g_{k\bmod2}\cos(\omega k+\phi)$ with positive gains, unknown phase, and known $0<\omega<\pi/2$. Exact normalized stems at $k=0,1,2,3$ are $1,0,-1,-2$. Determine every compatible $\omega,\phi,g_0,g_1$ modulo $2\pi$ for phase, or establish the precise nonidentifiability if any. Validate all four samples.

**Correct Answer:**
The zero forces $\omega+\phi=\pi/2+n\pi$. Then the first and third stems are opposite automatically. The first is $g_0(-1)^n\sin\omega=1$, so $n$ is even. The fourth is $-g_1\sin2\omega=-2$, hence $g_0=1/\sin\omega$, $g_1=2/\sin2\omega$, $\phi=\pi/2-\omega$ modulo $2\pi$. Every frequency in the full open interval gives finite positive gains and substitution recovers all four stems. The apparent equal spacing of the first three ordinates supplies no further frequency constraint.

**Topic:**
Recovery of interleaved ADC gains

### Q3-606

**Question:**
A scalar sampled servo alternates $x_{2j+1}=2x_{2j}+u$ and $x_{2j+2}=b x_{2j+1}+u$ with constant command $u=1$. An exact steady plot reports a mean of $5/2$ over the two phase readings. Determine $b$, check attraction from arbitrary initial states, and decide whether replacing phase gains by their arithmetic mean would predict the correct steady mean.

**Correct Answer:**
Writing the readings $v,w$ gives $v+w=5$, $w=2v+1$, hence $v=4/3,w=11/3$. Closure forces $b=(v-1)/w=1/11$. The two-tick perturbation factor is $2/11$, proving attraction even though the first phase expands. The arithmetic mean gain is $23/22>1$, so the replacement predicts no attracting steady mean (its fixed state is $-22$). Reconstructing $v,w$ confirms the given mean.

**Topic:**
Lifted periodic steady response with an unstable phase

### Q3-607

**Question:**
A continuous pole $-a$, $a>0$, is simulated with tick $h$ by the rational update $x_{k+1}=R(ah)x_k$, $R(z)=(1-z/2)/(1+z/2)$. Classify all $z>0$ for which the update equals some exact finite-rate scalar real stable flow over a tick. On that region prove whether the reconstructed decay rate lies above or below $a$ and determine its limit as $z\uparrow2$ at fixed $h$.

**Correct Answer:**
A scalar real stable exponential multiplier is strictly between zero and one. Here that holds precisely for $0<z<2$; zero at two requires infinite rate and negative multipliers beyond cannot arise. The unique decay rate is $\tilde a=(2/h)\operatorname{artanh}(z/2)$. Since $\operatorname{artanh}x=\int_0^x(1-t^2)^{-1}dt>x$ for $0<x<1$, it exceeds $a$ throughout and diverges as $z\uparrow2$.

**Topic:**
Exact exponential equivalence of a delta-domain approximation

### Q3-608

**Question:**
A unit mass is acted on by force $u=-k v_n$ held constant over each sampling interval of length $h>0$; $v_n$ is its exact initial velocity on the interval. Find all $k>0$ making the kinetic energy nonincreasing at every instant for every initial velocity. Contrast this with the full range giving strictly decreasing energy between ticks for nonzero tick velocity, proving the boundary behavior.

**Correct Answer:**
At elapsed time $\tau$, $v=(1-k\tau)v_n$ and $\dot E=-k(1-k\tau)v_n^2$. Monotonicity throughout needs $kh\le1$, including equality when zero velocity occurs just at the end. Tick energy is multiplied by $(1-kh)^2$, hence decreases strictly for $0<kh<2$. For $1<kh<2$ reversal inside a tick makes energy regrow before ending below the starting value. At $kh=2$ the tick energy repeats and above two it grows.

**Topic:**
Energy dissipated by a sampled velocity damper

### Q3-609

**Question:**
A continuous integrator $\dot x=u$ starts at $x=0$. On $[0,T]$ the command is absolutely continuous, $u(0)=0$, $u(T)=b$, $0\le b\le LT$, $|\dot u|\le L$ almost everywhere, $L,T>0$. Find the exact interval of attainable $x(T)$, proving that every point in it is reached.

**Correct Answer:**
The endpoint cones give lower envelope $\max(-Lt,b-L(T-t))$ and upper envelope $\min(Lt,b+L(T-t))$. Both are admissible since each joins the endpoints with slopes of magnitude $L$. Their respective switch times are $(T-b/L)/2$ and $(T+b/L)/2$. Integration gives center $bT/2$ and half-width $(L^2T^2-b^2)/(4L)$. Convex combinations of the envelopes preserve the slew constraint and interpolate all areas. At $b=LT$ both coincide and the interval collapses.

**Topic:**
One-step reachability under a slew limit

### Q3-610

**Question:**
A position sensor on a rotating disk records $y(\theta)=c+a\cos\theta+b\sin\theta+d\cos2\theta+e\sin2\theta$ in mm. Uniformly averaging three readings separated by $2\pi/3$ removes both harmonics. One sensor station is lost. Can any two angular stations and real fixed weights still recover $c$ for every shaft orientation and all coefficients? Prove the answer even allowing signed weights.

**Correct Answer:**
Exactness on constants forces weights $w,1-w$. Killing the first harmonic requires $w+(1-w)e^{i\delta}=0$ after removing the first angle. The two terms must have equal modulus, forcing $w=1/2$ for real $w$. Thus stations are antipodal. Their second harmonics then have identical phase and the weights sum to one, so that coefficient survives. No two-station scheme exists even with signed weights.

**Topic:**
Circular runout versus rigid eccentricity

### Q3-611

**Question:**
A real causal discrete transfer $G(z)=z^{-d}(1+\alpha z^{-1})/(1-\beta z^{-1})$ has $d\in\{0,1,2,3\}$, $0<\alpha,\beta<1$. An exact unwrapped phase plot gives net variation $-3\pi$ from frequency zero to $\pi$ radians/tick. The DC gain is $3$ and the Nyquist-frequency magnitude is $1/3$. Infer all parameters, proving any phase wrapping ambiguities are resolved.

**Correct Answer:**
Both factors $1+\alpha e^{-i\theta}$ and $1-\beta e^{-i\theta}$ stay in the open right half-plane and start and end on the positive real axis. Their net continuous phase variations vanish. Hence $d=3$. The gains yield $1+\alpha=3(1-\beta)$ and $3(1-\alpha)=1+\beta$. Solving gives $\alpha=\beta=1/2$. Both positivity bounds and measured phases/gains hold, and the two linear equations give uniqueness.

**Topic:**
Locating an unmodeled sample delay by parity

### Q3-612

**Question:**
A controller samples position at times $0,1,3$ and may place one extra sample at any $s\in(0,3)$. Its estimator joins consecutive samples by straight lines. In normalized units trajectories have continuous velocity, absolutely continuous on each leg, with $|\ddot x|\le 4$ for $0<t<1$ and $|\ddot x|\le1$ for $1<t<3$ almost everywhere. Determine every placement minimizing worst-case peak interpolation error over all admissible trajectories. Is a strict improvement over three samples possible?

**Correct Answer:**
On a leg of duration $h$ and curvature bound $A$, subtracting the chord and comparing with $\pm At(h-t)/2$ bounds absolute error by $Ah^2/8$: each comparison follows from convexity with equal endpoint values. The bound is sharp simultaneously on all legs by integrating acceleration $4$ before time one and $1$ thereafter with continuous velocity. Both original legs have error bound $1/2$. Any interior extra sample divides at most one of them, so the other still achieves $1/2$ on that same admissible trajectory. Subdivision cannot increase either local bound. Every placement is therefore optimal with value $1/2$, including a redundant reading at $s=1$; strict improvement requires sampling both legs.

**Topic:**
Optimal encoder sampling with a changing curvature bound

### Q3-613

**Question:**
A relay is on iff $b+A\cos(\omega t)>0$, with $A,\omega>0$. In normalized units its exact on fraction is $2/3$, and the mean input conditional on the on interval is $m>0$. Determine $b,A$ in terms of $m$ and justify rejection of always-on or always-off branches. Is $\omega$ identifiable from these two statistics?

**Correct Answer:**
Intermediate duty forces $|b|<A$, with a symmetric on arc $(-\theta,\theta)$ modulo $2\pi$. Its fraction gives $\theta=2\pi/3$; at the ends $b=-A\cos\theta=A/2$. The conditional mean is $b+A\sin\theta/\theta=A[1/2+3\sqrt3/(4\pi)]$. Thus $A=m/[1/2+3\sqrt3/(4\pi)]$ and $b=A/2$, uniquely positive and satisfying the branch condition. Both cycle statistics cancel the time scaling, so every positive $\omega$ gives the same results.

**Topic:**
Rectified output from an uncertain sinusoidal bias

### Q3-614

**Question:**
A sampled stable plant has impulse $g_k=c r^k$ for $k\ge0$ with $c>0,-1<r<1$. A periodic unit-impulse train repeats every three ticks. An exact steady output stem plot in phase order has readings $8/9,-4/9,2/9$, up to a cyclic offset of the plotted origin relative to the input. Recover the impulse phase and plant parameters, proving no alternate cyclic shift fits.

**Correct Answer:**
At the true impulse tick the value is $c/(1-r^3)$ by summation. In the next two phases successive ratios must both equal $r$. Starting with $8/9$ these ratios are $-1/2,-1/2$, while either other shift includes the ratio $4$, impossible for a stable pole. The impulse phase is the $8/9$ tick and $c=(8/9)(1+1/8)=1$, $r=-1/2$. These reconstruct the exact folded tail.

**Topic:**
Recovering a time constant from a folded impulse tail

### Q3-615

**Question:**
A normalized three-state plant satisfies $\dot x_1=x_2,\ \dot x_2=x_3+d,\ \dot x_3=u$, with regulated output $z=x_1+\alpha x_2$. A designer may use constant full-state feedback $u=Kx$ and choose real $\alpha$. From zero initial state, decide whether any design makes $z$ identically zero for every continuous disturbance $d$. Prove the result using only the first instants at which feedback could affect the output.

**Correct Answer:**
A constant disturbance $d=1$ suffices to test necessity. At zero state $\dot x=(0,1,0)$, hence $\dot z(0)=\alpha$, forcing $\alpha=0$. Then $z=x_1$ and $\ddot z(0)=\dot x_2(0)=1$ for every feedback. The second derivative contradicts identically zero output. No choice works; cancelling the immediate disturbance path exposes an unavoidable later one.

**Topic:**
Finding a disturbance decoupling subspace

### Q3-616

**Question:**
A normalized plant satisfies $\dot x_1=-x_1+x_2+d$, $\dot x_2=-2x_2+d$, with arbitrary continuous $d$ and measured $y=x_1$. Seek a derivative-free observer $\hat x_2=z+\ell y$, $\dot z=fz+gy$, such that the error $\hat x_2-x_2$ obeys a scalar autonomous strictly stable equation for every initial state and disturbance. Find every triple and prove necessity.

**Correct Answer:**
The coefficient of $d$ in the error derivative is $\ell-1$, so $\ell=1$. The true quantity $w=x_2-y$ then obeys $\dot w=-3x_2+y=-3w-2y$. Hence $e=z-w$ satisfies $\dot e=fe+(f+3)w+(g+2)y$. Initial $w,y$ are independent and can be arbitrarily chosen even at zero error, forcing $f=-3,g=-2$. These coefficients give $\dot e=-3e$ for every disturbance, proving sufficiency.

**Topic:**
Unknown-input observer by elimination

### Q3-617

**Question:**
A position/velocity observer has error dynamics $\dot e_1=-2\ell e_1+e_2$, $\dot e_2=-\ell^2 e_1$, with $\ell>0$, $e_1(0)=1,e_2(0)=0$ in normalized coordinates. A safety monitor trips when $|e_2|\ge M$, $M>0$. Determine all bandwidths avoiding a trip for the entire transient, and decide if arbitrarily fast pole placement can respect that restriction.

**Correct Answer:**
Eliminating $e_1$ gives $\ddot e_2+2\ell\dot e_2+\ell^2 e_2=0$, initial slope $-\ell^2$. Thus $e_2=-\ell^2t e^{-\ell t}$. Its magnitude first increases then decreases, uniquely maximizing at $1/\ell$ with value $\ell/e$ (where $e$ denotes Euler's number). Therefore exactly $0<\ell<eM$ avoid the inclusive trip. Both eigenvalues are $-\ell$, so unbounded pole speed violates the bound.

**Topic:**
Observer peaking under perfectly placed fast poles

### Q3-618

**Question:**
A real diagonalizable matrix $A$ has known distinct real eigenvalues $\lambda_1,\ldots,\lambda_p$ with eigenspace dimensions $m_i$. With freely chosen real sensor matrix $C$ and exact continuous-time free response, find the smallest number of scalar sensor rows allowing recovery of every initial state from a finite positive-length interval. Give a construction reaching it and prove the lower bound.

**Correct Answer:**
On an eigenspace the complete trace is $e^{\lambda_i t}Cx_i$, hence $C$ must be injective there, requiring at least $r=\max m_i$ rows. In an eigenbasis choose the columns of $C$ for each eigenspace as the first $m_i$ coordinate vectors of $\mathbb R^r$. If the trace vanishes, differentiating $0,\ldots,p-1$ times at an interior instant gives a Vandermonde system in the vectors $e^{\lambda_i t}Cx_i$. Distinct eigenvalues force every such vector zero and block injectivity forces every $x_i=0$. Thus the lower bound is attainable on any such interval.

**Topic:**
Sensor count for a repeated eigenspace

### Q3-619

**Question:**
A controller must use the same real proportional gain $k$ on two channels, giving normalized state matrix $\begin{pmatrix}-1-k&1\\k&-2-k\end{pmatrix}$. A pole chart specifies two distinct real decay rates with separation exactly $3$ but leaves their center unspecified. Determine every admissible stable design and its spectral center. Could the same separation ever be achieved by a negative gain?

**Correct Answer:**
The characteristic polynomial is $s^2+(3+2k)s+2+2k+k^2$. Squared root separation is $(3+2k)^2-4(2+2k+k^2)=1+4k$. Setting this to $9$ gives uniquely $k=2$. The center is $-7/2$ and roots are $-2,-5$, satisfying both stability and separation. A negative gain makes the squared separation less than one (or gives complex roots), so cannot qualify.

**Topic:**
Pole assignment with tied physical gains

### Q3-620

**Question:**
A diffusion controller uses $\dot x=-Lx+bu$ where $L=\begin{pmatrix}1&-1&0\\-1&2&-1\\0&-1&1\end{pmatrix}$. A single force is applied between two distinct nodes so $b=e_i-e_j$. Classify actuator pairs that can drive any zero-sum initial state to any zero-sum terminal state in any prescribed $T>0$. Justify endpoint attainability rather than just counting modes.

**Correct Answer:**
The constant mode is unforced and zero-sum persists. Difference modes $(1,0,-1)$ and $(1,-2,1)$ have distinct decay rates $1,3$. Pair $(1,3)$ kills the second mode, excluding full transfer. Each neighboring pair projects nontrivially onto both modes. Their two terminal input functionals have kernels proportional to $e^{-(T-t)}$ and $e^{-3(T-t)}$, linearly independent on $[0,T]$. Their Gram matrix is positive definite, so a linear combination of the two kernels realizes arbitrary differences from the free endpoint. Either orientation of either neighboring pair works.

**Topic:**
Actuator placement on a symmetric three-node path

### Q3-621

**Question:**
A planar state feedback dissipator $K$ must be symmetric positive semidefinite and obey the exact calibration $Kv=f$ for specified real column vectors $v\ne0,f$. Characterize feasibility and the minimum possible trace when feasible, proving attainment even on the boundary $v^Tf=0$.

**Correct Answer:**
For any $K\succeq0$, $v^Tf=\|K^{1/2}v\|^2$, hence zero requires $Kv=0$. For $f=0$ the zero matrix attains minimum trace zero. Negative inner product or zero inner product with nonzero $f$ is infeasible. Otherwise $K_0=ff^T/(v^Tf)$ maps $v$ to $f$. Cauchy-Schwarz in the $K$ seminorm gives $x^TKx\ge(x^Tf)^2/(v^Tf)$, so $K-K_0\succeq0$. Trace is minimized uniquely at $K_0$ with value $\|f\|^2/(v^Tf)$.

**Topic:**
Symmetric feedback under an orientation constraint

### Q3-622

**Question:**
A normalized stable oscillator has $x(t)=e^{-t}R(t)x_0$, $R(t)$ counterclockwise rotation through $t$ radians. A sensor plots $q(t)=e^{2t}x_1(t)^2$. Exact readings $q(0)=4$, $q(\pi/2)=1$ and $q(\pi/4)=1/2$ are available. Determine every initial state compatible with the trace and prove whether additional readings from this same sensor can resolve any remaining ambiguity.

**Correct Answer:**
Write $x_0=(a,b)$. The axes give $a^2=4,b^2=1$. At the diagonal $(a-b)^2/2=1/2$, hence $2ab=4$ and $ab=2$. Thus $x_0=(2,1)$ or $(-2,-1)$, both reproducing all three readings. Negating the state negates the entire linear trajectory and leaves every squared sensor reading unchanged, so even continuous observation cannot distinguish the pair.

**Topic:**
State reconstruction from an unsigned energy readout

### Q3-623

**Question:**
In normalized time a real linear oscillator has unknown decay $\sigma>0$ and angular frequency $\omega>0$. A unit sample interval gives exact eigenvalues $e^{-1}e^{\pm i\pi/3}$. An independent sampler at interval $3/2$ gives an exact unordered eigenvalue pair $\{+ie^{-3/2},-ie^{-3/2}\}$. Find all compatible frequencies and decide whether this additional experiment separates any alias left by the first.

**Correct Answer:**
Magnitudes force $\sigma=1$. The first pair requires $\omega=2\pi n\pm\pi/3>0$ for integer $n$. Multiplication by $3/2$ yields $3\pi n\pm\pi/2$, with exponential always $\pm i$; taking conjugates gives the same unordered pair. Thus every positive first-experiment alias remains. Conversely no frequency outside that first list can fit both. The lost ordering of conjugate modes is decisive.

**Topic:**
Dual-rate pole ambiguity from a real modal pair

### Q3-624

**Question:**
A zero-input system has $\dot x=Ax$, $A=\begin{pmatrix}0&0&0\\1&0&-1\\0&1&0\end{pmatrix}$ and output $y=x_1+x_2$. A trace is exactly constant of value $c$ over a positive interval containing time zero. Determine all possible initial states and decide whether such constancy implies equilibrium. Prove continuation beyond the observed interval.

**Correct Answer:**
The first coordinate is constant. Hence constancy of $y$ implies $x_2$ is constant there, and $\dot x_2=x_1-x_3=0$ forces $x_3=x_1$ throughout. Then $\dot x_3=x_2=0$ forces $x_2=0$. Thus $x_1=c,x_3=c$, giving only $(c,0,c)$. This state lies in $\ker A$, so the unique trajectory is an equilibrium for all time.

**Topic:**
Constant output during an unforced rotating transient

### Q3-625

**Question:**
A normalized closed-loop error after a command change is $e(t)=4e^{-2t}-3e^{-t}$ for $t\ge0$. For each $0<\delta<1$, determine the least $T$ for which $|e(t)|\le\delta$ for every $t\ge T$. Resolve the tolerance at which a later boundary contact ceases to determine settling.

**Correct Answer:**
With $r=e^{-t}$ the parabola $4r^2-3r$ descends from $1$ to $-9/16$ at $r=3/8$ then approaches zero. For $\delta<9/16$ the last exit from the forbidden band ends at $r=(3-\sqrt{9-16\delta})/8$, so $T=-\log r$. For $\delta\ge9/16$ the negative excursion is allowed even at tangency; permanent entry occurs instead at $r=(3+\sqrt{9+16\delta})/8$. Strict monotonicity on either side of the minimum proves earliest entry in both cases.

**Topic:**
Absolute settling after a sign reversal

### Q3-626

**Question:**
A scalar loop is $\dot x=-ax+u$, $u=k_p(r-x)+z$, $\dot z=k_i(r-x)-\ell z$, with $a,k_p,k_i,\ell>0$. The reference is $r(t)=t$. Determine the asymptotic slope and intercept of the tracking error $r-x$; prove whether any finite positive gain choices give bounded ramp error.

**Correct Answer:**
The stable closed-loop denominator is $D=s^2+(a+k_p+\ell)s+(a+k_p)\ell+k_i$ by the positive quadratic coefficients. Error transfer is $(s+a)(s+\ell)/D$. Put $d=(a+k_p)\ell+k_i$, $b=a+k_p+\ell$. At zero its value and derivative are $m=a\ell/d$ and $c=[(a+\ell)d-a\ell b]/d^2$. Multiplication by $1/s^2$ gives $e(t)=mt+c+o(1)$ since the other poles decay, also for any finite initial state. The positive slope rules out bounded ramp error.

**Topic:**
Tracking an affine signal with a leaky integrator

### Q3-627

**Question:**
A stable scalar filter obeys $\dot x=-ax+u(t)$, $a>0$, with unknown continuous periodic input of period $T>0$. An exact steady output chart gives $\int_0^T x(t)\,dt=0$ and $\int_0^T x(t)^2dt=E>0$. Find the sharp lower bound on $\int_0^T u(t)^2dt$ and characterize every equality waveform. You may use the Fourier series of a continuously differentiable periodic function.

**Correct Answer:**
Squaring $u=\dot x+ax$ and integrating kills the cross term by periodicity. The zero mean removes the constant Fourier mode, so Parseval gives $\int\dot x^2\ge(2\pi/T)^2 E$, with equality only in the modes $\pm1$. Thus the minimum is $[(2\pi/T)^2+a^2]E$. Equality outputs are $x=\sqrt{2E/T}\cos(2\pi t/T+\phi)$ for arbitrary phase, and their inputs are exactly $\dot x+ax$. Each is periodic and the stable filter has that unique periodic output.

**Topic:**
Integral output constraint under periodic disturbances

### Q3-628

**Question:**
A unity-negative-feedback plant is $P=(s-1)/(s+2)$ and a target sensitivity is $S=(s^2+as+b)/(s+3)^2$ with real $a,b$. Require the controller $C$ to be stable, strictly proper and the closed interconnection internally stable. Determine every $(a,b)$ yielding such a controller. Prove the condition by reconstructing $C$, checking hidden cancellations.

**Correct Answer:**
The identity $C=(1-S)/(PS)$ gives $C=(s+2)[(6-a)s+9-b]/[(s-1)(s^2+as+b)]$. At $s=1$ internal stability and stable $C$ require $S(1)=1$, since $P(1)=0$. This means $a+b=15$. Then $C=(6-a)(s+2)/(s^2+as+15-a)$. Except for $a=6$, a possible cancellation at $-2$ is stable and cannot hide any unstable root. Stability of $C$ therefore requires $0<a<15$; at $a=6$ the zero controller qualifies too. Conversely all points on this open segment give a stable strictly proper controller and $S,PS,CS,1-S$ stable since $P,C,S$ are stable. The feedback is well posed by strict properness of $C$.

**Topic:**
Stable compensator for a prescribed sensitivity

### Q3-629

**Question:**
An exactly measured sensitivity in a unity-feedback system is $S=1+A/(s+1)+B/(s+2)$. Its step response has initial slope $-1$ and final value $-1/2$ under a unit step. Determine the number of open-right-half-plane poles of the minimal loop transfer $L=(1-S)/S$, counting multiplicities. Justify any pole-zero cancellations in that count.

**Correct Answer:**
The right initial slope is $A+B=-1$ after the unit feedthrough jump. The final value gives $1+A+B/2=-1/2$, hence $A=-2,B=1$. The numerator of $S$ over $(s+1)(s+2)$ is $s^2+2s-1$, with roots $-1\pm\sqrt2$. The positive root cannot cancel from $L$: at a regular zero of $S$ the numerator $1-S$ equals one. The two stable denominator poles of $S$ do not supply any other RHP pole. Exactly one RHP pole remains.

**Topic:**
Deducing open-loop instability from closed-loop sensitivity residues

### Q3-630

**Question:**
A first-order lag section $G=(1+s/z)/(1+s/p)$ has $0<p<z$. Exact phase readings coincide at distinct positive frequencies $\omega_1,\omega_2$ in rad/s; their common tangent is $-m$ with $m>0$. Derive both corners from these readings, proving a unique physically ordered pair exists for every such triple.

**Correct Answer:**
The tangent is $-(z-p)\omega/(pz+\omega^2)$, hence equal readings give $pz=\omega_1\omega_2$ after cancelling $\omega_1-\omega_2$. Substitution gives $z-p=m(\omega_1+\omega_2)=d$. With $v=\omega_1\omega_2$, the positive pair is $p=(\sqrt{d^2+4v}-d)/2,\ z=p+d$. The other quadratic root is negative. Both phases lie strictly between $-\pi/2$ and zero, so tangent equality indeed reproduces the measured phases.

**Topic:**
Identifying a corner from equal phase at two frequencies

### Q3-631

**Question:**
A strictly proper minimum-phase measurement chain has magnitude $|G(i\omega)|=K[1+(\omega/p)^2]^{-n/2}$ for unknown $K,p>0$ and positive integer $n$. At $\omega=2$ rad/s the exact log-log magnitude graph has slope $-3/2$ and its derivative with respect to $\log\omega$ is $-3/2$ (natural logs). Find all $(p,n)$ and determine whether the data bound $K$. Prove identifiability using both local shape measurements.

**Correct Answer:**
With $w=(\omega/p)^2/[1+(\omega/p)^2]\in(0,1)$ the slope is $-nw$ and its derivative is $-2nw(1-w)$. Dividing the two observed values gives $2(1-w)=1$, so $w=1/2$, $p=2$, $n=3$. These values give the exact derivatives. Changing $K$ adds a constant to log magnitude and therefore any positive $K$ fits; no positive lower or finite upper bound follows.

**Topic:**
Inverse Bode slope at a repeated real pole

### Q3-632

**Question:**
Two identical-form low-pass sensor stages have DC gain one and corner frequencies $p,q>0$ with fixed product $pq=P$. Choose the corners to maximize the output magnitude at a specified frequency $\omega_0>0$ and characterize every optimal design. Determine whether the same design is optimal at all positive frequencies.

**Correct Answer:**
Inverse squared magnitude is $(1+\omega_0^2/p^2)(1+\omega_0^2/q^2)=1+\omega_0^4/P^2+\omega_0^2(p^{-2}+q^{-2})$. By arithmetic-geometric mean the last sum is at least $2/P$, with equality only for $p=q=\sqrt P$. Thus maximum magnitude is $1/(1+\omega_0^2/P)$ and the same unique design works at every positive frequency. At DC the product constraint would not identify an optimum, which is why positivity of the test frequency matters.

**Topic:**
Lag allocation under a product bandwidth constraint

### Q3-633

**Question:**
A normalized delay-free phase equalizer must be a cascade of $n$ sections $(a_j-s)/(a_j+s)$ with real $a_j>0$. At a test frequency $\omega_0>0$ its phase unwrapped continuously from DC must be $-3\pi/2$, and all group-delay contributions there must be equal. Find the least $n$ and all designs of that length. Group delay means minus the derivative of unwrapped phase with angular frequency.

**Correct Answer:**
Each phase is $-2\theta_j$, $\theta_j=\arctan(\omega_0/a_j)\in(0,\pi/2)$, and its delay is $\sin(2\theta_j)/\omega_0$. One section cannot reach the required phase. For two sections $\theta_1+\theta_2=3\pi/4$. Equal sines imply either equal angles or $\theta_1+\theta_2=\pi/2$; the second case contradicts the target. Thus both angles are $3\pi/8$ and $a_j=\omega_0\cot(3\pi/8)$. Their positive values attain both specifications, proving minimality and uniqueness.

**Topic:**
Least-order phase equalizer on a specified branch

### Q3-634

**Question:**
A scalar plant $x_{k+1}=a x_k+u_k$ with $a>0$ is driven by a fractional command mixture $u_k=-a[(1-\eta)x_k+\eta x_{k-1}]$, $0\le\eta\le1$. Determine the entire range of $\eta$ giving asymptotic stability. At the first boundary, classify the resulting bounded or unbounded trajectories and justify the classification for arbitrary initial histories.

**Correct Answer:**
The recurrence has polynomial $z^2-a\eta z+a\eta$. For $0<a\eta<1$ its discriminant $a\eta(a\eta-4)$ is negative and both roots have magnitude $\sqrt{a\eta}<1$. At zero the recurrence is deadbeat. At $a\eta=1$ distinct roots $e^{\pm i\pi/3}$ give bounded six-periodic histories, with only the zero history decaying. For $a\eta>1$ the product exceeds one, precluding asymptotic stability. Intersect $\eta<1/a$ with $[0,1]$; a boundary at $1/a$ is accessible exactly for $a\ge1$.

**Topic:**
Critical actuator delay in a sampled deadbeat law

### Q3-635

**Question:**
A velocity estimator averages equally spaced positions through $v_k=(a y_k+b y_{k-1}+c y_{k-2})/h$, $h>0$. It must reproduce the velocity at an unknown delay $\tau$ for every quadratic position and minimize independent equal-variance readout noise among all such delayed estimates, with $0\le\tau\le2h$. Find the optimal delay and stencil and prove uniqueness.

**Correct Answer:**
Matching constants and ramps gives $a+b+c=0$, $-b-2c=1$. Hence $a=1+c,b=-1-2c$. Matching $t^2$ at tick zero gives $h(b+4c)=-2\tau$, thus $\tau=h(1/2-c)$. Variance is proportional to $(1+c)^2+(1+2c)^2+c^2=6(c+1/2)^2+1/2$. Its unique minimum $c=-1/2$ gives $(a,b,c)=(1/2,0,-1/2)$ at $\tau=h$. Time translation verifies reproduction at every tick.

**Topic:**
Eliminating integral drift in a multirate estimator

### Q3-636

**Question:**
A scalar servo obeys $x_{k+1}=u_k+d_k$, where $d_{k+1}=-d_k$ has unknown amplitude and phase. A causal real controller uses $u_k=p u_{k-1}+q x_k$ with no other state. Determine all $(p,q)$ giving $x_k\to0$ for every initial history and disturbance. Prove when regulation becomes finite-time exact.

**Correct Answer:**
Substitution $u_{k-1}=x_k-d_{k-1}=x_k+d_k$ after the first plant update yields $x_{k+1}=(p+q)x_k+(p+1)d_k$. If all trajectories converge to zero, taking even and odd subsequences for nonzero alternating forcing forces $p=-1$. Then arbitrary homogeneous histories decay exactly for $|q-1|<1$, i.e. $0<q<2$. With $q=1$ the multiplier is zero and the output vanishes after the first consistent update; otherwise a nonzero homogeneous error never becomes exactly zero.

**Topic:**
Removing an alternating disturbance with an internal model

### Q3-637

**Question:**
A two-channel iteration has $x^+=Ax$ with $A=\begin{pmatrix}0&a\\b&0\end{pmatrix}$, real $a,b$. A designer uses weighted norm $\max(|x_1|/r,|x_2|)$ with $r>0$. Find the infimum induced one-step gain and classify exactly when it is attained, including single failed links.

**Correct Answer:**
Row sums in scaled coordinates give $\max(|a|/r,|b|r)$. For both links nonzero the product of these two terms is fixed, yielding minimum $\sqrt{|ab|}$ only at $r=\sqrt{|a/b|}$. With one nonzero link and $ab=0$ the infimum zero is approached as $r$ tends to infinity for nonzero $a$ or zero for nonzero $b$, never attained. With both zero every $r$ attains zero. These cases also agree with $A^2=abI$ but nilpotence alone does not imply a zero one-step gain.

**Topic:**
When real diagonal scaling certifies contraction

### Q3-638

**Question:**
An actuator applies linearly interpolated force $f(t)$ over one normalized tick, with endpoints $f_0,f_1$. The velocity $v$ is any nonnegative integrable function of known total displacement $\int_0^1v=D>0$ and known displacement centroid $\int_0^1tv=Dm$, $0<m<1$. Determine necessary and sufficient conditions on the readings for work to be strictly positive for every compatible velocity. Derive whether that conclusion survives an unknown quadratic force bow $c\,t(1-t)$ with $|c|\le C$, $C>0$, including equality cases.

**Correct Answer:**
Linear work is $DH$ with $H=(1-m)f_0+mf_1$, hence strict positivity requires $H>0$. With bow, worst sign is $c=-C$. For density $v/D$, $E[t(1-t)]=m(1-m)-\operatorname{Var}(t)<m(1-m)$: an integrable density of positive mass cannot concentrate at one point. Uniform densities on shrinking symmetric intervals about $m$ approach equality. Thus every actual work is strictly positive iff $H\ge C m(1-m)$, including equality because the adversarial bound is unattained. If smaller, a sufficiently concentrated allowed velocity violates the demand.

**Topic:**
Robust sign of sampled incremental work

### Q3-639

**Question:**
A discrete unit-delay plant with $x_{k+1}=a x_k+b u_k$, $y=x$, receives $u_k=r_k-Ky_k$ with $b>0$. The causal impulse response from $r$ at rest has exact nonzero samples $g_1=2$ and $g_3=1/2$, while $g_2$ was lost. Before feedback an independent test shows $a=3/4$. Determine all stabilizing gains compatible with the samples, and which meet the requirement that the unit-step output never decreases.

**Correct Answer:**
The response is $g_k=b(a-bK)^{k-1}$ for $k\ge1$, so $b=2$ and $a-bK=\pm1/2$. Thus $K=1/8$ or $5/8$, both stable. A unit-step increment is exactly $g_k$. The negative root gives $g_2=-1$ and violates monotonicity; the positive one gives positive increments throughout. Only $K=1/8$ meets the extra requirement.

**Topic:**
Gain design from a repeated closed-loop Markov coefficient

### Q3-640

**Question:**
Three scalar subsystems in normalized continuous time obey $\dot x_1=-x_1+a x_3,\ \dot x_2=-x_2+b x_1,\ \dot x_3=-x_3+c x_2$ with signed nonzero gains. Keeping magnitudes fixed, the designer may reverse exactly one link. Determine which original products $g=abc$ admit a stable reversed loop while the original loop fails asymptotic stability. Include marginal cases.

**Correct Answer:**
The determinant is $(s+1)^3-g$. For $g>0$ the rightmost pole is $-1+g^{1/3}$. For $g<0$ the conjugate roots have real part $-1+|g|^{1/3}/2$ and dominate the negative real root. Thus stability is $-8<g<1$. Any single reversal changes only the sign of $g$. Intersect original failure $(g\le-8\ \text{or}\ g\ge1)$ with $-8<-g<1$ to get $1\le g<8$. At one the original has a zero pole; at eight the reversed loop is marginal and excluded.

**Topic:**
Finding a stabilizing sign pattern in a cyclic feedback chain

### Q3-641

**Question:**
A collocated receptance is $G(s)=\sum_{j=1}^n r_j/(s^2+\omega_j^2)$ with $r_j>0$ and $0<\omega_1<\cdots<\omega_n$. Under positive stiffness feedback the closed-loop equation is $1+kG(s)=0$, $k>0$. Locate every closed-loop squared frequency relative to the open-loop frequencies, prove simplicity and determine whether any squared frequency can fall below $\omega_1^2$.

**Correct Answer:**
Set $x=-s^2$. The function $F(x)=1+k\sum r_j/(\omega_j^2-x)$ has strictly positive derivative between poles. Each interior gap runs from $-\infty$ to $+\infty$, giving one simple root; above the last pole it increases from $-\infty$ to $1$, giving another. Below the first all terms are positive. Clearing denominators gives degree $n$ with no pole cancellations since residues are positive. The roots listed exhaust the spectrum and each exceeds the first open-loop squared frequency.

**Topic:**
Root count for a collocated lossless flexible plant

### Q3-642

**Question:**
A normalized two-axis stage has stiffness $K(k)=\begin{pmatrix}2+k&-1\\-1&2\end{pmatrix}$, $k\ge0$. Under any unit Euclidean static load the displacement norm must be at most $c>0$. Determine the minimum finite $k$ or prove none exists, and distinguish the limiting unattainable tolerance.

**Correct Answer:**
Positive definiteness gives worst displacement $1/\lambda_{\min}$. Writing $r=1/c$, the specification is $K-rI\succeq0$. For $r\le1$ the nominal minimum eigenvalue $1$ suffices. For $1<r<2$, the Schur complement yields $k\ge r-2+1/(2-r)$, positive and attained with a zero eigenvalue of $K-rI$. At $r=2$ the second diagonal vanishes while off-diagonal is nonzero, impossible for a positive semidefinite matrix; larger $r$ also fails. As $k\to\infty$ the smaller eigenvalue tends to $2$ from below, for instance from the explicit quadratic roots, so $c=1/2$ is the unattained limiting tolerance.

**Topic:**
Least stiffness to bound static compliance in every direction

