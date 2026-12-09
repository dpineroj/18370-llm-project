**Answer: (a) the closed loop is asymptotically stable, with poles at $s=-4\pm\sqrt6$. (b) $J=-\pi$.**

## (a) Closed-loop stability

Write $1+L(s)$ over a common denominator:

$$1+L(s)=\frac{(s-2)(s+4)+6(s+3)}{(s-2)(s+4)}=\frac{s^2+8s+10}{(s-2)(s+4)}.$$

The closed-loop characteristic polynomial is therefore $s^2+8s+10$. Its roots are

$$s=-4\pm\sqrt6\approx -1.55,\ -6.45.$$

Both roots are real and negative. Equivalently, all coefficients of this second-order polynomial are positive. No pole–zero cancellation occurs between $s^2+8s+10$ and $(s-2)(s+4)$, so the unstable open-loop pole at $s=2$ has been moved by feedback. The closed loop is **asymptotically stable**.

## (b) Exact value of $J$

The sensitivity function is

$$S(s)=\frac{(s-2)(s+4)}{(s+4-\sqrt6)(s+4+\sqrt6)}.$$

**Rewrite the integrand.** For any real $r$, $|j\omega-r|^2=\omega^2+r^2$. With $r_1=4-\sqrt6$ and $r_2=4+\sqrt6$ (both positive), this gives

$$\ln|S(j\omega)|=\tfrac12\Big[\ln\tfrac{\omega^2+2^2}{\omega^2+r_1^2}+\ln\tfrac{\omega^2+4^2}{\omega^2+r_2^2}\Big].$$

**Lemma.** For $a,b>0$:

$$\int_0^\infty \ln\frac{\omega^2+a^2}{\omega^2+b^2}\,d\omega=\pi(a-b).$$

*Proof.*
- The integrand decays like $(a^2-b^2)/\omega^2$ as $\omega\to\infty$, so the integral converges.
- At $a=b$ the integral is zero.
- Differentiating under the integral sign with respect to $a$ gives $\int_0^\infty \frac{2a}{\omega^2+a^2}\,d\omega=\pi$. This is independent of $a$.
- Integrating from $b$ to $a$ therefore gives $\pi(a-b)$. ∎

**Apply the lemma** to each of the two terms:

$$J=\frac{\pi}{2}\big[(2+4)-(r_1+r_2)\big]=\frac{\pi}{2}(6-8)=-\pi.$$

**Cross-check with Bode's sensitivity integral.** For a stable closed loop where $L$ has relative degree one, the integral includes a correction term:

$$\int_0^\infty\ln|S(j\omega)|\,d\omega=\pi\sum_k \operatorname{Re}p_k-\frac{\pi}{2}\lim_{s\to\infty}sL(s).$$

Here the sum runs over the open right-half-plane poles $p_k$ of $L$.

- The only unstable pole is $p=2$, giving $\pi\cdot 2=2\pi$.
- $\lim_{s\to\infty} sL(s)=6$, so the correction term is $\frac{\pi}{2}\cdot 6=3\pi$.
- The total is $2\pi-3\pi=-\pi$, which agrees with the direct computation.

The naive value $\pi\sum p_k=2\pi$ is wrong here because it omits the $-3\pi$ correction from the relative-degree-one term.

$$\boxed{J=-\pi}$$
