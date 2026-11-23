# Source-image-first solutions, 2026-11-19

Each derivation is recorded before opening that answer in this pass. Historical
conversation exposure exists, so this is not represented as a blind experiment.
Screenshots are in pages/. Comparisons are recorded separately.

## 1.1.easy — page 1
For tau>0 the causal inverse Laplace transform is g(t)=exp(-t/tau)/tau.
It is nonnegative, so integral |g| = [-exp(-t/tau)]_0^infinity = 1.

## 1.2.easy — page 1
Zero-state unit-step response y=1-exp(-t/tau). Reaching fraction p takes
t_p=-tau ln(1-p). Thus t90-t10=tau ln9=2.197224577tau, approximately2tau.
The monotone error exp(-t/tau) enters and stays inside epsilon at
t_s=-tau ln epsilon: 4.605170186tau,3.912023005tau,2.995732274tau for1%,2%,5%.

## 1.3.easy — page 1
For identical subsystems (A,B,C), augmented free dynamics diag(A,A) and
output [C C] annihilate every initial (v,-v). Such nonzero states produce
zero output for all time, so the pair is not observable. The circuit with
equal R3 resistors averages the op-amp outputs; multiplying output by1/2
preserves the invisible difference mode.

## 1.4.easy — page 2
Variation of constants: x=e^(at)x0+int_0^t e^(a(t-u))e^(su)du
=e^(at)x0+(e^(st)-e^(at))/(s-a) for s!=a.
The coefficient of e^(st) is G(s)=1/(s-a). At s=a the integral is t e^(at),
giving x=e^(at)(x0+t). No stability assumption on a is necessary.

## 1.5.easy — page 2
G(iw)=1+iw/a. log10|G|=.5 log10(1+(w/a)^2), phase=atan(w/a).
Magnitude asymptotes:0 below corner a, log10w-log10a above.
On logarithmic frequency the straight phase line through (.1a,0deg) and
(10a,90deg) is45+45log10(w/a), clamped to0/90outside. At a exact phase45deg.

## 1.6.easy — page 2
Plant step is (t-1)H(t-1): tangent slope1, delay1, intercept-1.
Hence a=1,tau=1 in reaction-curve tuning notation. With proportional gain,
loop phase=-pi/2-w, first critical crossing w=pi/2, kc=pi/2,Tc=4.
Using the repository's source-verified 2008 table, step gains P1,PI.9,PID1.2;
PI Ti3;PID Ti2,Td.5. Frequency gains Ppi/4,PIpi/5,PID3pi/10;
PI Ti3.2;PID Ti2,Td.5. Step tuning is more aggressive.
Table-source image must be recovered for this pass; no constants invented.

## 1.7.easy — page 3
Let rf=Fr,S=1/(1+PC),T=PCS. Equations e=rf-y,u=Ce,v=u+d,eta=Pv,y=eta+n.
Rows(e,u,v,eta,y), columns(rf,d,n) give
[S,-PS,-S; CS,-T,-CS; CS,S,-CS; T,PS,-T; T,PS,S].
This lists every independent-input transfer, including negative signs.
For original reference r, multiply the first column by F.

## 1.1.medium — page 4
First expression is not a norm: nonzero constant1 has zero derivative.
Others are finite and absolutely homogeneous. Second is definite because
u'=0 implies u constant, then u(0)=0 implies u=0. Third/fourth are definite
because sup|u|=0 forces zero. Triangle inequalities follow from evaluation
and supremum inequalities; for max use max(a+c,b+d)<=max(a,b)+max(c,d).

## 1.2.medium — page 4
False literally without gain normalization: +/-1/(s+1) are stable and
minimum phase with equal magnitudes and phases differing by pi. If positive
gain is part of the convention, the normalized rational theorem is true.
Source wording does not explicitly give gain sign.

## 1.3.medium — page 4
Both norms are delay invariant on the full real line: change variable
v=t-tau in integral |u(t-tau)|^2 and use translation bijection for sup.

## 1.4.medium — page 4
True. Triangle inequality then Tonelli:
int |int G(tau)u(t-tau)dtau|dt <= int |G(tau)| int |u(t-tau)|dt dtau
=||G||1||u||1. Absolute integrability justifies convolution almost everywhere.

## 1.5.medium — page 5
Rows(e,u,y), columns(r,d,n): [S,-PS,-S;CS,-T,-CS;T,PS,-T].
PS and CS suffice. Let reduced P=N/D,C=X/Y and Q=DY+NX.
If lambda is a Q zero and both numerators NY,XD vanish there, coprimality
forces a contradiction: N=0 implies D!=0,X=0,Y!=0 so Q=DY!=0;
Y=0 implies X!=0,D=0,N!=0 so Q=NX!=0. Thus every nonstable characteristic
root appears in at least one of PS/CS. Minimal component realizations and
strictly proper plant ensure the unreduced characteristic polynomial is Q.

## 1.6.medium — page 5
False: controller2 stabilizes P1=1/(s-1),P2=1/(s+1), with closed poles-1,-3.
Their open RHP pole counts differ1vs0. All four internal maps stable/proper.

## 1.7.medium — page 5
Let x=wgc/wn. Unity magnitude gives x^4+4zeta^2 x^2=1, so
x=sqrt(sqrt(1+4zeta^4)-2zeta^2). Phase margin=atan(2zeta/x).
It increases continuously from0to90degrees as zeta increases; at zeta.5
it is51.8273deg, at1 it is76.3454deg. This supplies the requested sketch.

## 1.8.medium — page 5
Characteristic s^3+(alpha+1)s^2+alpha s+k. Routh requires alpha>0 and
0<k<alpha(alpha+1). At k1 stability iff alpha>(sqrt5-1)/2.
In this nominal stable range lower limiting multiplier0, upper alpha(alpha+1).
Neither boundary stable; at upper boundary pair +/-i sqrt(alpha).

## 1.9.medium — page 5
Nominal stable iff k>1. T=k/(s+k-1), W2T=2k/[(s+10)(s+k-1)].
Magnitude maximized at0: norm=k/[5(k-1)]. Robust criterion2norm<1
gives2k<5(k-1), hence k>5/3. For1<k<=5/3 choose constant
Delta=-5(k-1)/k of magnitude<=2; return difference vanishes at0.
For k<=1 nominal Delta0 already fails, proving necessity.

## 1.10.medium — page 6
Choose C=(38s^2+4s+1)/(3s^2(s+8)). Then (s-4)s^2(s+8)+
(38s^2+4s+1)=(s+1)^4. All retained closed poles-1. S=(s-4)s^2(s+8)/(s+1)^4,
so E=S/s^2=(s-4)(s+8)/(s+1)^4 is strictly proper stable; ramp error tends0.

## 1.11.medium — page 6
Set Dc=s(s^2+4)(s^2+a s+b) and Nc degree<=5. Match
s(s^2+s/5+1)Dc+Nc=(s+1)^8 by coefficients. This uniquely defines a proper
controller; symbolic coefficients recorded in numeric_checks below. Origin
factor in Dc makes S have double origin zero; s^2+4 makes PS vanish at
the sinusoidal disturbance poles. Hence E=S/s^2-2PS/(s^2+4) stable proper.
All four internal maps have denominator(s+1)^8, proving internal stability.

## 1.12.medium — page 6
Choose C=(139s-59)/(s-10). Characteristic
(s-1)(10s+1)(s-10)+s(139s-59)=10(s+1)^3.
All three closed poles-1; internal maps proper with this stable denominator.
Disturbance transfer PS=s(s-10)/(10(s+1)^3), DC gain0.

## 1.13.medium — page 6
For s=sigma+iw, denominator real A-Bw^2 and imaginary w(C-w^2), where
A=sigma^3+2sigma^2+2sigma+1,B=3sigma+2,C=3sigma^2+4sigma+2.
Magnitude=1/sqrt((A-Bw^2)^2+w^2(C-w^2)^2).
Factorization(s+1)(s^2+s+1) shows distance to each LHP pole increases
strictly with sigma, so the .1 curve is everywhere above1 above10.
All decay as w^-3; DC values1/1.221,1/6,1/1221.
Plots and numerical curve checks are to be generated from this expression.

## 1.14.medium — page 7
Apply given inequality at a2: 0<=mu log m+(1-mu)log1.5,
mu=(2/pi)atan(.1/2). Therefore m>=(1.5)^(-(1-mu)/mu)>0.

## 1.15.medium — page 7
Choose lead C=300(s+3)/(s+30). Characteristic s^3+30s^2+300s+900
is Hurwitz since30*300>900. With x=w^2,
|S|^2=x^2(x+900)/(x^3+300x^2+36000x+810000).
Derivative numerator=-600x(x^3-120x^2-58050x-2430000).
The latter cubic has one positive root by Descartes; evaluating its root
and peak gives about1.28365<1.4. On[0,1], |S|<=sqrt901/870<.05.

