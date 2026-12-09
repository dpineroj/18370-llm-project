You are auditing questions written for an undergraduate control-systems course project. Each question below is malformed in at least one way under these criteria; find the defect:
(a) it is control-systems content from such a course;
(b) it is completely self-contained, with every parameter, transfer function and convention given;
(c) it has exactly one mathematically correct answer up to stated rounding (no competing readings);
(d) it states clearly what is asked and in what form;
(e) it is answerable purely in text, with no figure, image, link or file.
Each question is followed by the answer that was graded correct. Also say if that answer is wrong.

Reply with exactly one line per question, in order, in this form:
<ID>: NONE
or
<ID>: <criterion letter(s) or WRONG-ANSWER> - <the concrete defect in one sentence>
If after checking you find no real defect, write NONE; do not invent one. No other text.

=== Q2-281 ===
QUESTION:
An ideal gear imposes $\theta_m=n\theta_L$ with $n>0$. A torsional spring at the load stores $k\theta_L^2/2$; the motor angle is the generalized coordinate. Derive the signed motor-side restoring torque as a function of $\theta_m$, $k$, and $n$.

GRADED ANSWER:
Since $\theta_L=\theta_m/n$, the spring potential in the motor coordinate is

$$
U(\theta_m)=\frac{k}{2}\left(\frac{\theta_m}{n}\right)^2.
$$

The signed motor-side restoring torque is the negative derivative of this potential:

$$
\boxed{\tau_m=-\frac{dU}{d\theta_m}=-\frac{k}{n^2}\theta_m.}
$$

The negative sign means the torque acts toward $\theta_m=0$.

=== Q2-282 ===
QUESTION:
A gravity tank satisfies $A\dot h=u-c\sqrt h$ with $A,c>0$. At a positive equilibrium inflow $u_0$, derive the small-signal time constant from inflow perturbation to level perturbation as a function of $A,c,u_0$.

GRADED ANSWER:
At equilibrium, $u_0=c\sqrt{h_0}$, so $\sqrt{h_0}=u_0/c$. Linearizing about $h_0$ gives

$$
A\,\delta\dot h=\delta u-\frac{c}{2\sqrt{h_0}}\,\delta h.
$$

Dividing by the coefficient of $\delta h$ puts the equation in first-order form. The small-signal time constant is

$$
\boxed{\tau=\frac{2A\sqrt{h_0}}{c}=\frac{2Au_0}{c^2}}.
$$

=== Q2-283 ===
QUESTION:
At rest, dry friction can take any torque in $[-F,F]$, $F>0$. A position servo applies $K(r-x)$ and a constant disturbance adds $d$, with $K>0$. In terms of $F,K,d$, give the closed interval of errors $e=r-x$ at which rest equilibrium is possible.

GRADED ANSWER:
The closed interval is

$$
\boxed{\left[\frac{-F-d}{K},\,\frac{F-d}{K}\right]}.
$$

At rest, friction must supply torque $-(Ke+d)$. This is possible exactly when $|Ke+d|\le F$.

=== Q2-284 ===
QUESTION:
Two opposed cables provide net force $F=t_1-t_2$ and are preloaded by the exact constraint $t_1+t_2=P$. The limits are $0\le t_i\le M$ with $M<P<2M$. Give the closed interval of achievable $F$ in terms of $P,M$.

GRADED ANSWER:
The achievable net force is $F\in[P-2M,\;2M-P]$.

Since $t_2=P-t_1$, the cable limits give $P-M\le t_1\le M$. Then $F=2t_1-P$ increases continuously from $P-2M$ to $2M-P$.

=== Q2-285 ===
QUESTION:
A servo must generate a specified real torque $v=u_1+u_2$ with two unconstrained actuators. Given $a,b>0$, derive the unique allocation $(u_1,u_2)$ minimizing $a u_1^2+b u_2^2$.

GRADED ANSWER:
The unique minimizing allocation is

$$
(u_1,u_2)=\left(\frac{b}{a+b}v,\;\frac{a}{a+b}v\right).
$$

