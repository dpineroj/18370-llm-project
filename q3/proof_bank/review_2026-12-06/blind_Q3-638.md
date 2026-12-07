**Result:** with a linear force the work is fixed by $D$ and $m$ alone, so the test is $(1-m)f_0+m f_1>0$. With an unknown bow of size up to $C$, the test becomes $(1-m)f_0+m f_1\ge C\,m(1-m)$, and the equality case still gives strictly positive work.

## 1. Linear force: the work is fully determined

With $f(t)=f_0+(f_1-f_0)t$,

$$
W=\int_0^1 f v\,dt = f_0 D+(f_1-f_0)Dm = D\big[(1-m)f_0+m f_1\big].
$$

The work depends on $v$ only through $D$ and $m$, so every compatible velocity gives the same $W$. Define

$$
L := (1-m)f_0+m f_1 .
$$

**Condition:** $W>0$ for every compatible $v$ if and only if $L>0$. Equivalently, $f_0/m+f_1/(1-m)>0$. This is the force interpolated at the displacement centroid, $f(m)>0$.

**Equality case:** if $L=0$, then $W=0$ for every $v$, so the condition fails.

## 2. Adding the unknown bow $c\,t(1-t)$ with $|c|\le C$

The work becomes

$$
W = D\big[L + c\,q\big], \qquad q := \frac1D\int_0^1 t(1-t)\,v\,dt .
$$

### Range of $q$ over compatible velocities

Let $\mu = v\,dt/D$. This is an absolutely continuous probability measure on $[0,1]$ with mean $m$. Then

$$
q = m - \mathbb E_\mu[t^2] = m(1-m) - \operatorname{Var}_\mu(t).
$$

- **Lower end:** $q>0$, because $t(1-t)>0$ almost everywhere and $v\not\equiv 0$. Moreover $q\to 0$ is approached by pushing the mass toward the endpoints $0$ and $1$ with weights $1-m$ and $m$. One example is $v\approx D\big[\tfrac{1-m}{\varepsilon}\mathbf 1_{[0,\varepsilon]}+\tfrac{m}{\varepsilon}\mathbf 1_{[1-\varepsilon,1]}\big]$, with the weights adjusted slightly to keep the mean at $m$.
- **Upper end:** $q<m(1-m)$, because $\operatorname{Var}>0$ for any density. $q\to m(1-m)$ is approached by concentrating $v$ near $t=m$.
- **Interior:** the set of admissible densities is convex and $q$ is linear in $v$, so every intermediate value is attained.

Therefore $q$ ranges over exactly the open interval $(0,\ m(1-m))$, and neither endpoint is attained.

### Worst case

The adversary chooses $c=-C$ and $q\uparrow m(1-m)$, which means concentrating the velocity near the centroid while the force sags. The requirement is

$$
L - Cq>0\quad \forall\, q\in(0,m(1-m)) \iff L \ge C\,m(1-m).
$$

**Robust condition (necessary and sufficient):**

$$
(1-m)f_0+m f_1 \;\ge\; C\,m(1-m)
\quad\Longleftrightarrow\quad
\frac{f_0}{m}+\frac{f_1}{1-m}\;\ge\; C .
$$

### Equality and failure cases

- **$L>C\,m(1-m)$:** $W>0$ uniformly. It is bounded below by $D\,[L-Cm(1-m)]>0$.
- **$L=C\,m(1-m)$:** $W = DC\,[m(1-m)-q]>0$ strictly for every compatible $v$, because $q<m(1-m)$ is never attained. However, $\inf W=0$, so there is no uniform positive margin. If impulsive velocities (point masses) were allowed, a point mass at $t=m$ would give $W=0$ and this case would fail.
- **$0<L<C\,m(1-m)$:** the nominal linear test passes, but the conclusion does not survive. Choose $c=-C$ and a $v$ concentrated near $t=m$ with $q>L/C$; then $W<0$.
- **$L\le 0$:** the condition fails. With $c=0$, $W=DL\le 0$.

So the strict-positivity conclusion survives the bow exactly when the centroid force reading exceeds the bow allowance $C\,m(1-m)$, with equality still allowed.