## 1.16.medium — page 7
B=(s-2)(s-3)/((s+2)(s+3)), S=BQ, Q stable and Q1=6 sinceS1=1.
On imaginary axis |B|1, hence ||S||=||Q||>=6. Equality forcesQ=6 by
maximum modulus at interior1, incompatible with proper-controller S(infinity)=1.
Infimum6 is not attained. Choose a>0,Qa=(s+6a+5)/(s+a), Sa=BQa.
Qa1=6,Qainfinity1,||Qa||=6+5/a ->6. C=(1-Sa)/(P Sa) is proper:
1-Sa=O(1/s), P=O(1/s); zero at1 cancels from1-Sa and unstable poles
cancel only inside stable closed-loop maps. PSa stable;CSa also stable.

## 1.17.medium — page 7
If e->ell!=0 then int_0^t e = ell*t+o(t). Finite e and derivative->0
mean P/D terms bounded, so nonzero ki forces unbounded u, contradiction.
Thus ell0. Finite y alone does not suffice: P=0,r1,C=ki/s givesy0,
e1,u=ki*t. Nonzero alternative plant with origin zero also permits hidden drift.

## 1.18.medium — page 8
xi=y^(i-1). Rows1..n-1 give xdot_i=x_(i+1); last row
xdot_n=-an x1-...-a1 xn+u. Thus superdiagonal ones, stated last row,
B=en,C=e1^T,D0. This is exactly equivalent to original nth-order ODE.

## 1.19.medium — page 8
(a)y[k]=a11^k x1[0]. (b) x2e=r/(1-a22),x1e=a12r/((1-a11)(1-a22))
when denominators nonzero. If a22=1 equilibrium requiresr0, with remaining
linear constraint(1-a11)x1=a12x2; ifa11=1 requiresa12x2=0.
For |a11|,|a22|<1, A^k->0 including repeated eigenvalue (k a^(k-1)->0),
so every initial condition converges. (c)y[k]=8/3-8(1/2)^k+(16/3)(1/4)^k:
0,0,1,1.75,2.1875,... ->8/3. Program should sample y BEFORE state update.

## 1.20.medium — page 9
Cnext=a(C+I+G), Inext=b(Cnext-C)=b(a-1)C+abI+abG.
A=[[a,a],[b(a-1),ab]], B=[a,ab]^T, outputY=[1,1]x+G.
Equilibrium Ie=b(Ce-Ce)=0,Ce=aYe,Ye=(Ie+Ge)/(1-a)=Ge/(1-a).
For a.75, equilibrium multiplier4. Dynamic convergence requires extra
stability restrictions on b; equilibrium algebra itself does not.

## 1.21.medium — page 9
Divide bym: qddot+2zeta*w0*qdot+w0^2 q=w0^2 u, u=F/k.
Use theta=w0*t,z1=q,z2=qdot/w0,v=u. Then z1'=z2,
z2'=-z1-2zeta*z2+v, with derivatives in theta. Q=1/(2zeta).


Reviewer correction: the first M19 draft had coefficients -4,4/3 instead
of -8,16/3. Checking k=1 against the state recurrence exposed that reviewer
error. The current submitted formula has the correct coefficients.

## 1.22.medium ? page 10
Let tau=sqrt(E V/(J X))*t. The swing equation becomes
 delta''=mu-sin(delta), mu=Pm X/(E V). This is a pendulum with a constant
applied torque (no damping). Equilibria sin(delta)=mu exist iff |mu|<=1;
for |mu|<1 those with positive cosine are centers, negative cosine saddles.
Provenance: source image viewed first, but current answer read before this
written derivation (also applies to M23); do not label these blind reviews.

## 1.23.medium ? page 10
With x=(theta1,theta2,theta1dot/w0,theta2dot/w0), unscaled time,
A rows are (0,0,w0,0),(0,0,0,w0),
(-k/(J1*w0),k/(J1*w0),-c/J1,c/J1),
(k/(J2*w0),-k/(J2*w0),c/J2,-c/J2).
B rows (0,0),(0,0),(kI/(J1*w0),0),(0,1/(J2*w0)).
These follow directly by dividing each torque balance by Ji*w0.

## 1.24.medium ? page 11
x_tilde(tau)=x(tau+t0) has derivative f(x(tau+t0))=f(x_tilde(tau))
and x_tilde(0)=x0. Autonomy is essential to removing t0 from the vector field.

## 1.25.medium ? page 11
V=(m*v^2+k*q^2)/2 is positive definite and radially unbounded.
Vdot=v*(-c*v-k*q)+k*q*v=-c*v^2. In Vdot=0, v=0; invariance
also requires vdot=-k*q/m=0, hence q=0. LaSalle gives global asymptotic
stability (positive m,c,k); Vdot alone is semidefinite, not definite.

## 1.26.medium ? page 11
Acl=[[k,1],[-4*k,-3]], characteristic lambda^2+(3-k)*lambda+k.
Eigenvalues (k-3 +/- sqrt((k-1)*(k-9)))/2. Double roots: k=1 at -1,
k=9 at 3. Imaginary crossing: k=3 at +/-i*sqrt(3). At k=0 roots 0,-3.
Complex arc satisfies (Re(lambda)-1)^2+Im(lambda)^2=4. Stable iff 0<k<3.

## 1.27.medium ? page 11
Quadratic Hurwitz iff a1,a2>0 (real roots use sum/product; complex pair
has real part -a1/2). Cubic Routh first column is
1,a1,(a1*a2-a3)/a1,a3, giving a1,a2,a3>0 and a1*a2>a3.
Strict positivity excludes all imaginary-axis roots and degeneracies.