Substitute $u_2=v-u_1$ and complete the square:

$$
a u_1^2+b(v-u_1)^2
=(a+b)\left(u_1-\frac{b}{a+b}v\right)^2
+\frac{ab}{a+b}v^2.
$$

Since $a+b>0$, the objective is minimized uniquely when the squared term vanishes. The constraint then determines $u_2$, and the minimum cost is $\frac{ab}{a+b}v^2$.

=== Q2-286 ===
QUESTION:
A unity negative feedback loop is internally stable and $P(s)=(s-z)/(s+a)^2$, $z,a>0$. A proper controller $C(s)$ has no pole at $z$. For the unit-step response $y$ at initial rest assume $y(t)$ tends to a positive limit. Explain why $y(t)$ must be negative at some time, using the Laplace transform evaluated at $z$.

GRADED ANSWER:
The closed-loop transfer function is $T(s)=P(s)C(s)/(1+P(s)C(s))$. Since $P(z)=0$ and $C$ has no pole at $z$, we have $T(z)=0$. For a unit step from rest, $Y(s)=T(s)/s$, so

$$
0=Y(z)=\int_0^\infty e^{-zt}y(t)\,dt.
$$

The positive limit makes $y(t)$ bounded below by a positive constant for all sufficiently large $t$. That tail therefore contributes strictly positively to the integral. Since $e^{-zt}>0$ at every time, the integral can vanish only if $y(t)$ is negative at some earlier time.

=== Q2-287 ===
QUESTION:
For continuous-time $\dot x=Ax$, $y=Cx$, suppose $Av=\lambda v$ and $Cv=0$ for nonzero $v$. Prove in one line that no constant observer injection $L$ can move the error eigenvalue associated with $v$. Use error matrix $A-LC$.

GRADED ANSWER:
For every constant $L$, $(A-LC)v=Av-L(Cv)=\lambda v$, so $v\neq 0$ remains an error eigenvector with eigenvalue $\lambda$.

=== Q2-288 ===
QUESTION:
Starting at zero, $\dot x=Ax+Bu$ with $A$ real and $B$ a column. A nonzero real row $w^T$ satisfies $w^TA=\lambda w^T$ and $w^TB=0$. Is any target $x_f$ with $w^Tx_f=1$ reachable in finite time by a piecewise continuous input? Give yes or no and justify using a scalar differential equation.

GRADED ANSWER:
No. Let $y(t)=w^Tx(t)$. Then

$$
\dot y(t)=w^TAx(t)+w^TBu(t)=\lambda y(t),\qquad y(0)=0.
$$

The unique solution is $y(t)=0$ for all $t$, regardless of the input. Thus every reachable state satisfies $w^Tx=0$, so no target with $w^Tx_f=1$ is reachable.

=== Q2-289 ===
QUESTION:
Let $P(s)=s/(s+1)$ and $C(s)=k/s$ with $k>0$ in unity negative feedback at initial rest. For a unit step reference, can the controller output converge to a finite constant? Decide and justify from the unreduced reference-to-control map.

GRADED ANSWER:
No. For unity negative feedback, the unreduced reference-to-control map is

$$
\frac{U(s)}{R(s)}
=\frac{C(s)}{1+P(s)C(s)}
=\frac{k(s+1)}{s(s+1)+ks}
=\frac{k(s+1)}{s(s+1+k)}.
$$

The pole at $s=0$ remains because the numerator is nonzero there. With $R(s)=1/s$, $U(s)$ has a double pole at the origin. Its $1/s^2$ coefficient is $k/(1+k)>0$, so

$$
u(t)=\frac{k}{1+k}t+\frac{k^2}{(1+k)^2}\bigl(1-e^{-(1+k)t}\bigr).
$$

The controller output therefore grows without bound.

=== Q2-290 ===
QUESTION:
With zero initial conditions take $u=k_d s e$, $y=u/(s+a)$, $e=r-y$, $a,k_d>0$. For a unit step $r$, derive the coefficient of the Dirac impulse in $u(t)$ as a function of $k_d$. Use the ideal differentiator as written.

