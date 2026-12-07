# Proof: the crossover distance does not bound the peak sensitivity

**Claim.** Fix $\omega_0>0$ and $0<\phi<\pi$. There is a family $\{L_M\}_{M\ge M_0}$ of proper real-rational loops with these properties:

1. Every member has a stable closed loop.
2. Every member has the same value $L_M(j\omega_0)=L_0:=e^{j(-\pi+\phi)}$ at the crossover.
3. $\sup_\omega |S_M(j\omega)|\to\infty$ as $M\to\infty$.

So $L(j\omega_0)$ is the same for every member, and therefore so are the crossover distance $|1+L(j\omega_0)| = 2\sin(\phi/2)$ and the phase margin $\phi$. Any lower bound on that distance is satisfied by all members, yet the peak sensitivity is unbounded.

## Step 0: Nominal crossover data

Since $L_0=-e^{j\phi}$, we have $1+L_0 = 1-e^{j\phi}$ and $|1+L_0| = 2\sin(\phi/2)$. The nominal sensitivity at $\omega_0$ is
$$
S_0=\frac{1}{1-e^{j\phi}} = \tfrac12 + j\,\tfrac12\cot(\phi/2) =: x + jy .
$$
Here $x=\tfrac12$ and $y=\tfrac12\cot(\phi/2)$ are both real.

## Step 1: Parametrize by $S$ instead of $L$

Take unity feedback with plant $L$ and controller $C=1$. The four closed-loop maps (the "gang of four") are $S$, $LS=T$, $CS=S$ and $CLS=T$.

So the loop is internally stable if and only if $S$ and $T=1-S$ are both in $\mathcal{RH}_\infty$. This holds if and only if $S\in\mathcal{RH}_\infty$.

Conversely, let $S$ be any stable, proper, real-rational function with $S(\infty)\neq 0$. Then
$$
L := \frac{1-S}{S}
$$
is proper and real-rational, and it satisfies $1/(1+L)=S$. Its unity-feedback loop is therefore internally stable.

$L$ may have right-half-plane poles; these are the right-half-plane zeros of $S$. The problem statement allows this.

The interpolation condition $L(j\omega_0)=L_0$ is equivalent to $S(j\omega_0)=S_0$.

## Step 2: The construction

For $M>0$, define
$$
S_M(s) = \underbrace{(x-y) + 2y\,\frac{s}{s+\omega_0}}_{a(s)} \;+\; M\,\underbrace{\frac{s^2+\omega_0^2}{(s+\omega_0)^2}}_{b(s)} .
$$

**Stable, proper, real-rational.** $S_M$ has real coefficients. Its only poles are at $s=-\omega_0<0$, and it is proper. So $S_M\in\mathcal{RH}_\infty$, and by Step 1 the closed loop is internally stable.

**Interpolation.**
- First, $\dfrac{j\omega_0}{j\omega_0+\omega_0}=\dfrac{j}{1+j}=\dfrac{1+j}{2}$. Hence $a(j\omega_0)=(x-y)+y(1+j)=x+jy=S_0$.
- Second, $b(j\omega_0)=\dfrac{\omega_0^2-\omega_0^2}{(\cdot)}=0$.
- Therefore $S_M(j\omega_0)=S_0$, and so $L_M(j\omega_0)=1/S_0-1=L_0$.

**Properness of $L_M$.** $S_M(\infty)=x+y+M$. This is nonzero whenever $M> |x+y|$. Choose $M_0 := 1+|x|+|y|$. Then for $M\ge M_0$, the loop $L_M=(1-S_M)/S_M$ is proper and real-rational.

**Unbounded peak.** At $\omega=0$ we have $b(0)=1$ and $a(0)=x-y$. So
$$
\|S_M\|_\infty \;\ge\; |S_M(0)| = |x-y+M| \;\ge\; M-|x-y| \;\xrightarrow[M\to\infty]{}\;\infty .
$$

## Step 3: Conclusion

Every $L_M$ with $M\ge M_0$ meets all of the following conditions:
- it is proper and real-rational;
- its closed-loop maps are stable;
- it crosses $|L|=1$ at $\omega_0$ with exactly the nominal value $L_0=e^{j(-\pi+\phi)}$.

Consequently every crossover quantity coincides across the family. This includes the distance $|1+L_M(j\omega_0)|=2\sin(\phi/2)$, the phase margin $\phi$, $S(j\omega_0)$ and $T(j\omega_0)$.

Now suppose some bound of the form $\|S\|_\infty\le F\big(|1+L(j\omega_0)|\big)$ held. Equivalently, suppose any bound held that depends only on a lower bound $\delta\le 2\sin(\phi/2)$ on the crossover distance. Applying it to $L_M$ would give
$$
M-|x-y|\le F(\delta)
$$
for all $M\ge M_0$, which is a contradiction.

Hence a lower bound on the distance from $-1$ at this single crossover cannot bound the peak sensitivity over all frequencies.

The underlying reason is that $\|S\|_\infty = 1/\min_\omega|1+L(j\omega)|$. Crossover data constrain $|1+L|$ only at $\omega_0$. Meanwhile, $L_M(0)=(1-S_M(0))/S_M(0)\to -1$, so the Nyquist curve approaches $-1$ at another frequency. $\blacksquare$