## 1.28.medium ? page 11
Differentiate integral h(tau)*u(t-tau): dominated convergence applies
because |h(tau)*u'(t-tau)|<=||u'||inf*|h(tau)|, an integrable majorant.
y'=h*u'. Linearity alone is insufficient: Tu(t)=t*u(t) is linear but
(Tu)'=u+t*u' differs from T(u')=t*u'. Time invariance and regularity matter.

## 1.29.medium ? page 12
u(t)=integral delta(t-tau)*u(tau) dtau as a distribution. By LTI,
response to shifted impulse is h(t-tau); superposition yields convolution.
Causality and zero prehistory restrict integral to [0,t]. Direct feedthrough
uses the causal distribution convention; no artificial half-weight at zero.

## 1.30.medium ? pages 12-13
(a) Induction gives y[k]=C*A^k*x0+sum(j=0..k-1) C*A^(k-1-j)*B*u[j]+D*u[k].
(b) A^k->0 iff all |lambda|<1: Jordan blocks decay as polynomial times
geometric sequences; necessity follows from eigenvectors (real/imag parts).
(c) X=(exp(i*w)*I-A)^(-1)B gives sinusoidal particular state; transient
A^k*(x0-xpart[0]) decays. H=C*X+D is the frequency response.
(d) Jacobians fx,fu,hx,hu at equilibrium give first-order state/output
perturbations with remainders o(norm(delta x,delta u)).

## 1.31.medium ? page 13
A=[[a,a],[b*(a-1),a*b]], B=[a,a*b]. Trace=a*(1+b), determinant=a*b.
Jury conditions: 1-a>0,1+a+2*a*b>0,1-a*b>0. For a=1/4,b=1/2,
lambda=(3 +/- i*sqrt(23))/16, modulus=1/(2*sqrt(2)), stable.
At constant G, Ce=G/3,Ie=0,Ye=4*G/3. For increase h=G/10 at k=0,
delta x[k]=(I-A^k)*[h/3,0], delta Y[k]=h+[1,1]*delta x[k].
Consumption and income approach new equilibria with damped oscillations.

## 1.32.medium ? page 13
Unique unforced equilibrium x=1. Setting z=x-1 gives
zdot=-3*z-3*z^2-z^3+u; linearization zdot=-3*z+u (A=-3,B=1).

## 1.33.medium ? page 13
For qddot=u, initial (q,v)=(0,0), choose u=1 for one second,
then u=0 for half a second: (q,v)=(1/2,1) then (1,1).
Alternatively constant u=1/2 for T=2 reaches exactly (1,1).

## 1.34.medium ? page 13
Variation of constants gives x(T)=exp(A*T)x0+W_T u. Surjectivity of W_T
allows choice W_T u=xf-exp(A*T)x0, proving every transition is possible.

## 1.35.medium ? page 13
For duplicate systems driven by the same input, d=x-z satisfies ddot=A*d.
Starting both at zero keeps d=0, so reachable states lie in diagonal
subspace of dimension n<2n. Reachability matrix is [W;W], rank<=n.

## 1.36.medium ? page 14
For companion A, det(sI-A)=s^n+a1*s^(n-1)+...+an=:p(s).
Lower rows imply z_k=D^(n-k)z_n; first row implies p(D)z_n=u.
Commuting constant-coefficient derivatives gives p(D)z_k=D^(n-k)u.

## 1.37.medium ? page 14
Reachability W is upper triangular Toeplitz with h0=1,
hj=-sum(i=1..j) ai*h_(j-i). Its inverse is upper triangular Toeplitz
with diagonal 1 and jth superdiagonal aj. Convolution recurrence proves
W*W_inverse=I; in particular det(W)=1, so the companion pair is reachable.


## 1.38.medium ? page 15
Let beta=sqrt(15)/4. Step response is
 y=1+exp(-t/4)*[-cos(beta*t)+(a-1/4)/beta*sin(beta*t)].
Thus y(0)=0, ydot(0+)=a. Negative a gives inverse initial response and a RHP
zero -1/a. At t=n*pi/beta all curves intersect at 1-(-1)^n exp(-t/4).
For a>0 the first peak advances and grows as a increases; inverse responses
initially move away from their target. Quantitative simulation pending below.

## 1.39.medium ? page 15
Atilde=T*A/T, Ctilde=C/T. Therefore Ctilde*Atilde^k=C*A^k/T;
stacking gives Wotilde=Wo/T, whose rank equals rank(Wo).

## 1.40.medium ? page 15
Let O be original observability matrix and Oo that of the prescribed
canonical pair. Oo is unit lower triangular, hence invertible. T=Oo^-1*O.
Cayley-Hamilton implies O*A=J*O and Oo*Ao=J*Oo for the same derivative
companion J. Consequently T*A=Ao*T and C=Co*T. B transforms to T*B;
D is unchanged. Invertibility follows from observability of both pairs.

## 1.41.medium ? page 16
Choose K with A-BK Hurwitz and L=(Lx,Lu) with Aa-L*Ca Hurwitz.
Observer: xhatdot=A*xhat+B*(u+uhat0)+Lx*(y-C*xhat),
uhat0dot=Lu*(y-C*xhat). Set u=-K*xhat-uhat0.
Estimation error obeys edot=(Aa-L*Ca)e; actual state obeys
xdot=(A-BK)x+B*(K*ex+eu), so both error and state vanish.
Controller realization after substituting u has top block
A-BK-Lx*C, top-right zero, bottom-left -Lu*C, bottom-right zero:
there is an integral mode, integrating output innovation to estimate offset.

## 1.42.medium ? page 16
In observable canonical coordinates, L changes first-column coefficients
from -aj to -(aj+Lj). Matching desired monic polynomial fixes each Lj
uniquely; invertible coordinate change gives unique original L.
Two-output counterexample A=0_(2x2),C=I: L1=diag(1,2),L2=diag(2,1)
are distinct and both give observer pole multiset {-1,-2}; observable pair.

## 1.43.medium ? page 16
y^(j)=C*A^j*x, so derivative stack equals Wo*x and inverse recovers x
exactly without convergence delay. Noise epsilon*sin(w*t) in derivative j
has amplitude epsilon*w^j; repeated differentiation amplifies high frequencies.
Ill-conditioning of Wo adds amplification. Practical filters trade delay for noise.

## 1.44.medium ? page 17
For stable minimal realization, complex response to A0*exp(i*w*t) is
A0*[G(iw)*exp(iwt)-C*exp(A*t)*(iwI-A)^-1*B]. Stable transient decays;
imaginary part yields stated amplitude/phase, with zero output amplitude if
G(iw)=0. A stable transfer suffices under zero initial state even for a
nonminimal realization: hidden unstable modes do not enter the zero-state map.

## 1.45.medium ? page 17
Eliminating velocity gives Jt*yddot=m*g*l*y+u, hence
G(s)=1/(Jt*s^2-m*g*l). Poles +/-sqrt(m*g*l/Jt); no direct feedthrough.

## 1.46.medium ? page 17
Expand G(s)=sum(j>=0) C*A^j*B/s^(j+1) at infinity. Multiply by
p(s)=s^n+a1*s^(n-1)+...+an. Coefficient of s^(n-k) is
bk=sum(j=0..k-1) a_j*C*A^(k-1-j)*B, with a0=1.
All negative powers vanish by Cayley-Hamilton; this proves the formula,
including possible pole-zero cancellation in nonminimal systems.

## 1.47.medium ? page 18
From y=P*(C*(F*r-y)+d)+n, (1+PC)y=PCF*r+P*d+n.
Therefore Gyd=P/(1+PC), Gyn=1/(1+PC). This is measured output y;
physical plant output eta=y-n would instead give noise map -PC/(1+PC).

## 1.48.medium ? page 18
Write coprime plant/controller fractions Np/Dp,Nc/Dc. With a common
factor q in Np*Nc and Dp*Dc, T=Np*Nc/(Dp*Dc+Np*Nc) cancels q.
Plant strict properness means combined denominator has full degree np+nc
before cancellation. Minimal transfer order drops, so the combined realization
cannot be both reachable and observable. It need not fail both separately.
Example P=1/(s+1),C=(s+1)/(s+2): using controller state first,
Acl=[[-2,-1],[-1,-2]],Bcl=[1,1],Ccl=[0,1]. Reachability rank1,
observability rank2, while T=1/(s+3). Thus only reachability fails.

## 1.49.medium ? page 18
PC=a/(s+1), hence Tyr=a/(s+a+1). Input disturbance map is
Tyd=1/((s-1)*(s+a+1)). Unit reference gives a/(a+1)*(1-exp(-(a+1)*t));
larger a improves time constant and steady-state tracking. Disturbance and
initial-condition responses retain pole +1, so loop is internally unstable.
Ideal PD also makes high-frequency control effort improper, but unstable
physical mode alone already disproves internal stability.


## 1.50.medium - page 19
Characteristic polynomial s^3+(a1+a2)s^2+a1*a2*s+k*a1*a2.
Routh gives 0<k<a1+a2. At k=a1+a2 polynomial factors
(s+a1+a2)*(s^2+a1*a2), frequency sqrt(a1*a2). Upper multiplicative
gain margin at stable k0 is (a1+a2)/k0; k=0 has an origin pole.

## 1.51.medium - page 19
Put x=w*tau, z=a*tau. P(iw)=z*(1-exp(-i*x))/(i*x*(z+i*x))
=exp(-i*x/2)*sinc(x/2)/(1+i*x/z), sinc here sin(v)/v.
First negative-real crossing solves x/2+atan(x/z)=pi, pi<x<2*pi.
At a nonzero crossing, z*sin(x)+x*(1-cos(x))=0. Its real part is
-2*z/(z*z+x*x), so Kcrit=(z*z+x*x)/ (2*z). Higher crossings have
larger x and larger critical gains, so the first is the first stability loss.
For z=1 solve scalar equation numerically; the positive-frequency curve
starts at 1 and spirals through origin at x=2*pi*n. Numerical plot pending.

## 1.52.medium - page 20
Principal square root: sqrt(iw)=(1+i)*sqrt(w/2), w>0. Thus Nyquist
P= k*exp(-v)*(cos(v)-i*sin(v)), v=sqrt(w/2). Logarithmic clockwise
spiral from k to zero, with conjugate negative branch. Phase -pi at
v=pi, w=2*pi^2, magnitude k*exp(-pi). First boundary k=exp(pi).
Closed-loop roots satisfy sqrt(s)=ln(k)+i*(2n+1)*pi (up to sign),
so first real part crosses zero at ln(k)=pi on the principal branch.

## 1.53.medium - page 20
Using the printed rounded gains, loop numerator is
(.5*s+1)*(6.484*s+4), denominator s^2*(s^2+4.242*s+5.756792).
Solve |L(iw)|=1 and Im L(iw)=0 with negative real part to obtain
phase and gain margins; also minimize |1+L(iw)| for stability margin.
Numerical roots and extrema to be recorded by independent script.

## 1.54.medium - page 20
With x=w/w0, L=-1/x^2-i*2*zeta/x. Gain crossover satisfies
xg^2=2*zeta^2+sqrt(1+4*zeta^4); phase margin atan(2*zeta*xg).
No finite negative-real crossing: upper gain margin infinity.
|1+L|^2=1+(4*zeta^2-2)/x^2+1/x^4. Minimizing in v=1/x^2>=0
gives sm=2*zeta*sqrt(1-zeta^2) for zeta<1/sqrt(2), and sm=1
for zeta>=1/sqrt(2) (infimum at infinity, not attained finitely).

## 1.55.medium - page 21
Step response by residues: y=1-9*exp(-2*t)+8*exp(-3*t).
Initial slope -6, minimum at t=ln(4/3), value -11/16.
Replacing zero while retaining DC gain gives Gmin=6*(s+1)/((s+2)*(s+3)),
ymin=1+3*exp(-2*t)-4*exp(-3*t), initial slope +6,
maximum at ln(2), value 5/4. Both final values 1 and stable poles -2,-3.

## 1.56.medium - page 21
(a) u=(kp+ki/s+kd*s)*(r-y); (b) u=ki/s*(r-y)-(kp+kd*s)*y.
Multiplying plant equation by s gives common denominator
(1+b*kd)s^2+(a+b*kp)s+b*ki, with numerators respectively
b*kd*s^2+b*kp*s+b*ki and b*ki. Choose a=b=kp=ki=kd=1:
(a)=(s^2+s+1)/(2*s^2+2*s+1), (b)=1/(2*s^2+2*s+1).
Initial outputs .5 and 0; final both1; explicit responses
ya=1-.5*exp(-t/2)*(cos(t/2)+sin(t/2)),
yb=1-exp(-t/2)*(cos(t/2)+sin(t/2)). Thus overshoot of (a) is HALF
that of (b) for this choice. Removing numerator zeros does not universally
reduce overshoot; compare the submitted chosen parameters on their own merits.

## 1.57.medium - page 22
PI yields characteristic s^3+a1*s^2+(a2+b*kp)s+b*ki. Sum of poles
is -a1 and the other two coefficients are arbitrary for b!=0, with
real conjugate-closed desired poles for real gains. Target requires
alpha0+2*zeta0*w0=a1, kp=(w0^2+2*alpha0*zeta0*w0-a2)/b,
ki=alpha0*w0^2/b. Stability needs positive alpha0,zeta0,w0.

## 1.58.medium - page 22
States y and xI: ordinary derivatives (clip(r-y+xI),r-y);
antiwindup derivatives (clip(r-y+xI),clip(r-y+xI)-xI), since Tt=1.
During initial positive saturation y=t. Ordinary xI=r*t-t^2/2,
v=r+(r-1)*t-t^2/2, exits saturation at
te=(r-1)+sqrt(r*r-1), for r>=1. Antiwindup xI=1-exp(-t),
v=r-t+1-exp(-t), exits when t+exp(-t)=r (r>1; r1 exits immediately).
Antiwindup therefore shortens saturation for r2,3 and limits stored integral.
After exit both obey ydot=r-y+xI, xIdot=r-y until any resaturation.
All six cases to be simulated on [0,20] with two ODE methods.


## 1.59.medium - page 23
For r=0, generalized plant maps (n,d,u) to (eta,v,y) with matrix
[[0,P,P],[0,1,1],[1,P,P]], and generalized controller is -C.
Eliminating y: Hzw=[[-PC/(1+PC),P/(1+PC)],[-C/(1+PC),1/(1+PC)]].
These are -T,PS,-CS,S, the Gang of Four with signs from noise feedback.

## 1.60.medium - page 23
Choose any w>0 and target H=w^2/(s+w)^2. F=H/P=
w^2*(m*s^2+c*s+k)/(s+w)^2 is proper stable, giving unit DC critically
damped response 1-(1+w*t)*exp(-w*t). Stable plant poles cancel in this
reference map; uncertain models will not exactly cancel.

## 1.61.medium - page 24
Gyr=F*P*C/(1+PC); differentiating gives dG/dF=PC/(1+PC),
dG/dC=FP/(1+PC)^2=G*S/C (last ratio interpreted by continuous extension
at C=0). Relative sensitivities are 1 to F and S to C.

## 1.62.medium - page 24
Open output Yol=P*d+n. Closed equations yield (1+PC)Ycl=P*d+n,
so Ycl=S*Yol. This is equality of zero-state responses; arbitrary unmatched
initial states would add transients and invalidate the simple equality.

## 1.63.medium - page 24
Apply S to each measured component. At w, |S|=w/sqrt((1-w*w)^2+w*w),
phase=pi/2-atan2(w,1-w*w). Remaining sinusoid amplitudes:
5|S(.1)|,3|S(.17)|,.5|S(.9)| with respective phase shifts.
Ramp .1/s^2 times S becomes .1/[s*(s^2+s+1)], tending to .1.
Thus growing ramp is replaced by bounded offset, and oscillations attenuate
by frequency-dependent factors. Stable startup terms decay as exp(-t/2).

## 1.64.medium - page 25
At w0, C(iw0)=kp+ks/(2*zeta*w0), real positive. For specified gains
C(i)=11; L(i)=-11i, disturbance H=P/(1+PC)=1/(s+C),
H(i)=1/(11+i), amplitude1/sqrt122=.0905357, phase -atan(1/11).
PI C=1+1/s gives H=s/(s^2+s+1), H(i)=1, unit amplitude.
Resonant controller H=(s^2+.1s+1)/(s^3+1.1s^2+2.1s+1);
Routh 1.1*2.1>1 proves stability. Simulate to100 to inspect transients.

## 1.65.medium - page 25
DeltaA=(1-a)/((s+a)*(s+1)); DeltaM=(1-a)/(s+a); DeltaF=a-1.
For a>0 first two stable, norms |1-a|/a and |1-a|/a respectively
(the additive factor 1/(s+1) has unit DC and largest magnitude at zero).
Any compact positive a interval gives bounded norm-continuous paths.
For a<0 the endpoint itself has an uncancelled RHP pole in DeltaA,M,
and approaching a=0 from above makes the norms diverge. DeltaF constants
remain stable and bounded on a linear path through a=0 to either sign;
intermediate plant may have an origin pole, allowed by the question.

## 1.66.medium - page 25
At |L|=1 with positive PM=phi, |1+L|=2*sin(phi/2)>=1/Ms=1/2,
so phi>=2*asin(1/4). For gain k, 1+kL=k*(1+L)*(1+(1/k-1)*S).
Small gain ensures stable inverse if 2*|1/k-1|<1, equivalent2/3<k<2.
All perturbed internal maps are products of nominal stable maps and that
inverse. Endpoints only give norm<=1, insufficient for strict small gain;
a pole can reach the imaginary axis or well-posedness fail at equality.

## 1.67.medium - page 26
Use t=exp(x), s^-1/2=(2/pi)*integral exp(x)/(s+exp(2x)) dx.
Midpoint trapezoidal quadrature x_j=-14+j*.1 (j=0..280) gives rational
Q(s)=(.2/pi)*sum exp(x_j)/(s+exp(2*x_j)). Choose C=(s+1)*Q, proper,
with stable real poles. Actual L=Q/s. On [.01,100] test ratio
Q(iw)*sqrt(iw) against1 for magnitude and phase. Tail errors are bounded
by (2/pi)*(exp(-14)/|s|+exp(-14)), very small relative to |s|^-1/2.
For plant gain k, loop becomes kL; magnitude shifts20log10(k), phase stays
unchanged. Ideal crossover k^(2/3), phase margin45deg, approximately retained.

## 1.68.medium - page 26
D=(s+1)(s^2+10s+40)(s+40), N=(s+3)(s+200).
Set Dc=s^3+d2*s^2+d1*s+d0, Nc=c3*s^3+c2*s^2+c1*s+c0.
Matching seven nonleading coefficients of D*Dc+N*Nc to F gives a square
linear system. Coprimeness of D,N implies unique solution: homogeneous
D*dDc=-N*dNc forces N divides dDc, then degree constraints force zero.
Solve rationally at w1,10; Hyr=N*Nc/F. All seven poles strictly LHP,
and S=D*Dc/F,PS=N*Dc/F,CS=D*Nc/F,T=N*Nc/F are proper stable.
DC tracking is Hyr(0), not automatically1. Zero -3 affects residues and
step shape; it is not a slow pole and cannot dominate asymptotic decay.
Numerical controller coefficients and step residues pending computation.


## 1.1.hard - page 27
Stable rational strictly proper impulse response is finite sum
c*t^(m-1)*exp(p*t)/(m-1)! with Re(p)<0. Each term has finite L1
norm bounded |c|/(-Re(p))^m. Triangle inequality gives finite total.
|G(iw)|=|integral h(t)exp(-iwt)dt|<=integral|h|, so Hinf<=L1.
Equality is possible for a nonnegative impulse response at w=0.

## 1.2.hard - page 27
G=1/4+(7/16)/(s+1/4). Its impulse measure is positive with total
mass1/4+7/4=2, hence induced Linf gain2. Causal unit step has output
2-(7/4)*exp(-t/4), whose supremum norm is2 (not attained at finite t).
This is a maximizing input despite no finite-time maximizing output value.

## 1.3.hard - page 27
Sphere subset ball gives <= in one direction. For 0<||u||<=1,
||Au||=||u||*||A(u/||u||)||<=sup_sphere||Av||; at u=0 same bound.
Take supremum over ball. Nonzero X ensures sphere nonempty; no attainment
assumption needed and A=0 is included.

## 1.4.hard - page 27
Choose G=H=1/(s+a), 0<a<1. Norms squared each1/(2a).
Product impulse t*exp(-a*t) has norm squared1/(4a^3).
Thus ||GH||2=1/(2a^(3/2))>1/(2a)=||G||2*||H||2.
For a=1/4, these are4 versus2, disproving submultiplicativity.

## 1.5.hard - page 27
Closed pole -(1+k)/10 stable for k>0. Step error1/(1+k)<=.1 requires
k>=9. Disturbance transfer1/(10s+1+k) has impulse .1exp(-(1+k)t/10),
L2 norm1/sqrt(20*(1+k))<=.1 requires k>=4. Therefore smallest k=9.
Boundary inequalities are nonstrict and k9 internally stable.

## 1.6.hard - page 27
Let P=Np/Dp,C=Nc/Dc individually coprime. Disturbance H=Np*Dc/F,
F=Dp*Dc+Np*Nc. Internal stability rules out any root of F on iw
in the full minimal interconnected realization. Thus H(iw)=0 iff
Np(iw)=0 or Dc(iw)=0, exactly plant zero or controller pole.
Potential simultaneous cancellation of plant zero and controller pole
would make F(iw)=0 and is excluded by internal stability. Stable H responds
with Im(H(iw)exp(iwt)) plus decaying transient, tending0 iff H(iw)=0.

## 1.7.hard - page 28
False: P_alpha=1/(s+1-2*alpha), C=2. Closed pole=2*alpha-3<0
for every alpha in[0,1], and all four maps stable. Plant pole moves from
-1 through0 to+1, so its open RHP pole count changes despite common stabilizer.

## 1.8.hard - page 28
No real proper rational controller. Write C=N/D coprime, D monic.
Characteristic polynomials sD+N and sD-N both have monic leading coefficient
since degN<=degD. A real monic Hurwitz polynomial has positive constant
coefficient. Here constants are N(0) and -N(0), impossible; N(0)=0
leaves an origin mode. Internal stability precludes hiding that mode.

## 1.9.hard - page 28
(a) closed pole a-10, so exact range a<10.
(b) Treat a as positive state feedback around nominal integrator: uncertain
feedback sees 1/(s+10), norm1/10; small gain |a|<10 guarantees -10<a<10.
(c) Nominal a=-100, perturbation delta=a+100; stable map1/(s+110),
small gain |a+100|<110 gives -210<a<10. Both symmetric norm balls are
conservative on negative a; sign-aware exact result remains a<10.

## 1.10.hard - page 28
Perturbed denominator factors (1+PC)*(1+T*E),
E=W*Delta1+V*Delta2+WV*Delta1*Delta2 stable. Sufficient condition
||TW||inf+||TV||inf+||TWV||inf<1 bounds ||TE||<1 uniformly.
Neumann inverse (1+TE)^-1 stable; each perturbed Gang-of-Four map is
nominal stable map times stable factors (1+WDelta1),(1+VDelta2) and
that inverse. Thus internal stability for every allowed uncertainty.

## 1.11.hard - page 28
Uncertainty return map M=W2*P*S=(W2*P)*S is stable, proper, since
W2P stable strictly proper and S nominal stable proper. Small gain
||M||inf<1 gives inverse R=(1+Delta*M)^-1 stable.
PS_delta=PS*R, T_delta=T*R, S_delta=(1+Delta*W2P)*S*R,
CS_delta=(1+Delta*W2P)*CS*R, all stable proper, proving result.


## 1.12.hard - page 29
Take N=s^3/(s+1)^3 and M=(s^2-s+1)/(s+1)^3. Both stable proper,
N/M=G. No common finite zero and no common zero at infinity (Ninf=1),
so coprime in the stable proper ring; explicit stable Bezout certificate
will be computed to avoid relying only on this criterion.

## 1.13.hard - page 29
CS=Q,T=Q/s,S=1-Q/s,PS=(s-Q)/s^2. Necessary and sufficient:
Q stable proper, Q(0)=0,Q'(0)=1. These exactly cancel origin singularities
in T and PS; other poles remain stable. C=sQ/(s-Q) is proper since Q
proper implies denominator asymptotic s, and s-Q cannot vanish identically.

## 1.14.hard - page 29
XN+YM=1 => M^-1=X*(NM^-1)+Y, in the ring by closure.
Without coprimeness take N=M=(s-1)/(s+1): ratio1 stable proper but
M^-1 has pole+1. Also N=M=1/(s+1) gives improper inverse.

## 1.15.hard - page 29
C=(Y+M*Q)/(X-N*Q), Q stable proper, subject to proper C and
well-posed feedback. Denominator identity M*(X-NQ)+N*(Y+MQ)=1 gives
S=M*(X-NQ),PS=N*(X-NQ),CS=M*(Y+MQ),T=N*(Y+MQ).
Completeness: for any stable coprime controller factors U,V normalized
MV+NU=1, Q=XU-YV is stable and recovers U=Y+MQ,V=X-NQ.
Unit-step zero error iff M0*(X0-N0*Q0)=0. Origin plant pole M0=0
makes tracking automatic; origin zero N0=0 forces S0=M0X0=1, impossible.
Otherwise Q0=X0/N0, with high-frequency properness still enforced.

## 1.16.hard - page 30
Perturbed Bezout denominator1+V*DeltaM+U*DeltaN has stable inverse
if gamma*(||V||inf+||U||inf)<1. Every perturbed internal map has this
inverse times products of stable factors M+DeltaM,N+DeltaN,U,V.
Sum of norms nonzero by MV+NU=1, so reciprocal is positive.

## 1.17.hard - page 30
Choose C=32*(s+1)^2/((s^2+s+1)*(s+6)), stable strictly proper.
After stable-factor cancellations loop=32*(s-1)/((s-2)*(s-3)*(s+6)).
Reduced characteristic polynomial s^3+s^2+8s+4, Hurwitz by 8>4.
Full characteristic polynomial adds factors (s+1)^2*(s^2+s+1),
all stable; hence internal stability with stable controller.

## 1.18.hard - page 30
False. P=(s-1)/((s-2)*(s+1)) minimal strictly proper, stabilizable.
C=9*(s+1)/(s-5) gives full characteristic (s+1)^3; all four
internal maps have stable denominators, so it explicitly stabilizes the plant.
Every stable T has T1=0,T2=1, giving norm>=3 by supplied inequality.
Thus delta=2 is impossible, even though plant is stabilizable.

## 1.19.hard - page 30
W1=W1*S+(W1*P)*(CS); triangle/submultiplicativity gives
||W1||inf<=epsilon+||W1P||inf*delta. Since fixed nonzero W1 has
positive norm and W1P finite, epsilon and delta cannot both vanish.

## 1.20.hard - page 31
1/epsilon=|1+PC|<=1+|P|*|C|, so
|C|>=(1/epsilon-1)/|P|=(1-epsilon)/(epsilon*|P|), diverging as epsilon->0.
Equality possible if PC is positive real at this frequency.

## 1.21.hard - page 31
T2 is strictly proper; proper Q gives T2Q->0 at infinity, whereas
T1->1. Every error norm>=1. Q=0 is admissible and ||s/(s+10)||inf=1,
so minimum1 attained.

## 1.22.hard - page 31
Pick determinant requires x^2-616x+400>=0, x=gamma^2, with x>=100.
Equivalently Schwarz-Pick gives (8/gamma)/(1-20/gamma^2)<=1/3,
so gamma>=12+2*sqrt(41). Extremizer: set a=2/gamma,q=(s-1)/(s+1),
G=gamma*(a+q)/(1+a*q). G1=2; equality relation yields G2=10.
Pole=-(1-a)/(1+a)<0 and boundary magnitude gamma, so admissible and optimal.

## 1.23.hard - page 31
Choose a=1 and C=k>0 sufficiently small. Weighted sensitivity squared
<1 iff (1+10000*w^2)*|D(iw)+k*N(iw)|^2-|D(iw)|^2>0,
D=(s+1)^3,N=(s-1)(s-2). Let x=w^2:
Dnorm=(1+x)^3; Re(Dbar*N)=2-16*x+6*x*x;
Nnorm=(x+1)*(x+4). Thus difference is
10000*x*(1+x)^3+(1+10000*x)*(2*k*(2-16*x+6*x*x)+k*k*(x+1)*(x+4)).
Take k=.01: coefficients strictly positive (verify expansion), proving bound
for all w including0. Characteristic D+kN=s^3+3.01s^2+2.97s+1.02,
Hurwitz by3.01*2.97>1.02. Stable constant controller; concrete feasible design.


## 1.24.hard - page 32
Reuse C=9*(s+1)/(s-5): S=(s-2)*(s-5)/(s+1)^2,
PS=(s-1)*(s-5)/(s+1)^3,CS=9*(s-2)/(s+1),T=9*(s-1)/(s+1)^2,
all stable proper. For any w, |S|<=2*5=10 by bounding each factor
|iw-a|/|iw+1|<=a for a>=1. Choose a(weight)=.05; then
||W1S||<=.5<1. DC S10,CS-18; high-frequency S1,CS9.

## 1.25.hard - page 32
T1=1 forces |W2(1)T1|=a/1.01<=||W2T||<1, hence a<1.01.
For eps,b>0 define T=K*(.01s+1)/((s+eps)*(s+b)),
K=(1+eps)*(1+b)/1.01 so T1=1. It is stable strictly proper,
S=1-T has zero1, hence C=(s-1)*T/(1-T) proper and internally stabilizing.
Weighted norm equals a*K/(eps+b), since max |iw/((iw+eps)(iw+b))|
is1/(eps+b) at w=sqrt(eps*b). Taking eps->0,b->infinity gives
norm->a/1.01. Every a<1.01 feasible, supremum1.01 unattained.
Concrete a1,eps.001,b1000 gives norm<1. Controller may be open-loop unstable.

## 1.26.hard - page 32
Let A=|W1S|,B=|W2T|, nonnegative pointwise. A^2+B^2<=(A+B)^2.
Supremum of left <=(sup(A+B))^2<1. Uniform strictness is retained;
pointwise strictness alone would not suffice.

## 1.27.hard - page 32
Minimize ||H*alpha-b||2^2. Gradient2H^T(Halpha-b)=0 gives
alpha_hat=(H^TH)^-1 H^T b, unique since H full column rank.
Exact b=Halpha recovers alpha. N>M alone permits duplicate columns
(e.g. f1=f2) or unexciting samples making columns dependent; rank is key.

## 1.28.hard - page 33
V1dot=-a*x1^2-b*x1*x2-c*x2^2. Strict negative iff b^2<4ac;
semidefinite iff b^2<=4ac. At equality LaSalle still establishes GAS:
null line is not invariant (its slope -sqrt(a/c) does not match dynamics).
For b^2>4ac V1 increases in some directions and is not a Lyapunov function.
V2 uses z=x2+b*x1/(c-a), zdot=-c*z, so V2dot=-a*x1^2-c*z^2<0
for c!=a. At c=a expression undefined; another weighted quadratic exists.

## 1.29.hard - page 33
P=integral_0^infinity exp(A^Tt)*Q*exp(At)dt converges since A Hurwitz,
is symmetric positive definite, and differentiating integrand yields
A^TP+PA=[exp(A^Tt)Qexp(At)]_0^infinity=-Q. Uniqueness:
if A^TZ+ZA=0 then exp(A^Tt)Zexp(At)=Z and limit0 forces Z0.
No distinct-eigenvalue assumption needed, including Jordan blocks.

## 1.30.hard - page 33
Choose small closed ball Br within the strict-decrease domain. By continuity
of f at0 choose smaller Bdelta mapped inside Br. Positive minimum of V on
annulus delta<=|x|<=r allows sublevel K={x in Br:V<=c} contained Bdelta.
Then f(K) lies Br and has V(f(x))<=V(x)<=c, proving forward invariance.
V(xk) decreases toell. Any accumulation point z in compact K satisfies
V(f(z))-V(z)=0 because successive scalar differences tend0, forcing z0.
Thus every accumulation point0 and xk->0. Arbitrarily small invariant
sublevels also establish Lyapunov stability, hence local asymptotic stability.

## 1.31.hard - page 34
Virtual-ground KCL: C2*v2dot=-(v1/R2+ae*v2/R22),
v3=-(R4/R3)*v2, C1*v1dot=-(v3/R1+ae*v1/R11).
The two bottom inverting sums yield ae=v1^2+v2^2-v0^2, giving printed ODE.
Set q=v1^2+v2^2, alpha=1/(R11*C1),beta=1/(R22*C2). Matching linear
rotation terms cancels cross terms: qdot=2*(v0^2-q)*(alpha*v1^2+beta*v2^2).
For q>0 radial energy moves monotonically toward v0^2; bounding bracket
between min(alpha,beta)q and max(alpha,beta)q proves convergence and boundedness.
On q=v0^2 dynamics are v1dot=w0v2,v2dot=-w0v1, circular periodic orbit
with amplitude v0 and period2pi/w0, orbitally asymptotically stable.
Origin remains an unstable equilibrium; attraction excludes exactly that point.


## 1.32.hard - page 35
Set A=gamma*delta/beta, f(p)=alpha*p^2/(1+k*p^2)+alpha0-A*p.
Equilibria m=delta*p/beta, with cubic
A*k*p^3-(alpha+alpha0*k)*p^2+A*p-alpha0=0. No nonpositive roots,
since original f(p)>0 for p<=0. At least one positive root; one or three
counting repeated roots. Jacobian trace=-(gamma+delta), determinant=-beta*f'(p).
If f'<0, Hurwitz and quadratic Lyapunov local exponential stability. If f'>0,
saddle unstable. To handle f'=0 use v=pdot and
pddot+(gamma+delta)pdot=beta*f(p). Energy
V=.5*v^2-beta*integral(pe..p)f(q)dq has Vdot=-(gamma+delta)*v^2.
If f changes + to - (including triple root), potential has strict local
minimum and LaSalle gives local asymptotic stability. Double root has same
sign on both sides, attracts only from one side on the center manifold,
thus not Lyapunov stable in a full neighborhood. Triple root has negative
cubic leading term from -A*k*(p-pe)^3/(1+k*p^2), hence stable but nonexponential.
For three simple roots in order, signs give stable,saddle,stable.

## 1.33.hard - page 35
If sum c_i*v_i=0, apply product_(j!=i)(A-lambda_j I): obtains
c_i*product_(j!=i)(lambda_i-lambda_j)*v_i=0, so every c_i0.
Thus eigenvectors form basis, AT=T*diag(lambda), proving diagonalization.
For v=a+i*b of sigma+i*w, Aa=sigma*a-w*b, Ab=w*a+sigma*b.
Real columns (a,b) produce block[[sigma,w],[-w,sigma]]. Replacing conjugate
pairs by these real columns preserves independence. Defective eigenvalues
lack enough eigenvectors, requiring Jordan blocks; repeated diagonalizable
ones can still use full independent bases.

## 1.34.hard - page 35
A=-zeta*w0 I+wd J, J=[[0,1],[-1,0]], J^2=-I. Commuting exponentials
give eAt=exp(-zeta*w0*t)*[[cos(wd*t),sin(wd*t)],[-sin(wd*t),cos(wd*t)]].
At0 equalsI; differentiating yields A times matrix. Clockwise rotation
by wd*t scaled by damping, including undamped zeta0.

## 1.35.hard - page 36
As H29, exponential decay gives convergence of P integral. For x!=0,
x^TPx=integral (eAt*x)^TQ(eAt*x)>0, so P positive definite.
Differentiating integral gives A^TP+PA=-Q, hence Vdot=-x^TQx<0.
Quadratic radially unbounded V proves global exponential stability.

## 1.36.hard - page 36
(a) A Jordan chain Nv2=v1,Nv1=0 at zero has exp(Nt)v2=v2+t*v1,
unbounded. Longer chains give higher polynomial growth.
(b) With rotation R=[[0,w],[-w,0]], block J=[[R,I],[0,R]],
exp(Jt)=[[exp(Rt),t*exp(Rt)],[0,exp(Rt)]]. Initial (0,v) yields
(t*exp(Rt)v,exp(Rt)v) of norm sqrt(1+t^2)||v||. Invertible coordinates
preserve unboundedness, so imaginary-axis defective modes are unstable.

## 1.37.hard - page 36
f(p)=alpha/(1+k*p^2)+alpha0-(gamma*delta/beta)*p strictly decreases
for p>=0, positive at0, negative at infinity =>unique positive equilibrium,
m=delta*p/beta. Let h=2*alpha*k*p/(1+k*p^2)^2>0. Linearization
A=[[-gamma,-h],[beta,-delta]], B=[-1,0], trace<0,det=gamma*delta+beta*h>0.
DeltaP/U=-beta/(s^2+(gamma+delta)s+gamma*delta+beta*h),
DeltaM/U=-(s+delta)/same. For step U, define wn?=gamma*delta+beta*h,
lambdas roots. Protein response -beta*U/wn? times standard second-order
unit-step response; RNA=(pdot+delta*p)/beta. For distinct roots lambda1,2,
normalized step1+(lambda2*exp(lambda1*t)-lambda1*exp(lambda2*t))/(lambda1-lambda2).
Repeated root -a gives1-(1+a*t)exp(-a*t). All decay; response only valid
for small perturbations and nonnegative physical states.

## 1.38.hard - page 37
Augmented A=[[A,0],[-C,0]], B=[B;0]. At nonzero lambda with Re>=0,
PBH reduces to stabilizability of(A,B). At zero, block[[A,B],[C,0]]
has determinant -det(A)*C*A^-1*B!=0. Hence augmented pair stabilizable.
Choose feedback[-K,kI] so augmented closed matrix Hurwitz; constant input
[Fd;0] gives a unique attracting equilibrium. Last equilibrium equation
0=-Cx forces y0, so every constant disturbance rejected asymptotically.

## 1.39.hard - page 37
Rear steer equation phiddot=a0*phi-c*deltadot+b0*delta,
a0=mgh/J,c=D*v0/(J*b),b0=m*v0^2*h/(J*b). State(phi,phidot+c*delta)
gives A=[[0,1],[a0,0]],B=[-c,b0]. Reachability determinant=a0*c^2-b0^2.
For v0!=0 lose reachability at v0?=g*D?/(m*J*h), approximately a?*g/h
using J=mh?,D=mah. At v0=0 no steering authority. At critical positive
speed transfer zero b0/c equals unstable pole sqrt(a0), hiding the unstable
lean mode; cannot stabilize by steering. Away from these speeds reachable.

## 1.40.hard - page 37
Full equilibrium requires xddot=u=0, then thetaddot=-theta+u=0
forces theta0. Nonzero prescribed angle cannot be equilibrium with fixed
cart position. Setting u=theta0 keeps angle constant only with accelerating cart.

## 1.41.hard - page 37
A-BK=[[-k1,1-k2],[0,0]], eigenvalues -k1 and0. Reachability matrix
[B,AB]=[[1,0],[0,0]],rank1. x2dot=0 unactuated; neither k2 nor kr
moves its zero eigenvalue, so arbitrary pole assignment impossible.


## 1.42.hard - page 38
A=T*Lambda*T^-1 implies p(A)=T*diag(p(lambda_i))*T^-1=0.
Divide s^k=q(s)p(s)+r(s), deg r<n, yielding A^k=r(A), or recursively
replace A^n=-a1*A^(n-1)-...-an*I. This proves every higher power reduces.

## 1.43.hard - page 38
Use printed matrices exactly as rational decimals. Open characteristic
s^2*(s^2+.1s+1), giving0,0,-.05+/-i*sqrt(.9975).
Match det(sI-A+BK)=(s+2)*(s+1)*(s^2+2s+2).
kr=-1/(C*(A-BK)^-1*B), C=[0,1,0,0]. For piecewise constant input,
x(t)=Acl^-1*(exp(Acl*t)-I)*B*kr plus at t>=10 an analogous term
Acl^-1*(exp(Acl*(t-10))-I)*E. Compute gains and trajectory numerically.

## 1.44.hard - page 38
x1=phi,x2=phidot-q*delta -> x1dot=x2+q*delta, x2dot=r*x1+t*delta.
A=[[0,1],[r,0]],B=[q,t],C=[1,0]. O=[C;CA]=I, observable for all
velocities including0. Reachability determinant=r*q^2-t^2; atv0=0 B0
so not reachable, yet both lean states reconstructible from y and ydot.

## 1.45.hard - page 39
With output x2, x3,x5 never feed any measured state, so arbitrary initial
values there are unobservable. Observable subsystem ordered(x1,x2,x4):
Ao=[[-.02,0,0],[.02,-.105,.05],[0,.1,-.055]],Bo=[1,0,0],Co=[0,1,0].
Choose L matching det(sI-Ao+LCo)=(s+.03)*(s+.05)*(s+.1).
Observer xhatdot=Ao*xhat+Bo*u+L*(y-Co*xhat). With stipulated true and
estimated initial states zero and exact model, error identically0 throughout;
this run cannot demonstrate recovery from initial estimation error. It still
simulates pulse response u1 on[0,10),0 thereafter. x3,x5 can be integrated
if their initial states are known, but that does not make them observable.

## 1.46.hard - page 40
Load equation yields phi1=(J2*s^2+c*s+k)/(c*s+k)*ym.
Summing torques gives Iff=(J1*s^2*phi1+J2*s^2*ym)/kI.
Thus Iff/r=[J1*J2*s^4+(J1+J2)*c*s^3+(J1+J2)*k*s^2]/[kI*(c*s+k)]
 times wm^3/(s^3+2.5*wm*s^2+2.5*wm^2*s+wm^3).
Numerator/denominator degree4, proper biproper. Generate ym and derivatives
with third-order filter, integrate c*edot+k*e=J2*ymddot, phi1=ym+e;
then velocities follow and current from torque sum. Step current initially
J1*J2*wm^3/(kI*c)=(1000/9)*wm^3, growing cubically with bandwidth.
Peak absolute current over[0,100] requires numerical check, including initial jump.

## 1.47.hard - page 40
(a) xk=sum(j0..k-1)uj ->mean0,variance kQ.
(b) Posterior P0=0. Prior Pminus_k=P_(k-1)+Q; Kk=Pminus/(Pminus+1),
xhatminus=xhat_previous, xhat=xhatminus+K*(yk-xhatminus), Pk=Pminus/(Pminus+1).
Stationary P solves P?+QP-Q=0: P=(-Q+sqrt(Q?+4Q))/2; K=P.
(c) Known mean mu only in u0 adds mu to prediction at k1, zero thereafter.
True state mean mu for k>=1, variancekQ unchanged. Correctly modeled filter
has zero mean estimation error and same covariance recurrence and stationarygain.


## 1.48.hard - page 41
Fresh exact diagonalization gives columns T=( (1,-5,1,2), (0,1,1,0),
(1,1,1,0), (2,2,2,1) ), with T^-1AT=diag(-4,-3,-2,-1),
T^-1B=(0,0,0,1), CT=(-6,0,0,0). Thus mode-1 is reachable/unobservable,
mode-4 unreachable/observable, modes-3,-2 neither, and no reachable-observable
mode. Transfer function0 (D0). Reachability rank1, observability rank1.
Reordering columns to (-1,-4,-3,-2) gives the nonempty Kalman blocks.

## 1.49.hard - page 41
(a) a(D)exp(lambda*t)=a(lambda)exp(lambda*t)=0, matching u0.
(b) b(D)exp(kappa*t)=b(kappa)exp(kappa*t)=0, so y identically0 solves
ODE with this input. This is an existence statement with compatible initial
conditions, not generally the zero-state response to a switched-on exponential
whose derivatives include impulses at the switching time.

## 1.50.hard - page 42
(a) G=-k*(R2*C*s+1)/(1+(k*R1+R2)*C*s). DC-k, phase-180deg;
pole wp=1/((kR1+R2)C), zero wz=1/(R2C), wp<wz. Slopes0,-20,0dB/dec;
high gain kR2/(kR1+R2) approximatelyR2/R1, phase returns-180 after
passing toward-270 between breaks. Assumption needed kR1>>R2.
(b) replace k by k/(1+sT): G=-k*(1+R2Cs)/[TR2Cs?+(T+R2C+kR1C)s+1].
Given R1C=.01,R2C1,k1e6,T.01: G=-1e6*(s+1)/(.01s?+10001.01s+1).
Zero-1; poles approximately-.000099989901 and-1000101.0. DC120dB;
slopes0,-20,0,-20 at wp_low,1,wp_high. Intermediate plateau near40dB.
Exact phase -180+atan(w)-atan(w/wp_low)-atan(w/wp_high) in degrees.
Atw1e-6 about-180.57294deg, avoiding wrong branch or rounding to-180.

## 1.51.hard - page 43
With zero initial state, unreachable blocks uo and uu stay0. Then ro evolves
xdot_ro=Aro*xro+Bro*u independent of ru, and y=Cro*xro+D*u.
Hence G=Cro*(sI-Aro)^-1*Bro+D; ru may be driven but never reaches output.
Unreachable observable blocks can affect nonzero-initial-state responses,
which are outside the zero-state transfer function definition.

## 1.52.hard - page 43
Theta=r/(Js?)*U1. Summing junction v=u1-mg*theta gives
X=(1-mgr/(Js?))/(ms?+cs)*U1=(Js?-mgr)/(Js?*(ms?+cs))*U1.
Thus both specified maps follow directly, with destabilizing tilt contribution.

## 1.53.hard - page 44
Wheel equation (mw*s?+kt)Xw=-F+kt*Xr. At s=i*sqrt(kt/mw),
left coefficient0, so finite steady response requires F=kt*Xr.
Body acceleration=F/mb, hence Gaxr(iwt)=kt/mb independently of damper.
Finite response and stable well-posed loop matter; cannot divide through a
singularity or assume cancellation without these given conditions.


## 1.54.hard - page 45
Force balances: (m1s?+c1s+k1+k2)X1-k2X2=F,
-k2X1+(m2s?+k2)X2=0. Elimination gives numerator m2s?+k2 and
D=m1m2s4+m2c1s3+(m1k2+m2(k1+k2))s2+k2c1s+k1k2.
Tune k2=m2*w0? with m2>0 for a zero at iw0. Denominator at that
frequency=-k2?!=0, so exact notch. With c1>0 transients decay and sustained
primary oscillation vanishes; undamped c1=0 may retain free oscillations.

## 1.55.hard - page 46
Let alpha=k*tau,x=w*tau. |1+L|?=1+alpha?/x?-2alpha*sin(x)/x.
Since sin(x)/x<=1, choose alpha=.3: expression>=1-.6=.4,
so sm>=sqrt(.4)>.6 for every tau>0 with k=.3/tau.
Also alpha=.3<pi/2 gives delay-loop stability (first imaginary crossing
alpha=pi/2); no-delay case tau0 has sm1 for any k>0.
This conservative construction suffices; optimizing k is not required.

## 1.56.hard - page 46
Both magnitudes1. Unwrapped phases phi1=-w*tau,phi2=-2atan(w*tau/2).
phi2=-w*tau+(w*tau)^3/12-(w*tau)^5/80+..., so leading phase error
phi2-phi1=(w*tau)^3/12, radians. Pade pole-2/tau,zero+2/tau:
nonminimum phase globally. Pure delay has no finite zeros but inverse is
noncausal time advance; not minimum phase in stable causal inverse sense.
Low-frequency approximation does not make either minimum phase in a band.

## 1.57.hard - page 46
Error dynamics edot=-clip(e+xI,-1,1), xIdot=e if |e|<1 else0.
Switches at e=+/-1, saturation lines e+xI=+/-1. In central unsaturated
region matrix[[-1,-1],[1,0]] has poles-.5+/-i*sqrt3/2, stable clockwise
or counterclockwise? At(e>0,xI0), edot<0,xIdot>0 -> counterclockwise.
Inside strip with upper saturation, edot=-1,xIdot=e; lower saturation,
edot1,xIdot=e, giving parabolic arcs. Outside strip xI fixed and e moves
horizontally toward -xI. If |xI|>=1 that target is an outer equilibrium:
e+xI=0,|e|>=1. Thus infinitely many nonzero-error equilibria; e2,xI-2
stays forever. At(e,xI)=(1,-1),(-1,1) equality convention also freezes.
Origin locally asymptotically stable but not globally attractive. Numerical
phase portrait must respect switches; smoothing them changes boundary behavior.

## 1.58.hard - page 47
First architecture Y=P*C*F/(1+PC)R. Second with d=n0,P=P1P2:
u=Fu*r+C*(Fm*r-y), so Y=P*(Fu+C*Fm)/(1+PC)R.
Given Fu+C*Fm=C*F proves equal zero-state command responses.

## 1.59.hard - page 47
Let q=k^(1/n)>1,x=w/a. Single phase atan(q*x)-atan(x) maximized at
x=1/sqrt(q), with tan(phi/n)=(q-1)/(2sqrt(q)). Solve sqrt(q)=
tan(phi/n)+sqrt(1+tan?(phi/n)); squaring and raising to n yields given k.
For fixed phi, logk=2n*asinh(tan(phi/n))->2phi (radians), so k->exp(2phi).
Feasible finite n requires0<phi/n<pi/2; no finite gain reaches n*pi/2.


## Hard 60-67 (source images 48-50)
Written before reading these current answers.

H60: 1+L=((1-k)s+kz-p)/(s-p). The closed-loop pole is (p-kz)/(1-k), giving exactly the two stated open gain intervals; k=1 is not well posed. Distance squared is ((1-k)^2*w^2+(kz-p)^2)/(w^2+p^2), a weighted mean of its endpoint values. Thus sm=min(|1-k|,|kz/p-1|). Within either stable interval maximize by equating the two opposing linear quantities: k=2p/(p+z), sm=|p-z|/(p+z). sm=2/3 gives p/z=5 or 1/5.

H61: Internal stability imposes S(p)=0, S(z)=1. Remove its RHP zero by F(s)=S(s)(s+p)/(s-p), analytic and bounded in RHP, same boundary modulus. Maximum modulus gives ||S||>=|F(z)|=(z+p)/|z-p|. For delay, T=e^(-s*tau)H with causal stable bounded H under the stated internally stable causal interconnection; T(p)=1 so H(p)=exp(p*tau). Boundary |H|=|T| gives norm bound. Boundedness/causality of the delay-removed map is an essential hypothesis, not permission to use noncausal delay cancellation.

H62: At crossover L=exp(i*(-pi+phi)). |1+L|^2=2-2cos(phi)=4sin^2(phi/2). Numerators of S and T have equal unit modulus, proving formula for conventional positive phase margin (absolute sine for unrestricted signed angle).

H63: Factor out each RHP zero using B_z(s)=(z-s)/(z+s.conjugate()), with conjugate factors grouped and B(0)=1. Then T=Tmin*B, |B(iw)|=1 and B'(0)=-2 sum Re(1/z). For zero-free Tmin normalized at zero, the half-plane Poisson formula divided by real x and x->0 gives integral=(pi/2)*Tmin'(0). Since Tmin'(0)=T'(0)+2 sum Re(1/z), obtain printed identity. Normalization avoids divergent constant/w^2 at zero; real coefficients make log magnitude O(w^2). Strict properness gives integrability at infinity. If T'(0)=0 only the RHP-zero sum remains; e.g. T=1/(s+1) has no RHP zero but integral=-pi/2, showing derivative cannot generally be omitted.

H64: Algebra uniquely gives DeltaA=(a-1)/(s+1)^2, DeltaM=(a-1)/(s+1), DeltaF=(1-a)(s+1)/(s+a). First two admit linear a interpolation across zero with bounded continuous norms. For a>0 linear interpolation stays bounded away from zero, DeltaF stable proper and norm-continuous. For a<0 endpoint DeltaF has uncancelled RHP pole -a, so not even admissible; a=0 also has boundary pole. Near a->0+, DC magnitude |1-a|/a diverges.

H65: Common denominator immediately gives T1-T2=(P1-P2)C/((1+P1C)(1+P2C)); S1-S2 is its negative because S+T=1.

H66: Let theta=n*pi/2 in (pi/2,pi), rho=(wc/w)^n. Magnitude slope -20n dB/decade, phase -90n degrees, crossover wc, PM=180-90n. Positive-frequency Nyquist is ray rho*exp(-i*theta). Distance squared=(rho+cos(theta))^2+sin(theta)^2, minimized at rho=-cos(theta)>0, so sm=sin(theta)=sin(pi*(1-n/2)). Frequency of minimum wc/(-cos(theta))^(1/n). Plot evidence pending.

H67: Put Q=P0*C0 and D=1+Q*(1-exp(-s*tau)). Then PC=exp(-s*tau)*Q/D and 1+PC=(1+Q)/D. Therefore S=D/(1+Q), T=exp(-s*tau)*Q/(1+Q). Algebra only, no additional stability or design assertion needed.


## Hard 68-72 (source images 51-52)
Derived before reading current answers.
H68: Nominal denominator 1+PC=1/(1-exp(-s)); S=1-exp(-s),T=exp(-s). For even n take perturbed delay 1+1/n and q=exp(-s/n). Characteristic polynomial is 1-q^n+q^(n+1). Put q=-r: 1-r^n-r^(n+1) has unique root 0<r<1. Thus s=-n*log(r)+i*n*pi has positive real part and is a genuine pole: numerator q^(n+1) nonzero. Delays approach1.
H69/H70: Matrix H is outer product [1,C]^T*[1,P]/(1+PC), hence rank1, zero singular value and other singular value sqrt((1+|P|^2)(1+|C|^2))/|1+PC|. Chordal separation to -1/C is its reciprocal, after multiplying numerator and denominator by |C|. Extend by limits at poles/zeros. inf reciprocal=reciprocal sup. This is pointwise separation, not a winding-number or internal-stability certificate.
H71: For plus-sign gains in the printed determinants, trace and determinant give k2=-wc^2/a and k1=(1-2*zc*wc+wc^2/a)/(a-1), for a!=0,1. Observer l2=1-2*zo*wo, l1=2*zo*wo-1-wo^2. At specified values K=[70/3,-50/3], L=[-89,-11]^T. Use u=K*xhat, xhatdot=(A+BK+LC)*xhat-L*y. Conventional negative-feedback compensator Cc=K*(sI-A-BK-LC)^-1*L=-40*(142s-125)/(3s^2+51s+6220). Plant=(s+1.5)/(s(s+1)). S=s(s+1)(3s^2+51s+6220)/(3(s^2+6s+25)(s^2+12s+100)), T=-20(2s+3)(142s-125)/(3(s^2+6s+25)(s^2+12s+100)). Perturbed 4x4 matrix [[A,1.02BK],[-LC,A+BK+LC]] has characteristic (15s^4+270s^3+2387s^2+13148s+38250)/15 and roots -6.904157989 +/-2.563652436i, -2.095842011 +/-6.528473849i. Stable but strongly displaced from nominal -3+/-4i,-6+/-8i. Weak reachability near a=1 predicts large gains and fragility: input first component a-1, zero -a nearly cancels stable pole -1. Numeric sensitivity peaks pending.
H72: Given internal stability, |Stilde|=1/|1+L+C*Delta| so invert positive quantities to prove equivalence. Perturbed Nyquist must be strictly outside closed disk centered -1 with frequency-dependent radius 1/Smax(iw). Distance alone does not count encirclements or detect hidden unstable cancellations.