GRADED ANSWER:
The Dirac impulse in $u(t)$ has coefficient $\boxed{\dfrac{k_d}{1+k_d}}$.

For a unit step, $R(s)=1/s$. Substituting the feedback relation into the ideal differentiator gives

$$
U(s)=k_d s\left(\frac1s-\frac{U(s)}{s+a}\right),
$$

so

$$
U(s)=\frac{k_d(s+a)}{(1+k_d)s+a}
=\frac{k_d}{1+k_d}
+\frac{a k_d^2}{(1+k_d)^2}\frac{1}{s+a/(1+k_d)}.
$$

The constant term in $s$ inverts to $\dfrac{k_d}{1+k_d}\delta(t)$, and the strictly proper term gives a causal exponential.

=== Q2-291 ===
QUESTION:
A measured disturbance enters through $Y=P U+D W$ where $P=1/(s+a)$, $D=1/[(s+b)(s+c)]$, and $a,b,c>0$. With $U=-K Y+F W$, $K>0$, derive the unique transfer $F$ which cancels the disturbance-to-output response at zero initial conditions.

GRADED ANSWER:
Substituting $U=-KY+FW$ into the plant equation gives

$$
(1+PK)Y=(PF+D)W.
$$

At zero initial conditions, the disturbance-to-output transfer is therefore

$$
\frac{Y}{W}=\frac{PF+D}{1+PK}.
$$

Since $1+PK=(s+a+K)/(s+a)$ is nonzero as a rational function, cancellation for every disturbance requires $PF+D\equiv 0$. Thus the unique feedforward transfer is

$$
\boxed{F(s)=-\frac{D(s)}{P(s)}=-\frac{s+a}{(s+b)(s+c)}}.
$$

The cancellation is independent of $K$.

=== Q2-292 ===
QUESTION:
Let $P(s)=1/(s-p)$, $p>0$, and let $C$ internally stabilize unity negative feedback. Explain why $T(p)=1$ for the complementary sensitivity $T=PC/(1+PC)$, using stability of the plant-input-disturbance map $P/(1+PC)$.

GRADED ANSWER:
Let $D=P/(1+PC)$ be the closed-loop map from a disturbance at the plant input to the plant output. Internal stability makes $D$ analytic at $s=p$, since $p>0$. The identity

$$
1-T=\frac{1}{1+PC}=(s-p)D(s)
$$

then gives $1-T(p)=0$, so $\boxed{T(p)=1}$.

=== Q2-293 ===
QUESTION:
A loop includes $A(s)=(a-s)/(a+s)$ with $a>0$. Derive the continuous unwrapped phase of this factor at $s=j\omega$, $\omega\ge0$, in radians with phase zero at DC.

GRADED ANSWER:
At $s=j\omega$, the numerator $a-j\omega$ and denominator $a+j\omega$ have phases $-\arctan(\omega/a)$ and $+\arctan(\omega/a)$, respectively. Subtracting gives the continuous unwrapped phase

$$
\phi(\omega)=-2\arctan\!\left(\frac{\omega}{a}\right),\qquad \omega\ge 0.
$$

It starts at $0$ at DC, equals $-\pi/2$ at $\omega=a$, and approaches $-\pi$ radians as $\omega\to\infty$.

=== Q2-294 ===
QUESTION:
For a feedback oscillator $H(s)=1/(s^2+2\zeta\omega_n s+\omega_n^2)$, $\zeta,\omega_n>0$, derive the local log-magnitude slope $d\ln|H(j\omega)|/d\ln\omega$ as a function of the normalized frequency $x=\omega/\omega_n>0$ and $\zeta$.

GRADED ANSWER:
Since $H(j\omega)=1/(\omega_n^2-\omega^2+j\,2\zeta\omega_n\omega)$, its magnitude is

$$
|H(j\omega)|=\frac{1}{\omega_n^2\sqrt{(1-x^2)^2+4\zeta^2x^2}},
\qquad x=\frac{\omega}{\omega_n}.
$$

