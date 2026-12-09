## Question 3

### W-d101

**Question:**
Two sensors used in feedback read $y_1=x+b$ and $y_2=\alpha x+b$ for an unknown drift $b(t)$ common to both. For known $\alpha\ne1$, design the unique constant weights $(w_1,w_2)$ such that $w_1y_1+w_2y_2=x$ for every $x,b$.

**Correct Answer:**
$(1/(1-\alpha),-1/(1-\alpha))$

**Topic:**
recheck

### W-d129

**Question:**
Claim: replacing the proportional controller $C(s)=k_{p}$ by $C(s)=k_{p}+k_{d}s$ (same $k_{p}>0$, with $k_{d}>0$) in a stable unity-feedback loop around $P(s)=\dfrac{6}{s(s+1)}$ leaves the steady-state error to a unit ramp unchanged, provided the loop remains stable. Is the claim true or false? Answer true or false.

**Correct Answer:**
true

**Topic:**
recheck

### W-d131

**Question:**
The plant $P(s)=\dfrac{1}{s+1}$ (time in seconds) is driven through a zero-order hold and sampled every $T=0.1$ s. A discrete proportional controller $u[k]=K\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the gain $K$ that places the closed-loop pole at $z=0.4$. Give $K$ as an exact expression.

**Correct Answer:**
$\frac{-5 + 2 e^{\frac{1}{10}}}{5 \left(1 - e^{\frac{1}{10}}\right)}$

**Topic:**
recheck

### W-d132

**Question:**
A plant $P(s)=\dfrac{3}{s^{2}+2s+4}$ is controlled in unity negative feedback by a controller $C(s)$, and the gains are such that the closed loop is stable. Claim: with $C(s)=k_{p}+k_{i}/s$ and $k_{i}\neq 0$, a constant disturbance added at the plant input causes zero steady-state change in the output. Is the claim true or false? Answer true or false.

**Correct Answer:**
true

**Topic:**
recheck

### W-d138

**Question:**
A plant with state $x=(z,v,b)^T$ has $\dot z=v$, $\dot v=b$, $\dot b=0$ and $y=-z+5v$. An observer copies the three plant equations and adds the column $L(y-\hat y)$ to their right-hand sides in the stated order, using the same sensor equation on its estimate. The error $x-\hat x$ must have poles $-1,-4,-7$. Give the signed first entry of $L$ as one integer.

**Correct Answer:**
$-907$

**Topic:**
recheck

### W-d163

**Question:**
A normalized controller applies $u=3(r-y_m)-K s y_m/(1+s/3)$ in the Laplace domain. During a sensor bench test both the true output and reference are held at zero and measurement noise is added to $y_m$. Choose $K>0$ so the limiting magnitude from noise to command at infinite frequency equals 9. Give $K$ as one integer.

**Correct Answer:**
$2$

**Topic:**
recheck

### W-d263

**Question:**
A unity negative-feedback loop has $L(s)=(210-2s)/[(s-9)(s+21)]$. Set $S(s)=1/(1+L(s))$. Using the natural logarithm and angular frequency, evaluate $(2/\pi)\int_0^\infty \ln|S(j\omega)|\,d\omega$. Give one integer.

**Correct Answer:**
$20$

**Topic:**
recheck

### W-d270

**Question:**
A plant with transfer function $G(s)=\dfrac{9}{s(s+3)}$ is placed in a negative feedback loop. The controller acts on $r-y_m$, where the measured output $y_m$ comes from a sensor with transfer function $H(s)=\dfrac{1}{0.15s+1}$ driven by the true output $y$, so $Y(s)=G(s)\left(R(s)-H(s)Y(s)\right)$. Time is in seconds. For the unit ramp reference $r(t)=t$ (for $t\geq 0$) and zero initial conditions, find the steady-state value of the true tracking error $e(t)=r(t)-y(t)$. Give it as a single number to 4 significant figures.

**Correct Answer:**
$0.1833$

**Topic:**
recheck

### W-d281

**Question:**
The plant $G(s)=\dfrac{1}{(s+1)(s+3)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.2$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

**Correct Answer:**
$-0.7661$

**Topic:**
recheck

### W-d327

**Question:**
A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{2}\rightarrow X_{3})$ with gain $1.5$
- $(X_{3}\rightarrow Y)$ with gain $\dfrac{4}{s}$
- $(Y\rightarrow X_{3})$ with gain $-1$
- $(X_{3}\rightarrow X_{2})$ with gain $-1.5$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{5}{s+4}$
- $(R\rightarrow X_{3})$ with gain $1.3$
- $(X_{2}\rightarrow X_{1})$ with gain $0.25$
- $(R\rightarrow X_{1})$ with gain $1$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Written in lowest terms, $T(s)=Y(s)/R(s)$ has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

**Correct Answer:**
$-8.519$

**Topic:**
recheck