With $\omega_n$ fixed, $d/d\ln\omega=x\,d/dx$. Defining $D(x)=(1-x^2)^2+4\zeta^2x^2$, we have $\ln|H|=-2\ln\omega_n-\tfrac12\ln D(x)$. Thus

$$
\boxed{
\frac{d\ln|H(j\omega)|}{d\ln\omega}
=-\frac{xD'(x)}{2D(x)}
=\frac{2x^2(1-2\zeta^2-x^2)}
{(1-x^2)^2+4\zeta^2x^2}
}.
$$

=== Q2-295 ===
QUESTION:
A real-rational strictly proper loop $L(s)$ has no imaginary-axis pole and its complete Nyquist curve avoids $-1$. Explain whether replacing it by $L(\tau s)$ for real $\tau>0$ changes the signed encirclement count of $-1$. Use the frequency parametrization.

GRADED ANSWER:
The signed encirclement count of $-1$ is unchanged. On the imaginary axis, the scaled loop traces

$$
L(\tau j\omega)=L(j\Omega),\qquad \Omega=\tau\omega.
$$

Since $\tau>0$, as $\omega$ runs from $-\infty$ to $+\infty$, so does $\Omega$, in the same order. The curve therefore visits the same points in the same direction.

Strict properness gives $L(j\Omega)\to 0$ at both ends, and the large closing semicircle maps to $0$ in the limit for both loops. Thus the complete Nyquist curve has the same winding number about $-1$.

=== Q2-296 ===
QUESTION:
Two sensors in a control loop see the same periodic motion at angular frequency $\omega>0$, but one has a pure delay $\tau\ge0$. From their exact relative phase at this frequency alone, measured modulo $2\pi$, is $\tau$ uniquely identifiable over all nonnegative delays? Give yes or no and an explicit ambiguity.

GRADED ANSWER:
No. The relative phase is $-\omega\tau$ modulo $2\pi$. For example, the distinct delays $0$ and $2\pi/\omega$ both give relative phase $0$ modulo $2\pi$.

=== Q2-297 ===
QUESTION:
At one frequency the nominal loop value is the negative real number $-a$, $a>0$, and additive complex uncertainty fills the closed disk of radius $r$ centered there, $0<r<a$. For positive real gain $k$, find all $k$ for which the scaled disk excludes $-1$ strictly.

GRADED ANSWER:
The allowable gains are

$$
\boxed{0<k<\frac{1}{a+r}\quad\text{or}\quad k>\frac{1}{a-r}.}
$$

Scaling by $k>0$ gives a closed disk centered at $-ka$ with radius $kr$. Thus $-1$ lies strictly outside exactly when $|ka-1|>kr$. This is equivalent to $1>k(a+r)$ or $1<k(a-r)$. At either endpoint, $-1$ lies on the disk boundary.

=== Q2-298 ===
QUESTION:
A regulated state satisfies $\dot x=(a-bk)x$, with independent uncertain $a\in[a_-,a_+]$, $b\in[b_-,b_+]$, $0<b_-<b_+$, and gain $k\ge0$. Given $\rho>0$ and $a_++\rho>0$, find all gains that ensure $|x(t)|\le e^{-\rho t}|x(0)|$ for every uncertainty and $t\ge0$.

GRADED ANSWER:
All gains

$$
\boxed{k\ge \frac{a_++\rho}{b_-}}
$$

ensure the required decay.

The solution is $x(t)=e^{(a-bk)t}x(0)$, so the bound holds for every initial state and all $t\ge0$ exactly when $a-bk\le-\rho$ for every admissible pair. Since $k\ge0$, the largest value of $a-bk$ occurs at $a=a_+$ and $b=b_-$. Thus the necessary and sufficient condition is $a_+-b_-k\le-\rho$, with equality allowed.

=== Q2-299 ===
QUESTION:
For the positive-gain root locus $1+K/[s(s+a)]=0$, $a>0$, let $K_*=a^2/4$. Derive the exact displacements of both closed-loop roots relative to $-a/2$ at $K=K_*+\epsilon$, $\epsilon>0$, in terms of $\epsilon$.

GRADED ANSWER:
At $K=a^2/4+\epsilon$, the characteristic equation becomes

$$
s^2+as+\frac{a^2}{4}+\epsilon=0
\quad\Longrightarrow\quad
\left(s+\frac a2\right)^2=-\epsilon.
$$

Thus the exact displacements from $-a/2$ are

$$
\boxed{s_\pm-\left(-\frac a2\right)=\pm i\sqrt{\epsilon}}.
$$

One root moves straight up and the other straight down, each by $\sqrt{\epsilon}$.

=== Q2-300 ===
QUESTION:
For $L(s)=K/(s+a)^2$, $a>0$, $K>0$, can a real point strictly to the left of $-a$ lie on the closed-loop root locus? Give yes or no and justify with the sign of the gain required there.

GRADED ANSWER:
No. The closed-loop characteristic equation is $(s+a)^2+K=0$. For real $s<-a$, $(s+a)^2>0$, so the required gain is $K=-(s+a)^2<0$. The root locus for $K>0$ therefore contains no such point.

=== Q2-301 ===
QUESTION:
The characteristic equation is $D(s)+K N(s)=0$ for real polynomials $D,N$. At gain $K_0$ a simple pole is $s_0$. Derive $ds/dK$ there in terms of $D,N$, their derivatives, $K_0$ and $s_0$.

GRADED ANSWER:
Differentiate $D(s(K))+K N(s(K))=0$ with respect to $K$. By the chain and product rules,

$$
\bigl[D'(s)+K N'(s)\bigr]\frac{ds}{dK}+N(s)=0.
$$

Since $s_0$ is a simple root at $K_0$, $D'(s_0)+K_0N'(s_0)\ne 0$. Therefore

$$
\boxed{\left.\frac{ds}{dK}\right|_{K=K_0}
=-\frac{N(s_0)}{D'(s_0)+K_0N'(s_0)}.}
$$

=== Q2-302 ===
QUESTION:
For $\dot x=Ax$, take $P=P^T>0$, $Q=-(A^TP+PA)>0$, and $V=x^TPx$. Give the largest real $\gamma$ satisfying $\dot V\le-\gamma V$ for all states, in terms of the eigenvalues of a symmetric matrix formed from $P,Q$.

GRADED ANSWER:
The largest such constant is

$$
\boxed{\gamma=\lambda_{\min}\!\left(P^{-1/2}QP^{-1/2}\right)}.
$$

Since $\dot V=-x^TQx$, the inequality requires $\gamma\le x^TQx/(x^TPx)$ for every $x\ne0$. With $y=P^{1/2}x$, this ratio is the Rayleigh quotient of the symmetric matrix $P^{-1/2}QP^{-1/2}$. Its minimum is attained at an eigenvector for the smallest eigenvalue, so the bound is sharp.

=== Q2-303 ===
QUESTION:
A loop uses a stable biproper transfer $G(s)=(s-z)/(s+a)$ with $a,z>0$. Can an exactly inverse, causal, BIBO-stable rational prefilter $F$ satisfy $FG=1$ identically? Answer yes or no and identify the forced pole.

GRADED ANSWER:
No. The identity $FG=1$ forces $F(s)=(s+a)/(s-z)$. Its pole at $s=z>0$ lies in the right half-plane, so the causal inverse is not BIBO stable.

=== Q2-304 ===
QUESTION:
A differentiable input drives $\dot x=Ax+Bu$, $y=Cx+Du$ with constant compatible matrices. Derive the exact sensor derivative $\dot y$ as a linear combination of $x,u,\dot u$; keep all feedthrough terms.

GRADED ANSWER:
Since $C$ and $D$ are constant, differentiating $y=Cx+Du$ gives $\dot y=C\dot x+D\dot u$. Substituting $\dot x=Ax+Bu$ yields

$$
\boxed{\dot y=CAx+CBu+D\dot u.}
$$

The direct feedthrough $Du$ contributes $D\dot u$.

=== Q2-305 ===
QUESTION:
For $\dot x=Ax+Bu+Ew$, $y=Cx+v$ and $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$, derive the error dynamics in terms of $e=\hat x-x$, process disturbance $w$ and measurement error $v$.

GRADED ANSWER:
Since $e=\hat x-x$, the measurement residual is $y-C\hat x=-Ce+v$. Subtracting the plant dynamics from the observer dynamics gives

$$
\dot e=A(\hat x-x)+L(-Ce+v)-Ew
      =\boxed{(A-LC)e-Ew+Lv}.
$$

The $Bu$ terms cancel because the plant and observer use the same input.

=== Q2-306 ===
QUESTION:
For a continuous-time LTI plant on $[0,T]$ with fixed $A$, let $W$ be its reachability Gramian for input matrix $B$. Replace $B$ by $\beta B$ with nonzero real $\beta$. Express the new Gramian in terms of $W,\beta$.

GRADED ANSWER:
The new reachability Gramian is $\boxed{\beta^2 W}$. The Gramian integrand contains $BB^\top$, and scaling $B$ gives $(\beta B)(\beta B)^\top=\beta^2BB^\top$.

=== Q2-307 ===
QUESTION:
A noiseless position encoder samples $x(t)$ every $T>0$. Design the unique causal three-tap estimate of instantaneous velocity at $kT$ using $x[k],x[k-1],x[k-2]$ that is exact for every quadratic position trajectory. Return the weight vector in that order.

GRADED ANSWER:
$$
\boxed{\frac{1}{2T}(3,-4,1)}
$$

For a quadratic, the Taylor expansion about $kT$ is exact. Matching the constant, linear, and quadratic terms gives $w_0+w_1+w_2=0$, $-T(w_1+2w_2)=1$, and $w_1+4w_2=0$. These equations uniquely determine the weights.

=== Q2-308 ===
QUESTION:
In $x[k+1]=Ax[k]+Bu[k]$, a slow controller issues $v[m]$ and the actuator applies $u[2m]=v[m]$, $u[2m+1]=-v[m]$. With $X[m]=x[2m]$, derive the lifted model in terms of $A,B$.

GRADED ANSWER:
The lifted model is

$$
X[m+1]=A^2X[m]+(AB-B)v[m].
$$

The first fast step gives $x[2m+1]=AX[m]+Bv[m]$. Substituting into the second step gives

$$
X[m+1]=A\bigl(AX[m]+Bv[m]\bigr)-Bv[m]
      =A^2X[m]+(AB-B)v[m].
$$

=== Q2-309 ===
QUESTION:
For $\dot x=-ax+u$, $a>0$, the actuator applies $u(kT+t)=v_k e^{-at}$, $0\le t<T$. Derive the exact coefficient of $v_k$ in the sampled state update, as a function of $a,T$.

GRADED ANSWER:
By variation of constants,

$$
x((k+1)T)
=e^{-aT}x(kT)+v_k\int_0^T e^{-a(T-t)}e^{-at}\,dt.
$$

The two exponential factors multiply to $e^{-aT}$ for every $t$, so the exact coefficient of $v_k$ is $\boxed{T e^{-aT}}$.

=== Q2-310 ===
QUESTION:
Let $A$ generate an undamped planar rotation at frequency $\omega>0$ and let $B$ be a fixed nonzero input column. Under zero-order hold at $T=2\pi/\omega$, explain why the sampled input cannot change the state at sample times, despite the continuous system being controllable.

GRADED ANSWER:
Under zero-order hold, the input $u_k$ is constant over each sampling interval. The sampled dynamics are

$$
x_{k+1}=e^{AT}x_k+\left(\int_0^T e^{As}B\,ds\right)u_k.
$$

At $T=2\pi/\omega$, $e^{AT}=I$. Since $A$ is invertible, the integral equals $A^{-1}(e^{AT}-I)B=0$. Thus $x_{k+1}=x_k$ for every input sequence. The input can move the state between samples, but its net contribution over each full rotation is zero.

In continuous time, $B$ and $AB$ span the plane, so the system is controllable. A time-varying input can weight different phases of the rotation differently and avoid the cancellation imposed by holding the input constant for a full period.

=== Q2-311 ===
QUESTION:
Under the bilinear map $s=(2/T)(z-1)/(z+1)$, $T>0$, let $z=x+jy\ne-1$. For prescribed $\sigma>0$, give a real inequality in $x,y,T,\sigma$ equivalent to $\Re(s)<-\sigma$; leave it as a polynomial inequality.

GRADED ANSWER:
The equivalent polynomial inequality is

$$
\boxed{(2+\sigma T)(x^2+y^2)+2\sigma T x+\sigma T-2<0.}
$$

Multiplying the fraction by the conjugate of $z+1$ gives

$$
\Re(s)=\frac{2}{T}\frac{x^2+y^2-1}{(x+1)^2+y^2}.
$$

Since $T>0$ and $z\ne-1$, clearing the denominator preserves the inequality. Expanding gives the polynomial above.

=== Q2-312 ===
QUESTION:
A sampled scalar plant satisfies $x[k+1]=a x[k]+b u[k-1]$ with $b\ne0$. At sample $k$, $x[k]$, $u[k-1]$, and the desired value $r[k+2]$ are known. Derive the unique command $u[k]$ that enforces $x[k+2]=r[k+2]$ in the nominal model.

GRADED ANSWER:
Apply the plant equation twice:

$$
x[k+2]=a x[k+1]+b u[k]
      =a^2x[k]+ab\,u[k-1]+b\,u[k].
$$

Setting $x[k+2]=r[k+2]$ and solving gives

$$
\boxed{u[k]=\frac{r[k+2]-a^2x[k]-ab\,u[k-1]}{b}}.
$$

The command is unique because $b\ne 0$.

=== Q2-313 ===
QUESTION:
A scalar digital servo has errors $e[k+1]=(1-g)e[k]$ at constant reference, with real $g$. Find the full set of gains for which every positive initial error converges monotonically to zero without ever becoming negative. Permit reaching zero in a finite number of steps.

GRADED ANSWER:
The full set is $\boxed{0<g\le 1}$.

Since $e[k]=(1-g)^k e[0]$, a nonnegative error after the first step requires $1-g\ge 0$. Convergence to zero then requires $1-g<1$. Together, these give $0\le 1-g<1$, which also guarantees that the error never increases. At $g=1$, the error reaches zero in one step and stays there.

=== Q2-314 ===
QUESTION:
An ideal unsaturated integrator in a position loop obeys $\dot z=r-y$. At constant $r$, a mechanical stop holds $y$ constant with $y\ne r$. Can this condition be an equilibrium of the full controller-plus-plant state? Give yes or no and explain using $z$.

GRADED ANSWER:
No. An equilibrium requires every state to be constant, including $z$. Since $r-y$ is a nonzero constant, $z(t)=z(0)+(r-y)t$ keeps changing even while the stop holds $y$ fixed.

=== Q2-315 ===
QUESTION:
A relay-controlled planar plant has modes $(\dot x,\dot y)=(a,b)$ for $x<0$ and $(-c,d)$ for $x>0$, $a,c>0$. At $x=0$ use the convex combination of the two mode velocities whose normal component is zero. Derive the tangential sliding velocity $\dot y$.

GRADED ANSWER:
Let $\lambda$ be the weight on the $x<0$ mode. The zero normal velocity condition gives

$$
\lambda a-(1-\lambda)c=0
\quad\Longrightarrow\quad
\lambda=\frac{c}{a+c},\qquad 1-\lambda=\frac{a}{a+c}.
$$

Applying these weights to the tangential components yields

$$
\boxed{\dot y=\frac{cb+ad}{a+c}}.
$$

=== Q2-316 ===
QUESTION:
A reset compensator obeys $\dot z=e_0$ between events $T>0$ apart, where $e_0$ is a fixed real constant. At each event $z^+=q z^-$ with $|q|<1$. Derive the asymptotic post-reset state as a function of $e_0,T,q$.

GRADED ANSWER:
The asymptotic post-reset state is

$$
z_\infty^+=\frac{q e_0T}{1-q}.
$$

Let $z_n^+$ be the state immediately after the $n$th reset. Over the next interval, $\dot z=e_0$ adds $e_0T$ to the state, so

$$
z_{n+1}^+=q(z_n^++e_0T).
$$

The fixed point satisfies $(1-q)z_\infty^+=q e_0T$. Subtracting it from the recurrence gives $z_{n+1}^+-z_\infty^+=q(z_n^+-z_\infty^+)$, so the post-reset state converges to this value from any initial state because $|q|<1$.

=== Q2-317 ===
QUESTION:
An integrator uses back-calculation $\dot z=k_i e+k_b(u-v)$, $v=k_p e+z$ with $k_i,k_b,k_p>0$. Suppose $e=e_0>0$ remains fixed and the actuator is held at its upper limit $u=M$. Derive the stationary integrator state in this regime.

GRADED ANSWER:
At stationarity, $\dot z=0$. Substituting $e=e_0$, $u=M$, and $v=k_p e_0+z$ gives

$$
0=k_i e_0+k_b(M-k_p e_0-z^\star).
$$

Solving for the stationary integrator state yields

$$
\boxed{z^\star=M-k_p e_0+\frac{k_i}{k_b}e_0.}
$$

The corresponding command is $v^\star=M+\frac{k_i}{k_b}e_0>M$, consistent with upper saturation.

=== Q2-318 ===
QUESTION:
An actuator has ideal backlash of half-width $b>0$. At reversal it is in contact on the positive flank with motor position $m=y+b$ and fixed load position $y$. Ignoring elasticity and inertia during take-up, for what reverse motor travel distances $d\ge0$ has contact with the negative flank not yet occurred? Exclude the instant of first contact.

GRADED ANSWER:
The negative flank has not yet been reached for $\boxed{0\le d<2b}$. After reverse travel $d$, the motor position is $m=y+b-d$. First contact occurs at $m=y-b$, which gives $d=2b$.

=== Q2-319 ===
QUESTION:
A plant obeys $\dot y=-a y+u$, $a>0$, and the actuator limits $|\dot u|\le S$, $S>0$, with no amplitude bound. With consistent initial conditions and sinusoidal target $y=A\sin(\omega t)$, $\omega>0$, give all amplitudes $A\ge0$ admitting exact tracking for all time.

GRADED ANSWER:
Exact tracking is possible precisely for

$$
\boxed{0\le A\le \frac{S}{\omega\sqrt{a^2+\omega^2}}.}
$$

The plant equation uniquely determines the required input:

$$
u(t)=\dot y(t)+ay(t)
=A\bigl(\omega\cos(\omega t)+a\sin(\omega t)\bigr).
$$

Its derivative is

$$
\dot u(t)=A\omega\bigl(a\cos(\omega t)-\omega\sin(\omega t)\bigr),
$$

so its peak absolute value is $A\omega\sqrt{a^2+\omega^2}$. With consistent initial conditions, this input gives exact tracking whenever that peak is at most $S$, including equality.

=== Q2-320 ===
QUESTION:
For $\dot x=Ax+Bu$, $y=Cx$ with no direct feedthrough, use $u=v-Kx$. Show by an invertible block column operation why the values of $s$ at which the Rosenbrock matrix $[sI-A,-B;C,0]$ loses normal rank are unchanged by this feedback. Give the right multiplier.

GRADED ANSWER:
The feedback $u=v-Kx$ gives the closed-loop state matrix $A-BK$. Its Rosenbrock matrix satisfies

$$
\begin{bmatrix}
sI-(A-BK)&-B\\
C&0
\end{bmatrix}
=
\begin{bmatrix}
sI-A&-B\\
C&0
\end{bmatrix}
\underbrace{\begin{bmatrix}
I_n&0\\
-K&I_m
\end{bmatrix}}_{\text{right multiplier}}.
$$

The multiplier is invertible, with inverse obtained by replacing $-K$ with $K$. Thus the two matrices have the same rank at every $s$, so they have the same normal rank and lose rank at exactly the same values of $s$.
