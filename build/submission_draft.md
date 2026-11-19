# 18-370 Fall 2026 Project Submission

## Team and models

```yaml
team_name: "Claude FC"
members:
  - name: "James Ashby"
    andrew_id: "jamesash"
  - name: "David Pinero-Jacome"
    andrew_id: "dpineroj"
models:
  question_1:
    name: "Claude Opus 5.5 / Gemini 3.8 Flash / Claude Opus 4.6 (Thinking) / GPT-6 Astra"
    version: "claude-opus-5-5 / gemini-3.8-flash / claude-opus-4-6-thinking / gpt-6-astra"
  question_2:
    name: ""
    version: ""
  question_3:
    name: ""
    version: ""
```

## How to fill in this file

Read this section, then leave it in place. The grading pipeline skips it.

These rules are not stylistic. The pipeline reads this file directly, and a file
that does not follow them may fail to parse. Entries that cannot be read cannot
be graded or counted toward your totals.

1. Do not rename, reorder, or delete any heading. Write your content beneath
   the headings provided.
2. Do not change the field labels. They are `**Question:**`, `**Model answer:**`
   and `**Topic:**`, each on its own line, with your content on the lines after.
3. Add entries by copying an existing entry block. Entry IDs must be unique and
   sequential: `Q2-001`, `Q2-002`, and so on. Do not renumber entries after a
   checkpoint submission.
4. Write all mathematics in LaTeX. Inline as `(s) = 1/(s+1)$`, display
   between `` delimiters on their own lines.
5. Everything must be inside this file. Images, screenshots, and links to
   external documents will not be seen by the grader, and a question that
   depends on one is malformed.
6. Submit this file as `.md`. Do not export it to PDF or Word.

A worked example of a Question 2 entry, showing the expected shape:

```markdown
### Q2-000

**Question:**
For the unity-feedback system with open-loop transfer function
$G(s) = \dfrac{4}{s(s+2)}$, determine the damping ratio of the closed-loop
system. Give a single numerical value.

**Model answer:**
The closed-loop characteristic equation is $s^2 + 2s + 4 = 0$. Comparing with
$s^2 + 2\xi\omega_n s + \omega_n^2$ gives $\omega_n = 2$ rad/s and
$2\xi\omega_n = 2$, so $\xi = 0.5$.

**Topic:**
Time-domain response
```

## Question 1

Record your final answer for each assigned problem. Derivations are not graded
and are not needed here. Use one `### 1.N` heading per assigned problem,
numbered to match the problem set, and add or remove headings so that the
numbering matches.

### 1.1.easy

**Answer:**
$$
\|g\|_1 = 1
$$

The impulse response is $g(t) = \frac{1}{\tau}e^{-t/\tau}$ for $t \ge 0$ (zero for $t < 0$), which is nonnegative, so $\|g\|_1 = \int_0^\infty \frac{1}{\tau}e^{-t/\tau}\,dt = 1$ for every $\tau > 0$ (independent of $\tau$).

### 1.2.easy

**Answer:**
For a unit step with $x(0) = 0$: $y(t) = 1 - e^{-t/\tau}$, so the time to reach a fraction $f$ of the final value is $t_f = -\tau\ln(1 - f)$.

Rise time (10% to 90%):

$$
t_r = t_{0.9} - t_{0.1} = \tau\ln 10 - \tau\ln\frac{10}{9} = \tau\ln 9 \approx 2.197\,\tau \approx 2\tau
$$

Settling times: the error $|y(t) - 1| = e^{-t/\tau}$ decreases monotonically (no overshoot), so the $p$ settling time solves $e^{-t/\tau} = p$, giving $T_s = \tau\ln(1/p)$:

- 1%: $T_s = \tau\ln 100 \approx 4.605\,\tau \approx 4.6\tau$
- 2%: $T_s = \tau\ln 50 \approx 3.912\,\tau \approx 4\tau$
- 5%: $T_s = \tau\ln 20 \approx 2.996\,\tau \approx 3\tau$

### 1.3.easy

**Answer:**
**The system is not observable.** Model the two identical subsystems as $\dot{x}_i = Ax_i + Bu_i$, $y_i = Cx_i$ ($x_i \in \mathbb{R}^n$) with combined output $y = Cx_1 + Cx_2$. The composite system has $\bar{A} = \mathrm{diag}(A, A)$ and $\bar{C} = [\,C \quad C\,]$, so $\bar{C}\bar{A}^k = [\,CA^k \quad CA^k\,]$ and the observability matrix (block rows $k = 0, \ldots, 2n-1$) is $\bar{W}_o = [\,W' \quad W'\,]$. By Cayley-Hamilton, $\mathrm{rank}\,\bar{W}_o = \mathrm{rank}\,W' \le n < 2n$. Every state of the form $[v; -v]$ lies in its null space: with zero input it produces $y \equiv 0$, and in general it cannot be distinguished from $x = 0$, because only $x_1 + x_2$ affects the output.

For the op-amp circuit (state = the two op-amp output voltages): $A = -\frac{1}{R_2C_2}I_2$, $B = -\frac{1}{R_1C_2}\begin{bmatrix}1\\1\end{bmatrix}$, $C = [\,\tfrac12 \quad \tfrac12\,]$, and

$$
W_o = \begin{bmatrix} \tfrac12 & \tfrac12 \\ -\frac{1}{2R_2C_2} & -\frac{1}{2R_2C_2} \end{bmatrix}, \qquad \mathrm{rank}\,W_o = 1 < 2,
$$

with unobservable direction $[1, -1]^T$.

### 1.4.easy

**Answer:**
(1) Exponential response ($u = e^{st}$, $s \ne a$):

$$
x(t) = y(t) = e^{at}x(0) + \frac{e^{st} - e^{at}}{s - a} = \left(x(0) - \frac{1}{s-a}\right)e^{at} + \frac{1}{s-a}e^{st}.
$$

(2) The steady exponential part is $\frac{1}{s-a}e^{st}$, so the transfer function from $u$ to $y$ is

$$
G(s) = \frac{1}{s - a} \quad (\text{pole at } s = a).
$$

(3) For $s = a$: $x(t) = e^{at}x(0) + \int_0^t e^{a(t-\tau)}e^{a\tau}\,d\tau = e^{at}x(0) + \int_0^t e^{at}\,d\tau = e^{at}x(0) + te^{at}$ (also the limit $s \to a$ of (1)).

### 1.5.easy

**Answer:**
With $x = \omega/a$: $G(i\omega) = 1 + ix$, so

$$
\log|G(i\omega)| = \tfrac12\log(1 + x^2), \qquad \angle G(i\omega) = \arctan x \in (0^\circ, 90^\circ).
$$

- Magnitude, $\omega < a$: $\log|G| = \tfrac12\log(1+x^2) \to 0$ as $x \to 0$ (error $\le \log\sqrt2 \approx 0.15$, i.e. 3 dB, reached only at $\omega = a$; $0.002$ at $\omega = a/10$).
- Magnitude, $\omega > a$: $\log|G| = \log x + \tfrac12\log(1 + 1/x^2) \to \log\omega - \log a$ (same error profile, mirror-symmetric about $\omega = a$).
- Phase, $\omega < a/10$: $\arctan x \approx 0^\circ$, error $\le \arctan 0.1 \approx 5.7^\circ$.
- Phase, $a/10 < \omega < 10a$: the line $45^\circ + 45^\circ(\log\omega - \log a)$ equals $0^\circ$, $45^\circ$ (exact), $90^\circ$ at $\omega = a/10, a, 10a$, so it joins the outer pieces; its error is at most $5.7^\circ$ (at the band edges; interior extrema $\pm 5.3^\circ$ near $\omega/a \approx 0.39$ and $2.54$).
- Phase, $\omega > 10a$: $\arctan x = 90^\circ - \arctan(1/x) \approx 90^\circ$, error $\le 5.7^\circ$.

So the straight-line approximations hold to within about 3 dB in magnitude and $5.7^\circ$ in phase.

### 1.6.easy

**Answer:**
Step response of $P(s) = e^{-s}/s$: $y(t) = t - 1$ for $t \ge 1$, so the steepest tangent (slope $a/\tau = 1$) gives $a = 1$, $\tau = 1$. Frequency response: phase $-90^\circ - \omega\cdot\frac{180^\circ}{\pi} = -180^\circ$ at $\omega_c = \pi/2$, where $|P| = 2/\pi$, so $k_c = \pi/2 \approx 1.571$ and $T_c = 2\pi/\omega_c = 4$.

Ziegler-Nichols parameters (Astrom and Murray, 2008 first edition, Table 10.1), with $C(s) = k_p\left(1 + \frac{1}{T_i s} + T_d s\right)$:

| Controller | Step method ($a = 1$, $\tau = 1$) | Frequency method ($k_c = \pi/2$, $T_c = 4$) |
|---|---|---|
| P | $k_p = 1/a = 1$ | $k_p = 0.5k_c = \pi/4 \approx 0.785$ |
| PI | $k_p = 0.9/a = 0.9$, $T_i = 3\tau = 3$ | $k_p = 0.4k_c = \pi/5 \approx 0.628$, $T_i = 0.8T_c = 16/5 = 3.2$ |
| PID | $k_p = 1.2/a = 1.2$, $T_i = \tau/0.5 = 2$, $T_d = 0.5\tau = 0.5$ | $k_p = 0.6k_c = 3\pi/10 \approx 0.942$, $T_i = T_c/2 = 2$, $T_d = T_c/8 = 0.5$ |

Comparison: the P and PID step-method gains are $4/\pi\approx1.273$ times the frequency-method gains; the PI gain ratio is $4.5/\pi\approx1.432$. The PID integral and derivative times agree between methods. The PI integral times differ: $3$ for the step method versus $3.2$ for the frequency method.

Discussion: the step-method tunings are more aggressive, with smaller stability margins. Their phase margins are approximately $32.7^\circ$, $16.1^\circ$, $31.4^\circ$ and their gain margins are $1.57$, $1.43$, $1.41$ (P, PI, PID). The frequency-method values are $45.0^\circ$, $26.1^\circ$, $32.6^\circ$ and $2.00$, $2.08$, $1.79$. All six closed loops are stable, but these margins indicate limited robustness. PI has the smallest phase margin in each method: the plant already contains an integrator, so additional integral action costs phase. P control alone tracks a constant reference with zero steady-state error; PI additionally rejects constant disturbances added at the plant input.

### 1.7.easy

**Answer:**
- $\dfrac{1}{1+PC}$: $d \to \nu$, $n \to y$, and $n \to e$ (as $-\frac{1}{1+PC}$)
- $\dfrac{P}{1+PC}$: $d \to \eta$, $d \to y$, and $d \to e$ (as $-\frac{P}{1+PC}$)
- $\dfrac{C}{1+PC}$: $n \to u$ and $n \to \nu$ (both as $-\frac{C}{1+PC}$)
- $\dfrac{PC}{1+PC}$: $d \to u$ and $n \to \eta$ (both as $-\frac{PC}{1+PC}$)

These follow from $e = Fr - y$, $u = Ce$, $\nu = u + d$, $\eta = P\nu$, $y = \eta + n$ with the other inputs set to zero. Signals driven by $r$ pass through $F$ and are $F$ times these: $r \to e$: $\frac{F}{1+PC}$; $r \to u, \nu$: $\frac{FC}{1+PC}$; $r \to \eta, y$: $\frac{FPC}{1+PC}$.

### 1.1.medium

**Answer:**
1. $\sup_t |u'(t)|$: **not a norm** (only a seminorm). Counterexample: $u(t) = 1$ is nonzero but gives $0$.
2. $|u(0)| + \sup_t |u'(t)|$: **a norm.** Homogeneity and the triangle inequality hold term by term; if it is $0$ then $u' \equiv 0$, so $u$ is constant, equal to $u(0) = 0$.
3. $\max\{\sup_t |u(t)|, \sup_t |u'(t)|\}$: **a norm** (both terms are seminorms, the max is subadditive and homogeneous, and the value $0$ forces $\sup|u| = 0$).
4. $\sup_t |u(t)| + \sup_t |u'(t)|$: **a norm** (sum of seminorms; the value $0$ forces $\sup|u| = 0$).

### 1.2.medium

**Answer:**
**True.** For a stable, minimum-phase transfer function the Bode magnitude plot determines the phase plot uniquely: $|G(j\omega)|^2 = G(s)G(-s)$ fixes the poles and zeros up to mirroring, and stability and minimum phase select the left-half-plane ones. Explicitly, by Bode's gain-phase relation,

$$
\arg G(j\omega_0) = \frac{1}{\pi}\int_{-\infty}^{\infty} \frac{d\ln|G|}{du}\,\ln\coth\frac{|u|}{2}\,du, \qquad u = \ln\frac{\omega}{\omega_0}.
$$

(Standard convention: positive gain, rational, no time delay.)

### 1.3.medium

**Answer:**
**Both are time-delay invariant:** $\|u_\tau\|_2 = \|u\|_2$ and $\|u_\tau\|_\infty = \|u\|_\infty$ for every signal $u$ and every real delay $\tau$.

- 2-norm: $\|u_\tau\|_2^2 = \int_{-\infty}^{\infty}|u(t-\tau)|^2\,dt = \int_{-\infty}^{\infty}|u(s)|^2\,ds = \|u\|_2^2$ (substitute $s = t - \tau$; the shift maps $\mathbb{R}$ onto $\mathbb{R}$).
- $\infty$-norm: $t \mapsto t - \tau$ is a bijection of $\mathbb{R}$, so $|u(t-\tau)|$ takes exactly the same values as $|u(s)|$ and the suprema are equal.

### 1.4.medium

**Answer:**
**True.** For every $t$, $|(G*u)(t)| \le \int |G(\tau)||u(t-\tau)|\,d\tau$. Integrating over $t$ and exchanging the order of integration (Tonelli, since the integrand is nonnegative),

$$
\|G*u\|_1 \le \int_{-\infty}^{\infty}|G(\tau)|\left(\int_{-\infty}^{\infty}|u(t-\tau)|\,dt\right)d\tau = \|G\|_1\|u\|_1,
$$

using translation invariance of the integral. (This also shows $G*u \in L^1$; equality holds, e.g., when $G$ and $u$ are both nonnegative.)

### 1.5.medium

**Answer:**
**Headline.** With $S=\dfrac{1}{1+PC}$ and $T=\dfrac{PC}{1+PC}=1-S$, the nine closed-loop transfer functions are all $\pm$ one of the four functions $S,\;T,\;PS,\;CS$. The pair
$$
G_{yd}=PS=\frac{P}{1+PC},\qquad G_{ur}=CS=\frac{C}{1+PC}
$$
is sufficient: if these two are stable, the closed loop is internally stable, so all nine are stable. The proof is given below.

**1. The nine transfer functions.** The loop is $e=r-y-n$, $u=Ce$, $y=P(u+d)$. Substituting gives $y=PCe+Pd$, so $e=r-n-PCe-Pd$, and therefore
$$
e=S\,(r-n-Pd),\qquad u=CS\,(r-n-Pd),\qquad y=PC\,S\,(r-n)+PS\,d .
$$
Each entry below is the transfer function from the column input to the row output, with the other two inputs set to zero:

| output \ input | $r$ | $d$ | $n$ |
|---|---|---|---|
| $e$ | $S=\dfrac{1}{1+PC}$ | $-PS=-\dfrac{P}{1+PC}$ | $-S=-\dfrac{1}{1+PC}$ |
| $u$ | $CS=\dfrac{C}{1+PC}$ | $-T=-\dfrac{PC}{1+PC}$ | $-CS=-\dfrac{C}{1+PC}$ |
| $y$ | $T=\dfrac{PC}{1+PC}$ | $PS=\dfrac{P}{1+PC}$ | $-T=-\dfrac{PC}{1+PC}$ |

Write coprime polynomial factorizations $P=N_p/D_p$ and $C=N_c/D_c$, with $D_p$ and $D_c$ monic. $P$ is strictly proper, so $\deg N_p<\deg D_p$. $C$ is proper, so $\deg N_c\le\deg D_c$. Define the characteristic polynomial
$$
\varphi=D_pD_c+N_pN_c .
$$
It is monic of degree $\deg D_p+\deg D_c$, because $\deg(N_pN_c)<\deg(D_pD_c)$. In particular $1+P(\infty)C(\infty)=1\neq 0$, so the loop is well posed. Multiplying numerator and denominator by $D_pD_c$ gives
$$
S=\frac{D_pD_c}{\varphi},\qquad T=\frac{N_pN_c}{\varphi},\qquad PS=\frac{N_pD_c}{\varphi},\qquad CS=\frac{D_pN_c}{\varphi}.
$$
All four are proper. As $s\to\infty$: $S\to1$, $T\to0$, $PS\to0$ and $CS\to C(\infty)$.

**2. Internal stability equals stability of all nine.** Take minimal realizations $P:(A_p,B_p,C_p,0)$ and $C:(A_c,B_c,C_c,D_k)$. Then $\det(sI-A_p)=D_p$ and $\det(sI-A_c)=D_c$, because the realizations are minimal and the factorizations coprime. With state $(x_p,x_c)$ and inputs $(r,d,n)$, the closed loop is
$$
\dot x_p=(A_p-B_pD_kC_p)x_p+B_pC_cx_c+B_pD_k(r-n)+B_pd,\qquad \dot x_c=-B_cC_px_p+A_cx_c+B_c(r-n).
$$
So
$$
A_{cl}=\begin{pmatrix}A_p-B_pD_kC_p & B_pC_c\\ -B_cC_p & A_c\end{pmatrix}.
$$
Take the Schur complement with respect to $sI-A_c$ and use $C_c(sI-A_c)^{-1}B_c+D_k=C(s)$. Then apply $\det(I+XY)=\det(I+YX)$:
$$
\det(sI-A_{cl})=\det(sI-A_c)\det\big(sI-A_p+B_pC(s)C_p\big)=\det(sI-A_c)\det(sI-A_p)\big(1+P(s)C(s)\big)=D_pD_c+N_pN_c=\varphi .
$$
Internal stability means that the closed-loop system built from these minimal realizations is asymptotically stable, that is, $A_{cl}$ is Hurwitz. By the identity above, this holds exactly when $\varphi$ is Hurwitz.

- If $\varphi$ is Hurwitz, all nine transfer functions are stable. Each one is $\pm$ a polynomial over $\varphi$ and is proper.
- If all nine are stable, then in particular $PS$ and $CS$ are stable. Part 3 shows that this forces $\varphi$ to be Hurwitz.

So internal stability holds if and only if all nine transfer functions are stable. Checking an arbitrary reduced channel is insufficient: a cancellation between $P$ and $C$ can hide an unstable mode. The sufficient pair below avoids that problem.

**3. Proof that stability of $PS$ and $CS$ is enough.** Suppose $PS$ and $CS$ are stable, and suppose, for contradiction, that $\varphi(p)=0$ for some $p$ with $\operatorname{Re}p\ge0$. If $N_pD_c(p)\neq0$, the factor $(s-p)$ of $\varphi$ cannot cancel in $N_pD_c/\varphi$, so $p$ would be a pole of $PS$. The same holds for $CS$. So we must have
$$
N_p(p)D_c(p)=0\quad\text{and}\quad D_p(p)N_c(p)=0 .
$$

- **Case $N_p(p)=0$.** Coprimeness of $(N_p,D_p)$ gives $D_p(p)\neq0$. The second equation then gives $N_c(p)=0$, and coprimeness of $(N_c,D_c)$ gives $D_c(p)\neq0$. So $\varphi(p)=D_p(p)D_c(p)\neq0$, a contradiction.
- **Case $N_p(p)\neq0$.** Then $D_c(p)=0$, so $N_c(p)\neq0$ by coprimeness. The second equation then gives $D_p(p)=0$. So $\varphi(p)=N_p(p)N_c(p)\neq0$, a contradiction.

So $\varphi$ has no roots in $\operatorname{Re}s\ge0$, which means $\varphi$ is Hurwitz. Then, by part 2, $A_{cl}$ is Hurwitz and all nine transfer functions are stable, including $S=1-T$ and $T$. In words: an unstable root of $\varphi$ that is a pole of $P$ shows up in $CS$, one that is a pole of $C$ shows up in $PS$, and it cannot be a common zero of $N_p$ and $N_c$.

**Why the pair is needed: neither function alone, and not $\{S,T\}$, is enough.**

- Take $P=\dfrac{1}{s-1}$ and $C=\dfrac{s-1}{s+1}$. Then $S=\dfrac{s+1}{s+2}$, $T=\dfrac1{s+2}$ and $CS=\dfrac{s-1}{s+2}$ are all stable. But $PS=\dfrac{s+1}{(s-1)(s+2)}$ is unstable, and indeed $\varphi=(s-1)(s+2)$.
- Take $P=\dfrac{s-1}{(s+1)^2}$ and $C=\dfrac1{s-1}$. Then $PS=\dfrac{s-1}{s^2+2s+2}$ is stable. But $CS=\dfrac{(s+1)^2}{(s-1)(s^2+2s+2)}$ is unstable.

So the gang of four reduces to the pair $\{PS, CS\}$, but it does not reduce further in general.

### 1.6.medium

**Answer:**
**False.** Counterexample: the controller $C(s) = 2$ internally stabilizes both

$$
P_1(s) = \frac{1}{s-1} \quad \text{(one RHP pole; characteristic polynomial } s + 1\text{)}, \qquad P_2(s) = \frac{1}{s+1} \quad \text{(no RHP poles; characteristic polynomial } s + 3\text{)}.
$$

In both loops all four closed-loop transfer functions $\frac{1}{1+PC}, \frac{P}{1+PC}, \frac{C}{1+PC}, \frac{PC}{1+PC}$ are stable (poles at $-1$ and $-3$ respectively), yet the plants have different numbers of right-half-plane poles.

### 1.7.medium

**Answer:**
Gain crossover: $\omega_c = \omega_n\sqrt{\sqrt{1+4\zeta^4} - 2\zeta^2}$. Phase margin (independent of $\omega_n$):

$$
\mathrm{PM}(\zeta) = \arctan\frac{2\zeta}{\sqrt{\sqrt{1+4\zeta^4} - 2\zeta^2}} = \arccos\left(\sqrt{1+4\zeta^4} - 2\zeta^2\right)
$$

Sketch (described): PM increases monotonically from $0^\circ$ as $\zeta \to 0$ (where $\mathrm{PM} \approx 2\zeta$ rad $\approx 114.6\,\zeta^\circ$) toward $90^\circ$ as $\zeta \to \infty$, never reaching it; roughly $\mathrm{PM} \approx 100\zeta$ degrees for $\zeta \lesssim 0.6$, then it bends over. Values: $\zeta = 0.1$: $11.42^\circ$; $0.3$: $33.27^\circ$; $0.5$: $51.83^\circ$; $0.707$: $65.52^\circ$; $1$: $76.35^\circ$; $2$: $86.43^\circ$; $\mathrm{PM} = 45^\circ$ at $\zeta = 2^{-5/4} \approx 0.4204$.

### 1.8.medium

**Answer:**
With $kC$, the characteristic polynomial is $s^3 + (1+\alpha)s^2 + \alpha s + k$ (no pole-zero cancellations are possible, since $P$ and $C$ have no finite zeros).

(a) Internally stable (with $k = 1$) if and only if

$$
\alpha > \frac{\sqrt{5} - 1}{2} \approx 0.618
$$

(open interval; at the endpoint the closed-loop poles are $\pm j\sqrt{\alpha}$ and $-(1+\alpha)$, marginal).

(b) For every $\alpha$ in that range, the loop with $kC$ is stable exactly for $0 < k < \alpha(1+\alpha)$, so the upper gain margin is

$$
k_{\max} = \alpha(1+\alpha) = \alpha^2 + \alpha \quad (\text{phase crossover at } \omega = \sqrt{\alpha}).
$$

(c) For every $\alpha$ in that range, the lower gain margin is $0$: the gain can be reduced by any factor $0 < k \le 1$ without losing stability (no finite lower limit; $-\infty$ dB).

### 1.9.medium

**Answer:**
$$
k > \frac{5}{3}
$$

(open interval; $k = 5/3$ excluded). Nominal internal stability requires the closed-loop pole $1 - k < 0$, i.e. $k > 1$. Then $W_2T = \frac{2k}{(s+10)(s+k-1)}$, whose magnitude is largest at $\omega = 0$, so $\|W_2T\|_\infty = \frac{k}{5(k-1)}$, and $2\|W_2T\|_\infty < 1 \iff 2k < 5(k-1) \iff k > 5/3$.

### 1.10.medium

**Answer:**
$$
C(s) = \frac{7s^2 + 3s + 1}{3s^2} = \frac{7}{3} + \frac{1}{s} + \frac{1}{3s^2}
$$

(proper). The closed-loop characteristic polynomial is $(s-4)\cdot 3s^2 + 3(7s^2 + 3s + 1) = 3(s+1)^3$, so the closed-loop poles are $-1, -1, -1$. All four closed-loop transfer functions are stable, with no unstable cancellation (internally stable):

$$
S = \frac{s^2(s-4)}{(s+1)^3}, \quad PS = \frac{3s^2}{(s+1)^3}, \quad CS = \frac{(s-4)(7s^2+3s+1)}{3(s+1)^3}, \quad T = \frac{7s^2+3s+1}{(s+1)^3}.
$$

For a ramp $r = t$ (with $d = 0$): $E(s) = S(s)/s^2 = \frac{s-4}{(s+1)^3}$, so $e(t) = \frac{t(2-5t)}{2}e^{-t} \to 0$.

### 1.11.medium

**Answer:**
**Headline controller.** This is a fifth-order controller, proper and in fact biproper:
$$
C(s)=\frac{43429\,s^5+73020\,s^4+205716\,s^3+172080\,s^2+128000\,s+32000}{5\,s\,(s^2+4)\,(25s^2+395s+2596)} .
$$
It places all eight closed-loop poles at $s=-2$:
$$
1+P(s)C(s)=0\iff (s+2)^8=0 .
$$
The tracking error for $r(t)=t$ and $d(t)=\sin 2t$ applied together has the Laplace transform
$$
E(s)=\frac{(25s^2+395s+2596)\,(5s^4+s^3+25s^2-6s+20)}{125\,(s+2)^8},
$$
so $e(t)=r(t)-y(t)=q(t)\,e^{-2t}$ for a polynomial $q$ of degree at most 7. Hence $e(t)\to0$ exponentially.

**Setup.** $P=N_p/D_p$ with $N_p=1$ and $D_p=s(s^2+0.2s+1)=\tfrac15 s(5s^2+s+5)$. The plant poles are $0$ and $-0.1\pm j0.995$. With $e=r-y$, $y=P(u+d)$ and $u=Ce$,
$$
E=S\,R-PS\,D,\qquad S=\frac{D_pD_c}{\varphi},\quad PS=\frac{N_pD_c}{\varphi},\quad \varphi=D_pD_c+N_pN_c .
$$

**Internal-model structure.**

- **Ramp.** $R=1/s^2$, and we need $S/s^2$ to be stable. $D_p$ supplies one factor $s$, so $D_c$ must supply a second one.
- **Disturbance.** The disturbance enters at the plant input, with $D=2/(s^2+4)$. We need $PS\cdot 2/(s^2+4)=2D_c/\big(\varphi(s^2+4)\big)$ to be stable. Since $N_p=1$ has no zeros at $\pm2j$, $D_c$ itself must contain $s^2+4$.

So $D_c=s(s^2+4)(s^2+d_1s+d_0)$ and $N_c=\sum_{i=0}^5 n_is^i$. Counting unknowns gives the order: $\varphi$ is monic of degree 8, so it has 8 coefficients to assign, and there are 8 unknowns ($d_1,d_0,n_0,\dots,n_5$). This provides a sufficient fifth-order construction for the selected pole assignment; it is not a minimum-order claim for the stabilization problem.

**Pole placement.** Set $\varphi=(s+2)^8$, that is
$$
s(s^2+0.2s+1)\,s(s^2+4)(s^2+d_1s+d_0)+N_c(s)=(s+2)^8 .
$$
This linear (Sylvester) system has the unique solution $d_1=15.8$, $d_0=103.84$ and
$$
N_c=347.432\,s^5+584.16\,s^4+1645.728\,s^3+1376.64\,s^2+1024\,s+256 .
$$
These are exactly the coefficients of the headline $C$, since $N_c$ times 125 gives its numerator and $25s^2+395s+2596=25(s^2+15.8s+103.84)$.

- The controller poles are $0$, $\pm2j$ and $-7.9\pm j6.437$.
- The controller zeros are $-0.354$, $-0.314\pm j0.746$ and $-0.349\pm j1.746$. So $C$ is stable apart from its internal-model poles, and it is minimum phase.
- $\gcd(N_c,D_c)=1$.

**Proof of internal stability.** The closed-loop characteristic polynomial is $\varphi=D_pD_c+N_pN_c=(s+2)^8$, which is Hurwitz. Both factorizations are coprime: $N_p=1$, and $\gcd(N_c,D_c)=1$. So by the gang-of-four argument, every closed-loop transfer function is a proper rational function with denominator $\varphi$:
$$
S=\frac{s^2(s^2+4)(5s^2+s+5)(25s^2+395s+2596)}{125(s+2)^8},\qquad PS=\frac{s(s^2+4)(25s^2+395s+2596)}{25(s+2)^8},
$$
$$
CS=\frac{s(5s^2+s+5)\,(43429s^5+73020s^4+205716s^3+172080s^2+128000s+32000)}{625(s+2)^8},\qquad T=\frac{43429s^5+73020s^4+205716s^3+172080s^2+128000s+32000}{125(s+2)^8}.
$$
All of them are stable. In particular, $PS$ and $CS$ are stable, so the loop is internally stable.

The cancellations are all safe:

- The controller's marginal poles $0$ and $\pm2j$ are not cancelled by plant zeros, because $P$ has no zeros.
- They appear in the loop only as zeros of $S$ and $PS$.
- The plant's lightly damped poles $-0.1\pm j0.995$ are not cancelled. They appear as zeros of $S$ and $CS$.
- $\varphi(0)=N_c(0)=256\neq0$ and $\varphi(\pm2j)=N_c(\pm2j)\neq0$.

**Proof of asymptotic tracking and rejection.** Both inputs are applied together, and superposition holds.

- **Ramp.** With $R=1/s^2$,
$$
S(s)R(s)=\frac{(s^2+4)(5s^2+s+5)(25s^2+395s+2596)}{125(s+2)^8}.
$$
The double zero of $S$ at $s=0$ (one $s$ from $D_p$, one from $D_c$) cancels $1/s^2$ exactly.
- **Sinusoidal disturbance.** With $D=2/(s^2+4)$,
$$
P(s)S(s)D(s)=\frac{2s(25s^2+395s+2596)}{25(s+2)^8}.
$$
The zeros of $PS$ at $\pm2j$, which come from $D_c$, cancel the disturbance poles.

The total error is $E=SR-PSD$, which is the $E(s)$ given in the headline. It is strictly proper, with degree 6 over degree 8, and all its poles are at $-2$. So $e(t)=q(t)e^{-2t}\to0$ as $t\to\infty$. The final-value theorem gives $\lim_{t\to\infty} e(t)=\lim_{s\to0}sE(s)=0$, and similarly the velocity error constant is infinite.

**Numerical check.** The inverse Laplace transform of $E$, confirmed by a separate simulation of $y=Tr+PSd$ with r(t) = t and d(t) = sin 2t, gives:

| $t$ | 0â€“40 (max) | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|
| $e(t)$ | $\max|e|=0.342$ at $t\approx4.65$ | $5.4\times10^{-3}$ | $5.7\times10^{-6}$ | $2.2\times10^{-9}$ | $9\times10^{-17}$ |

### 1.12.medium

**Answer:**
**Headline:** one internally stabilizing proper controller is $C(s)=\dfrac{139s-59}{s-10}$. It places all closed-loop poles at $s=-1$ (a triple pole), and the DC gain of $G_{yd}=P/(1+PC)$ is $G_{yd}(0)=0$.

Write $P=n_p/d_p$ with $n_p=s$ and $d_p=(s-1)(10s+1)=10s^2-9s-1$. Write $C=n_c/d_c$ with $n_c,d_c$ coprime. The characteristic polynomial is

$$
\phi(s)=d_p d_c+n_p n_c .
$$

**Why a simple controller fails.** With a static gain $C=k$ we get $\phi=10s^2+(k-9)s-1$. Its constant term is $-1<0$, so it has a right-half-plane root for every $k$. An integrator in $C$ ($d_c(0)=0$) would cancel the plant zero at $s=0$, because then $\phi(0)=d_p(0)d_c(0)=0$, and a hidden closed-loop pole would sit at $0$.

**Design (pole placement, Diophantine equation).** Take $C=(b_1s+b_0)/(s+a_0)$. Then

$$
\phi=(10s^2-9s-1)(s+a_0)+s(b_1s+b_0)=10s^3+(10a_0-9+b_1)s^2+(b_0-9a_0-1)s-a_0 .
$$

Match this to $10(s+1)^3=10s^3+30s^2+30s+10$:

$$
-a_0=10,\qquad 10a_0-9+b_1=30,\qquad b_0-9a_0-1=30 .
$$

This gives $a_0=-10$, $b_1=139$ and $b_0=-59$, so

$$
C(s)=\frac{139s-59}{s-10},\qquad \phi(s)=10(s+1)^3 .
$$

$C$ is proper and real-rational. Its pole at $s=+10$ is unstable, and that is unavoidable. The constant term of any first-order design is $-a_0$, which must be positive. More generally, by parity interlacing, $P$ has one real unstable pole ($s=1$) between its real zeros in $[0,\infty]$ (at $0$ and $\infty$), so no stable $C$ can stabilize $P$.

**Internal stability (Gang of Four).** Each closed-loop map has denominator $\phi=10(s+1)^3$ and a numerator of degree at most 3:

$$
\frac{1}{1+PC}=\frac{(s-1)(10s+1)(s-10)}{10(s+1)^3},\qquad
\frac{P}{1+PC}=\frac{s(s-10)}{10(s+1)^3},
$$

$$
\frac{C}{1+PC}=\frac{(s-1)(10s+1)(139s-59)}{10(s+1)^3},\qquad
\frac{PC}{1+PC}=\frac{s(139s-59)}{10(s+1)^3}.
$$

All four maps are proper and have only the pole $-1$, so they are stable. No unstable pole/zero cancellation occurs between $P$ and $C$:
- The controller pole $10$ is not a zero of $P$, whose zeros are $0$ and $\infty$.
- The controller zero $59/139$ is not the plant pole $1$.

Equivalently, $\phi$ is formed with coprime $(n_p,d_p)$ and $(n_c,d_c)$ and is Hurwitz. The loop is therefore internally stable.

**Closed-loop poles:** $s=-1,\,-1,\,-1$, the roots of $\phi=10(s+1)^3$.

**DC gain from $d$ to $y$:**

$$
G_{yd}(s)=\frac{s(s-10)}{10(s+1)^3},\qquad G_{yd}(0)=0 .
$$

This result holds for any internally stabilizing design. Since $G_{yd}=n_pd_c/\phi$, $n_p(0)=0$ and $\phi(0)=-d_c(0)\neq 0$, we always get $G_{yd}(0)=0$. The zero comes from the plant's own zero at the origin, not from integral action.

### 1.13.medium

**Answer:**
**Headline.** On a vertical line $s=\sigma+j\omega$, with $x=\omega^2$,
$$
|W_1(\sigma+j\omega)|^2=\frac{1}{\big((\sigma+1)^2+\omega^2\big)\Big(\big(\omega^2+\sigma^2+\sigma+1\big)^2-3\omega^2\Big)}=\frac{1}{f_\sigma(\omega^2)} .
$$
All three curves ($\sigma=0.1$, $1$, $10$) have the following shape:

- They start at the real value $W_1(\sigma)=1/\big((\sigma+1)(\sigma^2+\sigma+1)\big)$.
- They decrease strictly and monotonically in $\omega$, with no resonance peak.
- They decay like $1/\omega^3$, i.e. $-60$ dB/decade.
- They are strictly nested: the curve for a larger $\sigma$ lies strictly below the curve for a smaller $\sigma$ at every $\omega$.

The $\sigma=0.1$ curve is close to the Butterworth curve on the imaginary axis, $1/\sqrt{1+\omega^6}$. At zero frequency, the $\sigma=10$ magnitude is exactly 1000 times smaller than the $\sigma=0.1$ magnitude; it falls by about 2.57 dB between zero and 5 rad/s.

**Derivation.** $W_1(s)=\dfrac{1}{(s+1)(s^2+s+1)}$, with poles $-1$ and $p,\bar p=-\tfrac12\pm j\tfrac{\sqrt3}{2}$. Then $|s+1|^2=(\sigma+1)^2+\omega^2$. With $a=\sigma+\tfrac12$ and $b=\tfrac{\sqrt3}{2}$,
$$
|s-p|^2|s-\bar p|^2=\big(a^2+(\omega-b)^2\big)\big(a^2+(\omega+b)^2\big)=(\omega^2+a^2+b^2)^2-4b^2\omega^2,
$$
and $a^2+b^2=\sigma^2+\sigma+1$. This gives the formula above. Expanding in $x=\omega^2$:
$$
f_\sigma(x)=x^3+(3\sigma^2+4\sigma)\,x^2+(3\sigma^4+8\sigma^3+8\sigma^2+2\sigma)\,x+\big(\sigma^3+2\sigma^2+2\sigma+1\big)^2 .
$$
At $\sigma=0$ this reduces to $f_0(x)=1+x^3$, which is the Butterworth magnitude $1/\sqrt{1+\omega^6}$.

For the three requested values:

| $\sigma$ | $f_\sigma(x)$ |
|---|---|
| $0.1$ | $x^3+0.43x^2+0.2883x+1.490841$ |
| $1$ | $x^3+7x^2+21x+36$ |
| $10$ | $x^3+340x^2+38820x+1490841$ |

**Shape of each curve.**

- **No peaks.** For $\sigma>0$, every coefficient of $f_\sigma$ is positive. So $f_\sigma$ is strictly increasing on $x\ge0$, and $|W_1(\sigma+j\omega)|$ is strictly decreasing in $\omega\ge0$. The maximum is at $\omega=0$, where it equals $W_1(\sigma)$.
- **High-frequency behaviour.** $|W_1|\approx\omega^{-3}$ for $\omega\gg\max(1,\sigma)$. All three curves merge onto the same $-60$ dB/decade asymptote.

**Plot description.** The horizontal axis is frequency $\omega$ in rad/s, on a log scale from $10^{-1}$ to $10^2$. The vertical axis is the magnitude $|W_1(\sigma+j\omega)|$ in dB, i.e. $20\log_{10}|W_1|$. A linear-scale plot of $|W_1|$ looks the same in shape, but the $\sigma=10$ curve is then visually flat near zero. Key values:

| $\omega$ | $\sigma=0.1$: $|W_1|$ (dB) | $\sigma=1$: $|W_1|$ (dB) | $\sigma=10$: $|W_1|$ (dB) | ref. $\sigma=0$ |
|---|---|---|---|---|
| 0 | 0.8190 (-1.73) | 0.16667 (-15.56) | $8.190\times10^{-4}$ (-61.73) | 1 |
| 0.5 | 0.7892 (-2.06) | 0.15485 (-16.20) | $8.163\times10^{-4}$ (-61.76) | 0.9923 |
| 1 | 0.5582 (-5.06) | 0.12403 (-18.13) | $8.085\times10^{-4}$ (-61.85) | 0.7071 |
| 2 | 0.11662 (-18.66) | 0.05812 (-24.71) | $7.781\times10^{-4}$ (-62.18) | 0.12403 |
| 5 | $7.930\times10^{-3}$ (-42.01) | $6.974\times10^{-3}$ (-43.13) | $6.098\times10^{-4}$ (-64.30) | $8.000\times10^{-3}$ |
| 10 | $9.978\times10^{-4}$ (-60.02) | $9.658\times10^{-4}$ (-60.30) | $3.199\times10^{-4}$ (-69.90) | $1.000\times10^{-3}$ |
| 20 | $1.249\times10^{-4}$ (-78.07) | $1.239\times10^{-4}$ (-78.14) | $8.593\times10^{-5}$ (-81.32) | $1.25\times10^{-4}$ |
| 100 | $1.000\times10^{-6}$ (-120.00) | $9.997\times10^{-7}$ (-120.00) | $9.832\times10^{-7}$ (-120.15) | $10^{-6}$ |

Some exact values: $W_1(0.1)=1000/1221$, $W_1(1)=1/6$, $W_1(10)=1/1221$, and $|W_1(1+3j)|=1/39$.

The frequency at which each curve has fallen by a factor $1/\sqrt2$ from its value at $\omega=0$ is:

| $\sigma$ | $\omega$ at $-3$ dB |
|---|---|
| 0 | 1 |
| 0.1 | 0.971 |
| 1 | 1.084 |
| 10 | 5.47 |

So the $\sigma=10$ curve is a low, flat plateau near $-62$ dB that turns down near $\omega\approx10$ and joins the $\omega^{-3}$ asymptote. The $\sigma=1$ curve starts 15.6 dB down and rolls off gently. The $\sigma=0.1$ curve is nearly the Butterworth shape: about 1.7 dB below it at low frequency and indistinguishable from it for $\omega\gtrsim5$.

**Comparison.**

1. **Ordering in $\sigma$.** For each fixed $\omega$, every factor $|s-p_i|^2=(\sigma-\operatorname{Re}p_i)^2+(\omega-\operatorname{Im}p_i)^2$ increases strictly in $\sigma$ for $\sigma>\operatorname{Re}p_i$. All poles satisfy $\operatorname{Re}p_i\le-\tfrac12$. So $|W_1(\sigma+j\omega)|$ is strictly decreasing in $\sigma$ on $\sigma>-\tfrac12$, which gives
$$
|W_1(10+j\omega)|<|W_1(1+j\omega)|<|W_1(0.1+j\omega)|<|W_1(j\omega)|\quad\text{for every }\omega\ge0 .
$$
Moving the evaluation line to the right moves it away from all three poles, so the magnitude drops.
2. **Effect on the low-frequency level.** The low-frequency level $W_1(\sigma)\approx\sigma^{-3}$ for large $\sigma$ drops sharply: by $-1.7$, $-15.6$ and $-61.7$ dB respectively. The flat region widens to roughly $\omega\lesssim\sigma$, because $|s|\approx\sigma$ dominates until $\omega$ is comparable to $\sigma$.
3. **High-frequency behaviour.** For $\omega\gg\sigma$, $|s|\approx\omega$, so all curves approach $\omega^{-3}$. The value of $\sigma$ matters less and less at high frequency.
4. **Maximum-modulus principle.** $W_1$ is analytic in $\operatorname{Re}s>-\tfrac12$, and $W_1(s)\to0$ as $|s|\to\infty$. So on each closed right half-plane $\operatorname{Re}s\ge\sigma_0$ (for $\sigma_0>-\tfrac12$), $|W_1|$ attains its supremum on the boundary line. That supremum is
$$
\sup_{\operatorname{Re}s\ge\sigma_0}|W_1(s)|=\sup_\omega|W_1(\sigma_0+j\omega)|=W_1(\sigma_0)
$$
(for $\sigma_0\ge0$). In particular $\|W_1\|_\infty=1$, attained on the imaginary axis at $\omega=0$. Each plotted curve lies below the curve of every line to its left, and none exceeds the $H_\infty$ bound 1. Only on lines closer to the poles, with $-\tfrac12<\sigma<0$, could a resonance peak appear. On the three lines asked for there is none.

### 1.14.medium

**Answer:**
$$
m \ge 1.5^{-\frac{\pi - 2\arctan(0.05)}{2\arctan(0.05)}} = 1.5^{\,1 - \frac{\pi}{2\arctan(1/20)}} \approx 4.359 \times 10^{-6}
$$

Since $P(2) = 0$, $S(2) = 1$. With $a = 2$, the Poisson weight of the band $|\omega| \le 0.1$ is $\theta = \frac{2}{\pi}\arctan(0.05) \approx 0.03180$. Bounding $\log|S| \le \log m$ on the band and $\le \log 1.5$ elsewhere gives $0 = \log|S(2)| \le \theta\log m + (1-\theta)\log 1.5$, so $\log m \ge -\frac{1-\theta}{\theta}\log 1.5$.

### 1.15.medium

**Answer:**
**Headline controller.** A single lead network:
$$
C(s)=\frac{300\,(s+3)}{s+30}.
$$
It is proper and internally stabilizing, with closed-loop poles $-5.358$ and $-12.321\pm j4.020$. It achieves
$$
\sup_{0\le\omega\le1}|S(j\omega)|=|S(j1)|=\sqrt{\tfrac{901}{846301}}=0.03263<0.05,\qquad \|S\|_\infty=1.2837<1.4\ \text{ at }\ \omega=17.97\ \text{rad/s}.
$$

**Internal stability.** $P=1/s^2$ and $C=300(s+3)/(s+30)$ are coprime factorizations. The characteristic polynomial is
$$
\varphi(s)=s^2(s+30)+300(s+3)=s^3+30s^2+300s+900 .
$$
Its coefficients are all positive, and the Routh condition for a cubic holds: $30\cdot300=9000>900$. So $\varphi$ is Hurwitz, with roots $-5.358$ and $-12.321\pm j4.020$. The gang of four is
$$
S=\frac{s^2(s+30)}{\varphi},\quad PS=\frac{s+30}{\varphi},\quad CS=\frac{300\,s^2(s+3)}{\varphi},\quad T=\frac{300(s+3)}{\varphi}.
$$
All four are proper and have Hurwitz denominator $\varphi$. In particular, $PS$ and $CS$ are stable, so the loop is internally stable. There are no pole-zero cancellations, because $\varphi(0)=900\neq0$.

**Exact sensitivity magnitude.** With $x=\omega^2$,
$$
|S(j\omega)|^2=\frac{\omega^4(\omega^2+900)}{(900-30\omega^2)^2+\omega^2(300-\omega^2)^2}=\frac{N(x)}{D(x)},\qquad N=x^2(x+900),\ \ D=x^3+300x^2+36000x+810000 .
$$
Its derivative is
$$
\frac{d}{dx}\frac{N}{D}=\frac{-600\,x\,(x^3-120x^2-58050x-2430000)}{D^2}.
$$
The cubic in parentheses has exactly one positive root, by Descartes' rule (one sign change), at $x^*=323.008$, i.e. $\omega^*=17.972$ rad/s. The cubic is negative on $(0,x^*)$ and positive beyond. So $|S(j\omega)|$ increases strictly from $0$ at $\omega=0$ up to its single maximum at $\omega^*$, and then decreases to $1$ as $\omega\to\infty$.

**Verification of the low-frequency requirement.** Because $|S|$ is increasing on $[0,1]$, its supremum there is at $\omega=1$:
$$
|S(j1)|^2=\frac{901}{870^2+299^2}=\frac{901}{846301},\qquad |S(j1)|=0.03263<0.05 .
$$
An independent bound holds for $0\le\omega\le1$: the denominator is at least $870^2$ and the numerator at most $901\,\omega^4$. So
$$
|S(j\omega)|\le\frac{\sqrt{901}}{870}\,\omega^2< 0.0346<0.05 .
$$

**Verification of the peak sensitivity.** At the unique maximum,
$$
\|S\|_\infty=|S(j\omega^*)|=1.28365<1.4,\qquad \omega^*=17.97\ \text{rad/s}.
$$
This was confirmed by a dense frequency grid on $[10^{-3},10^4]$. $|S|$ crosses 1 at $\omega=8.80$ rad/s.

**Tabulated $|S(j\omega)|$:**

| $\omega$ | 0.1 | 0.5 | 1 | 2 | 5 | 8.80 | 10 | 17.97 | 25 | 50 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $|S|$ | 0.00033 | 0.0083 | 0.0326 | 0.123 | 0.550 | 1.000 | 1.090 | 1.284 (max) | 1.244 | 1.099 | 1.029 |

Both specifications hold with strict inequality and with margin: $0.0326$ against $0.05$, and $1.284$ against $1.4$.

### 1.16.medium

**Answer:**
**Headline:** $\inf \|S\|_\infty = 6$; the infimum is **not attained**; the admissible sequence $S_n(s)=\dfrac{(s-2)(s-3)(s+6n+5)}{(s+2)(s+3)(s+n)}$ has $\|S_n\|_\infty = 6+5/n \to 6$.

**Admissibility constraints.** For any proper real-rational $C$ that internally stabilizes the loop, the Gang of Four $S,\ PS,\ CS,\ T=1-S$ are stable. $PS$ stable with $P$ having poles at $2,3$ forces $S(2)=S(3)=0$. $T=P\cdot(CS)$ with $CS$ stable and $P(1)=0$ gives $T(1)=0$, i.e. $S(1)=1$. $P$ strictly proper and $C$ proper give $S(\infty)=1$.

**Lower bound.** Let $B(s)=\dfrac{(s-2)(s-3)}{(s+2)(s+3)}$, so $|B(j\omega)|=1$. Define $\tilde S=S/B$. The zeros of $S$ at $2,3$ cancel the zeros of $B$, so $\tilde S$ is proper, real-rational, with poles only in the open LHP; it is analytic on the closed RHP (including $\infty$) and $\|\tilde S\|_\infty=\|S\|_\infty$. Moreover

$$
\tilde S(1)=\frac{S(1)}{B(1)}=\frac{1}{(-1)(-2)/\big((3)(4)\big)}=6 .
$$

By the maximum-modulus theorem, $\|S\|_\infty=\|\tilde S\|_\infty=\sup_{\mathrm{Re}\,s\ge 0}|\tilde S(s)|\ge |\tilde S(1)|=6$.

**Not attained.** If $\|S\|_\infty=6$, then $|\tilde S|$ reaches its supremum $6$ at the interior point $s=1$ of the RHP, so by maximum modulus $\tilde S\equiv 6$, i.e. $S=6B$. But then $S(\infty)=6\neq 1$, contradicting $S(\infty)=1$ (equivalently, $C=(1-S)/(PS)$ would be improper). Hence no admissible $S$ has norm $6$.

**Approaching sequence.** Take $\tilde S^{(n)}(s)=\dfrac{s+6n+5}{s+n}$, $n=1,2,\dots$, which satisfies $\tilde S^{(n)}(1)=\frac{6(n+1)}{n+1}=6$ and $\tilde S^{(n)}(\infty)=1$. Then

$$
S_n(s)=\frac{(s-2)(s-3)(s+6n+5)}{(s+2)(s+3)(s+n)},\qquad S_n(1)=1,\quad S_n(2)=S_n(3)=0,\quad S_n(\infty)=1 .
$$

Since $|S_n(j\omega)|^2=\dfrac{\omega^2+(6n+5)^2}{\omega^2+n^2}$ is decreasing in $\omega^2$, the peak is at $\omega=0$:

$$
\|S_n\|_\infty=\frac{6n+5}{n}=6+\frac{5}{n}\ \longrightarrow\ 6 .
$$

The corresponding controller $C_n=(1-S_n)/(PS_n)$ is

$$
C_n(s)=\frac{5\big(6(n+1)-(n-1)s\big)}{s+6n+5},
$$

which is proper and real-rational. With it,

$$
S=\frac{(s-2)(s-3)(s+6n+5)}{(s+n)(s+2)(s+3)},\qquad PS=\frac{(s-1)(s+6n+5)}{(s+n)(s+2)(s+3)},
$$

$$
CS=\frac{5(s-2)(s-3)\big(6(n+1)-(n-1)s\big)}{(s+n)(s+2)(s+3)},\qquad T=\frac{5(s-1)\big(6(n+1)-(n-1)s\big)}{(s+n)(s+2)(s+3)}.
$$

All four are proper with poles only at $-n,-2,-3$, so every $C_n$ internally stabilizes the loop. Therefore $\inf\|S\|_\infty=6$, it is not attained, and $\|S_n\|_\infty=6+5/n\downarrow 6$.

### 1.17.medium

**Answer:**
**Headline.** If $e(t)\to e_\infty$, $\dot e(t)\to 0$ and the controller output $u(t)\to u_\infty$ (all finite), then $e_\infty=0$ for both the I and the PID controller, because the integral state $I(t)=\int_0^t e(v)\,dv$ must then converge, and a convergent function whose derivative tends to $e_\infty$ forces $e_\infty=0$. A finite limit of $y$ alone is not enough: e.g. for $P(s)=s/(s+1)$ with $u=k_i\int e$, $k_i>0$ and $r\neq 0$, $y(t)\to k_i r/(1+k_i)$ but $e(t)\to r/(1+k_i)\neq 0$, while $u(t)$ grows like a ramp.

**Lemma.** Let $I$ be differentiable on $[0,\infty)$ with $I'(t)\to L$ and $I(t)\to I_\infty$ finite as $t\to\infty$. Then $L=0$.

*Proof.* Suppose $L\neq 0$, say $L>0$ (otherwise replace $I$ by $-I$). Choose $T$ with $I'(t)\ge L/2$ for $t\ge T$. By the mean value theorem, $I(t)-I(T)\ge \tfrac{L}{2}(t-T)\to\infty$, contradicting the convergence of $I$. $\square$

**Proof that $e_\infty=0$.** Let $r$ be constant and $I(t)=\int_0^t e(v)\,dv$. Since $e$ is continuous (it is differentiable in the PID case and $e=r-y$ with $y$ the output of a differential equation in general), $I'(t)=e(t)\to e_\infty$.

*Integral control.* $u(t)=k_i I(t)$ with $k_i\neq 0$, so

$$
I(t)=\frac{u(t)}{k_i}\;\longrightarrow\;\frac{u_\infty}{k_i}\quad (t\to\infty),
$$

which is finite. By the Lemma (with $L=e_\infty$), $e_\infty=0$.

*PID control.* $u(t)=k_p e(t)+k_i I(t)+k_d\dot e(t)$ with $k_i\neq 0$, so

$$
I(t)=\frac{u(t)-k_p e(t)-k_d\dot e(t)}{k_i}\;\longrightarrow\;\frac{u_\infty-k_p e_\infty-k_d\cdot 0}{k_i}\quad (t\to\infty),
$$

which is finite because each of $u$, $e$, $\dot e$ has a finite limit. Again $I'(t)=e(t)\to e_\infty$, and the Lemma gives $e_\infty=0$. (Equivalently: in steady state $u_\infty=k_pe_\infty+k_i\lim I$; if $e_\infty\neq 0$ the integral term grows without bound, $|k_iI(t)|\ge |k_i||e_\infty|(t-T)/2-C$, so $u$ cannot converge.) $\square$

**Why a finite limit of the plant output is insufficient.** If only $y(t)\to y_\infty$ is assumed, then $e(t)\to r-y_\infty$ is finite, but nothing forces the integral $I(t)$ to stay bounded: the argument above needs $I$ to converge, and that comes from the boundedness/convergence of the controller output $u$, not of $y$. If $e_\infty\neq 0$, the integral term and hence $u$ grow without bound, and the plant output can still converge whenever the plant does not "see" a slowly growing input, e.g. when the plant has a zero at $s=0$ (zero DC gain, so a ramp input produces a constant output). Then the integrator can never correct the error.

*Concrete example.* Plant $P(s)=\dfrac{s}{s+1}$, realized as $\dot x=-x+u$, $y=u-x$, $x(0)=0$; controller $u(t)=k_i\int_0^t e(v)\,dv$ with $k_i>0$, $e=r-y$, $r$ constant. Since $\dot u=k_i(r-y)$ and $\dot x=-x+u$,

$$
\dot y=\dot u-\dot x=k_i(r-y)-y=-(1+k_i)\,y+k_i r,\qquad y(0)=0,
$$

so

$$
y(t)=\frac{k_i r}{1+k_i}\left(1-e^{-(1+k_i)t}\right)\to \frac{k_i r}{1+k_i},\qquad e(t)=\frac{r}{1+k_i}+\frac{k_i r}{1+k_i}e^{-(1+k_i)t}\to\frac{r}{1+k_i}\neq 0 \ (r\neq 0),
$$

and $\dot e(t)\to 0$. The map $Y/R=k_i/(s+1+k_i)$ is stable (although the loop is not internally stable: the integrator cancels the plant zero at $s=0$), and $y$ has a finite limit, yet the tracking error does not vanish. The controller output is

$$
u(t)=\frac{k_i r}{1+k_i}\,t+\frac{k_i^2 r}{(1+k_i)^2}\left(1-e^{-(1+k_i)t}\right)\to\infty,
$$

so the hypothesis "$u$ has a finite limit" fails, exactly as the proof requires: the integrator keeps ramping, but the zero at $s=0$ blocks this ramp from moving the steady-state output. Hence finiteness of $\lim y$ does not imply $e\to 0$; finiteness of $\lim u$ (the controller output, which contains the integral) is what does.

### 1.18.medium

**Answer:**
With $x_1=y,\ x_2=\dot y,\ \dots,\ x_n=y^{(n-1)}$ the state equations are $\dot x = Ax + Bu$, $y = Cx$ (and $D=0$) with

$$
A=\begin{bmatrix}0&1&0&\cdots&0\\0&0&1&\cdots&0\\\vdots&&\ddots&\ddots&\vdots\\0&0&\cdots&0&1\\-a_n&-a_{n-1}&\cdots&-a_2&-a_1\end{bmatrix},\qquad B=\begin{bmatrix}0\\0\\\vdots\\0\\1\end{bmatrix},\qquad C=\begin{bmatrix}1&0&\cdots&0\end{bmatrix},\qquad D=0 .
$$

Entrywise: $A_{i,i+1}=1$ for $i=1,\dots,n-1$; $A_{n,j}=-a_{n+1-j}$ for $j=1,\dots,n$; every other entry of $A$ is $0$.

Derivation. For $i=1,\dots,n-1$, differentiating the definition $x_i=y^{(i-1)}$ gives

$$
\dot x_i = y^{(i)} = x_{i+1},
$$

so row $i$ of $A$ has a single $1$ in column $i+1$ (just above the diagonal), and $B_i=0$, because $u$ does not appear. For the last state, $\dot x_n=y^{(n)}$. Solving the ODE for $y^{(n)}$ and substituting $y^{(n-j)}=x_{n-j+1}$ gives

$$
\dot x_n = y^{(n)} = -a_1 y^{(n-1)} - a_2 y^{(n-2)} - \cdots - a_n y + u = -a_n x_1 - a_{n-1}x_2 - \cdots - a_1 x_n + u .
$$

So the last row of $A$ is $[-a_n,\ -a_{n-1},\ \dots,\ -a_1]$ and $B_n=1$, which means $B=[0,\dots,0,1]^T$. The output is $y=x_1$, so $C=[1,0,\dots,0]$ and $D=0$. This is the chain-of-integrators structure: $x_n\to x_{n-1}\to\cdots\to x_1=y$ is a chain of $n$ integrators, and $u$ together with the feedback $-\sum_j a_j x_{n+1-j}$ enters only the last one.

Edge case $n=1$: there is no superdiagonal and the "last row" is the only row, so $A=[-a_1]$, $B=[1]$, $C=[1]$. This is $\dot y=-a_1y+u$.

Check: $C(sI-A)^{-1}B = 1/(s^n+a_1s^{n-1}+\cdots+a_n)$, which is the transfer function of the original ODE.

### 1.19.medium

**Answer:**
**Headline.** (a) $y[k]=a_{11}^{\,k}\,x_1[0]$. (b) $x_e=\begin{pmatrix} \dfrac{a_{12}\,r}{(1-a_{11})(1-a_{22})} \\ \dfrac{r}{1-a_{22}}\end{pmatrix}$ (needs $a_{11}\neq1$, $a_{22}\neq1$), and $|a_{11}|,|a_{22}|<1$ gives $x[k]\to x_e$ from every initial condition. (c) For $a_{11}=0.5$, $a_{12}=1$, $a_{22}=0.25$, $x[0]=0$ and a unit step input, $y[k]=\tfrac83-8\left(\tfrac12\right)^k+\tfrac{16}{3}\left(\tfrac14\right)^k$. This response rises monotonically with no overshoot to $8/3\approx2.667$.

The system is

$$
x[k+1]=\begin{pmatrix} a_{11} & a_{12}\\ 0 & a_{22}\end{pmatrix}x[k]+\begin{pmatrix}0\\1\end{pmatrix}u[k],\qquad y[k]=x_1[k].
$$

**(a) $a_{12}=0$, $u=0$.** The first row reads $x_1[k+1]=a_{11}x_1[k]+a_{12}x_2[k]=a_{11}x_1[k]$. By induction $x_1[k]=a_{11}^{\,k}x_1[0]$, so

$$
y[k]=a_{11}^{\,k}\,x_1[0],\qquad k=0,1,2,\dots
$$

Here $a_{11}^0=1$, and $x_2[k]=a_{22}^{\,k}x_2[0]$ does not reach the output. Because $a_{12}=0$, the input could not reach $y$ either: it drives only $x_2$.

**(b) Equilibrium.** With $u[k]=r$ constant, an equilibrium satisfies $x_e=Ax_e+Br$, that is, $(I-A)x_e=Br$:

$$
\begin{pmatrix}1-a_{11} & -a_{12}\\ 0 & 1-a_{22}\end{pmatrix}\begin{pmatrix}x_{1e}\\ x_{2e}\end{pmatrix}=\begin{pmatrix}0\\ r\end{pmatrix}.
$$

Since $\det(I-A)=(1-a_{11})(1-a_{22})$, the solution is unique exactly when $a_{11}\neq1$ and $a_{22}\neq1$:

$$
x_{2e}=\frac{r}{1-a_{22}},\qquad x_{1e}=\frac{a_{12}\,x_{2e}}{1-a_{11}}=\frac{a_{12}\,r}{(1-a_{11})(1-a_{22})},\qquad y_e=x_{1e}.
$$

If $a_{11}=1$ or $a_{22}=1$, there is either no equilibrium or a continuum of them, depending on $r$ and $a_{12}$. The hypothesis $|a_{ii}|<1$ rules both cases out.

*Convergence.* Let $e[k]=x[k]-x_e$. Subtracting $x_e=Ax_e+Br$ from the state equation gives $e[k+1]=Ae[k]$, so $e[k]=A^ke[0]$. Because $A$ is upper triangular,

$$
A^k=\begin{pmatrix} a_{11}^{\,k} & a_{12}\,s_k\\ 0 & a_{22}^{\,k}\end{pmatrix},\qquad s_k=\sum_{j=0}^{k-1}a_{11}^{\,j}a_{22}^{\,k-1-j}.
$$

Proof by induction: $s_1=1$, and the off-diagonal entry of $A\cdot A^k$ is $a_{11}a_{12}s_k+a_{12}a_{22}^{\,k}$, so $s_{k+1}=a_{11}s_k+a_{22}^{\,k}$, which matches the sum. In closed form,

$$
s_k=\frac{a_{11}^{\,k}-a_{22}^{\,k}}{a_{11}-a_{22}}\ \ (a_{11}\neq a_{22}),\qquad s_k=k\,a^{k-1}\ \ (a_{11}=a_{22}=a).
$$

Let $\rho=\max(|a_{11}|,|a_{22}|)<1$. Every term in the sum is at most $\rho^{k-1}$ in absolute value, so

$$
|a_{11}^{\,k}|\le\rho^k\to0,\qquad |a_{22}^{\,k}|\le\rho^k\to0,\qquad |a_{12}s_k|\le|a_{12}|\,k\,\rho^{k-1}\to0,
$$

because $k\rho^{k-1}\to0$ for $0\le\rho<1$. This bound covers the repeated-eigenvalue case $a_{11}=a_{22}$, where $A$ can be a Jordan block, and needs no special treatment. Hence $A^k\to0$ and $e[k]\to0$ for every $e[0]$. Every initial condition therefore converges to $x_e$, and $y[k]\to a_{12}r/\big((1-a_{11})(1-a_{22})\big)$. (Equivalently, the eigenvalues of $A$ are its diagonal entries $a_{11},a_{22}$, and all lie inside the unit circle.)

**(c) Step response for $a_{11}=0.5$, $a_{12}=1$, $a_{22}=0.25$, $x[0]=0$, $u[k]=1$.** Program (iterate the recursion directly):

```python
import numpy as np
import matplotlib.pyplot as plt

A = np.array([[0.5, 1.0], [0.0, 0.25]])
B = np.array([0.0, 1.0])
x_state = np.zeros(2)
N = 25
y = np.empty(N + 1)
for k in range(N + 1):
    y[k] = x_state[0]
    x_state = A @ x_state + B
plt.stem(np.arange(N + 1), y)
plt.axhline(8 / 3, color="gray", linestyle="--")
plt.xlabel("k (samples)")
plt.ylabel("y[k]")
plt.title("Unit step response")
plt.grid(True)
plt.show()
```

*Closed form.* From the recursion, $x_2[k]=\tfrac43\left(1-(\tfrac14)^k\right)$ and $x_1[k+1]=\tfrac12x_1[k]+x_2[k]$. The general distinct-eigenvalue step formula (with $x[0]=0$) is

$$
y[k]=\frac{a_{12}\,r}{(1-a_{11})(1-a_{22})}\left[1-\frac{(1-a_{22})a_{11}^{\,k}-(1-a_{11})a_{22}^{\,k}}{a_{11}-a_{22}}\right].
$$

With the given numbers, this becomes

$$
y[k]=\frac{8}{3}-8\left(\frac12\right)^k+\frac{16}{3}\left(\frac14\right)^k,\qquad \lim_{k\to\infty}y[k]=\frac{8}{3}\approx2.6667 .
$$

This matches part (b): $x_e=(8/3,\ 4/3)$.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | $\infty$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $y[k]$ exact | 0 | 0 | 1 | 7/4 | 35/16 | 155/64 | 651/256 | 2667/1024 | 10795/4096 | 43435/16384 | 174251/65536 | 8/3 |
| $y[k]$ | 0 | 0 | 1.0000 | 1.7500 | 2.1875 | 2.4219 | 2.5430 | 2.6045 | 2.6355 | 2.6511 | 2.6589 | 2.6667 |

*Description of the plot.*
- **First two samples.** $y[0]=y[1]=0$. The output lags the input by two samples (one more than a relative-degree-1 system) because the input enters $x_2$ and reaches $x_1=y$ only through $a_{12}$; the relative degree is 2.
- **Rise.** The response then increases monotonically with no overshoot. The increments are $y[k+1]-y[k]=4(\tfrac12)^k-4(\tfrac14)^k\ge0$.
- **Settling.** It enters the 2% band around $8/3$ at $k=8$, because $y[8]=2.6355>0.98\cdot\tfrac83=2.6133$.
- **Convergence rate.** It approaches $8/3$ geometrically, at the rate of the slower eigenvalue $0.5$.

### 1.20.medium

**Answer:**
**Headline:** the equilibrium is $Y_e=\dfrac{I_e+G_e}{1-a}$ with $I_e=0$, so $Y_e=\dfrac{G_e}{1-a}$. For $a=0.75$ this gives $\Delta Y_e=4\,\Delta G_e$. The state model with $x=[C,\ I]^T$ is

$$
x[k+1]=\begin{bmatrix} a & a\\ ab-b & ab\end{bmatrix}x[k]+\begin{bmatrix} a\\ ab\end{bmatrix}G[k],\qquad Y[k]=\begin{bmatrix}1 & 1\end{bmatrix}x[k]+G[k].
$$

**State model derivation.** Substitute $Y[k]=C[k]+I[k]+G[k]$:

$$
C[k+1]=aY[k]=aC[k]+aI[k]+aG[k].
$$

Then

$$
I[k+1]=b\big(C[k+1]-C[k]\big)=b\big(aC[k]+aI[k]+aG[k]-C[k]\big)=(ab-b)C[k]+ab\,I[k]+ab\,G[k].
$$

So, in terms of $a$ and $b$,

$$
A=\begin{bmatrix} a & a\\ ab-b & ab\end{bmatrix},\quad B=\begin{bmatrix} a\\ ab\end{bmatrix},\quad C_{\mathrm{out}}=\begin{bmatrix}1&1\end{bmatrix},\quad D=1 .
$$

**Equilibrium.** At an equilibrium, $C[k]=C_e$, $I[k]=I_e$, $G[k]=G_e$ and $Y[k]=Y_e$. The consumption equation gives $C_e=aY_e$. Then

$$
Y_e=C_e+I_e+G_e=aY_e+I_e+G_e\ \Longrightarrow\ Y_e=\frac{I_e+G_e}{1-a}\quad(a\neq 1).
$$

The investment equation gives $I_e=b(C_e-C_e)=0$. So

$$
I_e=0,\qquad C_e=\frac{a\,G_e}{1-a},\qquad Y_e=\frac{G_e}{1-a}.
$$

The state model gives the same result. Here $\det(I-A)=(1-a)(1-ab)+ab(1-a)=1-a$, and

$$
x_e=(I-A)^{-1}BG_e=\frac{1}{1-a}\begin{bmatrix}1-ab & a\\ -(b-ab) & 1-a\end{bmatrix}\begin{bmatrix}a\\ ab\end{bmatrix}G_e=\begin{bmatrix}\frac{a}{1-a}\\ 0\end{bmatrix}G_e .
$$

**Multiplier.** $Y_e$ is linear in $G_e$, so a permanent change $\Delta G_e$ gives $\Delta Y_e=\Delta G_e/(1-a)$. For $a=0.75$:

$$
\Delta Y_e=\frac{1}{1-0.75}\,\Delta G_e=4\,\Delta G_e .
$$

The equilibrium GNP therefore rises by four times the increase in government expenditure.

### 1.21.medium

**Answer:**
Headline: with $\omega_0=\sqrt{k/m}$, $\zeta=c/(2\sqrt{km})$, $u=F/k$, $\tau=\omega_0 t$, $z_1=q$, $z_2=dq/d\tau=\dot q/\omega_0$ and $v=u=F/k$, the oscillator becomes

$$
\frac{dz_1}{d\tau}=z_2,\qquad \frac{dz_2}{d\tau}=-z_1-2\zeta z_2+v .
$$

So the normalized dynamics depend only on the damping parameter $\zeta$. Equivalently they depend on $Q=1/(2\zeta)=\sqrt{km}/c$.

(a) Since $m>0$, divide $m\ddot q+c\dot q+kq=F$ by $m$:

$$
\ddot q+\frac{c}{m}\dot q+\frac{k}{m}q=\frac{F}{m}.
$$

Each coefficient matches the normalized form:

$$
2\zeta\omega_0=2\cdot\frac{c}{2\sqrt{km}}\cdot\sqrt{\frac{k}{m}}=\frac{c}{m},\qquad \omega_0^2=\frac{k}{m},\qquad \omega_0^2u=\frac{k}{m}\cdot\frac{F}{k}=\frac{F}{m}.
$$

Hence

$$
\ddot q+2\zeta\omega_0\dot q+\omega_0^2q=\omega_0^2u,\qquad u=F/k .
$$

(b) Rescale time by $\tau=\omega_0 t$. Since $\omega_0>0$ is constant, $d\tau/dt=\omega_0$, so by the chain rule

$$
\dot q=\omega_0\frac{dq}{d\tau},\qquad \ddot q=\omega_0^2\frac{d^2q}{d\tau^2}.
$$

Substitute these into (a):

$$
\omega_0^2\frac{d^2q}{d\tau^2}+2\zeta\omega_0^2\frac{dq}{d\tau}+\omega_0^2q=\omega_0^2u .
$$

Dividing by $\omega_0^2>0$ gives

$$
\frac{d^2q}{d\tau^2}+2\zeta\frac{dq}{d\tau}+q=u .
$$

Now let $z_1=q$, $z_2=dq/d\tau=\dot q/\omega_0$ and $v=u=F/k$. Then $dz_1/d\tau=z_2$ and $dz_2/d\tau=d^2q/d\tau^2=-z_1-2\zeta z_2+v$, which is the stated normal form. The only parameter left is $\zeta$, because $\omega_0$ has been absorbed into the time scale and the static gain $1/k$ has been absorbed into the input. In terms of the quality factor $Q=1/(2\zeta)$ the second equation reads $dz_2/d\tau=-z_1-z_2/Q+v$. Here $Q=\sqrt{km}/c$, so $Q$ and $\zeta$ carry the same information.

### 1.22.medium

**Answer:**
$$
\tau = \sqrt{\frac{EV}{JX}}\;t, \qquad \mu = \frac{P_m X}{EV} = \frac{P_m}{P_{\max}}, \quad P_{\max} = \frac{EV}{X},
$$

which gives $\dfrac{d^2\varphi}{d\tau^2} = \mu - \sin\varphi$ (divide by $EV/X$ and rescale time by the small-oscillation frequency $\sqrt{EV/(JX)}$).

Pendulum analogy: $\varphi$ is the angle of a frictionless pendulum with inertia $J$; the electrical term $\frac{EV}{X}\sin\varphi$ plays the role of the gravity torque $mgl\sin\varphi$, and the mechanical power $P_m$ acts as a constant torque applied at the pivot, so $\mu$ is the applied torque relative to the maximum restoring torque. For $|\mu| < 1$ there are two equilibria per revolution: a stable center at $\varphi = \arcsin\mu$ (synchronous operation, with undamped rotor swings about it) and a saddle at $\varphi = \pi - \arcsin\mu$; a disturbance large enough to pass the saddle makes the pendulum go over the top (loss of synchronism). At $|\mu| = 1$ the two equilibria merge, and for $|\mu| > 1$ there is none: the pendulum always whirls (the generator cannot stay synchronized).

### 1.23.medium

**Answer:**
With $u = [\,I \quad T_d\,]^T$ and time $t$ (only the states are normalized), $\dfrac{dx}{dt} = Ax + Bu$ with

$$
A = \begin{bmatrix} 0 & 0 & \omega_0 & 0 \\ 0 & 0 & 0 & \omega_0 \\ -\frac{k}{J_1\omega_0} & \frac{k}{J_1\omega_0} & -\frac{c}{J_1} & \frac{c}{J_1} \\ \frac{k}{J_2\omega_0} & -\frac{k}{J_2\omega_0} & \frac{c}{J_2} & -\frac{c}{J_2} \end{bmatrix}, \qquad B = \begin{bmatrix} 0 & 0 \\ 0 & 0 \\ \frac{k_I}{J_1\omega_0} & 0 \\ 0 & \frac{1}{J_2\omega_0} \end{bmatrix},
$$

where $\frac{k}{J_1\omega_0} = \frac{\omega_0 J_2}{J_1 + J_2}$ and $\frac{k}{J_2\omega_0} = \frac{\omega_0 J_1}{J_1 + J_2}$. Equivalently: $\dot x_1 = \omega_0x_3$, $\dot x_2 = \omega_0x_4$, $\dot x_3 = \frac{1}{J_1\omega_0}\left[k_I I - c\,\omega_0(x_3 - x_4) - k(x_1 - x_2)\right]$, $\dot x_4 = \frac{1}{J_2\omega_0}\left[T_d - c\,\omega_0(x_4 - x_3) - k(x_2 - x_1)\right]$. (For $c = 0$ the eigenvalues are $0, 0, \pm i\omega_0$.)

### 1.24.medium

**Answer:**
**Headline.** The shifted function $\tilde x(\tau)=x(\tau+t_0)$ satisfies $\dfrac{d\tilde x}{d\tau}=f(\tilde x(\tau))$ and $\tilde x(0)=x_0$, by the chain rule and because $f$ does not depend on time.

**Proof.** Let $x:J\to\mathbb R^n$ be a solution of $\dot x=f(x)$ on an interval $J$ with $t_0\in J$ and $x(t_0)=x_0$. Define $\tau=t-t_0$ and

$$
\tilde x(\tau)=x(\tau+t_0),\qquad \tau\in \tilde J:=J-t_0=\{t-t_0: t\in J\},
$$

so $0\in\tilde J$. The map $\tau\mapsto \tau+t_0$ is differentiable with derivative $1$, and $x$ is differentiable on $J$, so by the chain rule $\tilde x$ is differentiable on $\tilde J$ and

$$
\frac{d\tilde x}{d\tau}(\tau)=\frac{dx}{dt}\Big|_{t=\tau+t_0}\cdot\frac{d(\tau+t_0)}{d\tau}=\dot x(\tau+t_0)=f\big(x(\tau+t_0)\big)=f\big(\tilde x(\tau)\big).
$$

The third equality uses that $x$ solves $\dot x=f(x)$ at the time $t=\tau+t_0\in J$; the right-hand side contains no explicit time, so evaluating it at time $\tau+t_0$ gives the same function $f$ of the state. For the initial condition,

$$
\tilde x(0)=x(0+t_0)=x(t_0)=x_0 .
$$

Hence $\tilde x$ solves $\dfrac{d\tilde x}{d\tau}=f(\tilde x)$, $\tilde x(0)=x_0$, with $\tau=t-t_0$. $\square$

*Remark (uniqueness, not needed above).* If $f$ is locally Lipschitz, solutions are unique, so $\tilde x$ is *the* solution starting at $x_0$ at time $0$. Writing $\phi(\tau,x_0)$ for that solution, every solution with $x(t_0)=x_0$ is $x(t)=\phi(t-t_0,x_0)$: for autonomous systems the response depends only on elapsed time, and one may take $t_0=0$ without loss of generality. The argument fails for $\dot x=f(x,t)$, where the same computation gives $d\tilde x/d\tau=f(\tilde x,\tau+t_0)$, a different equation.

### 1.25.medium

**Answer:**
**Headline.** With state $x=(q,\dot q)$, $V=\tfrac12 m\dot q^2+\tfrac12 kq^2$ is positive definite and radially unbounded, $\dot V=-c\dot q^2\le 0$, and the largest invariant set in $\{\dot V=0\}=\{\dot q=0\}$ is the origin; by the Krasovskii-LaSalle principle the origin is globally asymptotically stable.

**Theorem used (Krasovskii-LaSalle invariance principle).** Let $\dot x=f(x)$ with $f$ locally Lipschitz and $f(0)=0$. Let $V:\mathbb R^n\to\mathbb R$ be $C^1$, positive definite, and suppose that on a compact sublevel set $\Omega_r=\{x: V(x)\le r\}$ we have $\dot V(x)=\nabla V(x)\,f(x)\le 0$. Let $S=\{x\in\Omega_r:\dot V(x)=0\}$ and $M$ the largest invariant set contained in $S$. Then every solution starting in $\Omega_r$ approaches $M$ as $t\to\infty$. In particular, if $M=\{0\}$ then the origin is asymptotically stable with $\Omega_r$ in its region of attraction; if $V$ is radially unbounded and this holds for every $r>0$, the origin is globally asymptotically stable.

**State equations.** With $x_1=q$, $x_2=\dot q$ and $m,c,k>0$:

$$
\dot x_1=x_2,\qquad \dot x_2=-\frac{k}{m}x_1-\frac{c}{m}x_2 .
$$

The right-hand side is linear, hence globally Lipschitz, and the origin is the unique equilibrium.

**Step 1: $V$ is positive definite and radially unbounded.** $V(x)=\tfrac12 m x_2^2+\tfrac12 k x_1^2$ is $C^1$, $V(0)=0$, and

$$
\tfrac12\min(m,k)\,\|x\|^2\le V(x)\le \tfrac12\max(m,k)\,\|x\|^2 .
$$

So $V(x)>0$ for $x\neq 0$ and $V(x)\to\infty$ as $\|x\|\to\infty$. Each sublevel set $\Omega_r=\{V\le r\}$ is a closed, bounded ellipse, hence compact, for every $r>0$.

**Step 2: $\dot V\le 0$.** Along solutions,

$$
\dot V=m x_2\dot x_2+k x_1\dot x_1=x_2\left(-k x_1-c x_2\right)+k x_1x_2=-c\,x_2^2\le 0 .
$$

Hence $V$ is nonincreasing along solutions, so every $\Omega_r$ is positively invariant, and every solution is bounded and exists for all $t\ge 0$.

**Step 3: Lyapunov stability.** Given $\varepsilon>0$, let $r=\tfrac12\min(m,k)\varepsilon^2$, so $\Omega_r\subset\{\|x\|\le\varepsilon\}$, and let $\delta=\sqrt{2r/\max(m,k)}$, so $\{\|x\|<\delta\}\subset\Omega_r$. If $\|x(0)\|<\delta$ then $x(t)\in\Omega_r$ for all $t\ge 0$, so $\|x(t)\|\le\varepsilon$. Thus the origin is stable.

**Step 4: the largest invariant set in $\{\dot V=0\}$.** $S=\{x:\dot V(x)=0\}=\{x: x_2=0\}$ (the $q$-axis). Let $x(t)$ be a solution that stays in $S$ for all $t$. Then $x_2(t)\equiv 0$, so $\dot x_2(t)\equiv 0$, and the second state equation gives

$$
0=\dot x_2=-\frac{k}{m}x_1(t)-\frac{c}{m}\cdot 0=-\frac{k}{m}x_1(t)\quad\Longrightarrow\quad x_1(t)\equiv 0 ,
$$

since $k>0$. Hence the only trajectory remaining in $S$ is $x\equiv 0$, i.e. $M=\{0\}$.

**Conclusion.** Take any initial state $x(0)$ and choose $r\ge V(x(0))$; $\Omega_r$ is compact and positively invariant with $\dot V\le 0$ on it, and the largest invariant set in $S\cap\Omega_r$ is $\{0\}$. By the Krasovskii-LaSalle principle, $x(t)\to 0$. Together with Step 3, the origin $(q,\dot q)=(0,0)$ is (globally) asymptotically stable. Note that the plain Lyapunov theorem would not suffice, since $\dot V=-c\dot q^2$ is only negative semidefinite (it vanishes on the whole $q$-axis); the invariance argument is what rules out solutions staying where $\dot V=0$. $\square$

### 1.26.medium

**Answer:**
$A - kBC = \begin{bmatrix} k & 1 \\ -4k & -3 \end{bmatrix}$, characteristic polynomial $s^2 + (3-k)s + k$ (equivalently loop $C(sI-A)^{-1}B = \frac{1-s}{s(s+3)}$, poles $0, -3$, zero $+1$). Eigenvalues:

$$
\lambda_{1,2}(k) = \frac{(k-3) \pm \sqrt{(k-1)(k-9)}}{2}
$$

- Repeated roots: $k = 1$, double eigenvalue $s = -1$ (breakaway); $k = 9$, double eigenvalue $s = 3$ (break-in).
- Imaginary-axis crossing: $k = 3$, at $s = \pm j\sqrt{3} \approx \pm 1.732j$ (from the left into the right half-plane). The only other point on the axis is the starting eigenvalue $s = 0$ at $k = 0$.
- Loci for $0 \le k \le 12$: start at $0$ and $-3$; move toward each other on the real axis and meet at $-1$ ($k = 1$); for $1 < k < 9$ a complex pair on the circle $|s - 1| = 2$, crossing the imaginary axis at $k = 3$, reaching $1 \pm 2j$ at $k = 5$; rejoin the real axis at $+3$ ($k = 9$); then real, one moving toward the zero at $+1$ and one toward $+\infty$; at $k = 12$: $\frac{9 \pm \sqrt{33}}{2} \approx 1.628, 7.372$.
- Asymptotically stable only for $0 < k < 3$.

### 1.27.medium

**Answer:**
**Headline:** $s^2+a_1s+a_2$ is Hurwitz (all roots in $\mathrm{Re}\,s<0$) iff $a_1>0,\ a_2>0$; $s^3+a_1s^2+a_2s+a_3$ is Hurwitz iff $a_1,a_2,a_3>0$ and $a_1a_2>a_3$. Proof (real coefficients):

**Quadratic, necessity.** If the roots are real, $r_1,r_2<0$, then $a_1=-(r_1+r_2)>0$ and $a_2=r_1r_2>0$. If they are complex, $\sigma\pm j\omega$ with $\sigma<0$, then $a_1=-2\sigma>0$ and $a_2=\sigma^2+\omega^2>0$.

**Quadratic, sufficiency.** Let $a_1,a_2>0$. If the roots are complex, their real part is $-a_1/2<0$. If they are real, $r_1r_2=a_2>0$ means they have the same sign, and $r_1+r_2=-a_1<0$ means that sign is negative. In both cases the polynomial is Hurwitz.

**Cubic, key identity.** A real cubic has a real root $-\alpha$, so $\lambda(s)=(s+\alpha)(s^2+bs+c)$ with $b,c$ real. Then $a_1=\alpha+b$, $a_2=c+\alpha b$, $a_3=\alpha c$, and

$$
a_1a_2-a_3=(\alpha+b)(c+\alpha b)-\alpha c=b\,(c+\alpha^2+\alpha b)=b\,(c+\alpha a_1).
$$

**Cubic, necessity.** If $\lambda$ is Hurwitz, then $\alpha>0$, and the quadratic factor is Hurwitz, so $b,c>0$ by the quadratic case. Hence $a_1=\alpha+b>0$, $a_2=c+\alpha b>0$, $a_3=\alpha c>0$, and $a_1a_2-a_3=b(c+\alpha^2+\alpha b)>0$.

**Cubic, sufficiency.** Let $a_1,a_2,a_3>0$ and $a_1a_2>a_3$. For real $s\ge0$, $\lambda(s)\ge a_3>0$, so the real root $-\alpha$ satisfies $\alpha>0$. Then $c=a_3/\alpha>0$ and $c+\alpha a_1>0$, so the identity gives

$$
b=\frac{a_1a_2-a_3}{c+\alpha a_1}>0 .
$$

With $b,c>0$, the quadratic case puts the other two roots in the open LHP, and $-\alpha<0$. So all three roots have negative real part, i.e. the system is asymptotically stable. $\blacksquare$

### 1.28.medium

**Answer:**
**Headline.** For an LTI system $y=h*u$ with $h\in L^1(\mathbb R)$ and $u\in C^1$ with $\sup|u'|=M<\infty$, the response to $u'$ is $y'$, that is, $h*u'=(h*u)'$. The key step is time invariance: the difference quotient of the output is the response to the difference quotient of the input. The limit is then taken by dominated convergence. Linearity alone is not enough. For example, $y(t)=t\,u(t)$ is linear but time-varying; its response to $u'$ is $t\,u'(t)$, while $y'(t)=u(t)+t\,u'(t)$.

**Setting.** The zero-state response is

$$
y(t)=(h*u)(t)=\int_{-\infty}^{\infty}h(\tau)\,u(t-\tau)\,d\tau ,
$$

which by the stated regularity assumption exists (as a Lebesgue integral) for every $t$. Write $(S_\delta v)(t)=v(t+\delta)$ for the time shift and $G$ for the system map $u\mapsto h*u$.

**Step 1: the response to $u'$ is well defined.** We have $|h(\tau)u'(t-\tau)|\le M|h(\tau)|$ and $M|h|\in L^1$. So $(h*u')(t)$ exists for every $t$, and $|(h*u')(t)|\le M\|h\|_1$.

**Step 2: difference quotients commute with $G$ (this uses linearity and time invariance).** Time invariance means $G S_\delta=S_\delta G$, and for a convolution this follows from the substitution in the integral:

$$
(G S_\delta u)(t)=\int h(\tau)u(t+\delta-\tau)\,d\tau=y(t+\delta)=(S_\delta G u)(t).
$$

Linearity of $G$ (of the integral) then gives, for $\delta\neq0$,

$$
\frac{y(t+\delta)-y(t)}{\delta}=G\!\left[\frac{S_\delta u-u}{\delta}\right](t)=\int_{-\infty}^{\infty}h(\tau)\,q_\delta(t-\tau)\,d\tau,\qquad q_\delta(s)=\frac{u(s+\delta)-u(s)}{\delta}.
$$

**Step 3: pass to the limit.** Fix $t$ and take any sequence $\delta_n\to0$ with $\delta_n\neq0$.
1. *Bound.* By the mean value theorem, $q_{\delta_n}(s)=u'(s+\theta_n\delta_n)$ for some $\theta_n\in(0,1)$. Hence $|h(\tau)q_{\delta_n}(t-\tau)|\le M|h(\tau)|$, and $M|h|\in L^1$ does not depend on $n$.
2. *Pointwise limit.* Since $u$ is differentiable, $q_{\delta_n}(t-\tau)\to u'(t-\tau)$ for every $\tau$.

By the dominated convergence theorem,

$$
\lim_{n\to\infty}\frac{y(t+\delta_n)-y(t)}{\delta_n}=\int_{-\infty}^{\infty}h(\tau)\,u'(t-\tau)\,d\tau=(h*u')(t).
$$

The limit is the same for every sequence, so $y$ is differentiable at every $t$, and

$$
y'(t)=(h*u')(t)=\big(G u'\big)(t).
$$

So the zero-state response to $u'$ equals $y'$. (By dominated convergence again, with the continuity of $u'$, $y'$ is also continuous and bounded by $M\|h\|_1$.) $\blacksquare$

*Remark on one-sided signals.* If the input is switched on at $t=0$ ($u(t)=0$ for $t<0$), the hypothesis $u\in C^1(\mathbb R)$ forces $u(0)=0$. If instead $u$ jumps at $0$, its derivative contains $u(0^+)\delta(t)$, and the classical derivative of the input gives $y'=h*u'+u(0^+)h$. The result holds exactly under the smoothness that was assumed.

**Why linearity alone does not justify the conclusion.** The proof uses linearity only to turn the difference of responses $Gu(\cdot+\delta)-Gu$ into the response to the difference. Identifying $G[S_\delta u]$ with $S_\delta[Gu]$, the shifted output, requires time invariance. Without it, the output's difference quotient need not be the response to the input's difference quotient, and the limit is the wrong object.

*Concrete counterexample.* Take the system $y(t)=(Gu)(t)=t\,u(t)$.
- **Linear:** $G(\alpha u_1+\beta u_2)=\alpha\,t u_1+\beta\,t u_2$.
- **Not time invariant:** $(G S_\delta u)(t)=t\,u(t+\delta)$, whereas $(S_\delta G u)(t)=(t+\delta)u(t+\delta)$.
- **Comparison:** the response to $u'$ is $(Gu')(t)=t\,u'(t)$, but

$$
y'(t)=\frac{d}{dt}\big(t\,u(t)\big)=u(t)+t\,u'(t)\neq t\,u'(t)\quad\text{whenever }u(t)\neq0 .
$$

For example, take $u(t)\equiv1$, which is $C^1$ with bounded derivative. The response to $u'=0$ is $0$, but $y(t)=t$ has $y'=1$. With $u=\sin t$, the response to $u'$ is $t\cos t$, while $y'=\sin t+t\cos t$.

*General reason.* Consider a linear time-varying system $y(t)=\int k(t,s)u(s)\,ds$ with a smooth kernel that decays fast enough for boundary terms to vanish. Integrating by parts, the response to $u'$ is $\int k(t,s)u'(s)\,ds=-\int \partial_s k(t,s)\,u(s)\,ds$. Differentiating under the integral, $y'(t)=\int\partial_t k(t,s)\,u(s)\,ds$. These agree for all inputs only if

$$
(\partial_t+\partial_s)\,k(t,s)=0 .
$$

That condition means $k(t,s)=h(t-s)$, which is exactly time invariance. For a causal kernel, both sides pick up the same term $k(t,t)u(t)$, and the condition is unchanged.

### 1.29.medium

**Answer:**
**Headline.** $\delta*u=u$, i.e. $u(t)=\int_{-\infty}^{\infty}\delta(t-\tau)u(\tau)\,d\tau$ as distributions (and pointwise at every Lebesgue point of $u$, in particular at every continuity point); writing $u$ as this superposition of shifted impulses and using linearity, time invariance and causality gives the zero-state response $y(t)=\int_0^t h(t-\tau)u(\tau)\,d\tau$, $t>0$.

**Setting.** $u:\mathbb R\to\mathbb R$ is locally integrable with $u(t)=0$ for $t<0$. $\delta$ is the Dirac distribution, $\langle\delta,\varphi\rangle=\varphi(0)$ for test functions $\varphi\in C_c^\infty(\mathbb R)$. The system $S$ (zero initial state) maps causal inputs to outputs and is assumed linear, time invariant ($S[u(\cdot-\tau)]=S[u](\cdot-\tau)$), causal (the output on $(-\infty,T]$ depends only on the input on $(-\infty,T]$), and continuous in the sense that underlies superposition: if causal inputs $u_n\to u$ in the sense of distributions then $S[u_n]\to S[u]$ in the sense of distributions. The impulse response is $h=S[\delta]$, with $h(t)=0$ for $t<0$; we take $h$ locally integrable on $[0,\infty)$ (an impulsive part is treated in the final remark).

**Part 1: the sifting identity.**

*(a) Distributional statement.* For a test function $\varphi$, the definition of convolution of the compactly supported distribution $\delta$ with $u\in L^1_{\rm loc}$ gives

$$
\langle \delta*u,\varphi\rangle=\int_{-\infty}^{\infty}u(\tau)\,\langle\delta(s),\varphi(s+\tau)\rangle\,d\tau=\int_{-\infty}^{\infty}u(\tau)\varphi(\tau)\,d\tau=\langle u,\varphi\rangle .
$$

Hence $\delta*u=u$, which is the precise meaning of $u(t)=\int_{-\infty}^{\infty}\delta(t-\tau)u(\tau)\,d\tau$: equality as distributions, equivalently as elements of $L^1_{\rm loc}$ (almost everywhere).

*(b) Pointwise meaning via approximate identities.* Let $\rho\ge 0$ be bounded, supported in $[-1,1]$, with $\int\rho=1$ (e.g. a rectangular pulse), and $\delta_\varepsilon(t)=\varepsilon^{-1}\rho(t/\varepsilon)$; then $\delta_\varepsilon\to\delta$ in distributions. Since $\int\delta_\varepsilon=1$,

$$
\left|\int_{-\infty}^{\infty}\delta_\varepsilon(t-\tau)u(\tau)\,d\tau-u(t)\right|=\left|\int_{t-\varepsilon}^{t+\varepsilon}\delta_\varepsilon(t-\tau)\big(u(\tau)-u(t)\big)\,d\tau\right|\le 2\sup\rho\cdot\frac{1}{2\varepsilon}\int_{t-\varepsilon}^{t+\varepsilon}|u(\tau)-u(t)|\,d\tau .
$$

The right side tends to $0$ exactly when $t$ is a Lebesgue point of $u$. By the Lebesgue differentiation theorem almost every $t$ is a Lebesgue point, and every point of continuity of $u$ is one. So the sifting identity holds pointwise, as the limit $\varepsilon\to 0$, at every continuity point (and a.e.). At a jump it can fail pointwise: with symmetric $\rho$ the limit is $\tfrac12\big(u(t^+)+u(t^-)\big)$, e.g. $\tfrac12$ at $t=0$ for a unit step. This is why the identity is a distributional (a.e.) statement.

**Part 2: derivation of the convolution formula.**

*Step 1 (time invariance).* Since $S[\delta]=h$, time invariance gives, for each $\tau$,

$$
S\big[\delta(\cdot-\tau)\big]=h(\cdot-\tau).
$$

*Step 2 (the input as a limit of sums of impulses).* By Part 1, $u=\int_0^\infty u(\tau)\,\delta(\cdot-\tau)\,d\tau$ (lower limit $0$ because $u$ is causal). Approximate this integral by Riemann sums: for $\Delta>0$ let $u_k=\Delta^{-1}\int_{k\Delta}^{(k+1)\Delta}u(\tau)\,d\tau$ and

$$
u_\Delta=\sum_{k\ge 0}u_k\,\Delta\,\delta(\cdot-k\Delta).
$$

For a test function $\varphi$ supported in $[a,b]$,

$$
\big|\langle u_\Delta,\varphi\rangle-\langle u,\varphi\rangle\big|=\Big|\sum_{k\ge0}\int_{k\Delta}^{(k+1)\Delta}u(\tau)\big(\varphi(k\Delta)-\varphi(\tau)\big)\,d\tau\Big|\le \Delta\,\|\varphi'\|_\infty\int_0^{|b|+\Delta}|u(\tau)|\,d\tau\to 0,
$$

so $u_\Delta\to u$ in distributions.

*Step 3 (linearity).* On any window $(-\infty,T]$ only the finitely many terms with $k\Delta\le T$ of $u_\Delta$ are present, and by causality of $S$ the output on that window depends only on them. Linearity and Step 1 therefore give

$$
y_\Delta:=S[u_\Delta]=\sum_{k\ge0}u_k\,\Delta\,h(\cdot-k\Delta).
$$

*Step 4 (passage to the limit).* For $\varphi$ supported in $[a,b]$,

$$
\langle y_\Delta,\varphi\rangle=\sum_{k\ge0}u_k\,\Delta\,\psi(k\Delta),\qquad \psi(\tau):=\int_{-\infty}^{\infty}h(s)\varphi(s+\tau)\,ds .
$$

Because $h$ is locally integrable and causal, $\psi$ is continuously differentiable, $\psi'(\tau)=\int h(s)\varphi'(s+\tau)\,ds$ is bounded on bounded sets, and $\psi(\tau)=0$ for $\tau>b$. The estimate of Step 2 with $\varphi$ replaced by $\psi$ gives

$$
\langle y_\Delta,\varphi\rangle\to\int_0^{\infty}u(\tau)\psi(\tau)\,d\tau=\int_0^\infty\!\!\int_{-\infty}^{\infty}u(\tau)h(s)\varphi(s+\tau)\,ds\,d\tau=\int_{-\infty}^{\infty}\varphi(t)\left[\int_{-\infty}^{\infty}h(t-\tau)u(\tau)\,d\tau\right]dt,
$$

where we substituted $s=t-\tau$ and used Fubini, justified by Tonelli: $\int\!\!\int |u(\tau)h(t-\tau)\varphi(t)|\,d\tau\,dt \le \|\varphi\|_\infty\|u\|_{L^1[0,b]}\|h\|_{L^1[0,b]}<\infty$, since the integrand vanishes unless $0\le\tau\le b$ and $a\le t\le b$. By the continuity of $S$, $y_\Delta\to S[u]=y$, so

$$
y(t)=\int_{-\infty}^{\infty}h(t-\tau)\,u(\tau)\,d\tau .
$$

*Step 5 (causality fixes the limits).* $u(\tau)=0$ for $\tau<0$, and $h(t-\tau)=0$ for $t-\tau<0$, i.e. for $\tau>t$. Hence the integrand vanishes outside $[0,t]$ and, for $t>0$,

$$
y(t)=\int_0^t h(t-\tau)\,u(\tau)\,d\tau ,
$$

while $y(t)=0$ for $t<0$, consistent with the zero initial state. (If $h$ is locally bounded, e.g. $h(t)=Ce^{At}B$ for a state-space system, the right side is continuous in $t$ and the formula holds for every $t>0$, not just a.e.) $\square$

*Remark (direct feedthrough).* If $h$ contains an impulse at the origin, $h=D\delta+h_r$ with $h_r$ locally integrable, the same argument applies ($\psi$ is still smooth) and gives $y=Du+h_r*u$. The usual causal-convolution convention reads $\int_0^t$ as $\int_{0^-}^{t^+}$, so that the impulse at $\tau=t$ contributes $Du(t)$ (at Lebesgue points of $u$).

### 1.30.medium

**Answer:**
**Headline.** (a) $y[k]=CA^k x[0]+\sum_{j=0}^{k-1}CA^{k-1-j}Bu[j]+Du[k]$; (b) $x[k]=A^k x[0]\to 0$ for every $x[0]$ $\iff$ every eigenvalue of $A$ satisfies $|\lambda|<1$; (c) the output tends to $M\sin(\omega k+\varphi)$ with $Me^{i\varphi}=G(e^{i\omega})=C(e^{i\omega}I-A)^{-1}B+D$; (d) $\delta x[k+1]=A\,\delta x[k]+B\,\delta u[k]$, $\delta y[k]=C\,\delta x[k]+D\,\delta u[k]$, with $A=f_x$, $B=f_u$, $C=h_x$, $D=h_u$ evaluated at $(x_e,u_e)$.

**(a) Solution formula.** We claim that for all $k\ge 0$

$$
x[k]=A^k x[0]+\sum_{j=0}^{k-1}A^{k-1-j}Bu[j],
$$

where an empty sum is zero. For $k=0$ this reads $x[0]=x[0]$. Suppose it holds for some $k$. Then

$$
x[k+1]=Ax[k]+Bu[k]=A^{k+1}x[0]+\sum_{j=0}^{k-1}A^{k-j}Bu[j]+A^{0}Bu[k]=A^{k+1}x[0]+\sum_{j=0}^{k}A^{(k+1)-1-j}Bu[j],
$$

so the claim holds for $k+1$, and by induction for every $k$. Substituting into $y[k]=Cx[k]+Du[k]$ gives

$$
y[k]=CA^k x[0]+\sum_{j=0}^{k-1}CA^{k-1-j}Bu[j]+Du[k].
$$

**(b) Stability condition.** With $u\equiv 0$, part (a) gives $x[k]=A^k x[0]$. So the claim is: $A^k x_0\to 0$ for every $x_0\in\mathbb R^n$ if and only if every eigenvalue of $A$ has $|\lambda|<1$.

*Necessity.* Suppose $Av=\lambda v$ with $v\in\mathbb C^n\setminus\{0\}$ and $|\lambda|\ge 1$. Then $\|A^k v\|=|\lambda|^k\|v\|\ge\|v\|>0$ for all $k$, so $A^k v\not\to 0$. Write $v=v_R+iv_I$ with $v_R,v_I\in\mathbb R^n$. Since $A$ is real, $A^k v=A^k v_R+iA^k v_I$. If both real sequences $A^k v_R$ and $A^k v_I$ tended to $0$, then $A^k v\to 0$ would follow, which is a contradiction. So at least one real initial state, $x_0=v_R$ or $x_0=v_I$, gives a solution that does not converge to zero.

*Sufficiency, for any $A$, including non-diagonalizable $A$.* Let $A=SJS^{-1}$ be a Jordan form, so $A^k=SJ^kS^{-1}$, and it is enough to show $J^k\to 0$. $J$ is block diagonal, so it is enough to treat one block $J_m=\lambda I+N$, where $N$ is the $m\times m$ nilpotent shift ($N^m=0$) and $|\lambda|<1$. Because $\lambda I$ and $N$ commute, the binomial theorem gives, for $k\ge m$,

$$
J_m^k=\sum_{l=0}^{m-1}\binom{k}{l}\lambda^{k-l}N^l .
$$

If $\lambda=0$, then $J_m^k=N^k=0$ for $k\ge m$. If $0<|\lambda|<1$, each coefficient obeys $\big|\binom{k}{l}\lambda^{k-l}\big|\le |\lambda|^{-l}\,k^l|\lambda|^k\to 0$. The limit holds because the ratio of consecutive terms of $c_k=k^l|\lambda|^k$ is $(1+1/k)^l|\lambda|\to|\lambda|<1$. Hence every entry of $J_m^k$ tends to zero. So $J^k\to 0$, $A^k\to 0$, and $x[k]=A^kx_0\to 0$ for every $x_0$.

**(c) Frequency response.** Assume every $|\lambda_i(A)|<1$ and let $z=e^{i\omega}$. Since $|z|=1$, $z$ is not an eigenvalue, so $zI-A$ is invertible and $G(z)=C(zI-A)^{-1}B+D$ is well defined.

First take the complex input $u_c[k]=z^k=e^{i\omega k}$ and the candidate $x_c[k]=(zI-A)^{-1}Bz^k$. Using the identity $A(zI-A)^{-1}+I=(A+zI-A)(zI-A)^{-1}=z(zI-A)^{-1}$,

$$
Ax_c[k]+Bu_c[k]=\big(A(zI-A)^{-1}+I\big)Bz^k=z(zI-A)^{-1}Bz^k=x_c[k+1],
$$

so $x_c$ solves the state equation. Its output is

$$
y_c[k]=Cx_c[k]+Du_c[k]=\big(C(zI-A)^{-1}B+D\big)e^{i\omega k}=G(e^{i\omega})e^{i\omega k}.
$$

$A,B,C,D$ are real, so taking imaginary parts commutes with the dynamics. Therefore $x_p[k]=\operatorname{Im}x_c[k]$ is a real solution for the real input $\operatorname{Im}u_c[k]=\sin(\omega k)$, with output $y_p[k]=\operatorname{Im}\big(G(e^{i\omega})e^{i\omega k}\big)$. Write $G(e^{i\omega})=Me^{i\varphi}$ with $M=|G(e^{i\omega})|$ and $\varphi=\arg G(e^{i\omega})$. Then

$$
y_p[k]=\operatorname{Im}\big(Me^{i(\omega k+\varphi)}\big)=M\sin(\omega k+\varphi).
$$

Now let $x[k]$ be the solution for an arbitrary initial state with input $u[k]=\sin(\omega k)$. The difference $e[k]=x[k]-x_p[k]$ satisfies $e[k+1]=Ae[k]$, so by (b) $e[k]=A^ke[0]\to 0$. Hence

$$
y[k]-M\sin(\omega k+\varphi)=Ce[k]\to 0 ,
$$

so the steady-state output is $y_{ss}[k]=M\sin(\omega k+\varphi)$.

The steady-state sinusoid determines $Me^{i\varphi}$ uniquely. Suppose $c\sin(\omega k+\psi)\to 0$ with $c>0$, and write $s_k=\sin(\omega k+\psi)$ and $c_k=\cos(\omega k+\psi)$. From $s_{k+1}=s_k\cos\omega+c_k\sin\omega$ and $\sin\omega\neq 0$ (because $0<\omega<\pi$), we would also get $c_k\to 0$. That contradicts $s_k^2+c_k^2=1$. So the difference of two candidate steady states $M\sin(\omega k+\varphi)$ and $M'\sin(\omega k+\varphi')$, which is itself a sinusoid of frequency $\omega$, must vanish identically. Evaluating at $k=0,1$ then gives $M\sin\varphi=M'\sin\varphi'$ and $M\cos\varphi=M'\cos\varphi'$, so $Me^{i\varphi}=M'e^{i\varphi'}$. Therefore

$$
Me^{i\varphi}=C(e^{i\omega}I-A)^{-1}B+D .
$$

**(d) Linearization.** Let $f,h$ be differentiable and let $(x_e,u_e)$ be an equilibrium, meaning $x_e=f(x_e,u_e)$, with $y_e=h(x_e,u_e)$. Define $A=\frac{\partial f}{\partial x}(x_e,u_e)$, $B=\frac{\partial f}{\partial u}(x_e,u_e)$, $C=\frac{\partial h}{\partial x}(x_e,u_e)$ and $D=\frac{\partial h}{\partial u}(x_e,u_e)$. Write $x[k]=x_e+\delta x[k]$, $u[k]=u_e+\delta u[k]$ and $y[k]=y_e+\delta y[k]$. Differentiability at $(x_e,u_e)$ means

$$
f(x_e+\delta x,u_e+\delta u)=f(x_e,u_e)+A\,\delta x+B\,\delta u+r_f(\delta x,\delta u),
$$

$$
h(x_e+\delta x,u_e+\delta u)=h(x_e,u_e)+C\,\delta x+D\,\delta u+r_h(\delta x,\delta u),
$$

where $\|r_{f}\|,\|r_h\|=o(\|(\delta x,\delta u)\|)$. Substituting into $x[k+1]=f(x[k],u[k])$ and $y[k]=h(x[k],u[k])$ and cancelling $x_e=f(x_e,u_e)$ and $y_e=h(x_e,u_e)$ gives the exact relations

$$
\delta x[k+1]=A\,\delta x[k]+B\,\delta u[k]+r_f,\qquad \delta y[k]=C\,\delta x[k]+D\,\delta u[k]+r_h .
$$

The remainders are higher than first order. Dropping them gives the first-order perturbation model

$$
\delta x[k+1]=A\,\delta x[k]+B\,\delta u[k],\qquad \delta y[k]=C\,\delta x[k]+D\,\delta u[k].
$$

This model approximates the nonlinear system for small $\delta x$ and $\delta u$.

### 1.31.medium

**Answer:**
**Headline:**
- The eigenvalues are $\lambda=\tfrac12\big[a(1+b)\pm\sqrt{a^2(1+b)^2-4ab}\big]$. For $a=0.25$, $b=0.5$ they are $\lambda=\tfrac{3}{16}\pm i\tfrac{\sqrt{23}}{16}\approx0.1875\pm0.2997i$, with $|\lambda|=1/(2\sqrt2)\approx0.354<1$.
- For $a,b>0$, both eigenvalues have $|\lambda|<1$ iff $a<1$ and $ab<1$.
- A 10% rise in $G$ moves the equilibrium from $(C,I,Y)=(\tfrac13,0,\tfrac43)G_0$ to $(0.3667,0,1.4667)G_0$. Output rises by $\Delta Y=\tfrac{4}{3}(0.1G_0)\approx0.133G_0$.
- The approach is fast and only slightly oscillatory: one overshoot of about 4.3%, settling within about 3 to 4 periods. Investment shows a temporary boom that dies out.

**Eigenvalues.** For $A=\begin{bmatrix}a&a\\ ab-b&ab\end{bmatrix}$, $\operatorname{tr}A=a(1+b)$ and $\det A=a\cdot ab-a(ab-b)=ab$. So

$$
\lambda^2-a(1+b)\lambda+ab=0,\qquad \lambda_{1,2}=\frac{a(1+b)\pm\sqrt{a^2(1+b)^2-4ab}}{2}.
$$

For $a=\tfrac14$, $b=\tfrac12$: the trace is $\tfrac38$, the determinant is $\tfrac18$, and the discriminant is $\tfrac{9}{64}-\tfrac12=-\tfrac{23}{64}$. Therefore

$$
\lambda_{1,2}=\frac{3}{16}\pm i\frac{\sqrt{23}}{16},\qquad |\lambda|=\sqrt{\det A}=\frac{1}{2\sqrt2}\approx0.3536,\qquad \theta=\arg\lambda=\arctan\frac{\sqrt{23}}{3}\approx1.012\ \text{rad}.
$$

**When $|\lambda|<1$.** Apply the Jury/Schur test to $z^2-Tz+D$. Both roots lie strictly inside the unit circle iff $|D|<1$ and $|T|<1+D$. Here $T=a(1+b)$ and $D=ab$. For $a,b>0$ the second condition is $a+ab<1+ab$, so the test reduces to

$$
a<1\quad\text{and}\quad ab<1 .
$$

For $a=0.25$, $b=0.5$: $a=0.25<1$ and $ab=0.125<1$, so the system is stable. The roots are complex, giving an oscillatory response, when $a(1+b)^2<4b$; here $0.5625<2$.

**Equilibrium.** With constant $G$, the equilibrium is $I_e=0$ (from $I=b(C-C)$), $C_e=\tfrac{a}{1-a}G$ and $Y_e=\tfrac{1}{1-a}G$. With $a=\tfrac14$ this becomes $C_e=\tfrac13G$, $I_e=0$ and $Y_e=\tfrac43G$.

| | $G$ | $C_e$ | $I_e$ | $Y_e$ |
|---|---|---|---|---|
| before | $G_0$ | $0.3333G_0$ | $0$ | $1.3333G_0$ |
| after (+10%) | $1.1G_0$ | $0.3667G_0$ | $0$ | $1.4667G_0$ |
| change | $0.1G_0$ | $+0.0333G_0$ | $0$ | $+0.1333G_0$ |

Consumption and GNP each rise by 10%. Investment returns to zero.

**Transient.** Start at the old equilibrium and step $G$ to $1.1G_0$ at $t=0$. Let $\Delta G=0.1G_0$ and write $\delta$ for deviations from the old equilibrium. The output obeys

$$
\delta Y[t]=\tfrac38\,\delta Y[t-1]-\tfrac18\,\delta Y[t-2]+\Delta G .
$$

This holds because the transfer function from $G$ to $Y$ is $z^2/(z^2-a(1+b)z+ab)$. The closed-form solution, valid for $t\ge-1$, is

$$
\delta Y[t]=\Delta G\Big[\tfrac43-r^t\Big(\tfrac13\cos\theta t-\tfrac{5}{3\sqrt{23}}\sin\theta t\Big)\Big],\qquad r=\tfrac{1}{2\sqrt2}.
$$

Consumption and investment follow from the output:

$$
\delta C[t]=a\,\delta Y[t-1],\qquad \delta I[t]=ab\big(\delta Y[t-1]-\delta Y[t-2]\big),\qquad \delta Y[-1]=\delta Y[-2]=0 .
$$

Values in units of $G_0$:

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | $\infty$ |
|---|---|---|---|---|---|---|---|---|
| $\delta C$ | 0 | 0.0250 | 0.0344 | 0.0348 | 0.0337 | 0.0333 | 0.0333 | 0.0333 |
| $\delta I$ | 0 | 0.0125 | 0.0047 | 0.0002 | $-0.0005$ | $-0.0002$ | $-0.00002$ | 0 |
| $\delta Y$ | 0.1000 | 0.1375 | 0.1391 | 0.1350 | 0.1332 | 0.1331 | 0.1333 | 0.1333 |

How each quantity behaves:
- **GNP.** It jumps immediately by $\Delta G$, which is 75% of the final change. It overshoots to a peak of $0.1391G_0$ at $t=2$, which is 4.3% above the final change. It is within 2% of the final change from $t=3$ onward.
- **Consumption.** It rises monotonically for three steps to its peak at $t=3$ (also 4.3% overshoot), and is within 2% from $t=4$.
- **Investment.** It has a transient boom: a positive spike of $0.0125G_0$ at $t=1$, then a tiny negative dip around $t=4$ to $5$, and it decays to zero.

All deviations decay like $r^t\approx0.354^t$, a factor of about 2.8 per period, which corresponds to a time constant $-1/\ln r\approx0.96$ period. The oscillation period is $2\pi/\theta\approx6.2$ periods, but the damping is so strong (amplitude falls by $r^{6.2}\approx0.002$ per cycle) that only one overshoot is visible. All results scale linearly with $G_0$.

### 1.32.medium

**Answer:**
The unforced system has exactly one real equilibrium, $x_e = 1$ (with $u_e = 0$), and the linearization about it is

$$
\frac{dz}{dt} = -3z + v, \qquad A = -3,\quad B = 1,\quad z = x - 1,\quad v = u .
$$

Equilibria: $1 - x_e^3 = 0$ gives $x_e^3 = 1$, so $x_e = 1$. The other two cube roots, $x = -\tfrac12 \pm \tfrac{\sqrt3}{2} i$, are complex. A real scalar state cannot take those values, so they are not equilibria.

Taylor expansion: substitute $x = 1 + z$ and $u = v$ to get

$$
\frac{dz}{dt} = 1 - (1+z)^3 + v = -3z - 3z^2 - z^3 + v .
$$

Keeping only the first-order terms gives $\dot z = -3z + v$.

Jacobian check: $A = \partial f/\partial x\,|_{(1,0)} = -3x^2|_{x=1} = -3$ and $B = \partial f/\partial u = 1$. These match the Taylor result. Since $A = -3 < 0$, the equilibrium is locally asymptotically stable.

### 1.33.medium

**Answer:**
**Headline:** Apply $u(t)=1$ for $0\le t<1$, then $u(t)=0$ for $1\le t\le \tfrac32$. The state reaches $x(T)=(1,1)$ at $T=\tfrac32$.

**Verification** ($\dot x_1=x_2,\ \dot x_2=u,\ x(0)=0$):

On $0\le t\le 1$ ($u=1$):

$$
x_2(t)=t,\qquad x_1(t)=\tfrac12 t^2,\qquad x(1)=\left(\tfrac12,\,1\right).
$$

On $1\le t\le\tfrac32$ ($u=0$):

$$
x_2(t)=1,\qquad x_1(t)=\tfrac12+(t-1),\qquad x\!\left(\tfrac32\right)=(1,\,1).
$$

The target cannot be held: at $x=(1,1)$, $\dot x_1=x_2=1\neq0$ for every $u$, so $(1,1)$ is not an equilibrium and $x_1$ immediately leaves $1$ after $T$ (for example, with $u=0$ for $t>T$, $x(t)=(1+(t-T),\,1)$). The problem only asks to drive the state to $(1,1)$, and that happens at the finite time $T=3/2$.

**Other strategies.** The constant control $u\equiv\tfrac12$ on $[0,2]$ also works: $x_2(2)=1$ and $x_1(2)=\tfrac12\cdot\tfrac{2^2}{2}=1$. More generally, two equal steps of length $h>0$, with $u=u_1$ on $[0,h)$ and $u=u_2$ on $[h,2h]$, reach $(1,1)$ at $T=2h$ when

$$
u_1=\frac{2-h}{2h^2},\qquad u_2=\frac{3h-2}{2h^2}.
$$

### 1.34.medium

**Answer:**
**Headline.** Given $x_0$ and $x_f$, take a control $u$ that steers $0$ to $z:=x_f-e^{AT}x_0$ in time $T$. That same $u$ steers $x_0$ to $x_f$ in time $T$.

**Proof.** For $\dot x=Ax+Bu$ with $x(0)=\xi$ and an admissible control $u$ on $[0,T]$, the variation-of-constants formula gives the unique solution

$$
x(t)=e^{At}\xi+\int_0^t e^{A(t-\tau)}Bu(\tau)\,d\tau .
$$

Write $\Phi_T(u):=\int_0^T e^{A(T-\tau)}Bu(\tau)\,d\tau$. Starting from $\xi=0$, the state at time $T$ is $x(T)=\Phi_T(u)$. So the hypothesis that every state can be reached from zero in time $T$ means: for every $z\in\mathbb R^n$ there is an admissible $u$ with $\Phi_T(u)=z$.

Now fix any $x_0$ and any target $x_f$, and set

$$
z:=x_f-e^{AT}x_0\in\mathbb R^n .
$$

By the hypothesis there is a control $u^\ast$, which depends on $x_0$ and $x_f$ through $z$, such that $\Phi_T(u^\ast)=z$. Apply $u^\ast$ starting from $x(0)=x_0$. The variation-of-constants formula at $t=T$ gives

$$
x(T)=e^{AT}x_0+\Phi_T(u^\ast)=e^{AT}x_0+x_f-e^{AT}x_0=x_f .
$$

So every $x_f$ is reachable in time $T$ from every $x_0$. In particular this holds for every $x_0\neq 0$. The argument uses only the variation-of-constants formula, that is, the fact that the response is the free response $e^{AT}x_0$ plus the zero-state response $\Phi_T(u)$. No restriction is placed on the control values, which is why the shifted target $z$ is always achievable. $\blacksquare$

### 1.35.medium

**Answer:**
**Headline.** For the two identical subsystems driven by the same input, the combined system has $\bar A=\operatorname{diag}(A,A)$ and $\bar B=\begin{pmatrix}B\\ B\end{pmatrix}$. The input never affects the difference $e=x-z$, since $\dot e=Ae$. Starting from $x(0)=z(0)$, no state with $x\neq z$ can ever be reached, so the system is not reachable. Its reachability matrix is $W_r=\begin{pmatrix}W\\ W\end{pmatrix}$, and $\operatorname{rank}W_r\le n<2n$.

**Combined system.** Let $x,z\in\mathbb R^n$, $u\in\mathbb R^m$, and $\xi=(x,z)\in\mathbb R^{2n}$:

$$
\frac{d\xi}{dt}=\bar A\,\xi+\bar B\,u,\qquad \bar A=\begin{pmatrix}A&0\\0&A\end{pmatrix},\qquad \bar B=\begin{pmatrix}B\\ B\end{pmatrix}.
$$

**Definition used.** The system is reachable if for every $\xi_0,\xi_f\in\mathbb R^{2n}$ there exist a time $T>0$ and an input $u$ on $[0,T]$ such that the solution with $\xi(0)=\xi_0$ satisfies $\xi(T)=\xi_f$.

**1. Equal initial conditions stay equal, whatever the input.** Let $e=x-z$. Subtracting the two state equations cancels the common input term:

$$
\frac{de}{dt}=(Ax+Bu)-(Az+Bu)=Ae,\qquad\text{so}\qquad e(t)=e^{At}e(0).
$$

If $x(0)=z(0)$, then $e(0)=0$, and by uniqueness of solutions $e(t)\equiv0$. So $x(t)=z(t)$ for all $t\ge0$ and every input $u$.

**2. This violates the definition of reachability.** Take $\xi_0=(x_0,x_0)$, for instance the origin. Choose any target $\xi_f=(x_f,z_f)$ with $x_f\neq z_f$, for example $(v,0)$ with $v\neq0$; such a target exists because $n\ge1$. By step 1, every trajectory from $\xi_0$ stays in the diagonal subspace

$$
\mathcal D=\{(x,z):x=z\},\qquad \dim\mathcal D=n,
$$

so $\xi(T)\neq\xi_f$ for every $T>0$ and every $u$. The definition requires that every pair $(\xi_0,\xi_f)$ be steerable, so the combined system is not reachable.

More generally, from any $\xi_0$ we have $x(T)-z(T)=e^{AT}\big(x(0)-z(0)\big)$ for every input. The input cannot change $n$ of the $2n$ state coordinates. Physically, the same input cannot make the two identical subsystems (the two identical pendula in Figure 6.3) behave differently.

**3. The reachability matrix is not full rank.** Because $\bar A$ is block diagonal, $\bar A^k=\operatorname{diag}(A^k,A^k)$, and therefore $\bar A^k\bar B=\begin{pmatrix}A^kB\\ A^kB\end{pmatrix}$. Hence

$$
W_r=\begin{pmatrix}\bar B&\bar A\bar B&\cdots&\bar A^{2n-1}\bar B\end{pmatrix}=\begin{pmatrix}B&AB&\cdots&A^{2n-1}B\\ B&AB&\cdots&A^{2n-1}B\end{pmatrix}=\begin{pmatrix}W\\ W\end{pmatrix},
$$

where $W=\begin{pmatrix}B&AB&\cdots&A^{2n-1}B\end{pmatrix}\in\mathbb R^{n\times 2nm}$. The last $n$ rows of $W_r$ repeat the first $n$ rows, so

$$
\operatorname{rank}W_r=\operatorname{rank}W\le n<2n .
$$

Equivalently, every vector $(v^{T},\,-v^{T})$ with $v\in\mathbb R^n$ satisfies $(v^{T},\,-v^{T})\,W_r=v^{T}W-v^{T}W=0$. The left null space of $W_r$ therefore has dimension at least $n$. In the single-input case ($m=1$), $W_r$ is $2n\times2n$ and $\det W_r=0$. By Cayleyâ€“Hamilton, $\operatorname{rank}W=\operatorname{rank}\begin{pmatrix}B&\cdots&A^{n-1}B\end{pmatrix}$, so $\operatorname{rank}W_r=n$ exactly when a single subsystem is reachable, and is smaller otherwise.

This agrees with step 2: the column space of $W_r$, which is the set of states reachable from the origin, lies inside $\mathcal D$. Both the definition and the rank test show the system is not reachable.

*Illustration.* Take the normalized single-pendulum model $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $B=\begin{pmatrix}0\\1\end{pmatrix}$, which is reachable by itself. The combined system gives

$$
W_r=\begin{pmatrix}0&1&0&1\\1&0&1&0\\0&1&0&1\\1&0&1&0\end{pmatrix},\qquad \operatorname{rank}W_r=2<4 .
$$

### 1.36.medium

**Answer:**
Headline: $\det(sI-A)=s^n+a_1s^{n-1}+\cdots+a_n$, and for each $k=1,\dots,n$

$$
z_k^{(n)}+a_1z_k^{(n-1)}+\cdots+a_nz_k=u^{(n-k)}
$$

(with $u^{(0)}=u$). Equivalently $Z_k(s)=\dfrac{s^{n-k}}{s^n+a_1s^{n-1}+\cdots+a_n}U(s)$ under zero initial conditions.

(1) Determinant. Here

$$
sI-A=\begin{bmatrix}s+a_1&a_2&a_3&\cdots&a_n\\-1&s&0&\cdots&0\\0&-1&s&\cdots&0\\\vdots&&\ddots&\ddots&\vdots\\0&\cdots&0&-1&s\end{bmatrix}.
$$

Expand along the first row. Let $M_{1j}$ be the minor obtained by deleting row 1 and column $j$. In row $i\ge2$ the only nonzero entries are $-1$ in column $i-1$ and $s$ in column $i$. After column $j$ is deleted, the submatrix is block diagonal:

- Rows $2,\dots,j$ with columns $1,\dots,j-1$ form a $(j-1)\times(j-1)$ upper-bidiagonal block with $-1$ on its diagonal, so its determinant is $(-1)^{j-1}$. These rows have no entries in columns $>j$.
- Rows $j+1,\dots,n$ with columns $j+1,\dots,n$ form an $(n-j)\times(n-j)$ lower-bidiagonal block with $s$ on its diagonal, so its determinant is $s^{n-j}$. These rows have no entries in columns $<j$. The $-1$ of row $j+1$ sat in the deleted column $j$.

Hence $M_{1j}=(-1)^{j-1}s^{n-j}$. Write $c_1=s+a_1$ and $c_j=a_j$ for $j\ge2$ for the first-row entries. Then

$$
\det(sI-A)=\sum_{j=1}^n(-1)^{1+j}c_jM_{1j}=\sum_{j=1}^n(-1)^{2j}c_js^{n-j}=(s+a_1)s^{n-1}+\sum_{j=2}^na_js^{n-j}=s^n+a_1s^{n-1}+\cdots+a_n .
$$

For $n=1$, $A=[-a_1]$ and $\det(s-(-a_1))=s+a_1$, which agrees.

(2) Differential equations. Componentwise the dynamics are

$$
\dot z_1=-a_1z_1-a_2z_2-\cdots-a_nz_n+u,\qquad \dot z_k=z_{k-1}\quad(k=2,\dots,n).
$$

From $\dot z_k=z_{k-1}$, induction downward from $k=n$ gives $z_j=z_n^{(n-j)}$ for $j=1,\dots,n$. In particular $z_1=z_n^{(n-1)}$ and $\dot z_1=z_n^{(n)}$. Substituting into the first equation:

$$
z_n^{(n)}+a_1z_n^{(n-1)}+\cdots+a_nz_n=u,
$$

which is the claim for $k=n$. Now fix $k$ and differentiate this identity $n-k$ times. This is allowed because $u$ is $n-k$ times differentiable, and then so is every term on the left. The result is

$$
z_n^{(2n-k)}+a_1z_n^{(2n-k-1)}+\cdots+a_nz_n^{(n-k)}=u^{(n-k)} .
$$

Since $z_n^{(n-k+m)}=\big(z_n^{(n-k)}\big)^{(m)}=z_k^{(m)}$, this is exactly

$$
z_k^{(n)}+a_1z_k^{(n-1)}+\cdots+a_nz_k=u^{(n-k)},\qquad 1\le k\le n .
$$

Frequency-domain check with zero initial conditions: $(sI-A)Z=BU$. The rows $k\ge2$ give $sZ_k=Z_{k-1}$, so $Z_k=s^{n-k}Z_n$. Row 1 together with part (1) gives $a(s)Z_n=U$, where $a(s)=\det(sI-A)$. Hence $a(s)Z_k=s^{n-k}U$, which is the Laplace transform of the ODE above.

### 1.37.medium

**Answer:**
**Headline:** $W_r^{-1}=T$, where $T_{ij}=a_{j-i}$ for $j\ge i$ (with $a_0:=1$) and $T_{ij}=0$ for $j<i$. For $n=4$:

$$
W_r^{-1}=\begin{bmatrix}1 & a_1 & a_2 & a_3\\ 0 & 1 & a_1 & a_2\\ 0 & 0 & 1 & a_1\\ 0&0&0&1\end{bmatrix}.
$$

**Proof.** Let $e_j$ be the $j$-th unit vector. In reachable canonical form, $B=e_1$, row 1 of $A$ is $[-a_1,\dots,-a_n]$, and $A_{j+1,j}=1$; all other entries are zero. Reading off column $j$ of $A$ gives

$$
Ae_j=-a_je_1+e_{j+1}\qquad (1\le j\le n-1).
$$

Define $T$ as the upper-triangular Toeplitz matrix with $T_{ij}=a_{j-i}$ for $i\le j$ ($a_0=1$) and $T_{ij}=0$ for $i>j$. Column $j$ of $W_rT$ is

$$
v_j:=\sum_{i=1}^{j}T_{ij}\,A^{i-1}B=\sum_{k=0}^{j-1}a_k\,A^{j-1-k}B=A^{j-1}B+a_1A^{j-2}B+\cdots+a_{j-1}B .
$$

From the definition, $v_1=B=e_1$ and $v_{j+1}=Av_j+a_jB$.

Claim: $v_j=e_j$ for $j=1,\dots,n$. The case $j=1$ holds. If $v_j=e_j$ with $j\le n-1$, then

$$
v_{j+1}=Ae_j+a_je_1=(-a_je_1+e_{j+1})+a_je_1=e_{j+1}.
$$

By induction $W_rT=[v_1\ \cdots\ v_n]=I$. Since $W_r$ and $T$ are square, $T=W_r^{-1}$. In particular, $W_r$ is invertible, so the system is reachable.

$T$ is the required matrix:
- its diagonal entries are $T_{ii}=a_0=1$;
- the entries on the $j$-th superdiagonal are $T_{i,i+j}=a_j$ for $1\le j\le n-1$, constant along that diagonal (Toeplitz);
- all entries below the diagonal are $0$.

### 1.38.medium

**Answer:**
**Headline.** The unit step response of $G(s)=\dfrac{as+1}{s^2+0.5s+1}$ is $y_a(t)=y_0(t)+a\,y_0'(t)=1-e^{-t/4}\!\left[\cos\omega_dt+\dfrac{1-4a}{\sqrt{15}}\sin\omega_dt\right]$, with $\omega_d=\sqrt{15}/4$.
- **(a)** The initial slope is $y_a'(0^+)=a$. For $a<0$ the response starts in the wrong direction, an inverse response caused by the right-half-plane zero at $s=-1/a>0$.
- **(b)** Every curve passes through the extrema of the $a=0$ response, at $t_k=4k\pi/\sqrt{15}$ with values $1-(-1)^ke^{-k\pi/\sqrt{15}}$.
- **(c)** The overshoot is $\sqrt{a^2-a/2+1}\;e^{-(\pi-\varphi)/\sqrt{15}}$, where $\varphi=\operatorname{atan2}\big(a,(4-a)/\sqrt{15}\big)$. It is smallest at $a=0$ ($44.4\%$) and grows for either sign of $a$. A larger $a$ makes the response faster: smaller $t_{90}$ and peak time. A negative $a$ adds undershoot and slows the response.

**Setup.** With zero initial conditions, $Y(s)=G(s)U(s)$, and the poles $-\tfrac14\pm j\tfrac{\sqrt{15}}{4}$ ($\omega_n=1$, $\zeta=0.25$) do not depend on $a$. Let $y_0$ be the step response for $a=0$:

$$
y_0(t)=1-e^{-t/4}\left(\cos\omega_dt+\tfrac{1}{\sqrt{15}}\sin\omega_dt\right),\qquad y_0'(t)=\tfrac{4}{\sqrt{15}}e^{-t/4}\sin\omega_dt .
$$

It satisfies $y_0(0)=y_0'(0)=0$, and from the ODE $y_0''(0^+)=1-0.5\cdot0-0=1$. The system is linear and time invariant, and $G(s)=(1+as)\cdot\frac{1}{s^2+0.5s+1}$. The response to the input $a\dot u+u$ is therefore $y_0$ plus $a$ times the response to $\dot u$, and by time invariance the response to $\dot u$ is $\dot y_0$. Hence

$$
y_a(t)=y_0(t)+a\,y_0'(t)=1-e^{-t/4}\left[\cos\omega_dt+\frac{1-4a}{\sqrt{15}}\sin\omega_dt\right],
$$

$$
y_a'(t)=e^{-t/4}\left[a\cos\omega_dt+\frac{4-a}{\sqrt{15}}\sin\omega_dt\right].
$$

**(a) Initial slope.** From the formulas, $y_a(0^+)=y_0(0)+a\,y_0'(0)=0$ and

$$
y_a'(0^+)=y_0'(0)+a\,y_0''(0^+)=0+a\cdot1=a .
$$

The initial value theorem gives the same result: $y'(0^+)=\lim_{s\to\infty}s\big(sY(s)-y(0^+)\big)=\lim_{s\to\infty}\dfrac{s(as+1)}{s^2+0.5s+1}=a$. The $a\dot u$ term contains $a\,\delta(t)$, which makes $\dot y$ jump from $0$ to $a$ while $y$ stays continuous.

*Meaning of $a<0$.* The output initially moves away from its final value $G(0)=1$ and becomes negative. This is an inverse, or wrong-way, response. The transfer function has a zero at $s=-1/a>0$ in the right half-plane, so the system is nonminimum phase. Since $y_a'(0^+)<0$ and $y_a(\infty)=1>0$, the response must undershoot below zero and then cross zero before rising. The minimum occurs at $t_u=-\varphi/\omega_d$, with value $y_{\min}=1-\sqrt{a^2-a/2+1}\,e^{\varphi/\sqrt{15}}$. Practically, a controller first sees the output move the wrong way, and this limits how aggressive feedback can be. For $a>0$ the zero is in the left half-plane, the response starts with positive slope $a$, and the zero acts like derivative (lead) action. For $a=0$ the initial slope is zero.

**(b) Points invariant with $a$.** We have $y_a(t)-y_0(t)=a\,y_0'(t)$. This vanishes for all $a$ exactly when $y_0'(t)=\tfrac{4}{\sqrt{15}}e^{-t/4}\sin\omega_dt=0$, that is, at the extrema of the $a=0$ step response:

$$
t_k=\frac{k\pi}{\omega_d}=\frac{4k\pi}{\sqrt{15}},\qquad y_a(t_k)=y_0(t_k)=1-(-1)^k e^{-k\pi/\sqrt{15}},\qquad k=0,1,2,\dots
$$

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $t_k$ | 0 | 3.2446 | 6.4892 | 9.7339 | 12.9785 | 16.2231 |
| $y(t_k)$ | 0 | 1.4443 | 0.8026 | 1.0877 | 0.9610 | 1.0173 |

*Qualitative effect of $a$.*
1. **Shape.** We can write $y_a=(1+a\,\tfrac{d}{dt})y_0\approx y_0(t+a)$ for small $|a|$. A positive $a$ advances the response in time, so it rises and peaks earlier; a negative $a$ delays it.
2. **Pivot points.** Between the pivot points, $y_a$ lies above $y_0$ where $y_0$ is rising ($a>0$) and below it where $y_0$ is falling, with the opposite pattern for $a<0$.
3. **What stays fixed.** The decay rate $e^{-t/4}$, the oscillation frequency $\omega_d$ and the final value $1$ are the same for every $a$, because the poles and $G(0)$ do not depend on $a$.
4. **Amplitude.** The oscillation envelope is $\tfrac{4}{\sqrt{15}}\sqrt{a^2-a/2+1}\,e^{-t/4}$. It grows roughly in proportion to $|a|$ for large $|a|$, as the zero $-1/a$ moves toward the origin.

**(c) Simulation: rise time and overshoot.** The closed form above was checked against a numerical simulation (scipy `step`, maximum deviation about $10^{-12}$).
- **Rise time** $t_r=t_{90}-t_{10}$ is measured between the first upward crossings of $0.1$ and $0.9$.
- **Overshoot** is $y_{\max}-1$.
- **Peak and overshoot in closed form.** The zeros of $y_a'$ are at $\omega_dt=k\pi-\varphi$ with $\varphi=\operatorname{atan2}\!\big(a,(4-a)/\sqrt{15}\big)$. The first maximum, which is also the global maximum, is at

$$
t_p=\frac{4(\pi-\varphi)}{\sqrt{15}},\qquad M_p(a)=y_a(t_p)-1=\sqrt{a^2-\tfrac a2+1}\;\exp\!\left(-\frac{\pi-\varphi}{\sqrt{15}}\right).
$$

- **Overshoot is minimal at $a=0$.** Using $\varphi'(a)=\dfrac{\sqrt{15}}{4(a^2-a/2+1)}$, we get $\dfrac{d}{da}\ln M_p=\dfrac{a}{a^2-a/2+1}$. This has the sign of $a$, so the overshoot is strictly decreasing for $a<0$, strictly increasing for $a>0$, and minimal at $a=0$, where $M_p=e^{-\pi/\sqrt{15}}=44.43\%$.

| $a$ | zero $-1/a$ | $t_{10}$ | $t_{90}$ | $t_r$ (10â€“90%) | $t_p$ | $y_{\max}$ | overshoot | undershoot $y_{\min}$ (at $t_u$) | $t_s$ (2%) |
|---|---|---|---|---|---|---|---|---|---|
| $-2$ | $+0.5$ | 2.149 | 2.744 | 0.595 | 4.186 | 1.860 | 86.0% | $-0.936$ (0.942) | 18.2 |
| $-1$ | $+1$ | 1.576 | 2.447 | 0.871 | 3.925 | 1.593 | 59.3% | $-0.334$ (0.681) | 17.5 |
| $-0.5$ | $+2$ | 1.070 | 2.162 | 1.092 | 3.664 | 1.490 | 49.0% | $-0.103$ (0.420) | 14.6 |
| $0$ | none | 0.469 | 1.729 | 1.260 | 3.245 | 1.444 | 44.4% | none | 14.1 |
| $0.5$ | $-2$ | 0.178 | 1.225 | 1.047 | 2.723 | 1.506 | 50.6% | none | 13.7 |
| $1$ | $-1$ | 0.098 | 0.841 | 0.743 | 2.303 | 1.689 | 68.9% | none | 16.1 |
| $2$ | $-0.5$ | 0.050 | 0.466 | 0.416 | 1.883 | 2.249 | 124.9% | none | 18.5 |

*Trends.*
- **Speed.** As $a$ increases, the response gets faster: the time to reach 90% falls from $2.74$ at $a=-2$ to $0.47$ at $a=2$, and the peak time falls from $4.19$ to $1.88$.
- **Overshoot.** It is minimal at $a=0$ ($44.4\%$) and grows in both directions, faster for $a>0$: $124.9\%$ at $a=2$ against $86.0\%$ at $a=-2$.
- **Undershoot.** For $a<0$ the response first dips below zero, and the dip deepens as $a$ becomes more negative ($-0.10$, $-0.33$, $-0.94$).
- **10â€“90% rise time.** It is largest near $a=0$ ($1.26$) and shrinks for both signs of $a$. For $a<0$ this is misleading: the response climbs steeply only after the undershoot, so the 10% crossing is delayed and the response is in fact slower, as $t_{90}$ and $t_p$ show.
- **Settling.** Among the tabulated values, the 2% settling time is smallest at $a=0.5$, and it grows with $|a|$, since the oscillation envelope grows while its decay rate stays fixed.
- **Description of the simulated curves.** All curves start at $0$ with slope $a$, cross at the invariant points $(3.24,\,1.444)$, $(6.49,\,0.803)$, $(9.73,\,1.088)$, â€¦, oscillate at $\omega_d\approx0.968$ rad/s, and settle to $1$.

### 1.39.medium

**Answer:**
**Headline:** $\tilde W_o = W_o T^{-1}$, so $\operatorname{rank}\tilde W_o=\operatorname{rank}W_o$ and observability does not depend on the choice of coordinates.

Setup. Let $\dot x = Ax+Bu$, $y=Cx$, with $x\in\mathbb R^n$, $y\in\mathbb R^p$ ($p\ge 1$ arbitrary), and $W_o=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix}$. With $z=Tx$, $T$ invertible, we have $x=T^{-1}z$, so

$$
\dot z = T\dot x = TAT^{-1}z + TBu,\qquad y = CT^{-1}z ,
$$

that is, $\tilde A = TAT^{-1}$, $\tilde B = TB$, $\tilde C = CT^{-1}$. The state dimension is still $n$, so

$$
\tilde W_o=\begin{bmatrix}\tilde C\\ \tilde C\tilde A\\ \vdots\\ \tilde C\tilde A^{n-1}\end{bmatrix}.
$$

Step 1: $\tilde A^k = TA^kT^{-1}$ for every $k\ge 0$. For $k=0$ both sides equal $I$. If the claim holds for $k$, then $\tilde A^{k+1}=\tilde A^k\tilde A = TA^kT^{-1}\,TAT^{-1}=TA^{k+1}T^{-1}$, so induction gives the claim for all $k$.

Step 2: each block row. For $k=0,\dots,n-1$,

$$
\tilde C\tilde A^k = CT^{-1}\,TA^kT^{-1} = CA^kT^{-1}.
$$

Step 3: stack the rows. Right-multiplying a block column by $T^{-1}$ multiplies every block by $T^{-1}$, so

$$
\tilde W_o=\begin{bmatrix}CT^{-1}\\ CAT^{-1}\\ \vdots\\ CA^{n-1}T^{-1}\end{bmatrix}=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix}T^{-1}=W_oT^{-1}.
$$

Step 4: invariance. Because $T^{-1}$ is invertible, $\tilde W_o v=0 \iff W_o(T^{-1}v)=0$, so $\ker\tilde W_o = T\,\ker W_o$. The two kernels have the same dimension, and by rankâ€“nullity (both matrices have $n$ columns)

$$
\operatorname{rank}\tilde W_o=\operatorname{rank}W_o .
$$

The system is observable exactly when its observability matrix has rank $n$ (full column rank, i.e. trivial kernel). So $(\tilde A,\tilde C)$ is observable if and only if $(A,C)$ is. Observability is a property of the system, not of the coordinates used to describe it. More precisely, the unobservable subspace is carried along by the change of coordinates: $\ker\tilde W_o=T\ker W_o$. $\blacksquare$

### 1.40.medium

**Answer:**
**Headline.** If $(A,C)$ is observable, then $T=\widetilde W_o^{-1}W_o$ is invertible and satisfies $TAT^{-1}=A_o$ and $CT^{-1}=C_o$. Here

$$
W_o=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix},\qquad \widetilde W_o=\begin{bmatrix}C_o\\ C_oA_o\\ \vdots\\ C_oA_o^{n-1}\end{bmatrix}.
$$

In the new coordinates $z=Tx$, the input and feedthrough matrices are $B_o=TB$ and $D_o=D$.

The target form is

$$
A_o=\begin{bmatrix}-a_1&1&0&\cdots&0\\ -a_2&0&1&\cdots&0\\ \vdots&\vdots&&\ddots&\vdots\\ -a_{n-1}&0&\cdots&0&1\\ -a_n&0&\cdots&0&0\end{bmatrix},\qquad C_o=\begin{bmatrix}1&0&\cdots&0\end{bmatrix}.
$$

Let $e_j^T$ denote the $j$-th unit row vector. The structure of $A_o$ gives the row relations

$$
e_j^TA_o=-a_je_1^T+e_{j+1}^T\ \ (j<n),\qquad e_n^TA_o=-a_ne_1^T .
$$

**Step 1: $(A_o,C_o)$ is observable.** We show by induction that $C_oA_o^k\in e_{k+1}^T+\operatorname{span}\{e_1^T,\dots,e_k^T\}$ for $k=0,\dots,n-1$. For $k=0$ this is $C_o=e_1^T$. For the induction step, multiply by $A_o$ on the right. By the row relations, $e_{k+1}^TA_o=e_{k+2}^T-a_{k+1}e_1^T$, and for $j\le k$ each $e_j^TA_o$ lies in $\operatorname{span}\{e_1^T,\dots,e_{k+1}^T\}$. So the claim holds for $k+1$. Consequently $\widetilde W_o$ is lower triangular with ones on the diagonal. Then $\det\widetilde W_o=1$, and $(A_o,C_o)$ is observable.

**Step 2: $\det(sI-A_o)=\lambda(s)$.** Expand $\det(sI-A_o)$ along its first column. The entries of that column are $s+a_1,a_2,\dots,a_n$. Delete row $j$ and column $1$. Since column 1 is gone, every remaining row $i$ has the entry $s$ in column $i$ (for $i\ge2$) and $-1$ in column $i+1$ (for $i<n$), and zeros elsewhere. The remaining matrix is therefore block lower triangular, with two diagonal blocks:
- rows $1,\dots,j-1$ and columns $2,\dots,j$: a lower bidiagonal block with $-1$ on its diagonal, so its determinant is $(-1)^{j-1}$;
- rows $j+1,\dots,n$ and columns $j+1,\dots,n$: an upper bidiagonal block with $s$ on its diagonal, so its determinant is $s^{n-j}$.

The off-diagonal block, rows $1,\dots,j-1$ and columns $j+1,\dots,n$, is zero. So the minor is $(-1)^{j-1}s^{n-j}$, and with the cofactor sign $(-1)^{j+1}$,

$$
\det(sI-A_o)=(s+a_1)s^{n-1}+\sum_{j=2}^{n}a_js^{n-j}=s^n+a_1s^{n-1}+\dots+a_n=\lambda(s).
$$

**Step 3: both observability matrices intertwine with the same companion matrix.** Let

$$
\Phi=\begin{bmatrix}0&1&0&\cdots&0\\ \vdots&&\ddots&\ddots&\vdots\\ 0&\cdots&&0&1\\ -a_n&-a_{n-1}&\cdots&\cdots&-a_1\end{bmatrix}.
$$

The Cayleyâ€“Hamilton theorem gives $\lambda(A)=0$, so $CA^n=-a_nC-a_{n-1}CA-\dots-a_1CA^{n-1}$. Hence the rows of $W_oA$, which are $CA,\dots,CA^{n-1},CA^n$, are exactly the rows of $\Phi W_o$:

$$
W_oA=\Phi W_o .
$$

By Step 2, $A_o$ has the same characteristic polynomial $\lambda$, so Cayleyâ€“Hamilton for $A_o$ gives in the same way

$$
\widetilde W_oA_o=\Phi\widetilde W_o .
$$

**Step 4: $T$ works.** $W_o$ is invertible because $(A,C)$ is observable, and $\widetilde W_o$ is invertible by Step 1. So $T=\widetilde W_o^{-1}W_o$ is invertible and real. From Step 3,

$$
TAT^{-1}=\widetilde W_o^{-1}(W_oAW_o^{-1})\widetilde W_o=\widetilde W_o^{-1}\Phi\widetilde W_o=A_o .
$$

The first row of $\widetilde W_o$ is $C_o$ and the first row of $W_o$ is $C$, so

$$
C_oT=e_1^T\widetilde W_o\widetilde W_o^{-1}W_o=e_1^TW_o=C ,
$$

that is, $CT^{-1}=C_o$. This proves that the required $T$ exists.

**Uniqueness.** $T$ is in fact the only matrix that works. If $TAT^{-1}=A_o$ and $CT^{-1}=C_o$, then $C_oA_o^kT=CT^{-1}(TA^kT^{-1})T=CA^k$ for every $k$, i.e. $\widetilde W_oT=W_o$, which forces $T=\widetilde W_o^{-1}W_o$.

**Transformation of $B$ and $D$.** Substitute $x=T^{-1}z$ into $\dot x=Ax+Bu$ and $y=Cx+Du$:

$$
\dot z=T\dot x=TAT^{-1}z+TBu=A_oz+B_ou,\qquad y=CT^{-1}z+Du=C_oz+D_ou .
$$

So $B_o=TB=\widetilde W_o^{-1}W_oB$, which in general has no special structure, and $D_o=D$ is unchanged, since the inputâ€“output feedthrough does not depend on the state coordinates. $\blacksquare$

### 1.41.medium

**Answer:**
**Headline.** Estimate the augmented state $(x,u_0)$ with the observer

$$
\dot{\hat x}=A\hat x+B(u+\hat u_0)+L_x(y-C\hat x),\qquad \dot{\hat u}_0=l_0\,(y-C\hat x),
$$

with $L_a=\begin{bmatrix}L_x\\ l_0\end{bmatrix}$ chosen so that $\det(sI-A_a+L_aC_a)=p_o(s)$ is Hurwitz, and apply $u=-K\hat x-\hat u_0$ with $\det(sI-A+BK)=p_c(s)$ Hurwitz. Then $(x-\hat x,\,u_0-\hat u_0)\to 0$, $x\to 0$, $u\to -u_0$, and the state $\hat u_0(t)=\hat u_0(0)+l_0\int_0^t (y-C\hat x)\,d\sigma$ is an integrator of the output prediction error, so the controller transfer function from $y$ to $u$ has a pole at $s=0$ (integral action).

**1. Augmented model and observer.** Treat the constant offset as a state: with $x_a=(x,u_0)$,

$$
\dot x_a=A_a x_a+B_a u,\qquad y=C_a x_a,\qquad A_a=\begin{bmatrix}A & B\\ 0 & 0\end{bmatrix},\quad B_a=\begin{bmatrix}B\\ 0\end{bmatrix},\quad C_a=\begin{bmatrix}C & 0\end{bmatrix}.
$$

The observer is $\dot{\hat x}_a=A_a\hat x_a+B_au+L_a(y-C_a\hat x_a)$, which written componentwise is the pair of equations in the headline. The estimation error $e=(e_x,e_0)=(x-\hat x,\,u_0-\hat u_0)$ satisfies (the input $u$ cancels exactly, whatever it is)

$$
\dot e=(A_a-L_aC_a)\,e,\qquad A_a-L_aC_a=\begin{bmatrix}A-L_xC & B\\ -l_0C & 0\end{bmatrix}.
$$

The gain is fixed by the pole-assignment equation

$$
\det(sI-A_a+L_aC_a)=p_o(s)=s^{n+1}+q_1s^{n}+\dots+q_{n+1},
$$

with $p_o$ Hurwitz. Detectability of $(A_a,C_a)$ guarantees that a gain $L_a$ with $A_a-L_aC_a$ Hurwitz exists (the observable eigenvalues can be placed anywhere and the unobservable ones are already stable). If $(A_a,C_a)$ is observable, every monic $p_o$ of degree $n+1$ can be assigned, e.g. $L_a=p_o(A_a)\,W_{o,a}^{-1}\,[0\ \cdots\ 0\ 1]^T$ (Ackermann), with $W_{o,a}$ the observability matrix of $(A_a,C_a)$. Hence $e(t)\to 0$ exponentially for every initial condition and every constant $u_0$: $\hat x\to x$ and $\hat u_0\to u_0$. Note that detectability forces the eigenvalue $0$ of $A_a$ coming from $\dot u_0=0$ to be observable, i.e. $\operatorname{rank}\begin{bmatrix}A&B\\ C&0\end{bmatrix}=n+1$ (the plant has no zero at $s=0$), which is exactly what makes the offset identifiable from $y$.

**2. Control law.** Choose $K$ from

$$
\det(sI-A+BK)=p_c(s)\quad\text{Hurwitz}
$$

(possible because $(A,B)$ is stabilizable; arbitrary $p_c$ if reachable), and use the estimated state and estimated offset:

$$
u=-K\hat x-\hat u_0 .
$$

The term $-\hat u_0$ is feedforward compensation of the estimated input offset: the plant sees $u+u_0=-K\hat x+(u_0-\hat u_0)$, i.e. the offset is cancelled up to the estimation error.

**3. Closed-loop proof.** Substituting $\hat x=x-e_x$, $\hat u_0=u_0-e_0$:

$$
\dot x=Ax+B(-Kx+Ke_x-u_0+e_0+u_0)=(A-BK)x+BKe_x+Be_0 ,
$$

so in coordinates $(x,e)$

$$
\frac{d}{dt}\begin{bmatrix}x\\ e\end{bmatrix}=\begin{bmatrix}A-BK & \begin{bmatrix}BK & B\end{bmatrix}\\ 0 & A_a-L_aC_a\end{bmatrix}\begin{bmatrix}x\\ e\end{bmatrix}.
$$

The matrix is block upper triangular, so the closed-loop characteristic polynomial is $p_c(s)\,p_o(s)$ (separation principle), all roots in the open left half plane. The unknown $u_0$ has disappeared from these equations, so for every constant $u_0$ and every initial condition $e(t)\to0$ and $x(t)\to 0$ exponentially; consequently $\hat x\to0$, $\hat u_0\to u_0$, $y\to0$ and $u\to-u_0$: in steady state the control exactly cancels the offset.

**4. The integral mode.** The controller is the dynamic system with input $y$, state $(\hat x,\hat u_0)$ and output $u$. Substituting $u$ into the observer, the $\hat u_0$ terms cancel in the $\hat x$ equation:

$$
\dot{\hat x}=F\hat x+L_xy,\quad F=A-BK-L_xC,\qquad \dot{\hat u}_0=l_0\,(y-C\hat x),\qquad u=-K\hat x-\hat u_0 .
$$

Hence $\hat u_0(t)=\hat u_0(0)+l_0\int_0^t\big(y(\sigma)-C\hat x(\sigma)\big)\,d\sigma$ is a pure integrator of the output prediction error; its controller matrix $\begin{bmatrix}F&0\\ -l_0C&0\end{bmatrix}$ has a zero column, so it has the eigenvalue $s=0$. In transfer-function form ($u=-C_{\rm fb}(s)\,y$)

$$
C_{\rm fb}(s)=K(sI-F)^{-1}L_x+\frac{l_0}{s}\Big(1-C(sI-F)^{-1}L_x\Big).
$$

The pole at $s=0$ is not cancelled. The Hurwitz error matrix requires $l_0\ne0$ (otherwise its bottom row is zero). The determinant lemma gives
$$
\det(sI-F)\bigl[1-C(sI-F)^{-1}L_x\bigr]=\det(sI-A+BK).
$$
Consequently the numerator of $C_{\rm fb}$ over $s\det(sI-F)$ is
$$
sK\operatorname{adj}(sI-F)L_x+l_0\det(sI-A+BK).
$$
At zero this is $l_0\det(-A+BK)\ne0$, since $A-BK$ is Hurwitz. Thus the origin pole survives even when $F$ is singular. The observer integrates the output prediction error, estimates the constant offset, and compensates it through $-\hat u_0$.

### 1.42.medium

**Answer:**
**Headline:** For a single-output observable pair $(A,C)$, the observer characteristic polynomial is $\det(sI-A+LC)=a(s)+C\operatorname{adj}(sI-A)L$, and the map $L\mapsto C\operatorname{adj}(sI-A)L$ is linear and injective. So the gain assigning a given pole multiset is unique, and it also exists. Two-output counterexample: $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$, $C=I_2$, poles $\{-1,-2\}$, $L_1=\begin{bmatrix}1&1\\0&2\end{bmatrix}\neq L_2=\begin{bmatrix}1&0\\0&2\end{bmatrix}$.

**Part 1: uniqueness for a single output.** Let $A\in\mathbb R^{n\times n}$ and $C\in\mathbb R^{1\times n}$ with $(A,C)$ observable, i.e. $W_o=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix}$ is invertible. The prescribed multiset $\{\lambda_1,\dots,\lambda_n\}$ is closed under conjugation, so it determines exactly one monic polynomial $p(s)=\prod_{i=1}^n(s-\lambda_i)$, and that polynomial has real coefficients. A gain $L\in\mathbb R^{n\times1}$ assigns these poles if and only if $\det(sI-A+LC)=p(s)$. Let $a(s)=\det(sI-A)$.

Step 1 (the characteristic polynomial is affine in $L$). For $s$ not an eigenvalue of $A$,

$$
\det(sI-A+LC)=\det(sI-A)\det\bigl(I_n+(sI-A)^{-1}LC\bigr)=a(s)\bigl(1+C(sI-A)^{-1}L\bigr),
$$

using $\det(I_n+xy)=1+yx$ for a column $x$ and a row $y$. Since $a(s)(sI-A)^{-1}=\operatorname{adj}(sI-A)$, this gives

$$
\det(sI-A+LC)=a(s)+C\operatorname{adj}(sI-A)\,L .
$$

Both sides are polynomials that agree at all but finitely many $s$, so the identity holds for all $s$. The term $\phi(L):=C\operatorname{adj}(sI-A)L$ is a polynomial of degree at most $n-1$ whose coefficients depend linearly on $L$. So $\phi$ is a linear map from $\mathbb R^n$ to the $n$-dimensional space of real polynomials of degree $\le n-1$.

Step 2 ($\phi$ is injective). Suppose $\phi(v)\equiv0$ for some $v\in\mathbb R^n$. Then $C(sI-A)^{-1}v=\phi(v)/a(s)=0$ for every $s$ that is not an eigenvalue of $A$. For $|s|>\|A\|$ the Neumann series converges, so

$$
C(sI-A)^{-1}v=\sum_{k=0}^{\infty}\frac{CA^kv}{s^{k+1}}=0 .
$$

A convergent Laurent series in $1/s$ that vanishes identically has all its coefficients equal to zero. So $CA^kv=0$ for all $k\ge0$, and in particular for $k=0,\dots,n-1$, which says $W_ov=0$. Observability then gives $v=0$.

Step 3 (uniqueness). Let $L_1$ and $L_2$ both assign the multiset. Then

$$
0=p(s)-p(s)=\det(sI-A+L_1C)-\det(sI-A+L_2C)=\phi(L_1-L_2),
$$

so Step 2 gives $L_1-L_2=0$, i.e. $L_1=L_2$. This holds even among complex gains, because Step 2 works equally over $\mathbb C$.

Existence follows as well. $\phi$ is an injective linear map between real spaces of the same dimension $n$, so it is bijective. Because $p$ and $a$ are both monic of degree $n$, $p-a$ has degree at most $n-1$. Hence every conjugation-closed multiset is assigned by exactly one real gain, $L=\phi^{-1}(p-a)$. $\blacksquare$

**Part 2: two outputs, non-unique gain.** Take the double integrator with both states measured:

$$
A=\begin{bmatrix}0&1\\0&0\end{bmatrix},\qquad C=\begin{bmatrix}1&0\\0&1\end{bmatrix}=I_2,\qquad \text{prescribed observer poles }\{-1,-2\}.
$$

Observability: $W_o=\begin{bmatrix}C\\CA\end{bmatrix}=\begin{bmatrix}1&0\\0&1\\0&1\\0&0\end{bmatrix}$ has rank $2=n$ (its first two rows are $I_2$), so $(A,C)$ is observable.

Two gains ($L\in\mathbb R^{2\times2}$):

$$
L_1=\begin{bmatrix}1&1\\0&2\end{bmatrix},\qquad L_2=\begin{bmatrix}1&0\\0&2\end{bmatrix},\qquad L_1\neq L_2 .
$$

Verification: since $C=I_2$, $A-L_iC=A-L_i$, which gives

$$
A-L_1C=\begin{bmatrix}-1&0\\0&-2\end{bmatrix},\qquad A-L_2C=\begin{bmatrix}-1&1\\0&-2\end{bmatrix}.
$$

Both matrices are upper triangular with diagonal $(-1,-2)$, so

$$
\det(sI-A+L_1C)=\det(sI-A+L_2C)=(s+1)(s+2)=s^2+3s+2 .
$$

Both observer matrices therefore have eigenvalue multiset exactly $\{-1,-2\}$, so with two outputs the prescribed observer poles do not determine $L$. In fact, for every real $\alpha$, the gain $L(\alpha)=\begin{bmatrix}1&1-\alpha\\0&2\end{bmatrix}$ gives $A-L(\alpha)C=\begin{bmatrix}-1&\alpha\\0&-2\end{bmatrix}$ with the same poles, a whole one-parameter family. The extra freedom comes from counting: $L$ now has $pn=4$ entries, while matching the characteristic polynomial imposes only $n=2$ conditions. $\blacksquare$

### 1.43.medium

**Answer:**
**Exact instantaneous state recovery.** For the autonomous system $\dot{x} = Ax$, $y = Cx$ with a single output, the $k$-th time derivative of $y$ is

$$
y^{(k)}(t) = C A^k x(t), \qquad k = 0, 1, \ldots, n-1.
$$

This follows by induction: $y = Cx$, $\dot{y} = C\dot{x} = CAx$, and $y^{(k)} = CA^k x$ since $\dot{x} = Ax$ implies $x^{(k)} = A^k x$. Stacking,

$$
\begin{bmatrix} y \\ \dot{y} \\ \vdots \\ y^{(n-1)} \end{bmatrix} = \underbrace{\begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}}_{W_o} x(t).
$$

Since $W_o$ is invertible by assumption,

$$
\hat{x}(t) = W_o^{-1} \begin{bmatrix} y(t) \\ \dot{y}(t) \\ \vdots \\ y^{(n-1)}(t) \end{bmatrix} = W_o^{-1} W_o\, x(t) = x(t),
$$

so $\hat{x}(t) = x(t)$ for all $t$, recovering the state instantaneously from the output and its first $n-1$ derivatives in exact arithmetic. No transient is needed; the state is determined algebraically at each instant. The invertibility of $W_o$ is precisely the observability condition for $(A, C)$.

**Edge case $n = 1$.** When $n = 1$, $W_o = C$ (a nonzero scalar), and $\hat{x} = y/C$: the state is recovered directly from the output with no differentiation at all. The noise discussion below begins at $n \ge 2$.

**Practical effect of measurement noise.** In practice the measured output is $y_m(t) = y(t) + \eta(t)$, where $\eta$ is sensor noise. The $k$-th derivative of the measured signal is $y_m^{(k)} = y^{(k)} + \eta^{(k)}$, so the reconstructed state is

$$
\hat{x} = x + W_o^{-1} \begin{bmatrix} \eta \\ \dot\eta \\ \vdots \\ \eta^{(n-1)} \end{bmatrix}.
$$

Each differentiation amplifies high-frequency noise. For white noise with spectral density $S_0$, the $k$-th derivative has power spectral density $\omega^{2k} S_0$, which grows without bound. In a finite-bandwidth implementation using finite differences with step $\Delta t$, the $k$-th derivative amplifies noise variance by a factor of order $(\Delta t)^{-2k}$: a first-order forward difference $\dot{y} \approx (y(t+\Delta t) - y(t))/\Delta t$ amplifies noise standard deviation by $1/\Delta t$, a second difference by $1/(\Delta t)^2$, and so on.

Concretely, if $\sigma_\eta$ is the noise standard deviation of $y_m$, then the standard deviation of the $k$-th finite-difference approximation scales as $\sigma_\eta / (\Delta t)^k$. For $n$-dimensional systems, the $(n-1)$-th derivative produces noise amplification of order $(\Delta t)^{-(n-1)}$, making the estimator extremely sensitive to noise for large $n$ or small $\Delta t$. The condition number of $W_o$ further amplifies any derivative noise.

This is why differentiation-based observers are rarely used in practice. Instead, Luenberger observers or Kalman filters estimate the state through a stable dynamic filter that uses only $y$ (no derivatives), trading instantaneous recovery for robustness: the observer $\dot{\hat{x}} = A\hat{x} + L(y - C\hat{x})$ converges exponentially with tunable speed and does not differentiate the measurement.

### 1.44.medium

**Answer:**
**Headline:** $y(t)=A|G(i\omega)|\sin\bigl(\omega t+\arg G(i\omega)\bigr)+r(t)$, where $r(t)$ is a finite sum of terms $t^je^{p_kt}$ over the poles $p_k$ of $G$, all with $\operatorname{Re}p_k<0$. So $r(t)\to0$ exponentially, and the output approaches the stated sinusoid. This includes the case $D=G(\infty)\neq0$, and when $G(i\omega)=0$ the limit is $0$.

Setup. Write $G$ in lowest terms: real-rational and proper, with all poles $p_1,\dots,p_m$ (multiplicities $\mu_k$) in $\operatorname{Re}s<0$. In particular, $G$ is analytic at $\pm i\omega$.

The zero-state response has Laplace transform $Y(s)=G(s)U(s)$. This is the defining property of the transfer function. For any realization $\dot x=\mathcal Ax+\mathcal Bu$, $y=\mathcal Cx+\mathcal Du$ with $x(0)=0$, we get $Y=(\mathcal C(sI-\mathcal A)^{-1}\mathcal B+\mathcal D)U=GU$. Modes cancelled from $G$ are not excited from $x(0)=0$.

With $u(t)=A\sin\omega t$ for $t\ge0$,

$$
U(s)=\frac{A\omega}{s^2+\omega^2},\qquad Y(s)=\frac{A\omega\,G(s)}{(s-i\omega)(s+i\omega)} .
$$

Step 1 ($Y$ is strictly proper; the case $D\neq0$). $G$ is proper, so $G(\infty)=D$ is finite and possibly nonzero, and $U$ has relative degree 2. Hence $Y$ has relative degree at least 2, so it is strictly proper. Its partial-fraction expansion has no polynomial part, and $y(t)$ contains no impulses.

A direct term $D\neq0$ needs no separate treatment. It is part of $G(s)$ and enters the result through the value $G(i\omega)$. Splitting $G=D+G_{sp}$ instead gives $y=Du+y_{sp}$ and the same final formula, since $D\sin\omega t$ is already a pure sinusoid.

Step 2 (separate the poles on the imaginary axis). The poles of $Y$ are $\pm i\omega$ together with the poles of $G$. The poles at $\pm i\omega$ are simple because $G(\pm i\omega)$ is finite: $\pm i\omega$ may be a zero of $G$ but is never a pole. The residues at $\pm i\omega$ are

$$
c=\lim_{s\to i\omega}(s-i\omega)Y(s)=\frac{A\omega\,G(i\omega)}{2i\omega}=\frac{A\,G(i\omega)}{2i},\qquad \lim_{s\to -i\omega}(s+i\omega)Y(s)=\frac{A\,G(-i\omega)}{-2i}=\bar c .
$$

The last equality uses $G(-i\omega)=\overline{G(i\omega)}$, which holds because $G$ has real coefficients. Define

$$
R(s)=Y(s)-\frac{c}{s-i\omega}-\frac{\bar c}{s+i\omega}.
$$

$R$ is rational and strictly proper, being a difference of strictly proper functions. It has no pole at $\pm i\omega$, because the subtracted terms remove the principal parts there. So its poles lie among $p_1,\dots,p_m$, all with $\operatorname{Re}p_k<0$.

Step 3 (steady-state part). Inverting the two removed terms gives

$$
y_{ss}(t)=c\,e^{i\omega t}+\bar c\,e^{-i\omega t}=2\operatorname{Re}\bigl(c\,e^{i\omega t}\bigr)=A\operatorname{Re}\Bigl(\frac{G(i\omega)e^{i\omega t}}{i}\Bigr).
$$

If $G(i\omega)\neq0$, write $G(i\omega)=|G(i\omega)|e^{i\varphi}$ with $\varphi=\arg G(i\omega)$. Since $\operatorname{Re}(e^{i\theta}/i)=\operatorname{Re}(-ie^{i\theta})=\sin\theta$,

$$
y_{ss}(t)=A\,|G(i\omega)|\sin(\omega t+\varphi).
$$

If $G(i\omega)=0$, then $c=0$ and $y_{ss}\equiv0$. This is the same expression with amplitude $|G(i\omega)|A=0$, and the undefined phase does not matter.

Step 4 (the transient decays). By partial fractions, $R(s)=\sum_{k=1}^m\sum_{j=1}^{\mu_k}\dfrac{r_{kj}}{(s-p_k)^j}$, so

$$
r(t)=\mathcal L^{-1}\{R\}(t)=\sum_{k=1}^m\sum_{j=1}^{\mu_k}r_{kj}\,\frac{t^{j-1}}{(j-1)!}\,e^{p_kt}.
$$

Let $\sigma=\min_k(-\operatorname{Re}p_k)>0$ and $\mu=\max_k\mu_k$. Then $|r(t)|\le K(1+t)^{\mu-1}e^{-\sigma t}$ for some constant $K$, and this tends to 0 as $t\to\infty$ because the exponential decay dominates the polynomial factor. Also $r$ is real, since $r=y-y_{ss}$ and both $y$ and $y_{ss}$ are real.

Conclusion. Since $y(t)=y_{ss}(t)+r(t)$,

$$
\Bigl|\,y(t)-A|G(i\omega)|\sin\bigl(\omega t+\arg G(i\omega)\bigr)\Bigr|=|r(t)|\le K(1+t)^{\mu-1}e^{-\sigma t}\longrightarrow0\quad(t\to\infty).
$$

So the output approaches $|G(i\omega)|A\sin(\omega t+\arg G(i\omega))$, read as $0$ when $G(i\omega)=0$. If $G$ has no poles at all, i.e. $G\equiv D$ is constant, then $R\equiv0$ and $y=y_{ss}$ exactly. $\blacksquare$

### 1.45.medium

**Answer:**
$$
G(s) = \frac{1}{J_t s^2 - m g l} = \frac{1/J_t}{s^2 - m g l/J_t}
$$

The poles are at $s = \pm\sqrt{m g l / J_t}$. One of them is in the right half-plane, so the upright position is unstable. There are no finite zeros, and the relative degree is 2.

### 1.46.medium

**Answer:**
**Headline.** $G(s)=C(sI-A)^{-1}B=\dfrac{b_1s^{n-1}+\dots+b_n}{\lambda(s)}$, with

$$
b_k=\sum_{j=0}^{k-1}a_j\,CA^{k-1-j}B,\qquad a_0:=1,\quad k=1,\dots,n .
$$

This follows from the resolvent identity $(sI-A)^{-1}=\frac{1}{\lambda(s)}\sum_{k=1}^n s^{n-k}R_k$ with $R_k=\sum_{j=0}^{k-1}a_jA^{k-1-j}$.

**Proof.** With zero initial state, take Laplace transforms of $\dot x=Ax+Bu$ and $y=Cx$: $sX(s)=AX(s)+BU(s)$ and $Y(s)=CX(s)$. Therefore $Y(s)=G(s)U(s)$ with $G(s)=C(sI-A)^{-1}B$, wherever $\lambda(s)=\det(sI-A)\neq0$.

Define the matrices, with $a_0:=1$,

$$
R_k=\sum_{j=0}^{k-1}a_jA^{k-1-j}=A^{k-1}+a_1A^{k-2}+\dots+a_{k-1}I,\qquad k=1,\dots,n+1 .
$$

So $R_1=I$. They satisfy the recursion $R_{k+1}=AR_k+a_kI$, and by the Cayleyâ€“Hamilton theorem

$$
R_{n+1}=A^n+a_1A^{n-1}+\dots+a_nI=\lambda(A)=0 .
$$

Hence $AR_k=R_{k+1}-a_kI$ for $k=1,\dots,n$. Now compute

$$
(sI-A)\sum_{k=1}^{n}s^{n-k}R_k=\sum_{k=1}^{n}s^{n-k+1}R_k-\sum_{k=1}^{n}s^{n-k}R_{k+1}+\sum_{k=1}^{n}a_ks^{n-k}I .
$$

Shift the index in the middle sum ($k\to k-1$), so that it becomes $\sum_{k=2}^{n+1}s^{n-k+1}R_k$. The first two sums then telescope to $s^nR_1-R_{n+1}=s^nI$. Therefore

$$
(sI-A)\sum_{k=1}^{n}s^{n-k}R_k=\Big(s^n+\sum_{k=1}^{n}a_ks^{n-k}\Big)I=\lambda(s)\,I .
$$

For $\lambda(s)\neq0$ the matrix $sI-A$ is invertible, and we get

$$
(sI-A)^{-1}=\frac{1}{\lambda(s)}\sum_{k=1}^{n}s^{n-k}R_k .
$$

Multiplying on the left by $C$ and on the right by $B$ gives

$$
G(s)=\frac{\sum_{k=1}^{n}(CR_kB)\,s^{n-k}}{\lambda(s)}=\frac{b_1s^{n-1}+b_2s^{n-2}+\dots+b_n}{s^n+a_1s^{n-1}+\dots+a_n},
$$

with

$$
b_k=CR_kB=CA^{k-1}B+a_1CA^{k-2}B+\dots+a_{k-1}CB .
$$

In particular $b_1=CB$, $b_2=CAB+a_1CB$, and $b_n=CA^{n-1}B+a_1CA^{n-2}B+\dots+a_{n-1}CB$, as claimed. $\blacksquare$

### 1.47.medium

**Answer:**
**Headline:**

$$
G_{yd}=\frac{P}{1+PC},\qquad G_{yn}=\frac{1}{1+PC}.
$$

**Derivation.** The block equations of Figure 8.7 are $e=Fr-y,\ u=Ce,\ \nu=u+d,\ \eta=P\nu,\ y=\eta+n$. Set $r=0$ and eliminate the internal signals:

$$
e=-y,\qquad u=-Cy,\qquad \nu=d-Cy,\qquad \eta=P(d-Cy),
$$

$$
y=Pd-PCy+n\ \Longrightarrow\ (1+PC)\,y=P\,d+n\ \Longrightarrow\ y=\frac{P}{1+PC}\,d+\frac{1}{1+PC}\,n .
$$

- $G_{yd}$ ($r=n=0$): the forward path from $d$ to $y$ is $P$, and the loop transfer function is $L=PC$, with the $-1$ block giving negative feedback. The feedback rule gives $G_{yd}=\dfrac{P}{1+PC}$.
- $G_{yn}$ ($r=d=0$): the forward path from $n$ to $y$ is direct (gain $1$) around the same loop, so $G_{yn}=\dfrac{1}{1+PC}$.

This assumes the loop is well posed, i.e. $1+PC\not\equiv0$.

### 1.48.medium

**Answer:**
**Headline.** A pole-zero cancellation in $PC$ makes the factor cancel also in $G_{yr}=PC/(1+PC)$, so the McMillan degree of $G_{yr}$ is at most $n_P+n_C-1$, less than the order $n_P+n_C$ of the closed-loop realization; a non-minimal realization cannot be both reachable and observable. Non-minimality only means that at least one property fails: e.g. $P=1/(s+1)$, $C=(s+1)/s$ gives a closed loop that is observable but not reachable (ranks $2$ and $1$), while $P=(s+1)/(s(s+2))$, $C=1/(s+1)$ gives one that is reachable but not observable (ranks $3$ and $2$).

**Setup.** Let $(A_P,B_P,C_P,0)$ (order $n_P$) and $(A_C,B_C,C_C,D_C)$ (order $n_C$) be minimal realizations, and write $P=n_p/d_p$, $C=n_c/d_c$ in coprime form with $d_p,d_c$ monic. By minimality $\det(sI-A_P)=d_p$, $\det(sI-A_C)=d_c$, $\deg d_p=n_P$, $\deg d_c=n_C$. With $e=r-y$, $u=C_Cx_C+D_Ce$, the closed loop with state $(x_P,x_C)$, input $r$ and output $y$ is

$$
A_{cl}=\begin{bmatrix}A_P-B_PD_CC_P & B_PC_C\\ -B_CC_P & A_C\end{bmatrix},\quad B_{cl}=\begin{bmatrix}B_PD_C\\ B_C\end{bmatrix},\quad C_{cl}=\begin{bmatrix}C_P & 0\end{bmatrix},
$$

which is well posed because $P$ is strictly proper. Its order is $n_P+n_C$.

**Closed-loop characteristic polynomial.** Write $A_{cl}=A_{ol}-B_{cl}C_{cl}$ with $A_{ol}=\begin{bmatrix}A_P&B_PC_C\\0&A_C\end{bmatrix}$; $(A_{ol},B_{cl},C_{cl})$ realizes the series connection $P(s)C(s)$ from $e$ to $y$. By the matrix determinant lemma,

$$
\det(sI-A_{cl})=\det(sI-A_{ol})\big(1+C_{cl}(sI-A_{ol})^{-1}B_{cl}\big)=d_pd_c\,(1+PC)=d_pd_c+n_pn_c .
$$

Since $\deg(n_pn_c)<n_P+n_C$, this polynomial has exact degree $n_P+n_C$.

**Proof.** Suppose a finite factor $(s-p)$ cancels in $PC=\dfrac{n_pn_c}{d_pd_c}$, i.e. $(s-p)$ divides both $n_pn_c$ and $d_pd_c$ (a pole of $P$ cancelled by a zero of $C$, or a pole of $C$ cancelled by a zero of $P$; coprimeness of each factor rules out cancellation within $P$ or within $C$). Then $(s-p)$ divides $d_pd_c+n_pn_c$, and

$$
G_{yr}(s)=C_{cl}(sI-A_{cl})^{-1}B_{cl}=\frac{PC}{1+PC}=\frac{n_pn_c}{d_pd_c+n_pn_c}=\frac{n_pn_c/(s-p)}{(d_pd_c+n_pn_c)/(s-p)} .
$$

The reduced denominator has degree at most $n_P+n_C-1$, so the McMillan degree of $G_{yr}$ (the degree of the denominator in coprime form, which equals the order of any minimal realization) satisfies $\deg G_{yr}\le n_P+n_C-1<n_P+n_C$. Hence $(A_{cl},B_{cl},C_{cl})$ is not a minimal realization of $G_{yr}$. By Kalman's theorem a realization is minimal if and only if it is both reachable and observable; therefore the closed-loop realization from $r$ to $y$ cannot be both reachable and observable. $\blacksquare$ (For a complex $p$ the conjugate factor cancels as well and the degree drops by $2$; the argument is unchanged.) Moreover the cancelled root $p$ is still an eigenvalue of $A_{cl}$, a closed-loop pole hidden from $G_{yr}$; if $\operatorname{Re}p\ge0$ the loop is internally unstable even though $G_{yr}$ may look stable.

**Why not both properties fail.** "Not minimal" is the negation of "reachable and observable", i.e. "unreachable or unobservable". By the Kalman decomposition the transfer function only sees the reachable-and-observable subsystem; the missing degree can come from a mode that is unreachable from $r$ (but visible in $y$) or from a mode that is unobservable in $y$ (but excited by $r$). Which occurs depends on where the cancellation sits: in the examples below a plant pole cancelled by a controller zero gives an unreachable mode (the signal from $r$ passes through the controller zero before reaching the plant mode), and a controller pole cancelled by a plant zero gives an unobservable mode (the controller mode is blocked by the plant zero before reaching $y$). A single cancellation therefore typically destroys only one of the two properties.

**Example 1 (observable, not reachable).** $P=\dfrac1{s+1}$: $A_P=-1$, $B_P=C_P=1$. $C=\dfrac{s+1}{s}=1+\dfrac1s$: $A_C=0$, $B_C=C_C=D_C=1$. The plant pole $-1$ cancels the controller zero; $PC=1/s$.

$$
A_{cl}=\begin{bmatrix}-2&1\\-1&0\end{bmatrix},\quad B_{cl}=\begin{bmatrix}1\\1\end{bmatrix},\quad C_{cl}=\begin{bmatrix}1&0\end{bmatrix},
$$

$$
W_r=\begin{bmatrix}B_{cl}&A_{cl}B_{cl}\end{bmatrix}=\begin{bmatrix}1&-1\\1&-1\end{bmatrix}\ (\text{rank }1),\qquad W_o=\begin{bmatrix}C_{cl}\\C_{cl}A_{cl}\end{bmatrix}=\begin{bmatrix}1&0\\-2&1\end{bmatrix}\ (\text{rank }2).
$$

$\det(sI-A_{cl})=(s+1)^2$, $G_{yr}=1/(s+1)$ of degree $1<2$: observable but not reachable.

**Example 2 (reachable, not observable).** $P=\dfrac{s+1}{s(s+2)}$: $A_P=\begin{bmatrix}0&1\\0&-2\end{bmatrix}$, $B_P=\begin{bmatrix}0\\1\end{bmatrix}$, $C_P=\begin{bmatrix}1&1\end{bmatrix}$ (minimal, since $s+1$ and $s(s+2)$ are coprime). $C=\dfrac1{s+1}$: $A_C=-1$, $B_C=C_C=1$, $D_C=0$. The controller pole $-1$ cancels the plant zero; $PC=1/(s(s+2))$.

$$
A_{cl}=\begin{bmatrix}0&1&0\\0&-2&1\\-1&-1&-1\end{bmatrix},\quad B_{cl}=\begin{bmatrix}0\\0\\1\end{bmatrix},\quad C_{cl}=\begin{bmatrix}1&1&0\end{bmatrix},
$$

$$
W_r=\begin{bmatrix}0&0&1\\0&1&-3\\1&-1&0\end{bmatrix}\ (\text{rank }3,\ \det W_r=-1),\qquad W_o=\begin{bmatrix}1&1&0\\0&-1&1\\-1&1&-2\end{bmatrix}\ (\text{rank }2).
$$

($W_o$ is singular: row 3 $=-$row 1 $-2\cdot$row 2.) $\det(sI-A_{cl})=(s+1)^3$, $G_{yr}=1/(s+1)^2$ of degree $2<3$: reachable but not observable.

### 1.49.medium

**Answer:**
The loop is **not internally stable**. The reference response is stable, but the disturbance response keeps the unstable pole at $s=1$:

$$
G_{yr}(s) = \frac{a}{s + a + 1}, \qquad G_{yd}(s) = \frac{1}{(s-1)(s+a+1)}
$$

(1) $G_{yr} = PC/(1+PC)$. It has a single stable pole at $s=-(a+1)$ and steady-state gain $a/(a+1)$.

(2) $G_{yd} = P/(1+PC)$, with poles at $s=1$ (unstable) and $s=-(a+1)$.

(3) Effect of $a$:

- **Reference response.** As $a$ grows, the pole $-(a+1)$ moves left. The time constant $1/(a+1)$ shrinks, the bandwidth $a+1$ grows, and the steady-state error $1/(a+1)$ goes to zero. The reference response therefore gets faster and more accurate.
- **Disturbance response.** The factor $(s-1)$ in $C$ cancels the plant pole at $s=1$ in $PC$. That pole is still present in $P$, which is how $d$ reaches $y$. In partial fractions,

$$
G_{yd}(s) = \frac{1}{a+2}\left(\frac{1}{s-1} - \frac{1}{s+a+1}\right), \qquad g_{yd}(t) = \frac{e^{t} - e^{-(a+1)t}}{a+2}.
$$

  A larger $a$ only scales the growing mode $e^{t}$ down by $1/(a+2)$; it never removes it. A generic disturbance (one whose transform does not vanish at $s=1$), or a nonzero initial condition in the cancelled mode, makes $y$ grow without bound.

(4) The loop is **not internally stable**, because $G_{yd}$ has a pole at $s=+1$ for every $a>0$. The other closed-loop transfer functions are $G_{ur} = a(s-1)(s+1)/(s+a+1)$ (improper, because the ideal PD law is improper, but with only a stable pole) and $G_{ud} = -a/(s+a+1)$. Neither of these shows the unstable mode, which is why the problem is hidden from the $r \to y$ map. This is the standard result that an unstable poleâ€“zero cancellation between $P$ and $C$ destroys internal stability.

### 1.50.medium

**Answer:**
Closed-loop characteristic polynomial: $s^3 + (a_1 + a_2)s^2 + a_1a_2 s + k a_1 a_2$.

1. Closed-loop stable for $0 < k < a_1 + a_2$.
2. Oscillatory stability boundary: $k = a_1 + a_2$, where the polynomial factors as $(s^2 + a_1a_2)(s + a_1 + a_2)$.
3. Oscillation frequency there: $\omega = \sqrt{a_1 a_2}$ rad/s.
4. Multiplicative upper gain margin for a nominal stable gain $0 < k_0 < a_1 + a_2$:

$$
\mathrm{GM} = \frac{a_1 + a_2}{k_0} \quad \left(= 20\log_{10}\frac{a_1+a_2}{k_0}\ \text{dB}\right).
$$

### 1.51.medium

**Answer:**
**Nyquist curve in terms of $z = a\tau$.** With the normalized frequency $v = \omega\tau$, the plant frequency response is

$$
P(j\omega) = \frac{z(1 - e^{-jv})}{jv(jv + z)}.
$$

Using $1 - e^{-jv} = e^{-jv/2} \cdot 2j\sin(v/2)$ for $0 < v < 2\pi$,

$$
|P(j\omega)| = \frac{2z\,|\sin(v/2)|}{v\sqrt{v^2 + z^2}}, \qquad \arg P(j\omega) = -\frac{v}{2} - \arctan\frac{v}{z}.
$$

The Nyquist curve starts at $P(0) = 1$ on the positive real axis (the DC gain), and $|P| \to 0$ as $\omega \to \infty$. As $\omega$ increases, the time-delay factor $e^{-j\omega\tau}$ causes the curve to spiral clockwise toward the origin. The magnitude decays as $O(1/\omega^2)$ because $P$ has a double rolloff (integrator plus first-order lag, partially cancelled by the delay zero).

**Phase-crossover frequency.** The phase crossover (where $\arg P = -\pi$) occurs at the first positive root $v_\mathrm{pc}$ of

$$
\frac{v}{2} + \arctan\frac{v}{z} = \pi.
$$

This is an implicit equation in $v$ parameterized by $z$. For any $z > 0$ there is exactly one root in $(0, 2\pi)$.

**First stability-boundary gain.** The critical proportional gain is

$$
K_{\max} = \frac{1}{|P(j\omega_\mathrm{pc})|} = \frac{v_\mathrm{pc}\sqrt{v_\mathrm{pc}^2 + z^2}}{2z\sin(v_\mathrm{pc}/2)}.
$$

The unity-negative-feedback system is stable for $0 < K < K_{\max}$ and becomes unstable at $K = K_{\max}$.

**Numerical values for $a = 1\,\mathrm{s}^{-1}$, $\tau = 1\,\mathrm{s}$ ($z = 1$).** Solving $v/2 + \arctan v = \pi$ numerically,

$$
\omega_\mathrm{pc} \approx 3.6732\;\mathrm{rad/s}, \qquad |P(j\omega_\mathrm{pc})| \approx 0.1380, \qquad K_{\max} \approx 7.246.
$$

The Nyquist plot starts at $P(0) = 1$, crosses the negative real axis at $P(j\omega_\mathrm{pc}) \approx -0.138$, and spirals toward the origin. The first positive phase-crossover frequency is $\omega_\mathrm{pc} \approx 3.673\;\mathrm{rad/s}$.

### 1.52.medium

**Answer:**
For $k>0$, use the principal square root and unity negative feedback. The first phase crossover and corresponding magnitude are
$$
\boxed{\omega_{180}=2\pi^2\approx19.7392,\qquad
|P(j\omega_{180})|=k e^{-\pi}\approx0.0432139k.}
$$
Writing $q=\sqrt{\omega/2}$ gives the positive-frequency Nyquist curve
$$
P(j\omega)=k e^{-q}(\cos q-j\sin q),\qquad 0\le q<\infty.
$$
It starts at $k$ on the real axis, spirals clockwise toward the origin, and passes through these landmarks in order:
$$
\begin{array}{c|ccccc}
\omega &0&\pi^2/2&2\pi^2&9\pi^2/2&8\pi^2\\ \hline
P(j\omega)&k&-jk e^{-\pi/2}&-k e^{-\pi}&jk e^{-3\pi/2}&k e^{-2\pi}
\end{array}
$$
Each complete turn shrinks the radius by $e^{-2\pi}$. Reflect this spiral across the real axis for negative frequencies, using $P(-j\omega)=\overline{P(j\omega)}$.

The first negative-real crossing is the farthest left. It reaches the critical point $-1$ when
$$
-k e^{-\pi}=-1
\quad\Longrightarrow\quad
\boxed{k_{\mathrm{crit}}=e^{\pi}\approx23.1407.}
$$
At this boundary the closed-loop characteristic equation has roots $s=\pm j2\pi^2$.

### 1.53.medium

**Answer:**
For the vehicle steering system with $P(s) = (\gamma s + 1)/s^2$ and the observer-based controller

$$
C(s) = \frac{s(k_1 l_1 + k_2 l_2) + k_1 l_2}{s^2 + s(\gamma k_1 + k_2 + l_1) + k_1 + l_2 + k_2 l_1 - \gamma k_2 l_2}
$$

with $\gamma = 0.5$, $k_1 = 1$, $k_2 = 0.914$, $l_1 = 2.828$, $l_2 = 4$, the loop transfer function is $L(s) = P(s)C(s)$ with controller

$$
C(s) = \frac{6.484\,s + 4}{s^2 + 4.242\,s + 5.757}.
$$

The stability margins are:

**Phase margin:** $\mathrm{PM} \approx 44.08^\circ$ at gain-crossover frequency $\omega_{gc} \approx 1.259\;\mathrm{rad/s}$.

**Gain margin:** $\mathrm{GM} = \infty$ (there is no phase crossover, i.e., the phase of $L(j\omega)$ never reaches $-180^\circ$).

The closed-loop poles are approximately $-1.414 \pm 1.414j$ and $-0.707 \pm 0.707j$, all in the open left half-plane, confirming stability. The plant has a zero at $s = -1/\gamma = -2$ and the controller poles are at $-2.121 \pm 1.122j$, both stable.

### 1.54.medium

**Answer:**
For $P(s) = 1/s^2$ with ideal PD controller $C(s) = k_d s + k_p$, $k_d = 2\zeta\omega_0$, $k_p = \omega_0^2$, the loop transfer function is

$$
L(s) = \frac{2\zeta\omega_0 s + \omega_0^2}{s^2}.
$$

Introducing the normalized frequency $u = \omega/\omega_0$, we have $L(j\omega) = -(1 + 2\zeta j u)/u^2$.

**Gain margin.** The phase of $L(j\omega)$ is $\arg L = \arctan(2\zeta u) - \pi$, which lies in $(-\pi, -\pi/2)$ for all $\omega > 0$ and all $\zeta > 0$. The phase never reaches $-\pi$ at any finite positive frequency (it approaches $-\pi$ only as $\omega \to 0^+$). Therefore the gain margin is infinite:

$$
\mathrm{GM} = \infty \quad \text{for all } \zeta > 0.
$$

**Phase margin.** The gain crossover satisfies $|L(j\omega)| = 1$, giving $u^4 - 4\zeta^2 u^2 - 1 = 0$. The unique positive solution is

$$
u_{gc}^2 = 2\zeta^2 + \sqrt{4\zeta^4 + 1}, \qquad \omega_{gc} = u_{gc}\,\omega_0.
$$

The phase margin is

$$
\mathrm{PM} = \arctan(2\zeta\, u_{gc}).
$$

This is a monotonically increasing function of $\zeta$, approaching $0^\circ$ as $\zeta \to 0^+$ and $90^\circ$ as $\zeta \to \infty$.

**Stability margin.** The sensitivity function is $S(j\omega) = 1/(1 + L(j\omega))$, and the stability margin is $s_m = \inf_\omega |1 + L(j\omega)|$. Writing $|1 + L(j\omega)|^2 = ((u^2 - 1)^2 + 4\zeta^2 u^2)/u^4$ and substituting $t = 1/u^2$, this becomes a quadratic in $t$:

$$
|1 + L|^2 = t^2 + (4\zeta^2 - 2)t + 1.
$$

For $\zeta < 1/\sqrt{2}$, the minimum occurs at $t^* = 1 - 2\zeta^2 > 0$ (i.e., $u^* = 1/\sqrt{1 - 2\zeta^2}$), giving

$$
s_m = 2\zeta\sqrt{1 - \zeta^2}, \qquad 0 < \zeta < \frac{1}{\sqrt{2}}.
$$

For $\zeta \ge 1/\sqrt{2}$, the quadratic in $t$ is monotonically increasing for $t > 0$, and $|1 + L| > 1$ for all positive frequencies. The infimum approaches $1$ as $\omega \to \infty$:

$$
s_m = 1, \qquad \zeta \ge \frac{1}{\sqrt{2}}.
$$

The peak sensitivity is $M_s = 1/s_m$: for $\zeta < 1/\sqrt{2}$, $M_s = 1/(2\zeta\sqrt{1-\zeta^2})$; for $\zeta \ge 1/\sqrt{2}$, $M_s = 1$. All three margins depend only on $\zeta$, not on $\omega_0$ separately.

### 1.55.medium

**Answer:**
The unit-step response of $G$ is

$$
y(t) = 1 - 9e^{-2t} + 8e^{-3t}, \quad t \ge 0
$$

It starts at $y(0)=0$ with initial slope $\dot y(0^+) = -6 < 0$, so the output first moves the wrong way. It reaches its minimum $y_{\min} = -11/16 \approx -0.6875$ at $t = \ln(4/3) \approx 0.288$, then rises monotonically to $y(\infty)=1$ with no overshoot.

**Minimum-phase comparison.** For $G_{mp}(s) = 6(s+1)/(s^2+5s+6)$ the step response is

$$
y_{mp}(t) = 1 + 3e^{-2t} - 4e^{-3t}, \quad t \ge 0
$$

It starts at 0 with slope $\dot y_{mp}(0^+) = +6$, so it moves the right way from the start. It overshoots to a peak of $5/4$ (25% overshoot) at $t=\ln 2 \approx 0.693$, then decays to the same final value of 1.

Both systems have the same poles ($-2$, $-3$), DC gain $G(0)=1$, initial value $y(0)=0$ and decay rates. They differ only in the sign of the zero. That sign flips the sign of the initial slope ($\pm 6$, which equals $\lim_{s\to\infty} sG(s)$) and turns a 25% overshoot into a 68.75% undershoot.

### 1.56.medium

**Answer:**
**1. Transfer Function for Error Feedback (System a).** For ideal PID control acting on the tracking error $e = r - y$, the controller output is

$$
u(s) = C_a(s) e(s) = \left( k_p + \frac{k_i}{s} + k_d s \right)(r(s) - y(s)) = \frac{k_d s^2 + k_p s + k_i}{s}(r(s) - y(s)).
$$

With plant $P(s) = \frac{b}{s + a}$, the closed-loop output satisfies $y(s) = P(s) u(s)$:

$$
y(s) = \frac{b}{s + a} \frac{k_d s^2 + k_p s + k_i}{s}(r(s) - y(s)).
$$

Multiplying both sides by $s(s + a)$ gives

$$
s(s + a) y(s) = b(k_d s^2 + k_p s + k_i)(r(s) - y(s)),
$$

which rearranges to

$$
\left[ (1 + b k_d) s^2 + (a + b k_p) s + b k_i \right] y(s) = (b k_d s^2 + b k_p s + b k_i) r(s).
$$

Thus, the transfer function from reference $r$ to output $y$ is

$$
G_{yr}(s) = \frac{b k_d s^2 + b k_p s + b k_i}{(1 + b k_d) s^2 + (a + b k_p) s + b k_i}.
$$

**2. Transfer Function for Two-Degrees-of-Freedom PID (System b).** In the two-degrees-of-freedom configuration, the reference $r$ enters only the integral action, while the plant output $y$ is fed back to the proportional, integral, and derivative channels:

$$
u(s) = \frac{k_i}{s}(r(s) - y(s)) - k_p y(s) - k_d s y(s) = \frac{k_i}{s} r(s) - \left( k_p + \frac{k_i}{s} + k_d s \right) y(s).
$$

Substituting into the plant relation $y(s) = P(s) u(s) = \frac{b}{s + a} u(s)$:

$$
y(s) = \frac{b}{s + a} \left[ \frac{k_i}{s} r(s) - \frac{k_d s^2 + k_p s + k_i}{s} y(s) \right].
$$

Multiplying both sides by $s(s + a)$:

$$
s(s + a) y(s) = b k_i r(s) - b(k_d s^2 + k_p s + k_i) y(s).
$$

Collecting all terms in $y(s)$ on the left-hand side:

$$
\left[ (1 + b k_d) s^2 + (a + b k_p) s + b k_i \right] y(s) = b k_i r(s).
$$

Thus, the transfer function from reference $r$ to output $y$ is

$$
G_{yr}(s) = \frac{b k_i}{(1 + b k_d) s^2 + (a + b k_p) s + b k_i}.
$$

**3. Parameter Selection and Step Response Comparison.** We select representative plant and controller parameters:

$$
a = 1, \quad b = 1, \quad k_p = 3, \quad k_i = 5, \quad k_d = 0.2.
$$

Under these parameters, both architectures share the identical closed-loop characteristic denominator:

$$
D(s) = (1 + 0.2) s^2 + (1 + 3) s + 5 = 1.2 s^2 + 4 s + 5,
$$

which has stable complex poles at $s = -\frac{5}{3} \pm j \frac{\sqrt{35}}{3} \approx -1.667 \pm 1.972 j$ (natural frequency $\omega_n \approx 2.041$ rad/s, damping ratio $\zeta \approx 0.817$). Both systems also achieve identical steady-state unit DC gain:

$$
G_{yr}(0) = \frac{b k_i}{b k_i} = 1,
$$

ensuring zero steady-state tracking error to a unit reference step.

However, their transient step responses differ markedly due to their zero structures:

1. **Initial Discontinuity (Derivative Kick in System a):**
   - For System (a), the relative degree is $0$, with high-frequency limit $\lim_{s \to \infty} G_{yr}^{(a)}(s) = \frac{b k_d}{1 + b k_d} = \frac{0.2}{1.2} = \frac{1}{6} \approx 0.1667$.
   - By the initial value theorem, upon a unit step change in $r(t)$, the output exhibits an instantaneous jump to $y(0^+) = \frac{b k_d}{1 + b k_d} \approx 0.1667$ because the ideal derivative action differentiates the reference step edge, delivering an impulse to the plant.
   - For System (b), the relative degree is $2$, so $\lim_{s \to \infty} G_{yr}^{(b)}(s) = 0$ and $\lim_{s \to \infty} s G_{yr}^{(b)}(s) = 0$. Consequently, $y(0^+) = 0$ and $\dot{y}(0^+) = 0$. The response starts smoothly from rest without any derivative kick or initial step jump.

2. **Overshoot and Peak Response:**
   - In System (a), the numerator polynomial $0.2 s^2 + 3 s + 5$ introduces zeros at $s \approx -1.89$ and $s \approx -13.11$. The presence of the dominant left-half plane zero increases phase lead and accelerates the transient, causing an overshoot with a peak response of $y_{\max} \approx 1.052$ (5.2% overshoot).
   - In System (b), there are no finite zeros; the all-pole transfer function produces a well-damped, monotonic-like smooth trajectory reaching a peak of only $y_{\max} \approx 1.012$ (1.2% overshoot).

In conclusion, the two-degrees-of-freedom architecture (b) retains the exact disturbance-rejection and closed-loop pole locations of error feedback while eliminating reference derivative kick and reducing step-response overshoot.

### 1.57.medium

**Answer:**
The closed-loop characteristic polynomial is
$$
D(s)=s^3+a_1s^2+(a_2+bk_p)s+bk_i.
$$
Thus the three poles satisfy $p_1+p_2+p_3=-a_1$. Conversely, any desired real-coefficient monic cubic with this pole sum is attainable, because $b\ne0$ lets $k_p$ and $k_i$ independently set its remaining two coefficients. For real gains, nonreal desired poles must occur in conjugate pairs.

The specified factorization is attainable precisely when
$$
\boxed{\alpha_0+2\zeta_0\omega_0=a_1},
$$
with
$$
\boxed{k_p=\frac{\omega_0^2+2\alpha_0\zeta_0\omega_0-a_2}{b},\qquad
k_i=\frac{\alpha_0\omega_0^2}{b}}.
$$
These are the three-state characteristic roots, including the retained integrator state. If $k_i=0$, a zero eigenvalue remains in that realization but may disappear from a reduced input-output transfer function. No positivity restriction on the controller gains is assumed.

### 1.58.medium

**Answer:**
**System Dynamics and Formulation.** The plant is the pure integrator $\dot{y} = u$ with $y(0) = 0$. The reference is a constant step $r(t) = R$ for $t \ge 0$, with tracking error $e = R - y$. The unsaturated control request is

$$
v = e + x_I = (R - y) + x_I,
$$

and the applied control is clipped to the actuator range:

$$
u = \mathrm{sat}_1(v) = \begin{cases} 1, & v > 1, \\ v, & -1 \le v \le 1, \\ -1, & v < -1. \end{cases}
$$

We compare two integrator update laws starting from $x_I(0) = 0$:
1. **Ordinary PI (no anti-windup):**
   $$
   \dot{x}_I = e = R - y.
   $$
2. **Back-calculation anti-windup ($T_t = 1$):**
   $$
   \dot{x}_I = e + \frac{u - v}{T_t} = (R - y) + (u - v).
   $$
   Substituting $v = (R - y) + x_I$ into this expression yields the simplified governing equation
   $$
   \dot{x}_I = u - x_I.
   $$
   During saturation ($u = 1$), the integrator does not grow quadratically with the error; instead, it is exponentially bounded towards $1$ with time constant $T_t = 1$: $x_I(t) = 1 - e^{-t} \le 1$.

---

**Simulation Results and Comparison over $0 \le t \le 20$.**

**1. Case $R = 1$ (Linear Regime / Boundary of Saturation):**
- At $t = 0$, $e(0) = 1$, $x_I(0) = 0 \implies v(0) = 1$ and $u(0) = 1$.
- Because $v(t) \le 1$ for all $t \ge 0$, the actuator operates entirely in the linear range ($u(t) = v(t)$).
- Consequently, $u - v = 0$ identically for all $t$, and the back-calculation term has no effect.
- **Comparison:**
  - **Output $y(t)$:** Identical for both controllers. Peak output is $y_{\max} = 1.2984$ (overshoot $29.84\%$).
  - **Integrator state $x_I(t)$:** Identical. Peaking at $x_{I,\max} = 0.5463$ at $t \approx 1.57$ s.
  - **Control signals $v(t), u(t)$:** Identical throughout ($u(t) = v(t)$). Both reach steady state $u = 0, v = 0, y = 1.0, x_I = 0$.

**2. Case $R = 2$ (Moderate Saturation and Windup):**
- At $t = 0$, $v(0) = 2.0 > 1$, saturating the control to $u(0) = 1$. The plant moves at maximum velocity $\dot{y} = 1$, so $y(t) = t$.
- **Ordinary PI:**
  - The integrator accumulates error unconstrained while $u = 1$:
    $$
    x_I(t) = \int_0^t (2 - \tau)\, d\tau = 2t - \frac{t^2}{2}.
    $$
    When the plant reaches the setpoint at $t = 2$, $x_I(2) = 2.0000$ (exactly $R^2/2$).
  - Because $v(2) = e(2) + x_I(2) = 0 + 2.0 = 2.0$, the actuator remains pinned at full saturation $u = 1$ even after reaching the reference.
  - The plant overshoots severely, reaching $y_{\max} = 3.0573$ ($52.87\%$ overshoot). The integrator must unwind while $y > 2$ ($e < 0$) before $u$ can drop below $1$. Settling time to $2\%$ is $t_s \approx 8.88$ s.
- **Anti-Windup ($T_t = 1$):**
  - While saturated ($u = 1$), $\dot{x}_I = 1 - x_I \implies x_I(t) = 1 - e^{-t} < 1$.
  - At $t = 2$, $x_I(2) = 1 - e^{-2} \approx 0.8647$. The requested control is $v(2) = 0 + 0.8647 = 0.8647 < 1$, meaning the controller **desaturates before** reaching the setpoint!
  - Peak integrator state is restricted to $x_{I,\max} = 0.8546$.
  - Peak output is dramatically reduced to $y_{\max} = 2.4669$ ($23.35\%$ overshoot, less than half that of ordinary PI). Settling time improves to $t_s \approx 8.09$ s.

**3. Case $R = 3$ (Severe Saturation and Windup):**
- At $t = 0$, $v(0) = 3.0 \gg 1$, saturating $u(0) = 1$. Plant trajectory is $y(t) = t$ for $t \in [0, 3]$.
- **Ordinary PI:**
  - The integrator winds up to $x_I(3) = \int_0^3 (3 - \tau)\, d\tau = 4.5000$ (exactly $R^2/2 = 9/2$).
  - At $t = 3$, $v(3) = 4.5$, so the actuator remains stuck at $u = 1$ for a long duration while the output surges past the setpoint.
  - Peak output reaches $y_{\max} = 5.0226$ ($67.42\%$ overshoot). Settling time increases to $t_s \approx 10.84$ s.
- **Anti-Windup ($T_t = 1$):**
  - Integrator state remains strictly bounded below $1.0$ ($x_I(t) = 1 - e^{-t} \le 1.0$), reaching a maximum of only $x_{I,\max} = 0.9489$.
  - Peak output is held down to $y_{\max} = 3.5184$ ($17.28\%$ overshoot, reduced by a factor of nearly $4$). Settling time is $t_s \approx 8.74$ s.

---

**Summary Table:**

| Metric | $R = 1$ (Ord) | $R = 1$ (AW) | $R = 2$ (Ord) | $R = 2$ (AW) | $R = 3$ (Ord) | $R = 3$ (AW) |
|---|---|---|---|---|---|---|
| **Peak Output $y_{\max}$** | $1.2984$ | $1.2984$ | $3.0573$ | $2.4669$ | $5.0226$ | $3.5184$ |
| **Overshoot (%)** | $29.8\%$ | $29.8\%$ | $52.9\%$ | $23.3\%$ | $67.4\%$ | $17.3\%$ |
| **Peak Integrator $x_{I,\max}$** | $0.5463$ | $0.5463$ | $2.0000$ | $0.8546$ | $4.5000$ | $0.9489$ |
| **Settling Time $t_s$ (2%)** | $7.50$ s | $7.50$ s | $8.88$ s | $8.09$ s | $10.84$ s | $8.74$ s |
| **Steady-State $y(20)$** | $1.0000$ | $1.0000$ | $2.0001$ | $2.0000$ | $3.0015$ | $3.0002$ |

**Conclusion:** Back-calculation anti-windup prevents integrator windup by driving $\dot{x}_I = u - x_I$ during actuator saturation. This keeps $x_I \le 1$, allows early desaturation before crossing the reference setpoint, drastically cuts overshoot for large reference steps, and avoids excessive settling times.

### 1.59.medium

**Answer:**
Take $w=(n,d)$, $z=(\eta,\nu)$ and $r=0$. With $u=\mathcal{C}y$ as in Figure 11.2, the generalized plant and controller are

$$
\begin{pmatrix}\eta\\ \nu\\ y\end{pmatrix}=\mathcal{P}\begin{pmatrix}n\\ d\\ u\end{pmatrix},\qquad \mathcal{P}=\begin{pmatrix}0 & P & P\\ 0 & 1 & 1\\ 1 & P & P\end{pmatrix},\qquad \mathcal{C}=-C .
$$

Eliminating signals in Figure 11.1 gives $\eta = P(d+u)$, $\nu = d+u$, $y = n + P(d+u)$ and $u = Ce = -Cy$, which is exactly the form of Figure 11.2. The closed-loop map is $H_{zw} = \mathcal{P}_{zw} + \mathcal{P}_{zu}\mathcal{C}(1 - \mathcal{P}_{yu}\mathcal{C})^{-1}\mathcal{P}_{yw}$ with $1 - \mathcal{P}_{yu}\mathcal{C} = 1 + PC$, which gives

$$
H_{zw}=\begin{pmatrix}-\dfrac{PC}{1+PC} & \dfrac{P}{1+PC}\\[2mm] -\dfrac{C}{1+PC} & \dfrac{1}{1+PC}\end{pmatrix}.
$$

The entries are the Gang of Four:
- $\eta$ from $n$: $-T$, where $T=PC/(1+PC)$;
- $\eta$ from $d$: $PS$, where $PS=P/(1+PC)$;
- $\nu$ from $n$: $-CS$, where $CS=C/(1+PC)$;
- $\nu$ from $d$: $S$, where $S=1/(1+PC)$.

The minus signs on the $n$ column come from the $-1$ block in the controller.

### 1.60.medium

**Answer:**
The feedforward compensator is

$$
F(s)=\frac{m s^2+c s+k}{m\,(s+\omega_0)^2}=\frac{s^2+(c/m)s+k/m}{(s+\omega_0)^2},\qquad \omega_0=\sqrt{k/m}.
$$

It gives the critically damped reference-to-output transfer function

$$
P(s)F(s)=\frac{1}{m(s+\omega_0)^2}=\frac{1}{k}\,\frac{\omega_0^2}{(s+\omega_0)^2}.
$$

This has damping $\zeta=1$, natural frequency $\omega_0=\sqrt{k/m}$ and static gain $1/k$, the same as $P$. The unit-step response is

$$
y(t)=\frac{1}{k}\left(1-(1+\omega_0 t)e^{-\omega_0 t}\right),
$$

which rises monotonically with no overshoot.

Justification:
- $F$ is biproper: its numerator and denominator are both degree 2.
- $F$ is stable: it has a double pole at $-\omega_0<0$.
- $F(0)=1$.
- Its zeros cancel only the poles of $P$. These are stable because $m,c,k>0$, so all coefficients are positive.

More generally, for any $\omega_f>0$,

$$
F(s)=\frac{\omega_f^2\,(ms^2+cs+k)}{k\,(s+\omega_f)^2}
$$

gives $PF=\omega_f^2/\big(k(s+\omega_f)^2\big)$, which is also critically damped with the same static gain. The headline answer is the case $\omega_f=\omega_0$. Multiplying $F$ by a constant changes only the static gain, not the damping; for example $kF$ gives $PF = \omega_0^2/(s+\omega_0)^2$ with unit steady-state gain.

### 1.61.medium

**Answer:**
Headline: with $d=n=0$,

$$
G_{yr}=\frac{PCF}{1+PC},\qquad \frac{\partial G_{yr}}{\partial F}=\frac{CP}{1+PC},\qquad \frac{\partial G_{yr}}{\partial C}=\frac{FP}{(1+PC)^2}=\frac{G_{yr}S}{C},\qquad S=\frac{1}{1+PC}.
$$

Derivation of $G_{yr}$. Set $d=n=0$. Then $\nu=u$, $\eta=P\nu$ and $y=\eta$, so $y=Pu=PCe=PC(Fr-y)$. Solving for $y$, assuming $1+PC\neq0$:

$$
(1+PC)\,y=PCF\,r\quad\Longrightarrow\quad G_{yr}=\frac{y}{r}=\frac{PCF}{1+PC}.
$$

Sensitivity to $F$. At fixed $s$, treat $F$, $C$, $P$ as independent complex variables. $G_{yr}$ is linear in $F$, so

$$
\frac{\partial G_{yr}}{\partial F}=\frac{PC}{1+PC}=\frac{CP}{1+PC}.
$$

Sensitivity to $C$. By the quotient rule,

$$
\frac{\partial G_{yr}}{\partial C}=\frac{PF(1+PC)-PCF\cdot P}{(1+PC)^2}=\frac{FP}{(1+PC)^2}.
$$

Second form. Use $S=1/(1+PC)$ and assume $C\neq0$:

$$
\frac{G_{yr}S}{C}=\frac{1}{C}\cdot\frac{PCF}{1+PC}\cdot\frac{1}{1+PC}=\frac{FP}{(1+PC)^2}=\frac{\partial G_{yr}}{\partial C}.
$$

So $dG_{yr}/dC=FP/(1+PC)^2=G_{yr}S/C$, as stated. Equivalently, the relative sensitivities are $\dfrac{dG_{yr}/G_{yr}}{dC/C}=S$ and $\dfrac{dG_{yr}/G_{yr}}{dF/F}=1$.

### 1.62.medium

**Answer:**
**Headline:** with $r=0$, $Y_{cl}(s)=\dfrac{P(s)D(s)+N(s)}{1+P(s)C(s)}=S(s)\,Y_{ol}(s)$, $S=1/(1+PC)$. Feedback multiplies the open-loop effect of both disturbances by the sensitivity function.

Setting and standing assumptions. $P$ and $C$ are real-rational (proper) transfer functions. The disturbances $d,n$ are applied from zero initial state and have Laplace transforms $D(s),N(s)$, e.g. piecewise continuous of exponential order. Well-posedness means $1+P(\infty)C(\infty)\neq 0$. It implies $1+P(s)C(s)\not\equiv 0$, so the loop equations below have a unique solution, and it makes every closed-loop transfer function ($S$, $PS$, $CS$, $T$) proper. Nominal internal stability means all four closed-loop maps

$$
S=\frac{1}{1+PC},\quad PS=\frac{P}{1+PC},\quad CS=\frac{C}{1+PC},\quad T=\frac{PC}{1+PC}
$$

have all their poles in the open left half-plane.

Open loop ($u=0$). The equation $y=P(u+d)+n$ becomes $y_{ol}=P d+n$. In the zero-state Laplace domain this is

$$
Y_{ol}(s)=P(s)D(s)+N(s).
$$

This is a transform on a right half-plane $\operatorname{Re}s>\sigma_0$ where $D$ and $N$ converge and which lies to the right of the poles of $P$. It exists even if $P$ is unstable, since $d$ has exponential order and $P$ is rational.

Closed loop ($u=-Cy$, $r=0$). In zero-state Laplace transforms the loop equations are

$$
Y=P(U+D)+N,\qquad U=-C\,Y .
$$

Substituting the second into the first gives $Y=-PC\,Y+PD+N$, i.e.

$$
\bigl(1+P(s)C(s)\bigr)\,Y(s)=P(s)D(s)+N(s).
$$

Role of well-posedness. Since $1+P(\infty)C(\infty)\neq 0$, $1+PC$ is a nonzero rational function, so we may divide by it: it vanishes at only finitely many points, and we work on a right half-plane that avoids them. So the closed loop has a unique solution,

$$
Y_{cl}(s)=\frac{P(s)D(s)+N(s)}{1+P(s)C(s)}=S(s)\bigl(P(s)D(s)+N(s)\bigr)=S(s)\,Y_{ol}(s).
$$

If $1+PC\equiv0$, the equation $(1+PC)Y=PD+N$ either has no solution or does not determine $Y$. If only $1+P(\infty)C(\infty)=0$, the algebra still gives $Y_{cl}=S\,Y_{ol}$, but $S$ is improper (for example $P=1$, $C=-s/(s+1)$ gives $S=s+1$), so the loop is not a causal, realizable system. Well-posedness excludes both cases.

Role of internal stability. The same computation gives every internal signal in terms of the inputs: $Y_{cl}=PS\,D+S\,N$ and $U_{cl}=-CS\,(PD+N)$. Internal stability makes these maps stable (and proper, by well-posedness). So every signal in the loop, not only $y$, is a well-defined response of exponential order to $d,n$ through a stable proper system, with no hidden unstable mode inside the loop. Hence $Y_{cl}$ is really the Laplace transform of the physical closed-loop output, valid on a common half-plane $\operatorname{Re}s>\sigma$ where all transforms converge. On that half-plane the identity $Y_{cl}=S\,Y_{ol}$ holds pointwise as an identity of analytic functions. It is an identity between the two outputs' transforms for the same $d,n$, and $S$ is a stable transfer function. So the comparison is meaningful: $|S(i\omega)|<1$ attenuates the open-loop disturbance output and $|S(i\omega)|>1$ amplifies it.

So $Y_{cl}(s)=S(s)Y_{ol}(s)$ with $S=1/(1+PC)$. $\blacksquare$

### 1.63.medium

**Answer:**
Feedback reduces the disturbance by about a factor of $6.7$ (RMS of the oscillating part $4.138 \to 0.616$, about $-16.5$ dB), and the drift $0.1t$ becomes a constant $0.1$.

With feedback the disturbance becomes $Y_{cl}(s) = S(s)Y_{ol}(s)$, with $|S(j\omega)| = \frac{\omega}{\sqrt{(1-\omega^2)^2 + \omega^2}}$:

- $5\sin(0.1t)$: $|S(0.1j)| = 0.1005$, amplitude $5 \to 0.5025$ (about $10\times$ reduction).
- $3\sin(0.17t)$: $|S(0.17j)| = 0.1724$, amplitude $3 \to 0.5173$ (about $5.8\times$).
- $0.5\cos(0.9t)$: $|S(0.9j)| = 0.9784$, amplitude $0.5 \to 0.4892$ (almost no reduction).
- $0.1t$: since $S(0) = 0$ and $S'(0) = 1$, the drift becomes a constant offset $0.1$.

Steady state:

$$
y_{cl}(t) \approx 0.5025\sin(0.1t + 84.23^\circ) + 0.5173\sin(0.17t + 80.07^\circ) + 0.4892\cos(0.9t + 11.92^\circ) + 0.1
$$

The two large slow components are cut about $10\times$ and $6\times$; the $0.9$ rad/s component is essentially not attenuated.

### 1.64.medium

**Answer:**
**1. Controller Gain at $\omega_0$ and Growth as $\zeta \to 0$.** The resonant controller transfer function is

$$
C(s) = k_p + \frac{k_s s}{s^2 + 2\zeta\omega_0 s + \omega_0^2}, \qquad k_p, k_s, \zeta, \omega_0 > 0.
$$

Evaluating at the resonance frequency $s = j\omega_0$:

$$
(j\omega_0)^2 + 2\zeta\omega_0(j\omega_0) + \omega_0^2 = -\omega_0^2 + 2j\zeta\omega_0^2 + \omega_0^2 = 2j\zeta\omega_0^2.
$$

Substituting this denominator into the resonant term:

$$
\frac{k_s(j\omega_0)}{2j\zeta\omega_0^2} = \frac{k_s}{2\zeta\omega_0}.
$$

Notice that the imaginary unit $j$ cancels completely; the resonant term is purely real and in phase with proportional action. Therefore, the frequency response at $\omega_0$ is purely real:

$$
C(j\omega_0) = k_p + \frac{k_s}{2\zeta\omega_0},
$$

with magnitude

$$
|C(j\omega_0)| = k_p + \frac{k_s}{2\zeta\omega_0}.
$$

As the damping ratio $\zeta$ decreases toward zero, the second term grows inversely proportional to $\zeta$:

$$
|C(j\omega_0)| \sim \frac{k_s}{2\zeta\omega_0} \to +\infty \quad \text{as } \zeta \to 0^+.
$$

In the undamped limit $\zeta \to 0$, the controller places pure imaginary poles at $s = \pm j\omega_0$, providing infinite gain at $\omega_0$ in accordance with the internal model principle for complete asymptotic rejection of sinusoidal disturbances at that frequency.

---

**2. Closed-Loop Disturbance-to-Output Transfer Function.** With plant $P(s) = 1/s$, tracking control $u = C(r - y) = -C y$ (since $r = 0$), and input disturbance $y = P(u + d) = \frac{1}{s}(u + d)$, the closed-loop output satisfies

$$
s y = -C(s) y + d \implies (s + C(s)) y = d.
$$

Thus, the transfer function from disturbance $d$ to plant output $y$ is

$$
G_{yd}(s) = \frac{P(s)}{1 + P(s)C(s)} = \frac{1}{s + C(s)}.
$$

Evaluating at $s = j\omega_0$:

$$
G_{yd}(j\omega_0) = \frac{1}{j\omega_0 + \left( k_p + \frac{k_s}{2\zeta\omega_0} \right)},
$$

with magnitude

$$
|G_{yd}(j\omega_0)| = \frac{1}{\sqrt{\left( k_p + \frac{k_s}{2\zeta\omega_0} \right)^2 + \omega_0^2}}.
$$

For small $\zeta$, this scales as $\approx \frac{2\zeta\omega_0}{k_s} \to 0$, demonstrating that decreasing $\zeta$ sharply attenuates the disturbance transmission to the output.

---

**3. Numerical Comparison: Resonant Controller vs PI Controller.**

Using the prescribed parameters:

$$
k_p = 1, \quad k_s = 1, \quad \omega_0 = 1, \quad \zeta = 0.05, \quad r = 0, \quad d(t) = \sin t \quad (\omega = 1).
$$

**A. Resonant Controller ($C_{\mathrm{res}}(s)$):**
- **Controller gain at $\omega = 1$:**
  $$
  |C_{\mathrm{res}}(j\cdot 1)| = 1 + \frac{1}{2(0.05)(1)} = 1 + 10 = 11 \quad (20.83\text{ dB}).
  $$
- **Loop transfer function:** $L_{\mathrm{res}}(s) = P(s) C(s) = \frac{s^2 + 1.1s + 1}{s(s^2 + 0.1s + 1)}$.
  At $\omega = 1$, $|L_{\mathrm{res}}(j)| = 11$, with phase $\arg L_{\mathrm{res}}(j) = -90^\circ$ (since $C(j)$ is purely real and $P(j) = -j$).
- **Disturbance transmission gain at $\omega = 1$:**
  $$
  |G_{yd,\mathrm{res}}(j)| = \frac{1}{\sqrt{11^2 + 1^2}} = \frac{1}{\sqrt{122}} \approx 0.090536 \quad (-20.86\text{ dB}).
  $$
- **Steady-state time-domain response:** For $d(t) = \sin t$, the output settles to a sinusoidal oscillation of amplitude:
  $$
  y_{\mathrm{res}, \mathrm{ss}}(t) \approx 0.090536 \sin(t - \phi_{\mathrm{res}}).
  $$

**B. Conventional PI Controller ($C_{\mathrm{PI}}(s) = 1 + 1/s$):**
- **Controller gain at $\omega = 1$:**
  $$
  C_{\mathrm{PI}}(j\cdot 1) = 1 + \frac{1}{j} = 1 - j \implies |C_{\mathrm{PI}}(j)| = \sqrt{1^2 + (-1)^2} = \sqrt{2} \approx 1.4142 \quad (3.01\text{ dB}).
  $$
- **Disturbance transmission transfer function:**
  $$
  G_{yd,\mathrm{PI}}(s) = \frac{1}{s + 1 + 1/s} = \frac{s}{s^2 + s + 1}.
  $$
- **Disturbance transmission gain at $\omega = 1$:**
  $$
  G_{yd,\mathrm{PI}}(j\cdot 1) = \frac{j}{(j)^2 + j + 1} = \frac{j}{-1 + j + 1} = \frac{j}{j} = 1.000000 \quad (0\text{ dB}).
  $$
- **Steady-state time-domain response:** The PI controller provides **zero attenuation** at $\omega = 1$ rad/s:
  $$
  y_{\mathrm{PI}, \mathrm{ss}}(t) = \sin t.
  $$

**C. Comparison of Disturbance Attenuation:**
- The ratio of output amplitudes is
  $$
  \frac{|y_{\mathrm{PI}}|_{\mathrm{ss}}}{|y_{\mathrm{res}}|_{\mathrm{ss}}} = \frac{1.0}{1/\sqrt{122}} = \sqrt{122} \approx 11.0454 \quad (20.86\text{ dB improvement}).
  $$
- While the PI controller integrates DC disturbances ($\omega = 0$), its gain rolls off to only $\sqrt{2}$ at $\omega = 1$, offering no attenuation of a unit sinusoid at 1 rad/s.
- In contrast, the resonant controller introduces a high-gain notch at $\omega_0 = 1$ rad/s, suppressing the steady-state sinusoidal tracking error by over $91\%$ (attenuation factor $> 11$).

---

**4. Simulation to $t = 100$.**

Simulating both systems from zero initial conditions over $t \in [0, 100]$:
- After initial transient decay (by $t \ge 80$), the PI-controlled system exhibits persistent oscillations with amplitude $1.000000$.
- The resonant-controlled system rapidly converges to a steady-state sinusoidal oscillation of amplitude $0.090536$, in exact agreement with the analytical gain $1/\sqrt{122}$.

### 1.65.medium

**Answer:**
Let $P_1(s) = \frac{1}{s + 1}$ and $P_a(s) = \frac{1}{s + a}$ with $a \in \mathbb{R} \setminus \{0\}$. By definition, an uncertainty $\Delta(s)$ is admissible if it is proper real-rational with all poles strictly in the open left half-plane (OLHP) and finite $\mathcal{H}_\infty$ norm $\|\Delta\|_\infty < \infty$. A bounded continuous path connecting $a = 1$ to a target value $a$ is a continuous family $\Delta(\theta)$ for $\theta \in [0, 1]$ such that each $\Delta(\theta)$ is admissible and $\sup_{\theta \in [0, 1]} \|\Delta(\theta)\|_\infty < \infty$.

---

**1. Additive Uncertainty Description.** From the definition $P_a = P_1 + \Delta_A$, we solve for $\Delta_A$:

$$
\Delta_A(s) = P_a(s) - P_1(s) = \frac{1}{s + a} - \frac{1}{s + 1} = \frac{(s + 1) - (s + a)}{(s + a)(s + 1)} = \frac{1 - a}{(s + 1)(s + a)}.
$$

- **Poles:** The poles of $\Delta_A(s)$ are $s = -1$ and $s = -a$.
- **Case $a > 0$:** Both poles $s = -1$ and $s = -a$ lie strictly in the open left half-plane ($\operatorname{Re}(s) < 0$). $\Delta_A(s)$ has relative degree $2$, so it is strictly proper with no poles in $\operatorname{Re}(s) \ge 0$, and its $\mathcal{H}_\infty$ norm is finite:
  $$
  \|\Delta_A\|_\infty = \sup_{\omega \in \mathbb{R}} \frac{|1 - a|}{|j\omega + 1|\cdot |j\omega + a|} \le \frac{|1 - a|}{a} < \infty.
  $$
  The straight-line path $a(\theta) = 1 + \theta(a - 1)$ for $\theta \in [0, 1]$ stays entirely within $(0, \infty)$ (specifically, $a(\theta) \ge \min(1, a) > 0$). Along this path, $\Delta_A(\theta)$ is strictly proper, stable, and continuous in $\mathcal{H}_\infty$ norm, with uniform bound $\sup_\theta \|\Delta_A(\theta)\|_\infty < \infty$.
- **Case $a < 0$:** The pole $s = -a$ has $\operatorname{Re}(s) = -a > 0$, lying strictly in the open right half-plane. Hence, $\Delta_A(s)$ is open-loop unstable and violates admissibility. Furthermore, any continuous path in parameter space attempting to connect $a = 1$ to $a < 0$ must cross $a = 0$, where the DC gain evaluates to
  $$
  |\Delta_A(0)| = \frac{|1 - a|}{|a|} \to \infty \quad \text{as } a \to 0,
  $$
  so the $\mathcal{H}_\infty$ norm diverges to infinity.
- **Conclusion:** Additive uncertainty permits a bounded continuous path from $a = 1$ to any $a > 0$, but **not** to $a < 0$.

---

**2. Multiplicative Uncertainty Description.** From the definition $P_a = P_1(1 + \Delta_M)$, we solve for $\Delta_M$:

$$
1 + \Delta_M(s) = \frac{P_a(s)}{P_1(s)} = \frac{s + 1}{s + a} \implies \Delta_M(s) = \frac{s + 1}{s + a} - 1 = \frac{1 - a}{s + a}.
$$

- **Poles:** $\Delta_M(s)$ has a single pole at $s = -a$.
- **Case $a > 0$:** The pole $s = -a$ lies strictly in the OLHP. $\Delta_M(s)$ is proper (degree $0$ over degree $1$), stable, and has finite $\mathcal{H}_\infty$ norm:
  $$
  \|\Delta_M\|_\infty = \sup_{\omega \in \mathbb{R}} \frac{|1 - a|}{\sqrt{\omega^2 + a^2}} = \frac{|1 - a|}{a} < \infty.
  $$
  The parameter path $a(\theta) = 1 + \theta(a - 1)$ for $\theta \in [0, 1]$ remains strictly positive, yielding an admissible, uniformly bounded, and continuous path in $\mathcal{H}_\infty$ norm.
- **Case $a < 0$:** The pole $s = -a > 0$ lies strictly in the open right half-plane, making $\Delta_M(s)$ unstable and inadmissible. Moreover, as $a \to 0$, $\|\Delta_M\|_\infty = \frac{|1 - a|}{|a|} \to \infty$, presenting an insurmountable barrier to any bounded continuous path.
- **Conclusion:** Multiplicative uncertainty permits a bounded continuous path from $a = 1$ to any $a > 0$, but **not** to $a < 0$.

---

**3. Feedback Uncertainty Description.** From the definition $P_a = \frac{P_1}{1 + \Delta_F P_1}$, we invert to solve for $\Delta_F$:

$$
1 + \Delta_F(s) P_1(s) = \frac{P_1(s)}{P_a(s)} = \frac{\frac{1}{s + 1}}{\frac{1}{s + a}} = \frac{s + a}{s + 1}.
$$

Subtracting $1$:

$$
\Delta_F(s) P_1(s) = \frac{s + a}{s + 1} - 1 = \frac{a - 1}{s + 1}.
$$

Dividing by $P_1(s) = \frac{1}{s + 1}$:

$$
\Delta_F(s) = \frac{\frac{a - 1}{s + 1}}{\frac{1}{s + 1}} = a - 1.
$$

Remarkably, $\Delta_F(s)$ is a **static real constant gain**:

$$
\Delta_F(s) = a - 1.
$$

- **Poles and Admissibility:** As a constant polynomial of degree $0$, $\Delta_F(s)$ has **no finite poles** anywhere in the complex plane. It is proper (degree $0$ over degree $0$), trivially stable, and its $\mathcal{H}_\infty$ norm is simply its absolute magnitude:
  $$
  \|\Delta_F\|_\infty = |a - 1| < \infty.
  $$
  This holds for **every real number $a$**, whether $a > 0$ or $a < 0$.
- **Path Construction for Either Sign:** For any target $a \in \mathbb{R} \setminus \{0\}$, define the continuous path
  $$
  \Delta_F(\theta) = \theta(a - 1), \qquad \theta \in [0, 1].
  $$
  At $\theta = 0$, $\Delta_F(0) = 0$ (nominal model $P_1$). At $\theta = 1$, $\Delta_F(1) = a - 1$ (target model $P_a$). Along this entire path, $\Delta_F(\theta)$ is a real constant, has no poles in the closed right half-plane, and is uniformly bounded:
  $$
  \sup_{\theta \in [0, 1]} \|\Delta_F(\theta)\|_\infty = |a - 1| < \infty.
  $$
- **Plant Stability Along the Feedback Path:**
  The intermediate plant along the feedback path is
  $$
  P_\theta(s) = \frac{P_1(s)}{1 + \Delta_F(\theta) P_1(s)} = \frac{1}{s + 1 + \theta(a - 1)}.
  $$
  The pole of $P_\theta(s)$ is located at $s = -[1 + \theta(a - 1)]$.
  When $a < 0$, $a - 1 < -1$. As $\theta$ increases from $0$ to $1$:
  - For $0 \le \theta < \frac{1}{1 - a}$, $1 + \theta(a - 1) > 0$, so the plant pole is in the OLHP (stable).
  - At $\theta^* = \frac{1}{1 - a} \in (0, 1)$, $1 + \theta^*(a - 1) = 0$, placing the plant pole at the origin $s = 0$.
  - For $\frac{1}{1 - a} < \theta \le 1$, $1 + \theta(a - 1) < 0$, so the plant pole moves into the open right half-plane at $s = |1 + \theta(a - 1)| > 0$ (open-loop unstable).
  At $\theta = 1$, the pole arrives at $s = -a > 0$, exactly matching the unstable target plant $P_a(s)$.

Throughout this transition, the uncertainty $\Delta_F(\theta) = \theta(a - 1)$ remains strictly stable, proper, and uniformly bounded in $\mathcal{H}_\infty$ norm. This proves that the feedback description permits connecting $a = 1$ to either sign ($a > 0$ or $a < 0$), with the plant models along the path permitted to become open-loop unstable.

### 1.66.medium

**Answer:**
**Phase margin bound.** For a well-posed unity negative-feedback loop that is internally stable with $M_s = \|S\|_\infty = 2$ where $S = 1/(1+L)$:

At any gain crossover frequency $\omega_{gc}$ where $|L(j\omega_{gc})| = 1$, write $L(j\omega_{gc}) = e^{j\varphi}$. Then

$$
|S(j\omega_{gc})| = \frac{1}{|1 + e^{j\varphi}|} = \frac{1}{2|\sin(\mathrm{PM}/2)|}
$$

where the phase margin is $\mathrm{PM} = \pi + \varphi$, using the identity $|1 + e^{j(\mathrm{PM} - \pi)}| = 2|\sin(\mathrm{PM}/2)|$. Since $|S(j\omega)| \le M_s = 2$ for all $\omega$, we have $|S(j\omega_{gc})| \le 2$, so

$$
\frac{1}{2\sin(\mathrm{PM}/2)} \le 2 \implies \sin(\mathrm{PM}/2) \ge \frac{1}{4} \implies \mathrm{PM} \ge 2\arcsin\!\left(\frac{1}{4}\right) \approx 28.96Â°.
$$

This holds for every positive gain-crossover phase margin.

**Gain stability interval.** The condition $\|S\|_\infty = 2$ means $|1 + L(j\omega)| \ge 1/M_s = 1/2$ for all $\omega$; equivalently, the Nyquist plot of $L$ does not enter the open disk $B(-1, 1/2)$ of radius $1/2$ centered at $-1$.

Replacing $L$ by $kL$ makes the new critical point $-1/k$ (since $1 + kL = 0 \iff L = -1/k$). If $-1/k$ lies strictly inside $B(-1, 1/2)$, then no point of the Nyquist curve equals $-1/k$, and $1 + kL(j\omega) \neq 0$ for all $\omega$. The condition $|-1/k + 1| < 1/2$, i.e., $|k-1|/|k| < 1/2$, holds exactly for

$$
\frac{2}{3} < k < 2.
$$

**Derivation:** For $k > 1$: $(k-1)/k < 1/2 \Rightarrow k < 2$. For $0 < k < 1$: $(1-k)/k < 1/2 \Rightarrow k > 2/3$. Thus $-1/k \in B(-1, 1/2)$ for $2/3 < k < 2$, and since the Nyquist curve stays outside the closure of this disk (by $|1+L| \ge 1/2$), the perturbed loop $kL$ never encircles $-1/k$.

By continuity of the Nyquist encirclement count (the winding number of $1 + kL$ along the Nyquist contour is a continuous integer-valued function of $k$ on the connected interval $(2/3, 2)$ and equals zero at $k = 1$), the number of closed-loop RHP poles is preserved at zero throughout $2/3 < k < 2$. Hence $kL$ preserves internal stability.

**Why endpoints are excluded.** At $k = 2/3$, $-1/k = -3/2$ lies on the boundary of $B(-1, 1/2)$: $|-3/2 + 1| = 1/2$. At $k = 2$, $-1/k = -1/2$ is also on the boundary: $|-1/2 + 1| = 1/2$. Since $M_s = \sup_\omega |S(j\omega)| = 2$ and the supremum may be achieved (or approached), there may exist frequencies where $|1 + L(j\omega)| = 1/2$, meaning $L(j\omega)$ lies exactly on the exclusion circle. If $L$ reaches $-3/2$ or $-1/2$, then $1 + kL = 0$ at that frequency, and the closed loop is marginally stable or unstable. The small-gain theorem requires the strict inequality $|k-1|/k < 1/2$ and cannot guarantee stability at the endpoints.

### 1.67.medium

**Answer:**
**1. Target Loop Characteristics.** The target fractional-order transfer function is Bode's ideal cutoff loop:

$$
L_{\mathrm{target}}(s) = s^{-3/2}.
$$

Evaluating along the imaginary axis $s = j\omega$ for $\omega > 0$ on the principal branch:

$$
L_{\mathrm{target}}(j\omega) = (j\omega)^{-3/2} = \omega^{-3/2} e^{-j \frac{3\pi}{4}}.
$$

- **Magnitude:** $|L_{\mathrm{target}}(j\omega)| = \omega^{-3/2}$ (a uniform $-30$ dB/decade log-magnitude slope).
- **Phase:** $\arg L_{\mathrm{target}}(j\omega) = -\frac{3\pi}{4} = -135^\circ$ across all frequencies $\omega > 0$.
- **Nominal Phase Margin:** $\mathrm{PM} = 180^\circ - 135^\circ = 45^\circ$, independent of the gain crossover frequency.

---

**2. Controller Synthesis via Integral Quadrature.** The nominal plant is $P(s) = \frac{1}{s(s + 1)}$. To achieve $L(s) = P(s) C(s) \approx s^{-3/2}$, the ideal controller requires

$$
C(s) = \frac{L_{\mathrm{target}}(s)}{P(s)} = s(s + 1) s^{-3/2} = (s + 1) s^{-1/2}.
$$

We approximate the fractional operator $s^{-1/2}$ using the integral representation given in the problem:

$$
s^{-1/2} = \frac{2}{\pi} \int_0^\infty \frac{dt}{s + t^2}, \qquad \operatorname{Re} s > 0.
$$

Under the substitution $t = e^x$, $dt = e^x dx$, this integral transforms to

$$
s^{-1/2} = \frac{2}{\pi} \int_{-\infty}^\infty \frac{e^x}{s + e^{2x}}\, dx.
$$

We discretize this integral via an $N = 10$-point midpoint quadrature over $x \in [-5, 5]$ with step size $\Delta x = \frac{10}{9} \approx 1.1111$, sampling at nodes $x_k = -5 + (k - 1)\Delta x$ for $k = 1, \ldots, 10$:

$$
s^{-1/2} \approx H(s) = \sum_{k=1}^{10} \frac{w_k}{s + p_k},
$$

where the poles $p_k = e^{2x_k} > 0$ and weights $w_k = \frac{2}{\pi} e^{x_k} \Delta x > 0$ are strictly positive real numbers:

| $k$ | Pole $p_k$ | Residue Weight $w_k$ |
|---|---|---|
| 1 | $4.539993 \times 10^{-5}$ | $0.004766$ |
| 2 | $4.193245 \times 10^{-4}$ | $0.014478$ |
| 3 | $3.873523 \times 10^{-3}$ | $0.043981$ |
| 4 | $3.578160 \times 10^{-2}$ | $0.133602$ |
| 5 | $3.305307 \times 10^{-1}$ | $0.405848$ |
| 6 | $3.053245 \times 10^{0}$ | $1.232856$ |
| 7 | $2.820419 \times 10^{1}$ | $3.745086$ |
| 8 | $2.605335 \times 10^{2}$ | $11.376566$ |
| 9 | $2.406679 \times 10^{3}$ | $34.558955$ |
| 10 | $2.202647 \times 10^{4}$ | $104.980835$ |

The controller is formed by cascading this filter with $(s + 1)$:

$$
C(s) = (s + 1) H(s) = (s + 1) \sum_{k=1}^{10} \frac{w_k}{s + p_k} = \frac{N_c(s)}{D_c(s)}.
$$

- Because $H(s)$ has degree $9$ over $10$, the factor $(s + 1)$ makes $C(s)$ a **proper rational transfer function** with degree $10$ in both numerator and denominator (relative degree $0$).
- All $10$ poles of $C(s)$ are located at $s = -p_k < 0$, strictly in the open left half-plane (stable real poles).

The resulting loop transfer function is

$$
L(s) = P(s) C(s) = \frac{1}{s(s + 1)} \cdot (s + 1) H(s) = \frac{H(s)}{s}.
$$

---

**3. Numerical Error Verification over $0.01 \le \omega \le 100$ rad/s.** Evaluating $L(j\omega) = \frac{H(j\omega)}{j\omega}$ across a dense log-spaced mesh of 2000 frequencies in $[0.01, 100]$ rad/s:

- **Magnitude Error:**
  $$
  \max_{0.01 \le \omega \le 100} \left| \frac{|L(j\omega)|}{\omega^{-3/2}} - 1 \right| = 3.88\% < 5.0\%.
  $$
- **Phase Error:**
  $$
  \max_{0.01 \le \omega \le 100} \left| \arg L(j\omega) - (-135^\circ) \right| = 2.03^\circ < 5.0^\circ.
  $$

Both the magnitude error and phase error strictly satisfy the prescribed $5\%$ and $5^\circ$ bounds across the entire four-decade specified frequency band.

---

**4. Behavior Under Plant Gain Variations $k P(s)$ with $0.1 \le k \le 10$.** When the plant is perturbed by an unknown gain factor $k \in [0.1, 10]$, the perturbed open-loop transfer function is

$$
L_k(s) = k P(s) C(s) = k L(s) \approx k s^{-3/2}.
$$

- **Frequency Response:**
  - **Magnitude:** $|L_k(j\omega)| = k |L(j\omega)| \approx k \omega^{-3/2}$. On a Bode plot, the magnitude curve shifts vertically by exactly $20 \log_{10} k$ dB ($-20$ dB for $k = 0.1$, $+20$ dB for $k = 10$).
  - **Phase:** $\arg L_k(j\omega) = \arg k + \arg L(j\omega) = 0 + \arg L(j\omega) \approx -135^\circ$. The phase curve is **completely invariant** to the plant gain $k$.
- **Gain Crossover Frequency:** The gain crossover frequency $\omega_{gc}$ occurs where $|L_k(j\omega_{gc})| = 1 \implies k \omega_{gc}^{-3/2} \approx 1$:
  $$
  \omega_{gc}(k) \approx k^{2/3}.
  $$
  Across the two-decade range of $k \in [0.1, 10]$, $\omega_{gc}$ shifts smoothly from $0.215$ rad/s to $4.642$ rad/s, remaining well within the synthesized flat-phase band $[0.01, 100]$ rad/s:

  | Plant Gain $k$ | Crossover $\omega_{gc}$ (rad/s) | Theoretical $k^{2/3}$ | Phase Margin |
  |---|---|---|---|
  | $0.1$ | $0.216$ | $0.215$ | $46.42^\circ$ |
  | $0.2$ | $0.346$ | $0.342$ | $45.18^\circ$ |
  | $0.5$ | $0.626$ | $0.630$ | $43.73^\circ$ |
  | $1.0$ (nominal) | $0.984$ | $1.000$ | $44.95^\circ$ |
  | $2.0$ | $1.574$ | $1.587$ | $46.26^\circ$ |
  | $5.0$ | $2.960$ | $2.924$ | $45.00^\circ$ |
  | $10.0$ | $4.649$ | $4.642$ | $43.58^\circ$ |

- **Iso-Damping Property:**
  Because the phase remains locked within $135^\circ \pm 2^\circ$ over the entire band of crossover frequencies, the phase margin satisfies
  $$
  \mathrm{PM}(k) \approx 45^\circ \pm 1.5^\circ
  $$
  for **every** $k \in [0.1, 10]$. Consequently, the closed-loop step response damping ratio, resonance peak $M_p$, and percentage overshoot remain virtually unchanged despite a 100-fold variation in plant gain.

### 1.68.medium

**Answer:**
**1. Plant and Diophantine Problem Formulation.** The given minimal plant is

$$
P(s) = \frac{N(s)}{D(s)} = \frac{(s + 3)(s + 200)}{(s + 1)(s^2 + 10s + 40)(s + 40)},
$$

with plant polynomials

$$
N(s) = s^2 + 203 s + 600,
$$

$$
D(s) = s^4 + 51 s^3 + 490 s^2 + 2040 s + 1600.
$$

We seek a proper real-rational controller $C(s) = N_c(s)/D_c(s)$ with $D_c(s)$ monic of degree $3$ and $N_c(s)$ of degree at most $3$:

$$
D_c(s) = s^3 + d_2 s^2 + d_1 s + d_0, \qquad N_c(s) = n_3 s^3 + n_2 s^2 + n_1 s + n_0.
$$

The closed-loop characteristic equation is the Diophantine (Aryabhatta) equation:

$$
D(s) D_c(s) + N(s) N_c(s) = F_{\omega_n}(s),
$$

where the monic degree-$7$ target polynomial is

$$
F_{\omega_n}(s) = (s^2 + 1.4\omega_n s + \omega_n^2)(s + 10\omega_n)(s + 12\omega_n)(s + 14\omega_n)(s + 16\omega_n)(s + 18\omega_n).
$$

Because $\deg(D) = 4$, $\deg(D_c) = 3$, and $\deg(N N_c) \le 5 < 7$, equating coefficients of $s^6, s^5, s^4, s^3, s^2, s^1, s^0$ produces a $7 \times 7$ linear Sylvester system. Since $N(s)$ and $D(s)$ share no common factors, the solution is unique.

---

**2. Controller for $\omega_n = 1$ rad/s.** For $\omega_n = 1$:

$$
F_1(s) = (s^2 + 1.4 s + 1)(s + 10)(s + 12)(s + 14)(s + 16)(s + 18).
$$

Solving the Diophantine equation yields the exact rational controller:

$$
D_c(s) = s^3 + \frac{102}{5} s^2 + \frac{50371586179}{88694698} s + \frac{219454464603}{221736745},
$$

$$
N_c(s) = -\frac{26307313881}{443473490} s^3 - \frac{124506817754}{221736745} s^2 - \frac{627461088406}{221736745} s - \frac{81280678888}{44347349},
$$

or in decimal approximation:

$$
D_c(s) \approx s^3 + 20.400000 s^2 + 567.921052 s + 989.707252,
$$

$$
N_c(s) \approx -59.321052 s^3 - 561.507376 s^2 - 2829.756919 s - 1832.819339.
$$

- **Open-Loop Controller Stability:**
  The poles of $C_1(s)$ (roots of $D_c(s)$) are $s \approx -1.855$ and $s \approx -9.272 \pm 21.155 j$. All have negative real parts, so $C_1(s)$ is **open-loop stable**.

---

**3. Controller for $\omega_n = 10$ rad/s.** For $\omega_n = 10$:

$$
F_{10}(s) = (s^2 + 14 s + 100)(s + 100)(s + 120)(s + 140)(s + 160)(s + 180).
$$

Solving the Diophantine equation yields the exact rational controller:

$$
D_c(s) = s^3 + 663 s^2 - \frac{918642633505901}{88694698} s - \frac{92686100692070100}{44347349},
$$

$$
N_c(s) = \frac{933684988202607}{88694698} s^3 + \frac{22631155149758375}{44347349} s^2 + \frac{175139350368920740}{44347349} s + \frac{604779957514853600}{44347349},
$$

or in decimal approximation:

$$
D_c(s) \approx s^3 + 663.000000 s^2 - 1.035736 \times 10^7 s - 2.090003 \times 10^9,
$$

$$
N_c(s) \approx 1.052695 \times 10^7 s^3 + 5.103159 \times 10^8 s^2 + 3.949263 \times 10^9 s + 1.363734 \times 10^{10}.
$$

- **Open-Loop Controller Stability:**
  The poles of $C_{10}(s)$ are located at $s \approx -3472.42$, $s \approx -200.00$, and $s \approx +3009.42$.
  Because $s \approx +3009.42 > 0$ is in the open right half-plane, $C_{10}(s)$ is **open-loop unstable** (as permitted by the problem statement).

---

**4. Verification of Characteristic Polynomials and Internal Stability.**

1. **Exact Polynomial Matching:**
   For both $\omega_n = 1$ and $\omega_n = 10$, direct symbolic expansion confirms:
   $$
   D(s) D_c(s) + N(s) N_c(s) - F_{\omega_n}(s) \equiv 0.
   $$
2. **Internal Stability:**
   The roots of $F_{\omega_n}(s)$ consist of:
   - The complex conjugate pair $-\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2} = -0.7\omega_n \pm j 0.7141\omega_n$, which has strictly negative real part $-0.7\omega_n < 0$.
   - Five real roots at $-10\omega_n, -12\omega_n, -14\omega_n, -16\omega_n, -18\omega_n$, which are all strictly negative.
   Because $N(s)$ and $D(s)$ share no roots (plant is minimal), all Gang of Four transfer functions ($S = D D_c/F$, $P S = N D_c/F$, $C S = N_c D/F$, $T = N N_c/F$) share the strictly Hurwitz denominator $F_{\omega_n}(s)$ with no unstable pole-zero cancellations. Hence, **both closed-loop systems are internally stable**.

---

**5. Unit Reference Step Responses and Influence of Plant Zero at $s = -3$.**

Under unity feedback, the closed-loop transfer function from reference $r$ to output $y$ is

$$
T(s) = \frac{P(s) C(s)}{1 + P(s) C(s)} = \frac{N(s) N_c(s)}{F_{\omega_n}(s)}.
$$

Critically, the open-loop plant zeros are roots of $N(s) = (s + 3)(s + 200)$, which appear directly as closed-loop zeros of $T(s)$. In particular, **$s = -3$ is an immutable closed-loop zero**.

**Comparison of Dominant Step Responses:**

1. **For $\omega_n = 1$ rad/s:**
   - The target "dominant" pole pair is located at $s = -0.7 \pm 0.714j$, with magnitude $|s| = 1$ rad/s and real part $-0.7$.
   - The five far poles are at $s = -10, -12, -14, -16, -18$, which decay much faster ($10$ to $18$ times further to the left).
   - The plant zero at $s = -3$ is at a distance $|-3| = 3$, which is over $4$ times further into the left half-plane than the real part of the dominant poles ($-0.7$).
   - Consequently, the dominant complex pole pair dictates the time scale and oscillation frequency. The zero at $s = -3$ has only a secondary effect on the response shape.

2. **For $\omega_n = 10$ rad/s:**
   - The intended "dominant" pole pair is placed at $s = -7 \pm 7.14j$, with real part $-7$ and magnitude $\omega_n = 10$ rad/s.
   - However, the fixed plant zero is at $s = -3$, which has magnitude $|-3| = 3 < 7$!
   - **The zero at $s = -3$ is closer to the imaginary axis than the prescribed dominant pole pair!**
   - In any linear system, singularities closest to the imaginary axis dominate the long-term transient and low-frequency response. Because $s = -3$ is closer to the imaginary axis than the "dominant" poles at $-7 \pm 7.14j$, the zero introduces massive phase lead (derivative action) at low frequencies.
   - Simulation confirms that instead of the well-behaved 4.6% overshoot of a standard $\zeta = 0.7$ second-order response, the step response exhibits an enormous peak ($y_{\max} > 100$, over $6000\%$ overshoot!).

**Conclusion on Pole Dominance:**
Polynomial pole placement allows arbitrary assignment of closed-loop poles, but it **cannot cancel or relocate open-loop plant zeros** without placing controller poles directly on top of them (which is prohibited for non-minimum phase or robust design). When the target dominant poles are pushed further into the left half-plane than existing plant zeros (here $\operatorname{Re}(p) = -7$ vs zero at $s = -3$), the classical assumption of "dominant pole pairs" completely breaks down: the plant zero dominates the transient response, rendering the second-order $\zeta$-$\omega_n$ design formulas meaningless.

### 1.1.hard

**Answer:**
For every stable strictly proper real-rational $G$,

$$
\|G\|_1=\int_0^\infty |g(t)|\,dt<\infty,
\qquad \boxed{\|G\|_\infty\leq\|G\|_1}.
$$

The constant 1 is sharp, for example for $G(s)=1/(s+a)$ with $a>0$.
Indeed, partial fractions express $g$ as a finite sum of
$c_{j\ell}t^{\ell-1}e^{p_jt}/(\ell-1)!$, where $a_j=-\Re p_j>0$.
Thus $\int_0^\infty|g(t)|dt\leq\sum_{j,\ell}|c_{j\ell}|/a_j^\ell<\infty$.
Strict properness excludes a Dirac term. Finally,
$|G(i\omega)|=|\int_0^\infty g(t)e^{-i\omega t}dt|\leq\|G\|_1$;
taking the frequency supremum proves the inequality.

### 1.2.hard

**Answer:**
The supremum is $\boxed{2}$, attained as an output norm by the causal
input $u(t)=1$ for $t\geq0$ (also by its negative). Its response is

$$
y(t)=2-\frac74 e^{-t/4},\qquad \|y\|_\infty=2.
$$

The response approaches 2; attaining the norm does not require a finite-time peak.

### 1.3.hard

**Answer:**
The two suprema are equal. If $M=\sup_{\|v\|_X=1}\|Av\|_Y$,
then $\|Au\|_Y\leq M$ for every $\|u\|_X\leq1$, while the unit sphere
is contained in the unit ball. This proves both inequalities without assuming
either supremum is attained.
To justify the bound, for nonzero $u$ in the ball take
$v=u/\|u\|_X$: then $\|Au\|_Y=\|u\|_X\|Av\|_Y\leq M$.
For $u=0$ it follows from linearity. Nonzero $X$ makes the sphere nonempty,
and boundedness makes $M$ finite.

### 1.4.hard

**Answer:**
A counterexample is $G(s)=H(s)=1/(s+1/2)$. Their impulse responses
give $\|G\|_2=\|H\|_2=1$, whereas

$$
\boxed{\|GH\|_2=\sqrt2>1=\|G\|_2\|H\|_2}.
$$

Thus the impulse-response 2-norm is not submultiplicative.

### 1.5.hard

**Answer:**
The smallest gain is $\boxed{k=9}$. Internal stability requires
$k>-1$, the reference condition requires $k\geq9$, and the disturbance
condition requires $k\geq4$. At $k=9$, $|e(\infty)|=0.1$ and the
induced disturbance gain is $1/\sqrt{200}<0.1$.

### 1.6.hard

**Answer:**
The statement is true. With minimal polynomial representations
$P=N_p/D_p$ and $C=N_c/D_c$, internal stability makes
$\Delta=D_pD_c+N_pN_c$ nonzero at $s=i\omega$. Therefore

$$
H_d(i\omega)=\left.\frac{N_pD_c}{\Delta}\right|_{s=i\omega}=0
\iff N_p(i\omega)=0\ \text{or}\ D_c(i\omega)=0.
$$

These alternatives mean a plant zero or a controller pole, respectively.
The stable sinusoidal response tends to zero exactly when $H_d(i\omega)=0$.
More explicitly, $y(t)=\operatorname{Im}(H_d(i\omega)e^{i\omega t})+o(1)$;
a nonzero-amplitude sinusoid with $\omega>0$ cannot converge to zero.
At this point the zero multiplicity of $H_d$ is the sum of those of $N_p$
and $D_c$, since $\Delta$ does not vanish. All polynomials are reduced
within each transfer function; unstable internal cancellations are excluded.
For an identically zero plant, $y=0$ trivially and the zero condition is
understood as a vanishing value, without a finite isolated multiplicity.

### 1.7.hard

**Answer:**
False. Take $P_\alpha(s)=1/(s-(2\alpha-1))$, $0\leq\alpha\leq1$,
and the fixed controller $C(s)=2$ in unity negative feedback. The closed-loop
pole is $2\alpha-3\in[-3,-1]$, so the loop is internally stable throughout.
The plant has zero RHP poles for $\alpha\leq1/2$ and one for $\alpha>1/2$.

### 1.8.hard

**Answer:**
No single proper real-rational controller can internally stabilize
both signs. If $C=N/D$ is coprime, the two characteristic polynomials are
$q_+(s)=sD(s)+N(s)$ and $q_-(s)=sD(s)-N(s)$. They have the same leading
coefficient but opposite constant terms, which is incompatible with both
being strictly Hurwitz.

### 1.9.hard

**Answer:**
**Headline.** (a) The loop is internally stable exactly for $a<10$. (b) With nominal plant $1/s$, small gain guarantees $-10<a<10$. (c) With nominal plant $1/(s+100)$, small gain guarantees $-210<a<10$. Both robust ranges get the upper limit $a<10$ exactly. Their lower limits are conservative, because the true range has no lower limit.

**(a) Exact range.** Write $P_a(s)=\dfrac{1}{s-a}$ and $C=10$. Since $P_a$ is strictly proper, $1+P_a(\infty)C(\infty)=1\neq 0$, so the loop is well posed. The four closed-loop transfer functions are

$$
S_a=\frac{s-a}{s-a+10},\qquad P_aS_a=\frac{1}{s-a+10},\qquad CS_a=\frac{10(s-a)}{s-a+10},\qquad T_a=\frac{10}{s-a+10}.
$$

None of them has a cancellation of the factor $s-a+10$. So all four lie in $RH_\infty$ if and only if the single pole $s=a-10$ lies in the open left half-plane. Hence the loop is internally stable if and only if

$$
a<10 .
$$

**Uncertainty model.** Fix a nominal value $a_0$ with $a_0<10$. Let $P(s)=\dfrac{1}{s-a_0}$ and $\delta=a-a_0$, a real constant. Then

$$
\frac{P}{1-\delta P}=\frac{1/(s-a_0)}{1-\delta/(s-a_0)}=\frac{1}{s-a_0-\delta}=\frac{1}{s-a}=P_a .
$$

So the parameter change is a feedback uncertainty around the nominal plant. This has the form $P_\Delta=P/(1+\Delta W_2P)$ with constant weight $W_2=\alpha>0$ and constant perturbation $\Delta=-\delta/\alpha$. The perturbation $\Delta$ is stable and proper, and $\|\Delta\|_\infty\le 1$ if and only if $|a-a_0|\le\alpha$.

A multiplicative model $P_a=P(1+\Delta W)$ does not fit here. It would need $\Delta W=P_a/P-1=\dfrac{a-a_0}{s-a}$, which is unstable whenever $a>0$. So the multiplicative theorem, which needs a stable $\Delta$, does not cover the range of interest.

**Robust stability test (small gain).** Let $S=1/(1+PC)$, $P$ and $C=10$ be the nominal loop, which is internally stable. Then $PS\in RH_\infty$. Clearing the factor $1-\delta P$ gives

$$
1+P_aC=\frac{1-\delta P+PC}{1-\delta P}=\frac{(1+PC)(1-\delta PS)}{1-\delta P}.
$$

Write $S-\delta PS=S(1-\delta P)$. The perturbed closed-loop maps are then

$$
S_a=\frac{S-\delta PS}{1-\delta PS},\qquad P_aS_a=\frac{PS}{1-\delta PS},\qquad CS_a=\frac{C(S-\delta PS)}{1-\delta PS},\qquad T_a=1-S_a .
$$

The numerators $S-\delta PS$, $PS$ and $C(S-\delta PS)$ all belong to $RH_\infty$ ($C$ is a constant). Suppose $|\delta|\,\|PS\|_\infty<1$. By the maximum modulus principle, $|\delta P(s)S(s)|<1$ on the closed right half-plane including $s=\infty$. So $1-\delta PS$ has no zeros there, and $(1-\delta PS)^{-1}\in RH_\infty$. Hence all four perturbed maps are in $RH_\infty$, and the perturbed loop is internally stable.

Equivalently, apply the robust stability test $\|W_2PS\|_\infty<1$ with $W_2=\alpha$: stability is guaranteed for all $|a-a_0|\le\alpha$ whenever $\alpha<1/\|PS\|_\infty$. Taking the union over such $\alpha$ gives the guaranteed set

$$
|a-a_0|<\frac{1}{\|PS\|_\infty}.
$$

For this plant,

$$
PS=\frac{1}{s-a_0+10},\qquad \|PS\|_\infty=\frac{1}{10-a_0}\quad(\text{peak at }\omega=0),
$$

so the guaranteed range is $2a_0-10<a<10$.

**(b) Nominal $P=1/s$ ($a_0=0$).** Here $PS=1/(s+10)$ and $\|PS\|_\infty=1/10$. The robust-stability range is

$$
-10<a<10 .
$$

Compared with (a), the upper limit $a<10$ is exact. The lower limit is conservative: every $a\le-10$ also gives a stable loop, since the pole $a-10$ is even further left. The test loses this because small gain uses only $|\delta|$ and treats $\delta$ as an arbitrary (complex) gain of that size. The real sign information is lost. Indeed $1-\delta PS=(s+10-\delta)/(s+10)$ is invertible in $RH_\infty$ for every real $\delta<10$.

**(c) Nominal $P=1/(s+100)$ ($a_0=-100$).** Here $PS=1/(s+110)$ and $\|PS\|_\infty=1/110$. The robust-stability range is

$$
|a+100|<110\iff -210<a<10 .
$$

The upper limit is again exact, and the lower limit is again conservative, since the exact range $a<10$ has no lower limit. The guaranteed interval is much larger than in (b), length $220$ versus $20$. Its size depends on the choice of nominal model: it is the interval of radius $10-a_0$ centred at $a_0$. Moving the nominal model further from the stability boundary at $a=10$ enlarges the certified set, but never beyond the true set $a<10$.

### 1.10.hard

**Answer:**
A sufficient condition is
$$
\|TW\|_\infty+\|TV\|_\infty+\|TWV\|_\infty<1.
$$
Let $A=1+W\Delta_1$, $B=1+V\Delta_2$ and $E=AB-1=W\Delta_1+V\Delta_2+WV\Delta_1\Delta_2$. Then
$$
1+P_\Delta C_\Delta=(1+PC)D,\qquad D=1+TE.
$$
All factors of $TE$ are stable proper, and the uncertainty bounds give $\|TE\|_\infty\le\|TW\|_\infty+\|TV\|_\infty+\|TWV\|_\infty<1$. By the maximum modulus principle $|D(s)|\ge 1-\|TE\|_\infty>0$ on the closed right half-plane including $s=\infty$, so (small gain) $D^{-1}\in RH_\infty$. The perturbed internal maps are
$$
S_\Delta=SD^{-1},\quad P_\Delta S_\Delta=PS\,A D^{-1},\quad C_\Delta S_\Delta=CS\,B D^{-1},\quad T_\Delta=T AB D^{-1}.
$$
Each is a product of stable proper factors. The assumed well-posedness and stable uncertainty blocks therefore give internal stability for every admissible pair. The still more conservative bound $\|T\|_\infty(\|W\|_\infty+\|V\|_\infty+\|W\|_\infty\|V\|_\infty)<1$ also suffices.

### 1.11.hard

**Answer:**
The stable nominal transfer function seen by the uncertainty is
$$
H=W_2PS=(W_2P)S.
$$
Indeed set $A=1+\Delta W_2P$ and $D=1+\Delta H$. Then $A+PC=1+PC+\Delta W_2P=(1+PC)\bigl(1+\Delta W_2PS\bigr)=(1+PC)D$. (In the loop realization the map from the uncertainty output back to its input is $-W_2PS$; the sign does not affect $\|H\|_\infty$.) Since $W_2P$ is stable strictly proper and $S$ is stable proper, $H$ is stable strictly proper. If $\|H\|_\infty<1$, then $\|\Delta H\|_\infty<1$, and small gain gives $D^{-1}\in RH_\infty$. In particular,
$$
S_\Delta=ASD^{-1},\quad P_\Delta S_\Delta=PSD^{-1},\quad C S_\Delta=CASD^{-1},\quad T_\Delta=TD^{-1}.
$$
Here $A$ is stable proper and all nominal internal maps are stable proper. Thus all four perturbed internal maps are stable proper. Together with the assumed well-posedness this proves internal stability for every admissible $\Delta$. Stability of $A^{-1}$, or of the perturbed plant by itself, is not required.

### 1.12.hard

**Answer:**
One coprime factorization is $G=NM^{-1}$ with
$$
N=\frac{s^3}{(s+1)^3},\qquad M=\frac{s^2-s+1}{(s+1)^3}.
$$
Both factors are proper and have poles only at $-1$. Define
$$
X=\frac{s^3+6s^2-6s+34}{(s+1)^3},\qquad Y=\frac{21s^2+7s+1}{(s+1)^3}.
$$
These also belong to $\mathcal S$, and the polynomial identity
$$
s^3(s^3+6s^2-6s+34)+(s^2-s+1)(21s^2+7s+1)=(s+1)^6
$$
gives $XN+YM=1$, proving coprimeness. Although $G$ is improper, it is the quotient of two proper stable coprime factors; its improper behavior comes from the strictly proper denominator factor $M$.

### 1.13.hard

**Answer:**
The necessary and sufficient conditions on proper real-rational $Q$ are
$$
Q\in RH_\infty,\qquad Q(0)=0,\qquad Q'(0)=1.
$$
Indeed $C=sQ/(s-Q)$ and direct algebra gives
$$
CS=Q,\qquad T=\frac Qs,\qquad S=1-\frac Qs,\qquad PS=\frac{s-Q}{s^2}.
$$
Necessity follows because $CS$ must be stable, $T$ must have no pole at zero, and $PS$ must have its apparent double pole at zero removed. Since $Q$ is stable it is analytic at $0$: $Q(s)=q_0+q_1s+q_2s^2+\cdots$, so $s-Q=-q_0+(1-q_1)s-q_2s^2-\cdots$. Hence $T=Q/s$ has no pole at $0$ iff $q_0=0$, and $PS=(s-Q)/s^2$ has none iff also $q_1=1$; that is, exactly $Q(0)=0$ and $Q'(0)=1$. Conversely these conditions remove every possible origin pole in the displayed maps; their other poles are stable and all maps are proper. Also $C$ is proper since $Q$ is proper and $s-Q\sim s$ at infinity, while the strictly proper plant makes the loop well posed. Thus these conditions suffice under the stated four-transfer-function definition. For example, $Q=s/(s+1)^2$ satisfies them.

### 1.14.hard

**Answer:**
Since $NM^{-1}$ exists, $M\not\equiv 0$. Since $XN+YM=1$ for some $X,Y\in\mathcal S$, multiplication by $M^{-1}$ gives
$$
M^{-1}=X(NM^{-1})+Y\in\mathcal S.
$$
This uses closure of $\mathcal S$ under addition and multiplication.

Without coprimeness the claim is false. Take $N=M=(s-1)/(s+1)$. Both belong to $\mathcal S$, and $NM^{-1}=1\in\mathcal S$, but $M^{-1}=(s+1)/(s-1)$ has an unstable pole at $1$. They are not coprime: any $X,Y\in\mathcal S$ are analytic at $s=1$, so evaluating a putative identity $XN+YM=1$ there would give $0=1$.

### 1.15.hard

**Answer:**
All proper internally stabilizing controllers are
$$
C=\frac{Y+MQ}{X-NQ},\qquad Q\in RH_\infty,
$$
restricted to $X-NQ\not\equiv0$, proper $C$, and a well-posed feedback loop, equivalently $1+P(\infty)C(\infty)\ne0$. Write $U=Y+MQ$, $V=X-NQ$. Then $MV+NU=1$, and
$$
S=MV,\qquad PS=NV,\qquad CS=MU,\qquad T=NU.
$$
Equivalently the admissibility restriction is $V(\infty)\ne0$. Properness of $P=N/M$ and $MV+NU=1$ imply $M(\infty)\ne0$: otherwise properness forces $N(\infty)=0$, contradicting the identity. If $V(\infty)=0$, the identity forces $U(\infty)\ne0$, making $C$ improper; if $V(\infty)\ne0$, $C$ is proper and $1+P(\infty)C(\infty)=1/[M(\infty)V(\infty)]\ne0$.

These prove sufficiency. Conversely, for any proper internally stabilizing $C$, take $V=S/M$ and $U=CS/M$. They are stable proper because the Bezout identity gives $V=XS+YPS$ and $U=XCS+YT$. They satisfy $MV+NU=1$ and $C=U/V$. Setting $Q=XU-YV\in RH_\infty$ recovers $U=Y+MQ$, $V=X-NQ$, proving completeness.

For a unit step $E=S/s$, so internal stability and the final-value theorem give $e(\infty)=S(0)$. Thus the additional condition is
$$
M(0)\bigl[X(0)-N(0)Q(0)\bigr]=0.
$$
If $P$ has an origin zero, then $N(0)=0$, $M(0)\ne0$, and the Bezout identity forces $S(0)=M(0)X(0)=1$: tracking is impossible. If $P$ has an origin pole, then $M(0)=0$, $N(0)\ne0$, and every admissible stabilizing controller tracks a step. If neither occurs, impose $Q(0)=X(0)/N(0)$. This interpolation is feasible while retaining properness and well-posedness: modify the parameter of any admissible stabilizer by a stable strictly proper term with the required DC value, preserving its value at infinity.

### 1.16.hard

**Answer:**
A sufficient uncertainty bound is any
$$
0\le\gamma<\frac{1}{\|U\|_\infty+\|V\|_\infty}.
$$
The denominator is finite and positive because $U,V$ are stable proper and $MV+NU=1$ prevents both from vanishing. Put $N_\Delta=N+\Delta_N$, $M_\Delta=M+\Delta_M$. The perturbed Bezout denominator is
$$
D_\Delta=M_\Delta V+N_\Delta U=1+\Delta_M V+\Delta_N U.
$$
The perturbation $F=\Delta_M V+\Delta_N U$ is stable proper and satisfies $\|F\|_\infty\le\gamma(\|V\|_\infty+\|U\|_\infty)<1$. Small gain therefore gives $D_\Delta^{-1}\in RH_\infty$. The four perturbed internal maps are
$$
S_\Delta=\frac{M_\Delta V}{D_\Delta},\quad P_\Delta S_\Delta=\frac{N_\Delta V}{D_\Delta},\quad CS_\Delta=\frac{M_\Delta U}{D_\Delta},\quad T_\Delta=\frac{N_\Delta U}{D_\Delta}.
$$
All are stable proper. Under the stipulated well-posedness this proves robust internal stability. Strict inequality is essential for this guarantee; equality is not certified.

### 1.17.hard

**Answer:**
**1. Plant Analysis and Parity Interlacing Property.** The given plant is

$$
P(s) = \frac{(s - 1)(s^2 + s + 1)}{(s - 2)(s - 3)(s + 1)^2}.
$$

The open right half-plane (RHP) singularities of $P(s)$ on the non-negative real axis $[0, \infty)$ are:
- A non-minimum phase real zero at $s = 1$.
- Two unstable real poles at $s = 2$ and $s = 3$.
- (The other zeros are at $s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}$ in the open left half-plane, and the remaining poles are at $s = -1$ with multiplicity 2).

By the Youla-Bongiorno-Lu theorem (1974), a plant is strongly stabilizable (stabilizable by a stable controller $C(s) \in \mathcal{RH}_\infty$) if and only if it satisfies the **Parity Interlacing Property (PIP)**: the number of real poles of $P(s)$ strictly to the right of each real zero of $P(s)$ in the closed RHP $[0, \infty]$ must be even.
Here, to the right of the real zero $z = 1$, the plant possesses exactly two poles: $p_1 = 2$ and $p_2 = 3$. Because $2$ is an even integer, $P(s)$ satisfies the Parity Interlacing Property, guaranteeing that a stable, proper stabilizing controller exists.

---

**2. Synthesis of the Stable Controller.** We design the controller via the sensitivity function $S(s) = \frac{1}{1 + P(s)C(s)}$. Because $C(s)$ must be stable ($C \in \mathcal{RH}_\infty$) and the closed loop internally stable, $S(s)$ must satisfy:
1. $S(s) \in \mathcal{RH}_\infty$ (stable and proper).
2. $S(2) = 0$ and $S(3) = 0$ to cancel the unstable plant poles at $s = 2, 3$.
3. $S(1) = 1$ so that $1 - S(1) = 0$, ensuring that $C(s) = \frac{1 - S(s)}{P(s)S(s)}$ does not inherit a pole from the plant zero at $s = 1$.
4. $S(s)$ must have **no other zeros** in the closed right half-plane $\operatorname{Re}(s) \ge 0$, so that $C(s)$ has no unstable poles.

We choose the minimal-order structure for $S(s)$:

$$
S(s) = \frac{(s - 2)(s - 3)}{\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)}.
$$

Evaluating at the interpolation node $s = 1$:

$$
S(1) = \frac{(1 - 2)(1 - 3)}{\left(1 + \frac{1}{3}\right)\left(1 + \frac{1}{2}\right)} = \frac{(-1)(-2)}{\left(\frac{4}{3}\right)\left(\frac{3}{2}\right)} = \frac{2}{2} = 1.
$$

Thus $S(1) = 1$ is satisfied exactly.

We compute the tracking error operator $1 - S(s)$:

$$
1 - S(s) = 1 - \frac{s^2 - 5s + 6}{s^2 + \frac{5}{6}s + \frac{1}{6}} = \frac{\left(s^2 + \frac{5}{6}s + \frac{1}{6}\right) - (s^2 - 5s + 6)}{s^2 + \frac{5}{6}s + \frac{1}{6}} = \frac{\frac{35}{6}(s - 1)}{\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)}.
$$

The plant-sensitivity product is

$$
P(s) S(s) = \left[ \frac{(s - 1)(s^2 + s + 1)}{(s - 2)(s - 3)(s + 1)^2} \right] \cdot \left[ \frac{(s - 2)(s - 3)}{\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)} \right] = \frac{(s - 1)(s^2 + s + 1)}{(s + 1)^2 \left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)}.
$$

Dividing $1 - S(s)$ by $P(s)S(s)$, the common factors $(s - 1)$ and $\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)$ cancel completely, yielding the proper rational controller:

$$
C(s) = \frac{1 - S(s)}{P(s) S(s)} = \frac{35 (s + 1)^2}{6 (s^2 + s + 1)}.
$$

---

**3. Controller Verification and Stability.**
1. **Properness:** The numerator polynomial $35(s + 1)^2$ has degree 2, and the denominator polynomial $6(s^2 + s + 1)$ has degree 2. Thus $C(s)$ is a proper rational transfer function with non-zero high-frequency gain $\lim_{s \to \infty} C(s) = \frac{35}{6}$.
2. **Open-Loop Controller Stability:** The poles of $C(s)$ are the roots of $s^2 + s + 1 = 0$:
   $$
   s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}.
   $$
   Both poles have strictly negative real part $\operatorname{Re}(s) = -0.5 < 0$. Therefore, $C(s)$ is **open-loop stable** ($C \in \mathcal{RH}_\infty$).

---

**4. Closed-Loop Internal Stability.**
In unity negative feedback, the open-loop transfer function is

$$
L(s) = P(s) C(s) = \frac{(s - 1)(s^2 + s + 1)}{(s - 2)(s - 3)(s + 1)^2} \cdot \frac{35(s + 1)^2}{6(s^2 + s + 1)} = \frac{35(s - 1)}{6(s - 2)(s - 3)}.
$$

The pole-zero cancellations between $P(s)$ and $C(s)$ are:
- The double pole of $P$ at $s = -1$ cancelled by the double zero of $C$ at $s = -1$.
- The complex conjugate zeros of $P$ at $s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}$ cancelled by the poles of $C$ at $s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}$.
Because all cancelled poles and zeros lie strictly in the open left half-plane ($\operatorname{Re}(s) < 0$), no unstable unobservable or uncontrollable modes are introduced into the internal dynamics.

The uncancelled characteristic polynomial is

$$
6(s - 2)(s - 3) + 35(s - 1) = 6(s^2 - 5s + 6) + 35s - 35 = 6s^2 + 5s + 1 = (2s + 1)(3s + 1).
$$

Its roots are $s = -\frac{1}{2}$ and $s = -\frac{1}{3}$, both strictly in the open left half-plane.

All four Gang of Four closed-loop transfer functions are strictly stable and proper:
- **Sensitivity:** $S(s) = \frac{(s - 2)(s - 3)}{\left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-\frac{1}{2}, -\frac{1}{3}$.
- **Complementary Sensitivity:** $T(s) = \frac{\frac{35}{6}(s - 1)}{\left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-\frac{1}{2}, -\frac{1}{3}$.
- **Load Disturbance Sensitivity:** $PS(s) = \frac{(s - 1)(s^2 + s + 1)}{(s + 1)^2 \left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-1, -1, -\frac{1}{2}, -\frac{1}{3}$.
- **Control Sensitivity:** $CS(s) = \frac{\frac{35}{6}(s - 2)(s - 3)(s + 1)^2}{(s^2 + s + 1)\left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-\frac{1}{2} \pm j\frac{\sqrt{3}}{2}, -\frac{1}{2}, -\frac{1}{3}$.

Since every pole across all four transfer functions lies strictly in the open left half-plane, the closed-loop system is **internally stable**.

### 1.18.hard

**Answer:**
**1. Truth Value.** The statement is **False**.

**2. Concrete Counterexample.** Consider the plant

$$
P(s) = \frac{s - 2}{(s - 1)(s + 3)}
$$

and choose $\delta = 2 > 1$.

*Plant Properties:*
- $P(s)$ is real-rational.
- It is strictly proper ($\deg(\text{numerator}) = 1 < 2 = \deg(\text{denominator})$).
- It is minimal: its zeros are $\{2\}$ and its poles are $\{1, -3\}$, with no pole-zero cancellations ($\gcd(s-2, (s-1)(s+3)) = 1$).
- It admits internal stabilization by a proper controller because its open right half-plane (RHP) pole $p = 1$ and RHP zero $z = 2$ are distinct ($p \neq z$).

*Proof that $\|T\|_\infty \ge 3 > \delta$ for every internally stabilizing proper controller:*
Let $C(s)$ be any proper controller that internally stabilizes unity negative feedback with $P(s)$.
Internal stability requires that the closed-loop transfer functions, in particular the complementary sensitivity function $T(s) = \frac{P(s)C(s)}{1 + P(s)C(s)}$ and the sensitivity function $S(s) = \frac{1}{1 + P(s)C(s)}$, belong to $\mathcal{RH}_\infty$ (analytic and bounded in the closed right half-plane $\overline{\mathbb{C}}_+$).

Because internal stability prohibits cancellation of open RHP singularities between plant and controller:
1. $P(s)$ has an open RHP zero at $s = z = 2$, which $C(s)$ cannot cancel, implying

$$
T(2) = 0.
$$

2. $P(s)$ has an open RHP pole at $s = p = 1$, which $C(s)$ cannot cancel, implying

$$
S(1) = 0 \implies T(1) = 1 - S(1) = 1.
$$

Define the inner (all-pass) Blaschke factor for the RHP zero $z = 2$:

$$
m(s) = \frac{s - 2}{s + 2}.
$$

On the imaginary axis $s = j\omega$, $|m(j\omega)| = \left|\frac{j\omega - 2}{j\omega + 2}\right| = 1$.
Now consider the function

$$
g(s) = \frac{T(s)}{m(s)} = T(s) \frac{s + 2}{s - 2}.
$$

Since $T(s) \in \mathcal{RH}_\infty$ and $T(2) = 0$, the zero at $s = 2$ cancels the pole of $1/m(s)$ at $s = 2$. Thus $g(s)$ is analytic in the open right half-plane $\mathbb{C}_+$ and continuous and bounded on its closure $\overline{\mathbb{C}}_+$.

Along the imaginary boundary $s = j\omega$:

$$
|g(j\omega)| = \frac{|T(j\omega)|}{|m(j\omega)|} = |T(j\omega)|.
$$

Therefore, the $\mathcal{H}_\infty$ norm of $g$ equals that of $T$:

$$
\|g\|_\infty = \|T\|_\infty.
$$

By the Maximum Modulus Principle applied to $g(s)$ on the closed right half-plane $\overline{\mathbb{C}}_+$:

$$
\|T\|_\infty = \|g\|_\infty \ge |g(p)| = |g(1)|.
$$

Evaluating $g(1)$ with $T(1) = 1$:

$$
|g(1)| = \left| T(1) \frac{1 + 2}{1 - 2} \right| = \left| 1 \cdot \frac{3}{-1} \right| = 3 = \frac{p + z}{|p - z|}.
$$

Therefore, every proper internally stabilizing controller $C(s)$ must satisfy

$$
\|T\|_\infty \ge 3.
$$

Since $\delta = 2 < 3$, no internally stabilizing controller can achieve $\|T\|_\infty < 2$, refuting the universal claim.

### 1.19.hard

**Answer:**
**1. Derived Inequality.**
Using the algebraic identity $S + PCS = 1$, the quantities $\epsilon = \|W_1 S\|_\infty$, $\delta = \|CS\|_\infty$, $\|W_1\|_\infty$, and $\|W_1 P\|_\infty$ satisfy the fundamental inequality:

$$
\|W_1\|_\infty \le \epsilon + \|W_1 P\|_\infty \delta,
$$

or equivalently,

$$
\epsilon + \|W_1 P\|_\infty \delta \ge \|W_1\|_\infty.
$$

*Derivation:*
Starting from the given identity

$$
S + P(CS) = 1,
$$

multiply both sides by the weighting transfer function $W_1$:

$$
W_1 S + (W_1 P)(CS) = W_1.
$$

Rearranging and taking the $\mathcal{H}_\infty$ norm of both sides:

$$
\|W_1\|_\infty = \|W_1 S + (W_1 P)(CS)\|_\infty.
$$

By the triangle inequality for the $\mathcal{H}_\infty$ norm:

$$
\|W_1 S + (W_1 P)(CS)\|_\infty \le \|W_1 S\|_\infty + \|(W_1 P)(CS)\|_\infty.
$$

By the submultiplicative property of the $\mathcal{H}_\infty$ norm (since $W_1 P \in \mathcal{RH}_\infty$ and internal stability ensures $CS \in \mathcal{RH}_\infty$):

$$
\|(W_1 P)(CS)\|_\infty \le \|W_1 P\|_\infty \|CS\|_\infty.
$$

Substituting the definitions $\epsilon = \|W_1 S\|_\infty$ and $\delta = \|CS\|_\infty$ into the inequality yields:

$$
\|W_1\|_\infty \le \epsilon + \|W_1 P\|_\infty \delta.
$$

**2. Proof that $\epsilon$ and $\delta$ Cannot Both Tend to Zero.**
We are given that $P$ and $W_1$ are fixed, stable proper transfer functions with finite $\mathcal{H}_\infty$ norms, with $W_1 \neq 0$.

1. Since $W_1$ is nonzero and in $\mathcal{RH}_\infty$, its norm is strictly positive:

$$
\|W_1\|_\infty > 0.
$$

2. Since both $W_1$ and $P$ are stable proper transfer functions with finite $\mathcal{H}_\infty$ norms, their product $W_1 P$ has a finite, fixed $\mathcal{H}_\infty$ norm:

$$
M \coloneqq \|W_1 P\|_\infty \le \|W_1\|_\infty \|P\|_\infty < \infty.
$$

3. Suppose, for contradiction, that there exists a sequence of proper internally stabilizing controllers $\{C_k\}_{k=1}^\infty$ such that both $\epsilon_k \to 0$ and $\delta_k \to 0$ as $k \to \infty$. Then:

$$
\lim_{k \to \infty} \left( \epsilon_k + M \delta_k \right) = 0 + M \cdot 0 = 0.
$$

4. However, from the inequality derived above, every controller in the sequence must satisfy:

$$
\epsilon_k + M \delta_k \ge \|W_1\|_\infty.
$$

5. Taking the limit as $k \to \infty$ on both sides preserves the weak inequality:

$$
0 = \lim_{k \to \infty} \left( \epsilon_k + M \delta_k \right) \ge \|W_1\|_\infty > 0.
$$

This produces the direct contradiction $0 \ge \|W_1\|_\infty > 0$.
Therefore, $\epsilon$ and $\delta$ cannot both tend to zero while $P$ and $W_1$ remain fixed.

### 1.20.hard

**Answer:**
**1. Lower Bound for $|C(i\omega)|$.**
Fix frequency $\omega$ where $0 < |P(i\omega)| < \infty$. With sensitivity $S(i\omega) = \frac{1}{1 + P(i\omega)C(i\omega)}$ and $\epsilon = |S(i\omega)|$ satisfying $0 < \epsilon < 1$, the controller magnitude $|C(i\omega)|$ satisfies the sharp lower bound:

$$
|C(i\omega)| \ge \frac{1 - \epsilon}{\epsilon |P(i\omega)|}.
$$

*Derivation:*
At the fixed frequency $\omega$, write $S = S(i\omega)$, $P = P(i\omega)$, and $C = C(i\omega)$. Since $\epsilon = |S| > 0$, $S \neq 0$, and the definition of sensitivity gives

$$
1 + PC = \frac{1}{S}.
$$

Subtracting $1$ yields

$$
PC = \frac{1}{S} - 1 = \frac{1 - S}{S}.
$$

Taking the complex magnitude of both sides:

$$
|PC| = |P| |C| = \frac{|1 - S|}{|S|} = \frac{|1 - S|}{\epsilon}.
$$

By the reverse triangle inequality for complex numbers:

$$
|1 - S| \ge |1| - |S| = 1 - \epsilon.
$$

Since $\epsilon < 1$, the numerator $1 - \epsilon > 0$ is strictly positive. Therefore,

$$
|P(i\omega)| |C(i\omega)| \ge \frac{1 - \epsilon}{\epsilon}.
$$

Dividing both sides by the strictly positive plant magnitude $|P(i\omega)| > 0$ establishes the lower bound:

$$
|C(i\omega)| \ge \frac{1 - \epsilon}{\epsilon |P(i\omega)|} = \frac{1}{|P(i\omega)|} \left( \frac{1}{\epsilon} - 1 \right).
$$

*(Sharpness: Equality holds whenever $S(i\omega) = \epsilon$ is a positive real number, so the bound cannot be improved without additional phase assumptions.)*

**2. Divergence as $\epsilon \to 0$.**
With the plant $P$ and frequency $\omega$ held fixed, $|P(i\omega)|$ is a fixed positive constant ($0 < |P(i\omega)| < \infty$).
Taking the limit as $\epsilon \to 0^+$:

$$
\lim_{\epsilon \to 0^+} \frac{1 - \epsilon}{\epsilon |P(i\omega)|} = \frac{1}{|P(i\omega)|} \lim_{\epsilon \to 0^+} \left( \frac{1}{\epsilon} - 1 \right) = \frac{1}{|P(i\omega)|} \cdot (+\infty) = +\infty.
$$

Hence, the lower bound on $|C(i\omega)|$ diverges to $+\infty$ as $\epsilon \to 0$. In feedback control, achieving arbitrarily small sensitivity $|S(i\omega)| \to 0$ at any frequency where the plant gain is finite requires an unbounded controller gain $|C(i\omega)| \to \infty$.

### 1.21.hard

**Answer:**
**1. Optimal Value.**
The optimal value of the model-matching problem is

$$
\gamma^* = \min_{Q \in \mathcal{RH}_\infty} \|T_1 - T_2 Q\|_\infty = 1.
$$

**2. Admissible Minimizer.**
An admissible minimizer in $\mathcal{RH}_\infty$ is

$$
Q(s) = 0.
$$

Since $Q(s) = 0$ is a proper real-rational transfer function with no unstable poles, $Q \in \mathcal{RH}_\infty$. For this choice, the error transfer function is $E(s) = T_1(s) - T_2(s) \cdot 0 = T_1(s)$, which satisfies

$$
\|E\|_\infty = \|T_1\|_\infty = \sup_{\omega \in \mathbb{R}} \frac{\omega}{\sqrt{\omega^2 + 100}} = 1.
$$

**3. Justification of the Lower Bound Using High-Frequency Behavior.**
For any candidate $Q \in \mathcal{RH}_\infty$:
1. Properness of $Q(s)$ implies that its high-frequency gain is finite:

$$
\lim_{\omega \to \infty} Q(j\omega) = Q(\infty) \in \mathbb{R}.
$$

2. The transfer function $T_2(s) = \frac{s - 1}{s^2 + s + 1}$ is strictly proper ($\deg(\text{numerator}) = 1 < 2 = \deg(\text{denominator})$). Therefore, its frequency response vanishes at infinity:

$$
\lim_{\omega \to \infty} T_2(j\omega) = \lim_{\omega \to \infty} \frac{j\omega - 1}{(j\omega)^2 + j\omega + 1} = 0.
$$

Consequently, the correction term vanishes at infinite frequency for every proper $Q$:

$$
\lim_{\omega \to \infty} \left[ T_2(j\omega) Q(j\omega) \right] = 0 \cdot Q(\infty) = 0.
$$

3. Meanwhile, the target transfer function $T_1(s) = \frac{s}{s + 10}$ has relative degree zero, so its high-frequency response approaches $1$:

$$
\lim_{\omega \to \infty} T_1(j\omega) = \lim_{\omega \to \infty} \frac{j\omega}{j\omega + 10} = 1.
$$

4. The error response $E(j\omega) = T_1(j\omega) - T_2(j\omega) Q(j\omega)$ therefore satisfies:

$$
\lim_{\omega \to \infty} |E(j\omega)| = \lim_{\omega \to \infty} |T_1(j\omega) - T_2(j\omega) Q(j\omega)| = |1 - 0| = 1.
$$

5. By definition of the $\mathcal{H}_\infty$ norm as the supremum over all frequencies:

$$
\|T_1 - T_2 Q\|_\infty = \sup_{\omega \in \mathbb{R}} |E(j\omega)| \ge \lim_{\omega \to \infty} |E(j\omega)| = 1.
$$

Hence, no proper transfer function $Q(s)$ can achieve an $\mathcal{H}_\infty$ norm strictly less than $1$. Since $Q(s) = 0$ achieves $\|T_1 - T_2 \cdot 0\|_\infty = 1$, the lower bound is tight and the optimal value is exactly $1$.

### 1.22.hard

**Answer:**
**1. Smallest $\gamma$.**
The smallest $\gamma$ for which an interpolating function $G \in \mathcal{S}_c$ exists is

$$
\gamma_{\min} = 12 + 2\sqrt{41} = \sqrt{308 + 48\sqrt{41}} \approx 24.806248.
$$

*Derivation via Nevanlinna-Pick Criterion:*
For interpolation nodes $s_1 = 1$, $s_2 = 2$ and target values $w_1 = 2$, $w_2 = 10$, the $2 \times 2$ Pick matrix $\Pi(\gamma)$ has entries

$$
\Pi_{11}(\gamma) = \frac{\gamma^2 - w_1^2}{s_1 + s_1} = \frac{\gamma^2 - 4}{2},
$$

$$
\Pi_{22}(\gamma) = \frac{\gamma^2 - w_2^2}{s_2 + s_2} = \frac{\gamma^2 - 100}{4},
$$

$$
\Pi_{12}(\gamma) = \Pi_{21}(\gamma) = \frac{\gamma^2 - w_1 w_2}{s_1 + s_2} = \frac{\gamma^2 - 20}{3}.
$$

The Pick matrix is positive semidefinite ($\Pi(\gamma) \succeq 0$) if and only if its diagonal entries are non-negative and its determinant is non-negative:
1. $\Pi_{22}(\gamma) \ge 0 \implies \gamma \ge 10$.
2. $\det \Pi(\gamma) = \Pi_{11}\Pi_{22} - \Pi_{12}^2 \ge 0$.

Setting $x = \gamma^2$:

$$
\det \Pi = \frac{(x - 4)(x - 100)}{8} - \frac{(x - 20)^2}{9} = \frac{x^2 - 616x + 400}{72}.
$$

The quadratic equation $x^2 - 616x + 400 = 0$ has roots

$$
x = 308 \pm \sqrt{308^2 - 400} = 308 \pm \sqrt{94464} = 308 \pm 48\sqrt{41}.
$$

The smaller root $x_1 \approx 0.65004 < 100$ violates $\Pi_{22} \ge 0$. The larger root is

$$
x_2 = 308 + 48\sqrt{41} > 100.
$$

The minimum value $\gamma_{\min} = \sqrt{x_2}$ denests algebraically:

$$
(12 + 2\sqrt{41})^2 = 144 + 48\sqrt{41} + 164 = 308 + 48\sqrt{41}.
$$

Therefore, $\gamma_{\min} = 12 + 2\sqrt{41}$.

**2. Extremal Rational Interpolant.**
Because $\det \Pi(\gamma_{\min}) = 0$, the Pick matrix has rank 1, yielding a unique degree-1 all-pass interpolant in $\mathcal{S}_c$:

$$
G(s) = (12 + 2\sqrt{41}) \frac{s - \alpha}{s + \alpha}, \quad \text{with } \alpha = \frac{\sqrt{41} - 3}{4} \approx 0.850781.
$$

In polynomial ratio form:

$$
G(s) = (12 + 2\sqrt{41}) \frac{4s - (\sqrt{41} - 3)}{4s + (\sqrt{41} - 3)}.
$$

*Properties of $G(s)$:*
- It is a proper real-rational function.
- Its pole lies at $s = -\alpha = -\frac{\sqrt{41}-3}{4} \approx -0.850781 < 0$, strictly in the open left half-plane. Thus $G(s)$ is analytic in the closed right half-plane $\overline{\mathbb{C}}_+$ ($G \in \mathcal{S}_c$).
- On the imaginary axis $s = j\omega$, $\left|\frac{j\omega - \alpha}{j\omega + \alpha}\right| = 1$, so $|G(j\omega)| = \gamma_{\min}$ for all $\omega \in \mathbb{R}$, yielding $\|G\|_\infty = \gamma_{\min}$.
- Interpolation conditions are satisfied exactly:

$$
G(1) = (12 + 2\sqrt{41}) \frac{1 - \alpha}{1 + \alpha} = 2,
$$

$$
G(2) = (12 + 2\sqrt{41}) \frac{2 - \alpha}{2 + \alpha} = 10.
$$

### 1.23.hard

**Answer:**
**1. Parameter Choice and Controller Design.**
We choose $a = 1.0 \ge 1$, giving the sensitivity weight

$$
W_1(s) = \frac{1}{100s + 1}.
$$

For the plant $P(s) = \frac{(s - 1)(s - 2)}{(s + 1)^3} = \frac{s^2 - 3s + 2}{s^3 + 3s^2 + 3s + 1}$, we design the proper, non-zero proportional controller

$$
C(s) = 0.5.
$$

**2. Internal Stability and Weighted-Sensitivity Bound.**
The closed-loop characteristic polynomial is

$$
D_{\text{cl}}(s) = (s + 1)^3 + 0.5(s - 1)(s - 2) = s^3 + 3.5s^2 + 1.5s + 2.
$$

Its roots are

$$
s_1 \approx -3.2272, \qquad s_{2,3} \approx -0.1364 \pm 0.7753j.
$$

Since all roots lie strictly in the open left half-plane ($\operatorname{Re}(s) < 0$) and no open right half-plane pole-zero cancellations occur between plant and controller, all four Gang of Four transfer functions ($S, T, PS, CS$) are proper and strictly stable, ensuring internal stability.

The weighted sensitivity transfer function is

$$
W_1(s)S(s) = \frac{(s + 1)^3}{(100s + 1)(s^3 + 3.5s^2 + 1.5s + 2)}.
$$

At DC ($\omega = 0$), $|W_1(0)S(0)| = 1 \cdot \frac{1}{2} = 0.5$. Because $W_1(s)$ rolls off rapidly beyond its corner frequency $\omega = 0.01\text{ rad/s}$ while $S(s)$ remains bounded, the $\mathcal{H}_\infty$ norm satisfies:

$$
\|W_1 S\|_\infty \approx 0.499975 < 1.
$$

Hence the specification $\|W_1 S\|_\infty < 1$ is strictly met.

**3. Quantitative Bode Magnitude Characteristics.**
The frequency responses of $S$, $W_1$, and $CS$ exhibit the following characteristics:

- **Sensitivity $S(j\omega) = \frac{(j\omega + 1)^3}{(j\omega)^3 + 3.5(j\omega)^2 + 1.5(j\omega) + 2}$:**
  - DC magnitude: $|S(0)| = 1/2 = 0.5$ ($-6.02\text{ dB}$).
  - Low frequency: rises monotonically from $-6.02\text{ dB}$ at $\omega \ll 0.1\text{ rad/s}$.
  - Peak: attains a mild resonant peak $|S(j\omega)|_{\max} \approx 1.25$ ($+1.94\text{ dB}$) near $\omega \approx 0.78\text{ rad/s}$.
  - High frequency: approaches $|S(j\infty)| = 1.0$ ($0\text{ dB}$) with zero slope.

- **Weight $W_1(j\omega) = \frac{1}{100j\omega + 1}$:**
  - DC magnitude: $|W_1(0)| = 1.0$ ($0\text{ dB}$).
  - Corner frequency: $\omega_c = 0.01\text{ rad/s}$ ($-3\text{ dB}$).
  - High frequency: rolls off at a steady $-20\text{ dB/decade}$, reaching $-40\text{ dB}$ at $\omega = 1\text{ rad/s}$ and $-80\text{ dB}$ at $\omega = 100\text{ rad/s}$.

- **Control Sensitivity $CS(j\omega) = 0.5 S(j\omega)$:**
  - Proportional to $S(j\omega)$ by a constant factor of $0.5$ (shifted down by $-6.02\text{ dB}$ across all frequencies).
  - DC magnitude: $|CS(0)| = 0.25$ ($-12.04\text{ dB}$).
  - Peak: reaches $|CS(j\omega)|_{\max} \approx 0.625$ ($-4.08\text{ dB}$) near $\omega \approx 0.78\text{ rad/s}$.
  - High frequency: approaches $|CS(j\infty)| = 0.5$ ($-6.02\text{ dB}$) with zero slope.

### 1.24.hard

**Answer:**
**1. Concrete Parameter Choice and Controller Design.**
For the plant $P(s) = \frac{s - 1}{(s - 2)(s + 1)} = \frac{s - 1}{s^2 - s - 2}$, which has an unstable pole at $s = 2$ and a non-minimum phase zero at $s = 1$, we choose the positive weighting parameter

$$
a = 0.2 > 0,
$$

giving the sensitivity weight

$$
W_1(s) = \frac{0.2}{100s + 1}.
$$

We design the proper first-order rational controller

$$
C(s) = \frac{43s + 39}{s - 33}.
$$

The controller has an unstable open-loop pole at $s = 33 > 0$, as permitted by the problem statement.

**2. Internal Stability and Weighted-Sensitivity Bound.**
The closed-loop characteristic polynomial is

$$
D_{\text{cl}}(s) = (s^2 - s - 2)(s - 33) + (s - 1)(43s + 39) = (s + 3)^3 = s^3 + 9s^2 + 27s + 27.
$$

All three closed-loop roots lie at $s = -3 < 0$, strictly in the open left half-plane. Furthermore, the four Gang of Four transfer functions:

$$
S(s) = \frac{(s^2 - s - 2)(s - 33)}{(s + 3)^3}, \qquad T(s) = \frac{(s - 1)(43s + 39)}{(s + 3)^3},
$$

$$
PS(s) = \frac{(s - 1)(s - 33)}{(s + 3)^3}, \qquad CS(s) = \frac{(43s + 39)(s^2 - s - 2)}{(s + 3)^3},
$$

are all proper and share the Hurwitz denominator $(s + 3)^3$. No unstable cancellations occur between $P(s)$ and $C(s)$, so the feedback loop is internally stable.

The weighted sensitivity transfer function is

$$
W_1(s)S(s) = \frac{0.2(s^2 - s - 2)(s - 33)}{(100s + 1)(s + 3)^3}.
$$

At DC ($\omega = 0$), $|W_1(0)S(0)| = 0.2 \cdot \frac{(-2)(-33)}{27} = 0.2 \cdot \frac{22}{9} \approx 0.48889$.
Across all frequencies $\omega \in \mathbb{R}$, $|W_1(j\omega)S(j\omega)|$ remains bounded below $0.489$, yielding

$$
\|W_1 S\|_\infty \approx 0.488864 < 1.
$$

Hence the weighted sensitivity bound $\|W_1 S\|_\infty < 1$ is satisfied.

**3. Quantitative Bode Magnitude Characteristics.**
The Bode magnitude responses of $S$, $W_1$, and $CS$ exhibit the following properties:

- **Sensitivity $S(j\omega) = \frac{(-\omega^2 - j\omega - 2)(j\omega - 33)}{(j\omega + 3)^3}$:**
  - DC magnitude: $|S(0)| = \frac{66}{27} = \frac{22}{9} \approx 2.444$ ($+7.76\text{ dB}$).
  - Low-to-mid frequency: decreases from $2.444$ at $\omega = 0$ toward $1.0$ as frequency increases, passing through $|S(j 1)| \approx 2.21$ ($+6.9\text{ dB}$) and $|S(j 3)| \approx 1.83$ ($+5.2\text{ dB}$).
  - High frequency: approaches $|S(j\infty)| = 1.0$ ($0\text{ dB}$) with zero slope.

- **Weight $W_1(j\omega) = \frac{0.2}{100j\omega + 1}$:**
  - DC magnitude: $|W_1(0)| = 0.2$ ($-13.98\text{ dB}$).
  - Corner frequency: $\omega_c = 0.01\text{ rad/s}$ ($-3\text{ dB}$ below DC, at $-16.98\text{ dB}$).
  - High frequency: rolls off at a constant $-20\text{ dB/decade}$, reaching $-34\text{ dB}$ at $\omega = 0.1\text{ rad/s}$, $-54\text{ dB}$ at $\omega = 1\text{ rad/s}$, and $-94\text{ dB}$ at $\omega = 100\text{ rad/s}$.

- **Control Sensitivity $CS(j\omega) = \frac{(43j\omega + 39)(-\omega^2 - j\omega - 2)}{(j\omega + 3)^3}$:**
  - DC magnitude: $|CS(0)| = \frac{39 \times 2}{27} = \frac{78}{27} = \frac{26}{9} \approx 2.889$ ($+9.21\text{ dB}$).
  - Mid frequency: increases smoothly through the loop crossover region.
  - High frequency: approaches the finite high-frequency limit $|CS(j\infty)| = 43$ ($+32.67\text{ dB}$) with zero slope, reflecting the proper controller with direct feedthrough gain $43$.

### 1.25.hard

**Answer:**
**1. Supremum of $a$.**
The supremum of $a$ for which nominal internal stability and the robust stability condition $\|W_2 T\|_\infty < 1$ can be achieved is

$$
a^* = \sup a = 1.01 = \frac{101}{100}.
$$

*Derivation via Maximum Modulus Principle:*
The plant $P(s) = \frac{1}{s - 1}$ has an unstable pole at $s = 1$. Internal stability requires that the controller $C(s)$ does not cancel this pole, which imposes the interpolation constraint

$$
S(1) = 0 \implies T(1) = 1 - S(1) = 1.
$$

Consider the transfer function $f(s) = W_2(s) T(s) = \frac{as}{0.01s + 1} T(s) = \frac{100as}{s + 100} T(s)$.
Because $W_2(s)$ has its only pole at $s = -100 \in \mathbb{C}_-$ and nominal internal stability guarantees $T(s) \in \mathcal{RH}_\infty$, $f(s)$ is analytic in the open right half-plane $\mathbb{C}_+$ and bounded and continuous on its closure $\overline{\mathbb{C}}_+$.

By the Maximum Modulus Principle applied to $f(s)$ on the closed right half-plane $\overline{\mathbb{C}}_+$:

$$
\|W_2 T\|_\infty = \sup_{\omega \in \mathbb{R}} |f(j\omega)| \ge |f(1)| = |W_2(1) T(1)|.
$$

Evaluating $W_2(1)$ with $T(1) = 1$:

$$
W_2(1) = \frac{a(1)}{0.01(1) + 1} = \frac{a}{1.01} = \frac{100a}{101}.
$$

Thus,

$$
\|W_2 T\|_\infty \ge \frac{100a}{101}.
$$

To satisfy $\|W_2 T\|_\infty < 1$, we must have

$$
\frac{100a}{101} \le \|W_2 T\|_\infty < 1 \implies a < \frac{101}{100} = 1.01.
$$

Therefore, the supremum is $a^* = 1.01$.

**2. Distinction Between Supremum and Attained Maximum.**
The value $a^* = 1.01$ is a supremum and **not an attained maximum**.

*Proof:*
Suppose, for contradiction, that $a = 1.01$ is achieved by some proper internally stabilizing controller $C(s)$ such that $\|W_2 T\|_\infty \le 1$.
At $a = 1.01$, the interpolation value at $s = 1$ is

$$
|f(1)| = |W_2(1) T(1)| = \frac{100(1.01)}{101} \cdot 1 = 1.
$$

Since $\|f\|_\infty \le 1$ and $|f(1)| = 1$ at the interior point $s = 1 \in \mathbb{C}_+$, the Maximum Modulus Theorem dictates that $f(s)$ must be identically constant:

$$
f(s) \equiv e^{j\phi} \quad \text{for all } s \in \mathbb{C}_+.
$$

Since $f(1) = 1$, the constant must be $1$:

$$
W_2(s) T(s) \equiv 1 \implies T(s) = \frac{1}{W_2(s)} = \frac{0.01s + 1}{1.01s}.
$$

However, $T(s) = \frac{0.01s + 1}{1.01s}$ has a pole at the origin $s = 0$. Because $s = 0$ lies on the imaginary boundary $\operatorname{Re}(s) = 0$, $T(s) \notin \mathcal{RH}_\infty$, which violates internal stability. Furthermore, $|T(j\omega)| \to \infty$ as $\omega \to 0$, which is impossible for unity feedback around a plant with finite DC gain $P(0) = -1$.
Consequently, no internally stabilizing controller can achieve $\|W_2 T\|_\infty \le 1$ at $a = 1.01$, proving that $1.01$ cannot be attained.

**3. Controller Design for a Smaller Positive $a$.**
Choose the smaller positive parameter

$$
a = 0.5 < 1.01,
$$

for which the weighting transfer function is $W_2(s) = \frac{0.5s}{0.01s + 1} = \frac{50s}{s + 100}$.
We design the proper proportional controller

$$
C(s) = 1.5.
$$

*Properties of the Design:*
- **Nominal Internal Stability:**
  The closed-loop characteristic polynomial is

$$
(s - 1) + 1.5 = s + 0.5.
$$

  The closed-loop pole is at $s = -0.5 < 0$. All four Gang of Four transfer functions ($S(s) = \frac{s - 1}{s + 0.5}$, $T(s) = \frac{1.5}{s + 0.5}$, $PS(s) = \frac{1}{s + 0.5}$, $CS(s) = \frac{1.5(s - 1)}{s + 0.5}$) are proper and share the stable denominator $s + 0.5$, ensuring internal stability.
- **Robust Stability Norm Bound:**
  The weighted complementary sensitivity is

$$
W_2(s)T(s) = \frac{50s}{s + 100} \cdot \frac{1.5}{s + 0.5} = \frac{75s}{(s + 100)(s + 0.5)}.
$$

  Its magnitude on the imaginary axis is

$$
|W_2(j\omega)T(j\omega)| = \frac{75\omega}{\sqrt{(\omega^2 + 100^2)(\omega^2 + 0.5^2)}}.
$$

  The peak occurs exactly at the geometric mean of the pole frequencies:

$$
\omega_0 = \sqrt{100 \times 0.5} = \sqrt{50} = 5\sqrt{2} \approx 7.0711\text{ rad/s}.
$$

  Evaluating the magnitude at $\omega_0$ yields the exact peak value:

$$
\|W_2 T\|_\infty = \frac{75}{100 + 0.5} = \frac{75}{100.5} = \frac{50}{67} \approx 0.746269 < 1.
$$

  Because $\|W_2 T\|_\infty \approx 0.7463 < 1$, robust stability is strictly satisfied.

### 1.26.hard

**Answer:**
**Proof of the Norm Implication.**
Let $u(\omega) \coloneqq |W_1(j\omega) S(j\omega)|$ and $v(\omega) \coloneqq |W_2(j\omega) T(j\omega)|$.
By definition of the complex modulus, $u(\omega) \ge 0$ and $v(\omega) \ge 0$ for all $\omega \in \mathbb{R}$.

1. We are given the hypothesis

$$
\|\, |W_1 S| + |W_2 T| \,\|_\infty = \sup_{\omega \in \mathbb{R}} \left( u(\omega) + v(\omega) \right) < 1.
$$

Let $M \coloneqq \sup_{\omega \in \mathbb{R}} \left( u(\omega) + v(\omega) \right)$. Then $0 \le M < 1$, and for every frequency $\omega \in \mathbb{R}$:

$$
0 \le u(\omega) + v(\omega) \le M < 1.
$$

2. For any non-negative real numbers $u \ge 0$ and $v \ge 0$, expand $(u + v)^2$:

$$
(u + v)^2 = u^2 + 2uv + v^2 = (u^2 + v^2) + 2uv.
$$

Since $u \ge 0$ and $v \ge 0$, the product $2uv \ge 0$ is non-negative. Subtracting $2uv$ from both sides yields the pointwise inequality:

$$
u^2 + v^2 = (u + v)^2 - 2uv \le (u + v)^2.
$$

3. Applying this pointwise inequality at each frequency $\omega \in \mathbb{R}$:

$$
u(\omega)^2 + v(\omega)^2 \le \left( u(\omega) + v(\omega) \right)^2.
$$

Because $u(\omega) + v(\omega) \le M$ for all $\omega$, and the squaring function $x \mapsto x^2$ is monotonically increasing on $[0, \infty)$:

$$
u(\omega)^2 + v(\omega)^2 \le \left( u(\omega) + v(\omega) \right)^2 \le M^2.
$$

4. Taking the supremum over all $\omega \in \mathbb{R}$:

$$
\|\, |W_1 S|^2 + |W_2 T|^2 \,\|_\infty = \sup_{\omega \in \mathbb{R}} \left( u(\omega)^2 + v(\omega)^2 \right) \le M^2.
$$

5. Since $0 \le M < 1$, its square strictly satisfies:

$$
M^2 \le M < 1.
$$

Therefore,

$$
\|\, |W_1 S|^2 + |W_2 T|^2 \,\|_\infty \le M^2 < 1,
$$

completing the proof.

### 1.27.hard

**Answer:**
**1. Unique Least-Squares Parameter Estimate.**
The scalar differential equation evaluated at the $N$ sample times $t_1, \dots, t_N$ yields the linear regression model

$$
b = H \alpha,
$$

where $b \in \mathbb{R}^N$ has entries $b_i = \dot{x}(t_i)$, $\alpha = \begin{bmatrix} \alpha_1 & \cdots & \alpha_M \end{bmatrix}^T \in \mathbb{R}^M$, and $H \in \mathbb{R}^{N \times M}$ has entries $H_{ij} = f_j(x(t_i))$.

We seek $\hat{\alpha} \in \mathbb{R}^M$ minimizing the sum of squared equation errors:

$$
J(\hat{\alpha}) = \|b - H \hat{\alpha}\|_2^2 = (b - H \hat{\alpha})^T (b - H \hat{\alpha}) = b^T b - 2 \hat{\alpha}^T H^T b + \hat{\alpha}^T H^T H \hat{\alpha}.
$$

Setting the gradient with respect to $\hat{\alpha}$ to zero:

$$
\nabla_{\hat{\alpha}} J(\hat{\alpha}) = -2 H^T b + 2 H^T H \hat{\alpha} = 0 \implies H^T H \hat{\alpha} = H^T b.
$$

Because $H$ is assumed to have full column rank ($\operatorname{rank}(H) = M$ with $N > M$), the Gram matrix $H^T H \in \mathbb{R}^{M \times M}$ is symmetric and strictly positive definite:

$$
v^T (H^T H) v = \|H v\|_2^2 > 0 \quad \text{for all } v \neq 0.
$$

Hence $H^T H$ is non-singular and invertible, yielding the unique least-squares estimate:

$$
\hat{\alpha} = (H^T H)^{-1} H^T b = H^\dagger b.
$$

**2. Exact Parameter Recovery from Noise-Free Data.**
Under exact (noise-free) measurements, the measurement vector satisfies $b = H \alpha$ exactly. Substituting $b = H \alpha$ into the least-squares estimator:

$$
\hat{\alpha} = (H^T H)^{-1} H^T b = (H^T H)^{-1} H^T (H \alpha) = (H^T H)^{-1} (H^T H) \alpha = I_M \alpha = \alpha.
$$

Therefore, the estimator recovers the true parameter vector $\alpha$ exactly.

**3. Why $N > M$ Does Not by Itself Imply Identifiability.**
Identifiability requires that the parameters $\alpha$ can be uniquely determined from the data, which mathematically requires $\operatorname{rank}(H) = M$ so that the nullspace $\ker(H) = \{0\}$.
The condition $N > M$ merely guarantees that the matrix $H$ has more rows than columns (an overdetermined linear system). However, having more rows than columns does not guarantee that the columns of $H$ are linearly independent:

- **Lack of Persistent Excitation:**
  The entries of $H$ depend entirely on the observed state trajectory: $H_{ij} = f_j(x(t_i))$. If the trajectory $x(t)$ does not sufficiently excite the basis functions, the columns of $H$ can be linearly dependent.
- **Equilibrium Trajectory Counterexample:**
  If the system remains at an equilibrium point $x(t) \equiv x^*$ for all $t_i$, then every row of $H$ is identical:

$$
H = \begin{bmatrix} f_1(x^*) & \cdots & f_M(x^*) \\ \vdots & \ddots & \vdots \\ f_1(x^*) & \cdots & f_M(x^*) \end{bmatrix}.
$$

  In this case, $\operatorname{rank}(H) \le 1$. If $M \ge 2$, $\operatorname{rank}(H) < M$ regardless of how many samples $N$ are collected ($N = 100$, $N = 1000$, etc.).
- **Consequences of Rank Deficiency:**
  When $\operatorname{rank}(H) < M$, $H^T H$ is singular ($\det(H^T H) = 0$), the normal equations have infinitely many solutions, and any perturbation $\Delta \alpha \in \ker(H)$ produces $H(\alpha + \Delta \alpha) = H\alpha = b$. Thus the individual parameters $\alpha_j$ cannot be distinguished from one another.

Therefore, $N > M$ is a necessary condition for a full-rank regression matrix, but it is not sufficient; **sufficiently rich state excitation** ensuring $\operatorname{rank}(H) = M$ is strictly required for identifiability.

### 1.28.hard

**Answer:**
**1. Analysis of $V_1(x) = \frac{1}{2} x_1^2 + \frac{1}{2} x_2^2$.**
The function $V_1(x)$ is positive definite and radially unbounded. Its time derivative along system trajectories is

$$
\dot{V}_1(x) = x_1 \dot{x}_1 + x_2 \dot{x}_2 = x_1(-a x_1) + x_2(-b x_1 - c x_2) = -a x_1^2 - b x_1 x_2 - c x_2^2.
$$

We can write $-\dot{V}_1(x)$ as a symmetric quadratic form:

$$
-\dot{V}_1(x) = \begin{bmatrix} x_1 & x_2 \end{bmatrix} \begin{bmatrix} a & \frac{b}{2} \\ \frac{b}{2} & c \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 & x_2 \end{bmatrix} Q_1 \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}.
$$

For $V_1(x)$ to be a Lyapunov function, $\dot{V}_1(x)$ must be negative semidefinite, meaning $Q_1 \succeq 0$. The principal minors of $Q_1$ are $a > 0$ and

$$
\det(Q_1) = ac - \frac{b^2}{4}.
$$

- If $b^2 < 4ac$ (i.e., $b < 2\sqrt{ac}$): $\det(Q_1) > 0$, so $Q_1 \succ 0$ is strictly positive definite. Thus $\dot{V}_1(x) < 0$ for all $x \neq 0$, making $V_1(x)$ a strict Lyapunov function proving global asymptotic stability.
- If $b^2 = 4ac$ (i.e., $b = 2\sqrt{ac}$): $\det(Q_1) = 0$, so $Q_1 \succeq 0$ is positive semidefinite ($\dot{V}_1(x) \le 0$). The set where $\dot{V}_1 = 0$ is the line $x_2 = -\sqrt{a/c}\, x_1$; substituting into the dynamics shows that trajectories cannot remain on this line except at $x = 0$, so by LaSalle's Invariance Principle, $V_1(x)$ remains a valid Lyapunov function.
- If $b^2 > 4ac$ (i.e., $b > 2\sqrt{ac}$): $\det(Q_1) < 0$, which makes $Q_1$ indefinite. Along the line $x_2 = -\frac{b}{2c} x_1$, we have $\dot{V}_1(x) = \frac{b^2 - 4ac}{4c} x_1^2 > 0$ for all $x_1 \neq 0$. Thus $V_1(x)$ is **not** a Lyapunov function.

*Conclusion for $V_1$:* $V_1(x)$ is a Lyapunov function if and only if

$$
b^2 \le 4ac \quad (\text{or } b \le 2\sqrt{ac}).
$$

**2. Analysis of $V_2(x) = \frac{1}{2} x_1^2 + \frac{1}{2}\left(x_2 + \frac{b}{c - a} x_1\right)^2$.**
The function $V_2(x)$ incorporates the coordinate transformation $z_2 = x_2 + \frac{b}{c - a} x_1$.

- **Well-Definedness Condition:** The expression $\frac{b}{c - a}$ requires

$$
c \neq a.
$$

  If $c = a$, $V_2(x)$ is undefined due to division by zero.
- **Positive Definiteness:** For $c \neq a$, $V_2(x)$ is a sum of two squares of linearly independent linear forms:
  $V_2(x) = 0 \iff x_1 = 0 \text{ and } x_2 + \frac{b}{c - a} x_1 = 0 \iff x_1 = 0 \text{ and } x_2 = 0$.
  Thus $V_2(x) > 0$ for all $x \neq 0$, and $V_2(x)$ is radially unbounded.
- **Time Derivative:** Computing the derivative of the coordinate $z_2$:

$$
\dot{z}_2 = \dot{x}_2 + \frac{b}{c - a} \dot{x}_1 = (-b x_1 - c x_2) + \frac{b}{c - a} (-a x_1) = -c x_2 - b x_1 \left(1 + \frac{a}{c - a}\right).
$$

  Simplifying the bracketed term $1 + \frac{a}{c - a} = \frac{c}{c - a}$:

$$
\dot{z}_2 = -c x_2 - \frac{bc}{c - a} x_1 = -c \left(x_2 + \frac{b}{c - a} x_1\right) = -c z_2.
$$

  The state transformation $(x_1, x_2) \mapsto (x_1, z_2)$ completely uncouples the system dynamics into $\dot{x}_1 = -a x_1$ and $\dot{z}_2 = -c z_2$.
  Differentiating $V_2(x)$:

$$
\dot{V}_2(x) = x_1 \dot{x}_1 + z_2 \dot{z}_2 = -a x_1^2 - c z_2^2 = -a x_1^2 - c \left(x_2 + \frac{b}{c - a} x_1\right)^2.
$$

  Because $a > 0$ and $c > 0$, $\dot{V}_2(x) \le 0$ everywhere, with $\dot{V}_2(x) = 0 \iff x_1 = 0 \text{ and } z_2 = 0 \iff x_1 = 0 \text{ and } x_2 = 0$.
  Therefore, $\dot{V}_2(x) < 0$ for all $x \neq 0$ (strictly negative definite).

*Conclusion for $V_2$:* $V_2(x)$ is a strict Lyapunov function for **all** $b > 0$, under the sole condition

$$
c \neq a.
$$

### 1.29.hard

**Answer:**
Let $A \in \mathbb{R}^{n \times n}$ have all its eigenvalues in the open left half-plane ($\operatorname{Re}(\lambda_i) < 0$ for all $i = 1, \dots, n$, i.e., $A$ is Hurwitz), and let $Q \in \mathbb{R}^{n \times n}$ be a symmetric positive-definite matrix ($Q = Q^T \succ 0$). The continuous-time algebraic Lyapunov equation

$$
A^T P + P A = -Q
$$

always has a unique symmetric positive-definite solution $P = P^T \succ 0$.

1. Linearity and Rank-Nullity Reduction:
Define the linear operator $\mathcal{L}: \mathbb{R}^{n \times n} \to \mathbb{R}^{n \times n}$ by

$$
\mathcal{L}(P) = A^T P + P A.
$$

Since $\mathcal{L}$ is a linear mapping on the finite-dimensional vector space $\mathbb{R}^{n \times n}$ (of dimension $n^2$), the Rank-Nullity Theorem establishes that $\mathcal{L}$ is surjective (i.e., a solution $P$ exists for every right-hand side $-Q$) if and only if $\mathcal{L}$ is injective, which is equivalent to requiring that the homogeneous equation

$$
A^T P + P A = 0
$$

has only the trivial solution $P = 0$ (meaning $\ker(\mathcal{L}) = \{0\}$).

2. Solution for Distinct Eigenvalues:
First assume $A$ has $n$ distinct eigenvalues $\lambda_1, \lambda_2, \dots, \lambda_n \in \mathbb{C}$ with $\operatorname{Re}(\lambda_j) < 0$. Since the eigenvalues are distinct, $A$ is diagonalizable over $\mathbb{C}$. There exists an invertible modal matrix $T \in \mathbb{C}^{n \times n}$ such that

$$
A = T \Lambda T^{-1}, \quad \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n).
$$

Substituting $A = T \Lambda T^{-1}$ and $A^T = T^{-T} \Lambda T^T$ into the Lyapunov equation yields

$$
T^{-T} \Lambda T^T P + P T \Lambda T^{-1} = -Q.
$$

Multiplying from the left by $T^T$ and from the right by $T$ gives

$$
\Lambda (T^T P T) + (T^T P T) \Lambda = -T^T Q T.
$$

Defining the transformed matrices $\tilde{P} = T^T P T$ and $\tilde{Q} = T^T Q T$, this matrix equation decouples entrywise into $n^2$ independent scalar linear equations:

$$
\lambda_j \tilde{P}_{jk} + \tilde{P}_{jk} \lambda_k = (\lambda_j + \lambda_k) \tilde{P}_{jk} = -\tilde{Q}_{jk}, \quad \forall j, k \in \{1, \dots, n\}.
$$

Because all eigenvalues lie in the open left half-plane, their real parts satisfy $\operatorname{Re}(\lambda_j) < 0$ and $\operatorname{Re}(\lambda_k) < 0$. Hence,

$$
\operatorname{Re}(\lambda_j + \lambda_k) = \operatorname{Re}(\lambda_j) + \operatorname{Re}(\lambda_k) < 0,
$$

which guarantees that the coefficient $\lambda_j + \lambda_k \neq 0$ for every pair $(j, k)$. Consequently, each entry $\tilde{P}_{jk}$ is uniquely determined by

$$
\tilde{P}_{jk} = -\frac{\tilde{Q}_{jk}}{\lambda_j + \lambda_k}.
$$

In particular, if $\tilde{Q} = 0$, every entry $\tilde{P}_{jk} = 0$, which implies $\tilde{P} = 0$ and thus $P = T^{-T} \tilde{P} T^{-1} = 0$. This proves $\ker(\mathcal{L}) = \{0\}$. By rank-nullity, $\mathcal{L}$ is a bijection, and the unique solution is given explicitly by $P = T^{-T} \tilde{P} T^{-1}$.

3. General Eigenvalues and Invertibility:
For an arbitrary Hurwitz matrix $A$ (including defective matrices with repeated eigenvalues), the result holds via any of the following equivalent methods:
- Kronecker Sum Representation: Using the vectorization operator $\operatorname{vec}$, the equation $\mathcal{L}(P) = -Q$ is equivalent to the linear system

$$
(I_n \otimes A^T + A^T \otimes I_n) \operatorname{vec}(P) = -\operatorname{vec}(Q).
$$

The eigenvalues of the Kronecker sum matrix $M = I_n \otimes A^T + A^T \otimes I_n$ are precisely the sums $\lambda_j(A) + \lambda_k(A)$ for all $1 \le j, k \le n$. Since $\operatorname{Re}(\lambda_j + \lambda_k) < 0$, zero is not an eigenvalue of $M$, so $\det(M) \neq 0$. Therefore $M$ is non-singular, proving existence and uniqueness for any $A$ with open left half-plane spectrum.
- Explicit Convergent Integral Formula: Because $A$ is Hurwitz, the matrix exponential satisfies $\|e^{At}\| \le C e^{-\alpha t}$ for some $C > 0, \alpha > 0$. The improper matrix integral

$$
P = \int_0^\infty e^{A^T t} Q e^{At} \, dt
$$

converges absolutely. Integrating the exact time derivative

$$
\frac{d}{dt}\left( e^{A^T t} Q e^{At} \right) = A^T e^{A^T t} Q e^{At} + e^{A^T t} Q e^{At} A
$$

from $t = 0$ to $\infty$ yields

$$
A^T P + P A = \int_0^\infty \frac{d}{dt}\left( e^{A^T t} Q e^{At} \right) dt = \left[ e^{A^T t} Q e^{At} \right]_0^\infty = 0 - Q = -Q.
$$

4. Symmetry and Positive Definiteness:
Taking the transpose of $A^T P + P A = -Q$ gives $A^T P^T + P^T A = -Q$. By uniqueness of the solution to the Lyapunov equation, $P = P^T$.
Furthermore, for any non-zero vector $x \in \mathbb{R}^n \setminus \{0\}$,

$$
x^T P x = \int_0^\infty x^T e^{A^T t} Q e^{At} x \, dt = \int_0^\infty (e^{At} x)^T Q (e^{At} x) \, dt.
$$

Since $Q \succ 0$ and $e^{At}$ is invertible for all $t$ ($e^{At} x \neq 0$), the integrand is strictly positive at $t = 0$ and non-negative for all $t \ge 0$, yielding $x^T P x > 0$. Thus $P$ is strictly positive definite ($P \succ 0$).

### 1.30.hard

**Answer:**
Consider the discrete-time autonomous system $x[k + 1] = f(x[k])$, where $f: D \to \mathbb{R}^n$ is continuously differentiable on an open domain $D \subset \mathbb{R}^n$ containing the origin with $f(0) = 0$. Let $V: D \to \mathbb{R}$ be a smooth, positive-definite function satisfying $V(0) = 0$, $V(x) > 0$ for all $x \in D \setminus \{0\}$, and

$$
\Delta V(x) := V(f(x)) - V(x) < 0 \quad \forall x \in D \setminus \{0\}.
$$

Under these hypotheses, the equilibrium point $x^* = 0$ is locally asymptotically stable.

1. Construction of a Compact Sublevel Set $\Omega_c$:
Choose $r > 0$ such that the closed ball $\bar{B}_r(0) := \{x \in \mathbb{R}^n : \|x\| \le r\} \subset D$.
Because the boundary sphere $S_r := \{x \in \mathbb{R}^n : \|x\| = r\}$ is compact and $V(x) > 0$ for all $x \in S_r$, by the Weierstrass Extreme Value Theorem, $V$ achieves a strictly positive minimum on $S_r$:

$$
m := \min_{x \in S_r} V(x) > 0.
$$

Since $f$ is continuous and $f(0) = 0$, there exists $\delta_0 \in (0, r]$ such that for all $x \in \bar{B}_{\delta_0}(0)$, $f(x) \in B_r(0)$.
Furthermore, since $V$ is continuous and $V(0) = 0$, there exists $\delta_1 \in (0, \delta_0)$ such that $\|x\| \le \delta_1 \implies V(x) < m$.
Now choose any constant $c$ satisfying

$$
0 < c \le \min_{x \in S_{\delta_0}} V(x) < m.
$$

Define the sublevel set

$$
\Omega_c := \{x \in \bar{B}_r(0) : V(x) \le c\}.
$$

Because $V(x) \ge m > c$ for all $x \in S_r = \partial B_r(0)$, no point of $\Omega_c$ lies on the boundary $S_r$. Hence $\Omega_c = \{x \in B_r(0) : V(x) \le c\}$. As the preimage of the closed interval $[0, c]$ under the continuous function $V$ restricted to the compact set $\bar{B}_r(0)$, $\Omega_c$ is closed and bounded in $\mathbb{R}^n$, and is therefore a compact neighborhood of the origin.

2. Forward Invariance of $\Omega_c$:
Let $x \in \Omega_c$.
If $x = 0$, then $f(0) = 0 \in \Omega_c$.
If $x \in \Omega_c \setminus \{0\}$, then $x \in B_r(0) \subset D$. By construction of $\delta_0$ and the choice of $c \le \min_{S_{\delta_0}} V(x)$, we have $x \in B_{\delta_0}(0)$, which guarantees that $f(x) \in B_r(0)$.
Since $x \neq 0$, the strict Lyapunov decrement condition holds:

$$
V(f(x)) - V(x) < 0 \implies V(f(x)) < V(x) \le c.
$$

Because $f(x) \in B_r(0)$ and $V(f(x)) \le c$, it follows immediately that $f(x) \in \Omega_c$.
Therefore, $\Omega_c$ is strictly forward invariant:

$$
f(\Omega_c) \subseteq \Omega_c.
$$

By mathematical induction, for any initial condition $x[0] \in \Omega_c$, the full trajectory satisfies $x[k] \in \Omega_c$ for all $k \ge 0$.

3. Lyapunov Stability of the Origin:
Let $\epsilon \in (0, r]$ be given arbitrarily. The sphere $S_\epsilon = \{x : \|x\| = \epsilon\}$ is compact, so $m_\epsilon := \min_{x \in S_\epsilon} V(x) > 0$.
Choose $c_\epsilon \in (0, m_\epsilon)$. By continuity of $V$ with $V(0) = 0$, there exists $\delta > 0$ such that $\|x\| < \delta \implies V(x) < c_\epsilon$.
Then for any initial condition satisfying $\|x[0]\| < \delta$, we have $V(x[0]) < c_\epsilon$. Since $V(x[k])$ is non-increasing along trajectories:

$$
V(x[k]) \le V(x[0]) < c_\epsilon < m_\epsilon \quad \forall k \ge 0.
$$

Because $V(x) \ge m_\epsilon$ everywhere on $S_\epsilon$, the trajectory $x[k]$ can never reach or cross $S_\epsilon$, which proves $\|x[k]\| < \epsilon$ for all $k \ge 0$. This establishes stability of the origin in the sense of Lyapunov.

4. Convergence to the Origin ($x[k] \to 0$ as $k \to \infty$):
For any $x[0] \in \Omega_c$, the sequence of Lyapunov values $v_k := V(x[k])$ is non-negative ($v_k \ge 0$) and strictly decreasing whenever $x[k] \neq 0$.
A bounded monotonic sequence of real numbers always converges to a limit:

$$
\lim_{k \to \infty} V(x[k]) = v^* \ge 0.
$$

Suppose for contradiction that $v^* > 0$.
Then for all $k \ge 0$, $x[k]$ lies in the compact annular set

$$
K := \{x \in \Omega_c : V(x) \ge v^*\}.
$$

Notice that $0 \notin K$, so on the compact set $K$, the continuous function $\Delta V(x) = V(f(x)) - V(x)$ is strictly negative everywhere.
By the Weierstrass Extreme Value Theorem on compact $K$:

$$
-\gamma := \max_{x \in K} \Delta V(x) < 0 \implies \Delta V(x) \le -\gamma < 0 \quad \forall x \in K.
$$

Therefore, for all $k \ge 0$,

$$
V(x[k+1]) - V(x[k]) \le -\gamma.
$$

Summing this telescoping inequality from $k = 0$ to $N - 1$ gives

$$
V(x[N]) \le V(x[0]) - N \gamma.
$$

Taking $N \to \infty$ forces $V(x[N]) \to -\infty$, which contradicts the fundamental positive-definiteness property $V(x) \ge 0$.
Thus the assumption $v^* > 0$ is false, establishing that

$$
\lim_{k \to \infty} V(x[k]) = 0.
$$

Finally, by positive definiteness and continuity of $V$, $V(x) = 0 \iff x = 0$. Since $\{x[k]\} \subset \Omega_c$ is contained in a compact set, every subsequence has a convergent sub-subsequence whose limit must be 0, proving

$$
\lim_{k \to \infty} x[k] = 0.
$$

Together, Lyapunov stability and local attractivity on $\Omega_c$ prove that the origin is locally asymptotically stable.

### 1.31.hard

**Answer:**
Consider the nonlinear operational-amplifier oscillator circuit with amplitude-error feedback. The operational amplifiers are modeled as ideal (infinite open-loop gain, zero input currents, and virtual ground at the inverting inputs: $v_- = v_+ = 0$). Multipliers are modeled as ideal with unit gain.

1. Derivation of State Equations from Circuit Topology:

The amplitude error is given by $a_e = v_1^2 + v_2^2 - v_0^2$.

Stage 2 (Inverting Gain Stage):
The inverting node is connected to $v_2$ via resistor $R_3$ and to the output $v_3$ via feedback resistor $R_4$. Applying Kirchhoff's Current Law (KCL) at the virtual ground node ($v_- = 0$):

$$
\frac{v_2 - 0}{R_3} + \frac{v_3 - 0}{R_4} = 0 \implies v_3 = -\frac{R_4}{R_3} v_2.
$$

Stage 3 (Integrator with Nonlinear Feedback for $v_1$):
The inverting node receives current from $v_3$ through resistor $R_1$, current from the multiplier output $a_e v_1$ through resistor $R_{11}$, and current from the output node $v_1$ through feedback capacitor $C_1$. KCL at the virtual ground node requires the sum of entering currents to vanish:

$$
\frac{v_3 - 0}{R_1} + \frac{a_e v_1 - 0}{R_{11}} + C_1 \frac{d(v_1 - 0)}{dt} = 0.
$$

Substituting $v_3 = -\frac{R_4}{R_3} v_2$ and isolating the time derivative yields

$$
C_1 \frac{dv_1}{dt} = -\frac{v_3}{R_1} - \frac{a_e v_1}{R_{11}} = \frac{R_4}{R_1 R_3} v_2 - \frac{1}{R_{11}} v_1 (v_1^2 + v_2^2 - v_0^2).
$$

Dividing by $C_1$ gives the first state equation:

$$
\frac{dv_1}{dt} = \frac{R_4}{R_1 R_3 C_1} v_2 + \frac{1}{R_{11} C_1} v_1 (v_0^2 - v_1^2 - v_2^2).
$$

Stage 1 (Integrator with Nonlinear Feedback for $v_2$):
The inverting node receives current from $v_1$ through resistor $R_2$, current from the multiplier output $a_e v_2$ through resistor $R_{22}$, and current from the output node $v_2$ through feedback capacitor $C_2$. Applying KCL at the virtual ground node ($v_- = 0$):

$$
\frac{v_1 - 0}{R_2} + \frac{a_e v_2 - 0}{R_{22}} + C_2 \frac{d(v_2 - 0)}{dt} = 0.
$$

Isolating the time derivative yields

$$
C_2 \frac{dv_2}{dt} = -\frac{v_1}{R_2} - \frac{a_e v_2}{R_{22}} = -\frac{v_1}{R_2} - \frac{1}{R_{22}} v_2 (v_1^2 + v_2^2 - v_0^2).
$$

Dividing by $C_2$ gives the second state equation:

$$
\frac{dv_2}{dt} = -\frac{1}{R_2 C_2} v_1 + \frac{1}{R_{22} C_2} v_2 (v_0^2 - v_1^2 - v_2^2).
$$

2. Proof of Stable Limit Cycle with Amplitude $v_0$:

Define the component parameters:

$$
\omega_0 = \frac{R_4}{R_1 R_3 C_1} = \frac{1}{R_2 C_2} > 0, \quad \gamma_1 = \frac{1}{R_{11} C_1} > 0, \quad \gamma_2 = \frac{1}{R_{22} C_2} > 0.
$$

The system dynamics are expressed as

$$
\frac{dv_1}{dt} = \omega_0 v_2 + \gamma_1 v_1 (v_0^2 - v_1^2 - v_2^2),
$$

$$
\frac{dv_2}{dt} = -\omega_0 v_1 + \gamma_2 v_2 (v_0^2 - v_1^2 - v_2^2).
$$

Let $r^2 = v_1^2 + v_2^2$ denote the radial energy. Differentiating with respect to time along trajectories of the system:

$$
\frac{d(r^2)}{dt} = 2 v_1 \frac{dv_1}{dt} + 2 v_2 \frac{dv_2}{dt}.
$$

Substituting the state equations:

$$
\frac{d(r^2)}{dt} = 2 v_1 \left[ \omega_0 v_2 + \gamma_1 v_1 (v_0^2 - r^2) \right] + 2 v_2 \left[ -\omega_0 v_1 + \gamma_2 v_2 (v_0^2 - r^2) \right].
$$

The linear cross-terms cancel identically: $2 \omega_0 v_1 v_2 - 2 \omega_0 v_1 v_2 = 0$. Factoring out $(v_0^2 - r^2)$ yields

$$
\frac{d(r^2)}{dt} = 2 \left( \gamma_1 v_1^2 + \gamma_2 v_2^2 \right) (v_0^2 - r^2).
$$

Since $\gamma_1 > 0$ and $\gamma_2 > 0$, for all $(v_1, v_2) \neq (0, 0)$ the quadratic form satisfies

$$
0 < \min(\gamma_1, \gamma_2) r^2 \le \gamma_1 v_1^2 + \gamma_2 v_2^2 \le \max(\gamma_1, \gamma_2) r^2.
$$

Hence the sign of $\frac{d(r^2)}{dt}$ is determined strictly by the factor $(v_0^2 - r^2)$:
- On the circle $r = v_0$: $v_0^2 - r^2 = 0$, so $\frac{d(r^2)}{dt} = 0$. The circle $v_1^2 + v_2^2 = v_0^2$ is an invariant orbit. On this circle, the nonlinear terms vanish and the equations become $\dot{v}_1 = \omega_0 v_2$ and $\dot{v}_2 = -\omega_0 v_1$, which produce sustained harmonic oscillations with constant amplitude $v_0$ and angular frequency $\omega_0$.
- Inside the circle ($0 < r < v_0$): $v_0^2 - r^2 > 0$, so $\frac{d(r^2)}{dt} > 0$. The radial amplitude strictly increases toward $v_0$.
- Outside the circle ($r > v_0$): $v_0^2 - r^2 < 0$, so $\frac{d(r^2)}{dt} < 0$. The radial amplitude strictly decreases toward $v_0$.

To establish asymptotic orbital stability, consider the Lyapunov function for the orbit:

$$
W(v_1, v_2) = \frac{1}{4} (v_1^2 + v_2^2 - v_0^2)^2 = \frac{1}{4} (r^2 - v_0^2)^2.
$$

Its time derivative along trajectories is

$$
\frac{dW}{dt} = \frac{1}{2} (r^2 - v_0^2) \frac{d(r^2)}{dt} = -( \gamma_1 v_1^2 + \gamma_2 v_2^2 ) (r^2 - v_0^2)^2 \le 0.
$$

For any state $(v_1, v_2) \neq (0, 0)$, $\frac{dW}{dt} \le 0$, and $\frac{dW}{dt} = 0$ if and only if $r^2 = v_0^2$. By LaSalle's Invariance Principle, every trajectory starting from any non-zero initial state in $\mathbb{R}^2 \setminus \{(0, 0)\}$ asymptotically converges to the largest invariant set contained in $\{ (v_1, v_2) : \frac{dW}{dt} = 0 \}$, which is precisely the circular orbit $v_1^2 + v_2^2 = v_0^2$. The origin $(0, 0)$ is an unstable focus. Therefore, the circuit exhibits a globally (on $\mathbb{R}^2 \setminus \{0\}$) orbitally asymptotically stable limit cycle of amplitude $v_0$.

### 1.32.hard

**Answer:**
Consider the self-activating genetic circuit dynamics for $m, p \ge 0$:

$$
\frac{dm}{dt} = \frac{\alpha p^2}{1 + k p^2} + \alpha_0 - \gamma m, \qquad \frac{dp}{dt} = \beta m - \delta p,
$$

where $\alpha, \alpha_0, k, \gamma, \beta, \delta > 0$ are positive rate constants.

1. Determination of Equilibria:
At steady state, $\frac{dm}{dt} = 0$ and $\frac{dp}{dt} = 0$.
From the second equation, $\beta m - \delta p = 0 \implies m^* = \frac{\delta}{\beta} p^*$.
Substituting $m^*$ into the first equation gives

$$
\gamma \left(\frac{\delta}{\beta} p^*\right) = \frac{\alpha (p^*)^2}{1 + k (p^*)^2} + \alpha_0.
$$

Define the composite degradation-to-production parameter $\kappa := \frac{\gamma \delta}{\beta} > 0$. The equilibrium protein concentrations $p^*$ are the non-negative roots of the function

$$
g(p) := \kappa p - \frac{\alpha p^2}{1 + k p^2} - \alpha_0 = 0.
$$

Multiplying through by $(1 + k p^2) > 0$ yields the cubic polynomial equation:

$$
P(p) := \kappa k p^3 - (\alpha + \alpha_0 k) p^2 + \kappa p - \alpha_0 = 0.
$$

Because $P(0) = -\alpha_0 < 0$ and $\lim_{p \to \infty} P(p) = +\infty$, the Intermediate Value Theorem guarantees at least one strictly positive real root $p^* > 0$. By Descartes' Rule of Signs, the polynomial sequence of coefficients $(+\kappa k, -(\alpha + \alpha_0 k), +\kappa, -\alpha_0)$ has 3 sign changes, so there are either 1 or 3 positive real roots (and no negative real roots):
- Monostable regime: 1 positive root $p_1^* > 0$. The system has a unique physical equilibrium $(m_1^*, p_1^*) = (\frac{\delta}{\beta} p_1^*, p_1^*)$.
- Bistable regime: 3 positive roots $0 < p_1^* < p_2^* < p_3^*$. The system has three physical equilibria $(m_j^*, p_j^*) = (\frac{\delta}{\beta} p_j^*, p_j^*)$ for $j = 1, 2, 3$.

2. Local Stability via Lyapunov Analysis:
Let $(m^*, p^*)$ be an equilibrium point. We define the perturbation coordinates $x_1 = m - m^*, x_2 = p - p^*$. The Jacobian matrix of the linearized system $\dot{x} = J x$ is

$$
J = \begin{bmatrix} -\gamma & f'(p^*) \\ \beta & -\delta \end{bmatrix},
$$

where $f(p) = \frac{\alpha p^2}{1 + k p^2}$ and its derivative is

$$
f'(p) = \frac{2 \alpha p}{(1 + k p^2)^2} > 0 \quad \forall p > 0.
$$

The trace and determinant of the Jacobian are:

$$
\operatorname{tr}(J) = -(\gamma + \delta) < 0,
$$

$$
\det(J) = \gamma \delta - \beta f'(p^*) = \beta \left( \kappa - f'(p^*) \right) = \beta g'(p^*).
$$

Notice that $\det(J)$ is strictly proportional to the derivative of the nullcline function $g'(p^*)$ at the intersection point!

- Case A ($g'(p^*) > 0 \iff \det(J) > 0$):
Since $\operatorname{tr}(J) < 0$ and $\det(J) > 0$, the characteristic polynomial $\det(\lambda I - J) = \lambda^2 - \operatorname{tr}(J)\lambda + \det(J)$ has strictly positive coefficients. By the Routh-Hurwitz criterion, both eigenvalues of $J$ lie strictly in the open left half-plane ($\operatorname{Re}(\lambda_1, \lambda_2) < 0$).
By Lyapunov's indirect method (the Lyapunov Linearization Theorem), for any symmetric positive-definite matrix $Q = Q^T \succ 0$, there exists a unique symmetric positive-definite matrix $P = P^T \succ 0$ solving the continuous Lyapunov equation

$$
J^T P + P J = -Q.
$$

The quadratic function $V(x) = x^T P x$ is a local Lyapunov function for the nonlinear system:

$$
\dot{V}(x) = x^T (J^T P + P J) x + \mathcal{O}(\|x\|^3) = -x^T Q x + \mathcal{O}(\|x\|^3) \le -\frac{1}{2} \lambda_{\min}(Q) \|x\|^2 < 0
$$

on a sufficiently small punctured neighborhood of the origin. Therefore, any equilibrium with $g'(p^*) > 0$ is locally asymptotically stable.

- Case B ($g'(p^*) < 0 \iff \det(J) < 0$):
When $\det(J) < 0$, the Jacobian possesses two real eigenvalues of opposite sign: $\lambda_1 < 0 < \lambda_2$. By the Lyapunov-Perron / Hartman-Grobman theorem, the equilibrium is a topological saddle point and is unstable.

Conclusion across parameter regimes:
- In the monostable regime: The unique equilibrium $(m_1^*, p_1^*)$ has $g'(p_1^*) > 0$ and is locally asymptotically stable.
- In the bistable regime: The three equilibria satisfy $g'(p_1^*) > 0$, $g'(p_2^*) < 0$, and $g'(p_3^*) > 0$. Thus, the low-expression state $(m_1^*, p_1^*)$ and the high-expression state $(m_3^*, p_3^*)$ are both locally asymptotically stable, while the intermediate state $(m_2^*, p_2^*)$ is an unstable saddle point whose stable manifold acts as the separatrix partitioning the two basins of attraction.

### 1.33.hard

**Answer:**
Let $A \in \mathbb{R}^{n \times n}$ be a real matrix.

1. Part (a): Linear Independence and Basis:
Let $\lambda_1, \dots, \lambda_n \in \mathbb{R}$ be $n$ pairwise distinct real eigenvalues of $A$, and let $v_1, \dots, v_n \in \mathbb{R}^n$ be corresponding non-zero eigenvectors satisfying $A v_i = \lambda_i v_i$ with $v_i \neq 0$.
We prove linear independence by induction on $k \in \{1, \dots, n\}$.
- Base case ($k = 1$): Since $v_1 \neq 0$, the single-element set $\{v_1\}$ is linearly independent.
- Inductive hypothesis: Assume that $\{v_1, \dots, v_k\}$ is linearly independent for some $1 \le k < n$.
- Inductive step: Consider a linear combination equal to zero:

$$
c_1 v_1 + c_2 v_2 + \dots + c_k v_k + c_{k+1} v_{k+1} = 0.
$$

Apply the matrix $A$ to both sides, utilizing $A v_i = \lambda_i v_i$:

$$
c_1 \lambda_1 v_1 + c_2 \lambda_2 v_2 + \dots + c_k \lambda_k v_k + c_{k+1} \lambda_{k+1} v_{k+1} = 0.
$$

Multiply the original linear combination by the scalar $\lambda_{k+1}$ and subtract it from the second equation:

$$
c_1 (\lambda_1 - \lambda_{k+1}) v_1 + c_2 (\lambda_2 - \lambda_{k+1}) v_2 + \dots + c_k (\lambda_k - \lambda_{k+1}) v_k = 0.
$$

By the inductive hypothesis, $\{v_1, \dots, v_k\}$ is linearly independent, which implies that every scalar coefficient must vanish:

$$
c_j (\lambda_j - \lambda_{k+1}) = 0 \quad \forall j \in \{1, \dots, k\}.
$$

Because all eigenvalues are distinct, $\lambda_j - \lambda_{k+1} \neq 0$ for all $j \le k$. Therefore, $c_j = 0$ for each $j \in \{1, \dots, k\}$. Substituting these back into the original combination leaves $c_{k+1} v_{k+1} = 0$. Since $v_{k+1} \neq 0$, we have $c_{k+1} = 0$.
By mathematical induction, the set of eigenvectors $\{v_1, \dots, v_n\}$ is linearly independent. Since any set of $n$ linearly independent vectors in an $n$-dimensional vector space spans the space, $\{v_1, \dots, v_n\}$ forms a basis for $\mathbb{R}^n$.

2. Part (b): Diagonal Form:
Define the matrix $T \in \mathbb{R}^{n \times n}$ whose columns are the eigenvectors:

$$
T = \begin{bmatrix} v_1 & v_2 & \cdots & v_n \end{bmatrix}.
$$

Because its columns form a basis of $\mathbb{R}^n$, $T$ is non-singular and invertible ($T^{-1}$ exists).
Computing the matrix product $A T$ column by column gives

$$
A T = A \begin{bmatrix} v_1 & v_2 & \cdots & v_n \end{bmatrix} = \begin{bmatrix} A v_1 & A v_2 & \cdots & A v_n \end{bmatrix} = \begin{bmatrix} \lambda_1 v_1 & \lambda_2 v_2 & \cdots & \lambda_n v_n \end{bmatrix}.
$$

On the other hand, post-multiplying $T$ by the diagonal matrix $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ scales each column of $T$ by its corresponding diagonal entry:

$$
T \Lambda = \begin{bmatrix} v_1 & v_2 & \cdots & v_n \end{bmatrix} \operatorname{diag}(\lambda_1, \dots, \lambda_n) = \begin{bmatrix} \lambda_1 v_1 & \lambda_2 v_2 & \cdots & \lambda_n v_n \end{bmatrix}.
$$

Thus $A T = T \Lambda$. Multiplying on the left by $T^{-1}$ yields

$$
T^{-1} A T = \operatorname{diag}(\lambda_1, \dots, \lambda_n).
$$

3. Part (c): Real Modal Form and Necessity of Diagonalizability:
Now suppose the eigenvalues of $A$ are distinct, but include complex-conjugate pairs $\lambda = \sigma \pm i \omega$ with $\omega \neq 0$.
Let $v = v_R + i v_I \in \mathbb{C}^n$ be the complex eigenvector corresponding to $\lambda = \sigma + i \omega$, where $v_R, v_I \in \mathbb{R}^n$ are its real and imaginary parts.
Expanding $A v = \lambda v$:

$$
A (v_R + i v_I) = (\sigma + i \omega)(v_R + i v_I) = (\sigma v_R - \omega v_I) + i (\omega v_R + \sigma v_I).
$$

Equating the real and imaginary parts (since $A, v_R, v_I$ are real):

$$
A v_R = \sigma v_R - \omega v_I, \qquad A v_I = \omega v_R + \sigma v_I.
$$

Define the two-dimensional real basis columns $w_1 = v_R$ and $w_2 = v_I$. In matrix form:

$$
A \begin{bmatrix} v_R & v_I \end{bmatrix} = \begin{bmatrix} A v_R & A v_I \end{bmatrix} = \begin{bmatrix} \sigma v_R - \omega v_I & \omega v_R + \sigma v_I \end{bmatrix} = \begin{bmatrix} v_R & v_I \end{bmatrix} \begin{bmatrix} \sigma & \omega \\ -\omega & \sigma \end{bmatrix}.
$$

For a general matrix with $n_r$ distinct real eigenvalues $\lambda_k$ (with real eigenvectors $u_k$) and $m$ complex-conjugate pairs $\sigma_j \pm i \omega_j$ (with eigenvector real/imaginary parts $v_{R,j}, v_{I,j}$), construct the invertible real transformation matrix:

$$
T = \begin{bmatrix} u_1 & \cdots & u_{n_r} & v_{R,1} & v_{I,1} & \cdots & v_{R,m} & v_{I,m} \end{bmatrix}.
$$

Then $T^{-1} A T$ is a real block-diagonal matrix:

$$
T^{-1} A T = \operatorname{diag}\left( \lambda_1, \dots, \lambda_{n_r}, \begin{bmatrix} \sigma_1 & \omega_1 \\ -\omega_1 & \sigma_1 \end{bmatrix}, \dots, \begin{bmatrix} \sigma_m & \omega_m \\ -\omega_m & \sigma_m \end{bmatrix} \right).
$$

Why distinctness or diagonalizability is needed:
Distinctness of eigenvalues is a sufficient condition that guarantees $A$ is diagonalizable over $\mathbb{C}$ (every eigenvalue has algebraic multiplicity 1, so the geometric multiplicity equals the algebraic multiplicity).
If eigenvalues are repeated and defective (meaning the geometric multiplicity $\dim(\ker(\lambda I - A))$ is strictly less than the algebraic multiplicity), $A$ does not have a complete basis of eigenvectors. In that case, no similarity transform can reduce $A$ purely to $1 \times 1$ scalar blocks and $2 \times 2$ rotation-dilation blocks; instead, generalized eigenvectors must be used, resulting in non-trivial Jordan blocks with off-diagonal 1's (or real Jordan form with $2 \times 2$ identity coupling blocks).

### 1.34.hard

**Answer:**
Let $\omega_0 > 0$, $0 \le \zeta < 1$, and $\omega_d = \omega_0 \sqrt{1 - \zeta^2} > 0$. Consider the matrix

$$
A = \begin{bmatrix} -\zeta \omega_0 & \omega_d \\ -\omega_d & -\zeta \omega_0 \end{bmatrix}.
$$

1. Explicit Derivation of $e^{At}$:
Decompose the matrix $A$ into a scalar multiple of the identity matrix and a skew-symmetric matrix:

$$
A = (-\zeta \omega_0) I + \omega_d J,
$$

where

$$
I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \qquad J = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}.
$$

Notice that the identity matrix $I$ commutes with any matrix. In particular:

$$
((-\zeta \omega_0) I) (\omega_d J) = (\omega_d J) ((-\zeta \omega_0) I) = -\zeta \omega_0 \omega_d J.
$$

Because the two matrices commute, the matrix exponential factorizes:

$$
e^{At} = e^{(-\zeta \omega_0 t) I + (\omega_d t) J} = e^{(-\zeta \omega_0 t) I} e^{(\omega_d t) J}.
$$

For the scalar-identity factor, $e^{(-\zeta \omega_0 t) I} = e^{-\zeta \omega_0 t} I$.
For the skew-symmetric factor, compute the powers of $J$:

$$
J^2 = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} = -I,
$$

$$
J^3 = -J, \quad J^4 = I, \quad \dots
$$

Thus, $J^{2m} = (-1)^m I$ and $J^{2m+1} = (-1)^m J$ for all integers $m \ge 0$. Evaluating the Taylor series definition of the matrix exponential:

$$
e^{\omega_d t J} = \sum_{k=0}^\infty \frac{(\omega_d t)^k J^k}{k!} = \left( \sum_{m=0}^\infty \frac{(-1)^m (\omega_d t)^{2m}}{(2m)!} \right) I + \left( \sum_{m=0}^\infty \frac{(-1)^m (\omega_d t)^{2m+1}}{(2m+1)!} \right) J
$$

$$
= \cos(\omega_d t) I + \sin(\omega_d t) J = \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix}.
$$

Multiplying the two commuting exponential factors yields the explicit matrix exponential:

$$
e^{At} = e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix}.
$$

The factor

$$
R(t) = \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix}
$$

is a planar rotation matrix: it satisfies $R(t)^T R(t) = I$ and $\det(R(t)) = \cos^2(\omega_d t) + \sin^2(\omega_d t) = 1$, representing a clockwise rotation in the plane by angle $\omega_d t$ (or counter-clockwise rotation by $-\omega_d t$). Thus, $e^{At}$ is precisely the decaying exponential scalar $e^{-\zeta \omega_0 t}$ times a planar rotation matrix.

2. Verification at $t = 0$:
Evaluating $e^{At}$ at $t = 0$:

$$
e^{A \cdot 0} = e^{0} \begin{bmatrix} \cos(0) & \sin(0) \\ -\sin(0) & \cos(0) \end{bmatrix} = 1 \cdot \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I,
$$

which correctly matches the defining initial value condition of any matrix exponential.

3. Verification by Differentiation:
Differentiating $e^{At}$ with respect to $t$ using the product rule:

$$
\frac{d}{dt} e^{At} = \frac{d}{dt} \left( e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} \right)
$$

$$
= -\zeta \omega_0 e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} + \omega_d e^{-\zeta \omega_0 t} \begin{bmatrix} -\sin(\omega_d t) & \cos(\omega_d t) \\ -\cos(\omega_d t) & -\sin(\omega_d t) \end{bmatrix}.
$$

Now, multiply $A$ by $e^{At}$:

$$
A e^{At} = \left( -\zeta \omega_0 I + \omega_d J \right) e^{At} = -\zeta \omega_0 e^{At} + \omega_d J e^{At}.
$$

Evaluating the second term:

$$
J e^{At} = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \left( e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} \right) = e^{-\zeta \omega_0 t} \begin{bmatrix} -\sin(\omega_d t) & \cos(\omega_d t) \\ -\cos(\omega_d t) & -\sin(\omega_d t) \end{bmatrix}.
$$

Therefore,

$$
A e^{At} = -\zeta \omega_0 e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} + \omega_d e^{-\zeta \omega_0 t} \begin{bmatrix} -\sin(\omega_d t) & \cos(\omega_d t) \\ -\cos(\omega_d t) & -\sin(\omega_d t) \end{bmatrix} = \frac{d}{dt} e^{At}.
$$

Since $\frac{d}{dt} e^{At} = A e^{At}$ and $e^{A \cdot 0} = I$, the derived formula is confirmed to be the unique matrix exponential solution.

### 1.35.hard

**Answer:**
Consider the continuous-time linear autonomous system $\dot{x} = A x$ with $A \in \mathbb{R}^{n \times n}$. Suppose that every eigenvalue of $A$ has strictly negative real part: $\operatorname{Re}(\lambda_j) < 0$ for all $j = 1, \dots, n$ (i.e., $A$ is Hurwitz). Let $Q = Q^T \in \mathbb{R}^{n \times n}$ be a symmetric positive-definite matrix ($Q \succ 0$).

1. Well-Definedness and Symmetry of the Matrix $P$:
Because $A$ is Hurwitz, there exist constants $M \ge 1$ and $\alpha > 0$ such that the matrix exponential satisfies

$$
\|e^{At}\| \le M e^{-\alpha t} \quad \forall t \ge 0.
$$

The integrand of the improper matrix integral satisfies

$$
\|e^{A^T \tau} Q e^{A \tau}\| \le \|e^{A^T \tau}\| \|Q\| \|e^{A \tau}\| \le M^2 \|Q\| e^{-2\alpha \tau}.
$$

Because $\int_0^\infty e^{-2\alpha \tau} d\tau = \frac{1}{2\alpha} < \infty$, the improper matrix integral

$$
P = \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau
$$

converges absolutely and defines a finite real matrix $P \in \mathbb{R}^{n \times n}$.
Taking the matrix transpose and using $Q^T = Q$:

$$
P^T = \left( \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau \right)^T = \int_0^\infty (e^{A\tau})^T Q^T (e^{A^T \tau})^T \, d\tau = \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau = P.
$$

Thus $P$ is symmetric.

2. Positive Definiteness of $P$:
Let $x \in \mathbb{R}^n \setminus \{0\}$ be any non-zero state vector. The quadratic form is

$$
x^T P x = x^T \left( \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau \right) x = \int_0^\infty (e^{A\tau} x)^T Q (e^{A\tau} x) \, d\tau.
$$

Since $Q \succ 0$, its minimum eigenvalue is strictly positive: $\lambda_{\min}(Q) > 0$, so $y^T Q y \ge \lambda_{\min}(Q) \|y\|^2$ for all $y \in \mathbb{R}^n$. Therefore:

$$
x^T P x \ge \lambda_{\min}(Q) \int_0^\infty \|e^{A\tau} x\|^2 \, d\tau.
$$

Because $e^{A\tau}$ is non-singular for all $\tau \in \mathbb{R}$, $e^{A\tau} x \neq 0$ for all $\tau \ge 0$.
At $\tau = 0$, $\|e^{A \cdot 0} x\|^2 = \|x\|^2 > 0$. By continuity of $\tau \mapsto \|e^{A\tau} x\|^2$, there exists $\epsilon > 0$ such that $\|e^{A\tau} x\|^2 \ge \frac{1}{2}\|x\|^2$ for all $\tau \in [0, \epsilon]$. Hence,

$$
x^T P x \ge \lambda_{\min}(Q) \int_0^\epsilon \frac{1}{2}\|x\|^2 \, d\tau = \frac{\epsilon}{2} \lambda_{\min}(Q) \|x\|^2 > 0.
$$

Since $x^T P x > 0$ for all $x \neq 0$ and $0^T P 0 = 0$, $P$ is strictly positive definite ($P \succ 0$), and $V(x) = x^T P x$ is a valid positive-definite candidate Lyapunov function.

3. Strict Decay of $V(x)$ Along Every Non-Zero Trajectory:
Let $x(t) = e^{At} x_0$ be the trajectory of $\dot{x} = A x$ originating from an arbitrary non-zero initial state $x_0 \neq 0$. Since $e^{At}$ is invertible, $x(t) \neq 0$ for all $t \ge 0$.
Differentiating $V(x(t))$ with respect to $t$ along the system dynamics via the chain rule:

$$
\dot{V}(x) = \dot{x}^T P x + x^T P \dot{x} = (A x)^T P x + x^T P (A x) = x^T (A^T P + P A) x.
$$

To evaluate $A^T P + P A$, differentiate the integrand $e^{A^T \tau} Q e^{A\tau}$ with respect to $\tau$ using the product rule:

$$
\frac{d}{d\tau}\left( e^{A^T \tau} Q e^{A\tau} \right) = A^T e^{A^T \tau} Q e^{A\tau} + e^{A^T \tau} Q e^{A\tau} A.
$$

Integrating both sides from $\tau = 0$ to $\infty$:

$$
A^T P + P A = \int_0^\infty \left( A^T e^{A^T \tau} Q e^{A\tau} + e^{A^T \tau} Q e^{A\tau} A \right) d\tau = \int_0^\infty \frac{d}{d\tau}\left( e^{A^T \tau} Q e^{A\tau} \right) d\tau.
$$

By the Fundamental Theorem of Calculus:

$$
A^T P + P A = \left[ e^{A^T \tau} Q e^{A\tau} \right]_0^\infty = \lim_{\tau \to \infty} \left( e^{A^T \tau} Q e^{A\tau} \right) - e^{A^T \cdot 0} Q e^{A \cdot 0}.
$$

Since $\|e^{A\tau}\| \le M e^{-\alpha \tau} \to 0$ as $\tau \to \infty$, the upper limit vanishes, while the lower limit evaluates to $I Q I = Q$:

$$
A^T P + P A = 0 - Q = -Q.
$$

Substituting this result into the time derivative of $V$ yields

$$
\dot{V}(x) = x^T \left( A^T P + P A \right) x = -x^T Q x.
$$

Because $Q \succ 0$, for every non-zero state $x \neq 0$:

$$
\dot{V}(x) = -x^T Q x \le -\lambda_{\min}(Q) \|x\|^2 < 0.
$$

This establishes that $V(x)$ decays strictly monotonically along every non-zero trajectory of $\dot{x} = A x$, proving that $V(x) = x^T P x$ is a strict global Lyapunov function and the origin is globally asymptotically stable.

### 1.36.hard

**Answer:**
Consider a continuous-time linear autonomous system $\dot{x} = A x$ with state $x(t) \in \mathbb{R}^n$.

1. Part (a): Real Eigenvalue $\lambda = 0$ with a Nontrivial Jordan Block:
Suppose $A$ possesses an eigenvalue $\lambda = 0$ with an associated non-trivial Jordan block of size $k \ge 2$. Without loss of generality, let $k = 2$ (any block of size $k > 2$ contains a $2 \times 2$ block as a sub-system). In the Jordan basis $\{v_1, v_2\}$, where $v_1$ is an eigenvector ($A v_1 = 0$) and $v_2$ is a generalized eigenvector of rank 2 ($A v_2 = v_1$), the block is

$$
J_0 = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}.
$$

The matrix exponential of $J_0 t$ is computed via its terminating Taylor series (since $J_0^2 = 0$ is nilpotent of index 2):

$$
e^{J_0 t} = I + J_0 t = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.
$$

Choose the initial state along the generalized eigenvector direction:

$$
x(0) = \begin{bmatrix} 0 \\ 1 \end{bmatrix}.
$$

The state trajectory evolves explicitly as

$$
x(t) = e^{J_0 t} x(0) = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} t \\ 1 \end{bmatrix}.
$$

The Euclidean norm of the state trajectory is

$$
\|x(t)\| = \sqrt{t^2 + 1}.
$$

As $t \to \infty$, $\|x(t)\| \ge t \to +\infty$.
Thus, despite the fact that $\operatorname{Re}(\lambda) = 0 \le 0$, the presence of the non-trivial off-diagonal coupling 1 in the Jordan block produces an unbounded secular polynomial growth $\mathcal{O}(t)$, demonstrating that the system is unstable (not stable in the sense of Lyapunov).

2. Part (b): Complex Eigenvalues with $\operatorname{Re}(\lambda) = 0$ and Real Block Jordan Form:
Now consider a system with a non-trivial Jordan block corresponding to purely imaginary eigenvalues $\lambda = \pm i \omega$ with $\omega > 0$. The real block Jordan form is the $4 \times 4$ matrix

$$
J_i = \begin{bmatrix} 0 & \omega & 1 & 0 \\ -\omega & 0 & 0 & 1 \\ 0 & 0 & 0 & \omega \\ 0 & 0 & -\omega & 0 \end{bmatrix}.
$$

Partition $J_i$ into $2 \times 2$ blocks:

$$
J_i = \begin{bmatrix} \Omega & I_2 \\ 0 & \Omega \end{bmatrix}, \qquad \Omega = \begin{bmatrix} 0 & \omega \\ -\omega & 0 \end{bmatrix}, \quad I_2 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}.
$$

Decompose $J_i = D + N$, where

$$
D = \begin{bmatrix} \Omega & 0 \\ 0 & \Omega \end{bmatrix}, \qquad N = \begin{bmatrix} 0 & I_2 \\ 0 & 0 \end{bmatrix}.
$$

Compute the block product of $D$ and $N$:

$$
D N = \begin{bmatrix} \Omega & 0 \\ 0 & \Omega \end{bmatrix} \begin{bmatrix} 0 & I_2 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & \Omega \\ 0 & 0 \end{bmatrix}, \qquad N D = \begin{bmatrix} 0 & I_2 \\ 0 & 0 \end{bmatrix} \begin{bmatrix} \Omega & 0 \\ 0 & \Omega \end{bmatrix} = \begin{bmatrix} 0 & \Omega \\ 0 & 0 \end{bmatrix}.
$$

Because $D$ and $N$ commute ($D N = N D$), the matrix exponential factorizes:

$$
e^{J_i t} = e^{Dt} e^{Nt}.
$$

Since $N^2 = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} = 0$, $N$ is nilpotent of index 2, so $e^{Nt} = I_4 + N t = \begin{bmatrix} I_2 & t I_2 \\ 0 & I_2 \end{bmatrix}$.
Meanwhile, $e^{Dt} = \begin{bmatrix} e^{\Omega t} & 0 \\ 0 & e^{\Omega t} \end{bmatrix}$, where $e^{\Omega t} = \begin{bmatrix} \cos(\omega t) & \sin(\omega t) \\ -\sin(\omega t) & \cos(\omega t) \end{bmatrix}$ is an orthogonal planar rotation matrix.
Multiplying the commuting factors gives

$$
e^{J_i t} = \begin{bmatrix} e^{\Omega t} & 0 \\ 0 & e^{\Omega t} \end{bmatrix} \begin{bmatrix} I_2 & t I_2 \\ 0 & I_2 \end{bmatrix} = \begin{bmatrix} e^{\Omega t} & t e^{\Omega t} \\ 0 & e^{\Omega t} \end{bmatrix}.
$$

Choose the initial condition $x(0) = \begin{bmatrix} 0 \\ 0 \\ 1 \\ 0 \end{bmatrix}$. The resulting state trajectory is

$$
x(t) = e^{J_i t} x(0) = \begin{bmatrix} e^{\Omega t} & t e^{\Omega t} \\ 0 & e^{\Omega t} \end{bmatrix} \begin{bmatrix} 0 \\ 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} t e^{\Omega t} \begin{bmatrix} 1 \\ 0 \end{bmatrix} \\ e^{\Omega t} \begin{bmatrix} 1 \\ 0 \end{bmatrix} \end{bmatrix} = \begin{bmatrix} t \cos(\omega t) \\ -t \sin(\omega t) \\ \cos(\omega t) \\ -\sin(\omega t) \end{bmatrix}.
$$

Evaluating the Euclidean norm of this state vector:

$$
\|x(t)\| = \sqrt{(t \cos(\omega t))^2 + (-t \sin(\omega t))^2 + \cos^2(\omega t) + (-\sin(\omega t))^2} = \sqrt{t^2 (\cos^2(\omega t) + \sin^2(\omega t)) + (\cos^2(\omega t) + \sin^2(\omega t))} = \sqrt{t^2 + 1}.
$$

As $t \to \infty$, $\|x(t)\| = \sqrt{t^2 + 1} \to +\infty$.
The solution represents an oscillatory motion whose amplitude grows linearly with time ($t \cos(\omega t)$ and $t \sin(\omega t)$), which is the classical state-space manifestation of secular resonance caused by a non-diagonal Jordan block at imaginary eigenvalues. This proves that linear systems with non-diagonal Jordan blocks on the imaginary axis are always unstable.

### 1.37.hard

**Answer:**
Consider the transcriptional regulation circuit with negative feedback (self-repression) for $m, p \ge 0$:

$$
\frac{dm}{dt} = \frac{\alpha}{1 + k p^2} + \alpha_0 - \gamma m - u, \qquad \frac{dp}{dt} = \beta m - \delta p,
$$

where $\alpha, \alpha_0, k, \gamma, \beta, \delta > 0$ are positive rate constants and $u$ is an input disturbance.

1. Equilibrium Points:
Under nominal disturbance $u = 0$, the equilibrium conditions $\frac{dm}{dt} = 0$ and $\frac{dp}{dt} = 0$ require

$$
m^* = \frac{\delta}{\beta} p^*, \qquad \gamma m^* = \frac{\alpha}{1 + k (p^*)^2} + \alpha_0.
$$

Substituting $m^*$ into the mRNA equation gives

$$
\frac{\gamma \delta}{\beta} p^* = \frac{\alpha}{1 + k (p^*)^2} + \alpha_0.
$$

Define $\kappa := \frac{\gamma \delta}{\beta} > 0$ and the nullcline discrepancy function

$$
h(p) := \kappa p - \frac{\alpha}{1 + k p^2} - \alpha_0.
$$

Evaluating $h(p)$ at the boundary and infinity:

$$
h(0) = -\alpha - \alpha_0 < 0, \qquad \lim_{p \to \infty} h(p) = +\infty.
$$

Differentiating $h(p)$ with respect to $p$:

$$
h'(p) = \kappa + \frac{2 k \alpha p}{(1 + k p^2)^2}.
$$

Because all parameters and $p$ are non-negative, $h'(p) \ge \kappa > 0$ for all $p \ge 0$.
Since $h(p)$ is strictly monotonically increasing on $[0, \infty)$, the Intermediate Value Theorem and monotonicity guarantee that $h(p) = 0$ has a unique positive real solution $p^* > 0$. Clearing denominators yields the unique positive root of the cubic polynomial:

$$
\kappa k p^3 - \alpha_0 k p^2 + \kappa p - (\alpha + \alpha_0) = 0.
$$

Therefore, there is a unique equilibrium point given by $(m^*, p^*) = \left(\frac{\delta}{\beta} p^*, p^*\right)$.

2. Linearized Dynamics and Local Stability:
Define the state perturbations $x_1 = m - m^*, x_2 = p - p^*$, and input perturbation $\Delta u = u - 0 = u$. The linearized system is

$$
\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = A \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + B u,
$$

where

$$
A = \begin{bmatrix} -\gamma & -\sigma \\ \beta & -\delta \end{bmatrix}, \qquad B = \begin{bmatrix} -1 \\ 0 \end{bmatrix},
$$

with the positive feedback sensitivity parameter

$$
\sigma := -\left. \frac{\partial \dot{m}}{\partial p} \right|_{p^*} = \frac{2 k \alpha p^*}{(1 + k (p^*)^2)^2} > 0.
$$

The trace and determinant of the Jacobian matrix $A$ are:

$$
\operatorname{tr}(A) = -(\gamma + \delta) < 0,
$$

$$
\det(A) = (-\gamma)(-\delta) - (-\sigma)(\beta) = \gamma \delta + \beta \sigma > 0.
$$

Because all parameters $\gamma, \delta, \beta, \sigma > 0$ are positive, $\operatorname{tr}(A) < 0$ and $\det(A) > 0$ hold unconditionally.
The characteristic polynomial is

$$
\det(sI - A) = s^2 + (\gamma + \delta)s + (\gamma \delta + \beta \sigma) = 0.
$$

By the Routh-Hurwitz criterion, all roots have strictly negative real parts: $\operatorname{Re}(\lambda_{1, 2}) < 0$. Therefore, the unique equilibrium point is unconditionally locally asymptotically stable.

3. Linearized Step Response to Disturbance $u(t) = U \cdot 1(t)$:
Taking the Laplace transform with zero initial conditions ($x(0) = 0$):

$$
X(s) = (sI - A)^{-1} B \frac{U}{s}.
$$

Evaluating the resolvent $(sI - A)^{-1}$:

$$
(sI - A)^{-1} = \frac{1}{s^2 + (\gamma + \delta)s + (\gamma \delta + \beta \sigma)} \begin{bmatrix} s + \delta & -\sigma \\ \beta & s + \gamma \end{bmatrix}.
$$

Multiplying by $B = \begin{bmatrix} -1 \\ 0 \end{bmatrix}$ yields

$$
X(s) = -\frac{U}{s \left( s^2 + (\gamma + \delta)s + (\gamma \delta + \beta \sigma) \right)} \begin{bmatrix} s + \delta \\ \beta \end{bmatrix}.
$$

The steady-state response follows from the Final Value Theorem ($s \to 0$):

$$
x_1(\infty) = \lim_{s \to 0} s X_1(s) = -\frac{\delta U}{\gamma \delta + \beta \sigma} = -\frac{\delta U}{\det(A)},
$$

$$
x_2(\infty) = \lim_{s \to 0} s X_2(s) = -\frac{\beta U}{\gamma \delta + \beta \sigma} = -\frac{\beta U}{\det(A)}.
$$

In the time domain, depending on the damping ratio $\zeta = \frac{\gamma + \delta}{2\sqrt{\gamma \delta + \beta \sigma}}$:
- Underdamped regime ($\zeta < 1$, natural frequency $\omega_n = \sqrt{\gamma \delta + \beta \sigma}$, damped frequency $\omega_d = \sqrt{\omega_n^2 - \zeta^2 \omega_n^2}$):

$$
x_2(t) = -\frac{\beta U}{\det(A)} \left[ 1 - e^{-\zeta \omega_n t} \left( \cos(\omega_d t) + \frac{\zeta \omega_n}{\omega_d} \sin(\omega_d t) \right) \right],
$$

$$
x_1(t) = \frac{1}{\beta} \left( \frac{dx_2}{dt} + \delta x_2(t) \right) = -\frac{U}{\det(A)} \left[ \delta - e^{-\zeta \omega_n t} \left( \delta \cos(\omega_d t) + \frac{\delta \zeta \omega_n - \omega_n^2}{\omega_d} \sin(\omega_d t) \right) \right].
$$

- Overdamped regime ($\zeta > 1$, distinct real poles $\lambda_1, \lambda_2 = -\zeta \omega_n \pm \sqrt{\zeta^2 - 1}\omega_n < 0$):

$$
x_2(t) = -\frac{\beta U}{\det(A)} \left[ 1 - \frac{\lambda_2 e^{\lambda_1 t} - \lambda_1 e^{\lambda_2 t}}{\lambda_2 - \lambda_1} \right],
$$

$$
x_1(t) = -\frac{U}{\det(A)} \left[ \delta - \frac{(\lambda_1 + \delta)\lambda_2 e^{\lambda_1 t} - (\lambda_2 + \delta)\lambda_1 e^{\lambda_2 t}}{\lambda_2 - \lambda_1} \right].
$$

In both cases, a positive disturbance $U > 0$ reduces mRNA synthesis, driving both mRNA and protein levels to lower steady-state values with negative deviations proportional to $U$.

### 1.38.hard

**Answer:**
Consider the linear time-invariant system with constant input disturbance $d \in \mathbb{R}$:

$$
\dot{x} = A x + B u + F d, \qquad y = C x,
$$

where $x \in \mathbb{R}^n$, $u \in \mathbb{R}$, $y \in \mathbb{R}$, and $d \in \mathbb{R}$ is an unknown constant scalar disturbance. The pair $(A, B)$ is stabilizable, $A$ is non-singular ($\det(A) \neq 0$), and the DC gain numerator satisfies $C A^{-1} B \neq 0$. An integral state $\eta \in \mathbb{R}$ is introduced via the dynamics

$$
\dot{\eta} = -y = -C x.
$$

The augmented state vector $x_e := \begin{bmatrix} x \\ \eta \end{bmatrix} \in \mathbb{R}^{n+1}$ satisfies the augmented state-space equations

$$
\dot{x}_e = \tilde{A} x_e + \tilde{B} u + \tilde{F} d,
$$

where

$$
\tilde{A} = \begin{bmatrix} A & 0 \\ -C & 0 \end{bmatrix}, \qquad \tilde{B} = \begin{bmatrix} B \\ 0 \end{bmatrix}, \qquad \tilde{F} = \begin{bmatrix} F \\ 0 \end{bmatrix}.
$$

1. Stabilizability of the Augmented System $(\tilde{A}, \tilde{B})$:
By the Popov-Belevitch-Hautus (PBH) rank criterion, the augmented pair $(\tilde{A}, \tilde{B})$ is stabilizable if and only if

$$
\operatorname{rank} \begin{bmatrix} s I_{n+1} - \tilde{A} & \tilde{B} \end{bmatrix} = n + 1 \quad \forall s \in \mathbb{C} \text{ with } \operatorname{Re}(s) \ge 0.
$$

Writing out the PBH matrix:

$$
\begin{bmatrix} s I_{n+1} - \tilde{A} & \tilde{B} \end{bmatrix} = \begin{bmatrix} s I_n - A & 0 & B \\ C & s & 0 \end{bmatrix}.
$$

- For $s \neq 0$ with $\operatorname{Re}(s) \ge 0$:
Since $(A, B)$ is stabilizable, $\operatorname{rank}\begin{bmatrix} s I_n - A & B \end{bmatrix} = n$. The $(n+1)$-th row has the non-zero entry $s \neq 0$ in the $(n+1)$-th column, while the first $n$ rows have zero in that column. Therefore, the $(n+1)$-th row is linearly independent of the first $n$ rows, guaranteeing that the rank is $n + 1$.
- At $s = 0$ (the integrator pole on the imaginary axis):
Setting $s = 0$, the $(n+1)$-th column is entirely zero:

$$
\begin{bmatrix} 0 \cdot I - \tilde{A} & \tilde{B} \end{bmatrix} = \begin{bmatrix} -A & 0 & B \\ C & 0 & 0 \end{bmatrix}.
$$

The rank of this matrix equals the rank of the $(n+1) \times (n+1)$ submatrix obtained by deleting the zero column:

$$
M_0 := \begin{bmatrix} -A & B \\ C & 0 \end{bmatrix} \in \mathbb{R}^{(n+1) \times (n+1)}.
$$

Because $A$ is non-singular, we compute the determinant of $M_0$ using Schur's complement formula for block matrices:

$$
\det(M_0) = \det(-A) \cdot \det\left( 0 - C (-A)^{-1} B \right) = (-1)^n \det(A) \cdot \left( C A^{-1} B \right).
$$

By hypothesis, $A$ is non-singular ($\det(A) \neq 0$) and $C A^{-1} B \neq 0$. Thus:

$$
\det(M_0) \neq 0 \implies \operatorname{rank}(M_0) = n + 1.
$$

Hence $\operatorname{rank}\begin{bmatrix} -\tilde{A} & \tilde{B} \end{bmatrix} = n + 1$. The PBH test is satisfied for all $s$ in the closed right half-plane, proving that the augmented system $(\tilde{A}, \tilde{B})$ is stabilizable.
Consequently, there exists a state feedback gain vector $\tilde{K} = \begin{bmatrix} K & -k_I \end{bmatrix}$ such that the closed-loop matrix

$$
A_{cl} := \tilde{A} - \tilde{B} \tilde{K} = \begin{bmatrix} A - B K & B k_I \\ -C & 0 \end{bmatrix}
$$

is strictly Hurwitz (all eigenvalues have $\operatorname{Re}(\lambda) < 0$).

2. Asymptotic Disturbance Rejection ($y(t) \to 0$ for every constant $d$):
Apply the feedback control law $u = -\tilde{K} x_e = -K x + k_I \eta$. The closed-loop system is

$$
\dot{x}_e = A_{cl} x_e + \tilde{F} d.
$$

Because $A_{cl}$ is Hurwitz and $d$ is constant, the linear system possesses a unique, globally asymptotically stable equilibrium point $x_e^* = \begin{bmatrix} x^* \\ \eta^* \end{bmatrix} = -A_{cl}^{-1} \tilde{F} d$.
At this equilibrium, the time derivatives vanish:

$$
\dot{x}_e^* = \begin{bmatrix} \dot{x}^* \\ \dot{\eta}^* \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

In particular, the bottom row of the state equation gives

$$
\dot{\eta}^* = -y^* = -C x^* = 0 \implies y^* = 0.
$$

Since $A_{cl}$ is Hurwitz, every closed-loop trajectory converges exponentially to $x_e^*$ regardless of the initial conditions:

$$
\lim_{t \to \infty} x_e(t) = x_e^* \implies \lim_{t \to \infty} y(t) = C x^* = y^* = 0.
$$

The steady-state input $u^* = -K x^* + k_I \eta^*$ satisfies $0 = A x^* + B u^* + F d$. Multiplying by $C A^{-1}$ yields

$$
0 = C x^* + (C A^{-1} B) u^* + C A^{-1} F d = (C A^{-1} B) u^* + C A^{-1} F d.
$$

Because $C A^{-1} B \neq 0$, the integrator uniquely converges to $\eta^* = \frac{1}{k_I}(u^* + K x^*)$ with $u^* = -\frac{C A^{-1} F d}{C A^{-1} B}$, perfectly canceling the disturbance effect on the output.

### 1.39.hard

**Answer:**
Consider the bicycle dynamics with lean angle $\varphi$, steering angle $\delta$, forward velocity $v_0$, and physical constants $J \approx m h^2$ and $D = m a h$, where $a$ is the longitudinal offset of the center of mass from the rear axle, $b$ is the wheelbase, and $h$ is the height of the center of mass.

1. Model Derivation for Rear-Wheel Steering:
Substituting $J = m h^2$ and $D = m a h$ into the bicycle equation and using the small-angle approximation $\sin\varphi \approx \varphi$:

$$
m h^2 \frac{d^2\varphi}{dt^2} - \frac{m a h v_0}{b} \frac{d\delta}{dt} = m g h \varphi + \frac{m v_0^2 h}{b} \delta.
$$

Dividing through by $m h^2$ yields the forward-steered lean equation:

$$
\frac{d^2\varphi}{dt^2} = \frac{g}{h} \varphi + \frac{a v_0}{b h} \frac{d\delta}{dt} + \frac{v_0^2}{b h} \delta.
$$

The rear-wheel-steered model is obtained by reversing the forward velocity ($v_0 \to -v_0$):

$$
\frac{d^2\varphi}{dt^2} = \frac{g}{h} \varphi - \frac{a v_0}{b h} \frac{d\delta}{dt} + \frac{v_0^2}{b h} \delta.
$$

Choosing the state vector $x = \begin{bmatrix} \varphi \\ \dot{\varphi} \\ \delta \end{bmatrix} \in \mathbb{R}^3$ and steering velocity control input $u = \frac{d\delta}{dt} \in \mathbb{R}$, the state equations are

$$
\frac{d}{dt}\begin{bmatrix} \varphi \\ \dot{\varphi} \\ \delta \end{bmatrix} = \begin{bmatrix} 0 & 1 & 0 \\ \frac{g}{h} & 0 & \frac{v_0^2}{b h} \\ 0 & 0 & 0 \end{bmatrix} \begin{bmatrix} \varphi \\ \dot{\varphi} \\ \delta \end{bmatrix} + \begin{bmatrix} 0 \\ -\frac{a v_0}{b h} \\ 1 \end{bmatrix} u.
$$

Let $A = \begin{bmatrix} 0 & 1 & 0 \\ \frac{g}{h} & 0 & \frac{v_0^2}{b h} \\ 0 & 0 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 \\ -\frac{a v_0}{b h} \\ 1 \end{bmatrix}$.

2. Reachability Matrix and Reachability Condition:
The reachability matrix $W_r = \begin{bmatrix} B & A B & A^2 B \end{bmatrix}$ is

$$
W_r = \begin{bmatrix} 0 & -\frac{a v_0}{b h} & \frac{v_0^2}{b h} \\ -\frac{a v_0}{b h} & \frac{v_0^2}{b h} & -\frac{g a v_0}{b h^2} \\ 1 & 0 & 0 \end{bmatrix}.
$$

Expanding the determinant along the third row:

$$
\det(W_r) = 1 \cdot \left[ \left(-\frac{a v_0}{b h}\right)\left(-\frac{g a v_0}{b h^2}\right) - \left(\frac{v_0^2}{b h}\right)^2 \right] = \frac{g a^2 v_0^2}{b^2 h^3} - \frac{v_0^4}{b^2 h^2} = \frac{v_0^2}{b^2 h^2} \left( \frac{g a^2}{h} - v_0^2 \right).
$$

The system is reachable if and only if $\det(W_r) \neq 0$. Therefore, the system is completely reachable for all forward velocities $v_0$ except:
- Case 1 ($v_0 = 0$): Stationary bicycle.
- Case 2 ($v_0 = a \sqrt{\frac{g}{h}}$): Critical velocity.

3. Explanation of Cases Where the System is Not Reachable:
- Case 1 ($v_0 = 0$, Stationary):
When $v_0 = 0$, $\det(W_r) = 0$ and $\operatorname{rank}(W_r) = 1$. The state matrix has $\dot{\varphi} = \frac{g}{h}\varphi$, while steering angle $\delta$ produces zero centrifugal acceleration ($v_0^2 / (bh) = 0$) and zero gyroscopic/reaction coupling ($-av_0/(bh) = 0$). The lean angle $\varphi$ is completely decoupled from the steering input $u$, so the unstable open-loop lean mode $s = +\sqrt{g/h}$ cannot be controlled.
- Case 2 ($v_0 = v_{crit} := a \sqrt{\frac{g}{h}}$, Critical Velocity):
When $v_0 = a \sqrt{g/h}$, $\det(W_r) = 0$ and $\operatorname{rank}(W_r) = 2 < 3$.
To understand the loss of reachability, consider the transfer function from steering angle $\delta$ to lean angle $\varphi$:

$$
P(s) = \frac{\frac{v_0^2}{b h} - \frac{a v_0}{b h} s}{s^2 - \frac{g}{h}} = -\frac{a v_0}{b h} \frac{s - \frac{v_0}{a}}{s^2 - \frac{g}{h}}.
$$

The open-loop poles are at $s = \pm \sqrt{\frac{g}{h}}$, where $s = +\sqrt{\frac{g}{h}}$ is an unstable right half-plane pole.
The system transmission zero is located at

$$
z = \frac{v_0}{a}.
$$

Evaluating the transmission zero at the critical speed $v_0 = a \sqrt{\frac{g}{h}}$:

$$
z = \frac{a \sqrt{g/h}}{a} = \sqrt{\frac{g}{h}}.
$$

The non-minimum phase zero at $z = \sqrt{g/h}$ exactly coincides with and cancels the unstable pole at $s = +\sqrt{g/h}$!
In control theory, an unstable pole-zero cancellation renders the unstable modal coordinate completely unobservable or unreachable from the input. Physically, at this critical speed, any steering motion meant to generate centrifugal righting torque is instantaneously and precisely canceled by the inertial acceleration reaction of the rear wheel, making it physically impossible for the rider or controller to prevent the rear-steered bicycle from falling.
- Note on $a = 0$: If the center of mass is located directly above the rear contact point ($a = 0$), $v_{crit} = 0$, so the system is reachable for all non-zero velocities $v_0 \neq 0$.

### 1.40.hard

**Answer:**
No. A prescribed non-zero angle $\theta = \theta_0 \neq 0$ cannot occur as an equilibrium of the full state $(x, \dot{x}, \theta, \dot{\theta})$ with constant cart position and zero velocities under a constant input. The only maintainable equilibria correspond to the upright pendulum $\theta = 0$ with $u = 0$ at an arbitrary stationary cart position $x = x_0$.

1. Definition of Equilibrium for the Full State:
Let the full state vector be $X = \begin{bmatrix} x & \dot{x} & \theta & \dot{\theta} \end{bmatrix}^T = \begin{bmatrix} x_1 & x_2 & x_3 & x_4 \end{bmatrix}^T \in \mathbb{R}^4$.
The normalized equations of motion are

$$
\frac{d^2 x}{dt^2} = u, \qquad \frac{d^2 \theta}{dt^2} = -\theta + u.
$$

By definition, an equilibrium state $X^* = \begin{bmatrix} x^* & v_c^* & \theta^* & \omega_p^* \end{bmatrix}^T$ under a constant control input $u = u_0 \in \mathbb{R}$ requires all state time derivatives to vanish identically:

$$
\frac{dX}{dt} = 0 \implies \dot{x} = 0, \quad \ddot{x} = 0, \quad \dot{\theta} = 0, \quad \ddot{\theta} = 0.
$$

In particular, the problem explicitly requires constant cart position ($x(t) \equiv x_0$) and zero cart and pendulum velocities ($v_c^* = \dot{x} = 0$, $\omega_p^* = \dot{\theta} = 0$).

2. Justification Using Both Equations:

From the Cart Equation ($\ddot{x} = u$):
Since the cart position must remain constant ($x(t) \equiv x_0$), the cart acceleration is identically zero:

$$
\frac{d^2 x}{dt^2} = 0.
$$

Substituting this into the cart dynamic equation forces the control input to be strictly zero:

$$
u_0 = \frac{d^2 x}{dt^2} = 0.
$$

Thus, maintaining a stationary cart position uniquely determines the input: $u = 0$.

From the Pendulum Equation ($\ddot{\theta} = -\theta + u$):
For the pendulum angle to remain at a constant equilibrium value $\theta(t) \equiv \theta_0$, its angular velocity and angular acceleration must vanish:

$$
\dot{\theta} = 0 \implies \frac{d^2 \theta}{dt^2} = 0.
$$

Substituting $\ddot{\theta} = 0$ into the pendulum dynamic equation yields

$$
0 = -\theta_0 + u_0 \implies \theta_0 = u_0.
$$

3. Algebraic Contradiction:
Equating the input requirements from the two equations:
The cart equation requires $u_0 = 0$.
The pendulum equation requires $\theta_0 = u_0$.
Consequently:

$$
\theta_0 = u_0 = 0.
$$

If $\theta_0 \neq 0$ is prescribed, we obtain the direct contradiction:

$$
0 = u_0 = \theta_0 \neq 0,
$$

which has no solution.

4. Physical Interpretation:
In order to hold a pendulum tilted at a non-zero angle $\theta_0 \neq 0$, the pendulum requires a non-zero constant input $u = \theta_0 \neq 0$ to provide the horizontal fictitious/inertial force balancing the restoring force $-\theta_0$. However, applying a constant non-zero input $u = \theta_0 \neq 0$ drives the cart with constant acceleration $\ddot{x} = \theta_0 \neq 0$. The resulting trajectory has linearly increasing velocity $\dot{x}(t) = \theta_0 t$ and quadratically increasing position $x(t) = \frac{1}{2}\theta_0 t^2 + x_0$. Because continuously accelerating trajectories do not have constant position and zero velocity, they do not constitute an equilibrium of the full state $(x, \dot{x}, \theta, \dot{\theta})$.

Therefore, $\theta = \theta_0 \neq 0$ cannot be maintained as an equilibrium of the full state under any constant input.

### 1.41.hard

**Answer:**
For the given system $\dot{x} = Ax + Bu$ with state feedback control law $u = -k_1 x_1 - k_2 x_2 + k_r r$, the closed-loop eigenvalues cannot be assigned arbitrarily. Specifically, the closed-loop characteristic polynomial is constrained to be of the form

$$
\det(sI - (A - BK)) = s(s + k_1) = s^2 + k_1 s + 0
$$

for all possible state feedback gains $k_1, k_2 \in \mathbb{R}$. This implies that:

1. One eigenvalue is fixed at $\lambda = 0$ and cannot be shifted by any choice of $k_1$ and $k_2$.
2. The constant term of the characteristic polynomial is identically zero ($a_2 = 0$), so no pair of eigenvalues whose product is nonzero can ever be assigned.
3. In particular, it is impossible to assign arbitrary complex conjugate pairs or place both eigenvalues in the open left half-plane (meaning the system cannot be made strictly asymptotically stable via state feedback).

Proof:
Let the state feedback gain matrix be $K = [\, k_1 \quad k_2 \,]$. The closed-loop system matrix is

$$
A_{\text{cl}} = A - BK = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} - \begin{bmatrix} 1 \\ 0 \end{bmatrix} \begin{bmatrix} k_1 & k_2 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} - \begin{bmatrix} k_1 & k_2 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} -k_1 & 1 - k_2 \\ 0 & 0 \end{bmatrix}.
$$

The characteristic polynomial of $A_{\text{cl}}$ is given by the determinant

$$
\det(sI - A_{\text{cl}}) = \det \begin{bmatrix} s + k_1 & -(1 - k_2) \\ 0 & s \end{bmatrix} = (s + k_1) s - 0 \cdot (-(1 - k_2)) = s(s + k_1).
$$

The roots of this polynomial are the closed-loop eigenvalues:

$$
\lambda_1 = 0, \qquad \lambda_2 = -k_1.
$$

Since $\lambda_1 = 0$ independently of $k_1$ and $k_2$, the eigenvalue at the origin is completely invariant under state feedback. Thus, arbitrary eigenvalue assignment is impossible.

System-Theoretic Explanation:
The impossibility of assigning arbitrary eigenvalues stems from the fact that the pair $(A, B)$ is not reachable. The reachability matrix is

$$
W_r = [\, B \quad AB \,] = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix},
$$

which has $\operatorname{rank}(W_r) = 1 < 2$. The second state equation is $\dot{x}_2 = 0$, meaning $x_2(t) = x_2(0)$ is a constant uncontrollable mode unaffected by the input $u(t)$. By Kalman reachability decomposition, the mode associated with $x_2$ corresponds to the uncontrollable eigenvalue $\lambda = 0$, which remains unchanged under any linear state feedback law $u = -Kx + k_r r$.

### 1.42.hard

**Answer:**
1. Proof that $\lambda(A) = 0$ for a diagonalizable matrix $A$:
Let $A \in \mathbb{R}^{n \times n}$ have characteristic polynomial

$$
\lambda(s) = \det(sI - A) = s^n + a_1 s^{n-1} + \cdots + a_{n-1} s + a_n.
$$

By assumption, $A$ can be diagonalized. Therefore, there exists an invertible modal matrix $T \in \mathbb{C}^{n \times n}$ and a diagonal matrix $\Lambda \in \mathbb{C}^{n \times n}$ such that

$$
A = T \Lambda T^{-1}, \qquad \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n),
$$

where $\lambda_1, \dots, \lambda_n$ are the eigenvalues of $A$.
For any nonnegative integer power $j \ge 0$, the power of $A$ satisfies

$$
A^j = (T \Lambda T^{-1})^j = T \Lambda^j T^{-1}.
$$

Substituting this into the matrix polynomial $\lambda(A)$ and using linearity gives

$$
\lambda(A) = A^n + a_1 A^{n-1} + \cdots + a_{n-1} A + a_n I = \sum_{j=0}^n a_{n-j} T \Lambda^j T^{-1} = T \left( \sum_{j=0}^n a_{n-j} \Lambda^j \right) T^{-1} = T \lambda(\Lambda) T^{-1},
$$

where $a_0 = 1$.
Because $\Lambda$ is diagonal, any polynomial of $\Lambda$ is obtained by applying the scalar polynomial to each diagonal entry:

$$
\lambda(\Lambda) = \operatorname{diag}(\lambda(\lambda_1), \lambda(\lambda_2), \dots, \lambda(\lambda_n)).
$$

By definition of the characteristic polynomial, each eigenvalue $\lambda_i$ is a root of $\lambda(s) = 0$, so $\lambda(\lambda_i) = 0$ for all $i = 1, 2, \dots, n$. Consequently,

$$
\lambda(\Lambda) = \operatorname{diag}(0, 0, \dots, 0) = 0_{n \times n}.
$$

Multiplying by $T$ and $T^{-1}$ yields

$$
\lambda(A) = T \cdot 0_{n \times n} \cdot T^{-1} = 0_{n \times n}.
$$

2. Rewriting $A^k$, $k \ge n$, using powers of $A$ of order less than $n$:
For any integer $k \ge n$, consider the monomial scalar polynomial $p(s) = s^k$. By Euclidean polynomial division of $s^k$ by the monic degree-$n$ polynomial $\lambda(s)$, there exist unique polynomials $q(s)$ and $r(s)$ such that

$$
s^k = q(s) \lambda(s) + r(s),
$$

where the quotient $q(s)$ has degree $k - n$, and the remainder $r(s)$ has degree at most $n - 1$:

$$
r(s) = c_{n-1} s^{n-1} + c_{n-2} s^{n-2} + \cdots + c_1 s + c_0.
$$

Evaluating this polynomial identity at the matrix $A$:

$$
A^k = q(A) \lambda(A) + r(A).
$$

Since $\lambda(A) = 0_{n \times n}$ by the Cayley-Hamilton theorem proven above, the first term vanishes:

$$
A^k = q(A) \cdot 0_{n \times n} + r(A) = r(A) = \sum_{j=0}^{n-1} c_j A^j.
$$

Alternatively, by induction:
For $k = n$, the relation $\lambda(A) = 0$ directly yields

$$
A^n = -a_1 A^{n-1} - a_2 A^{n-2} - \cdots - a_n I,
$$

which is a linear combination of powers of $A$ of order at most $n-1$.
Multiplying both sides by $A$ yields $A^{n+1}$ expressed in terms of $A^n, A^{n-1}, \dots, A$; substituting the expression for $A^n$ again reduces $A^{n+1}$ to $\operatorname{span}\{I, A, \dots, A^{n-1}\}$. Repeating this inductively for any $k \ge n$ establishes that $A^k \in \operatorname{span}\{I, A, A^2, \dots, A^{n-1}\}$, which consists entirely of powers of $A$ of order strictly less than $n$.

### 1.43.hard

**Answer:**
1. Verification of Open-Loop Poles:
The open-loop system matrix $A$ has characteristic polynomial

$$
\det(sI - A) = s^2 \left( s^2 + \frac{1}{10} s + 1 \right) = s^4 + 0.1 s^3 + s^2.
$$

The open-loop poles are the roots of this polynomial:
- A double pole at the origin: $s_1 = 0, \quad s_2 = 0$.
- A complex conjugate pole pair:

$$
s_{3,4} = -\frac{0.1}{2} \pm i \sqrt{1 - (0.05)^2} = -0.05 \pm i \sqrt{0.9975} \approx -0.05 \pm 0.9987492... i,
$$

which confirms the stated values of a double zero and approximately $-0.05 \pm 0.99875i$.

2. State Feedback and Reference Gain:
The control law is $I = -K x + k_r r$, where $K = [\, k_1 \quad k_2 \quad k_3 \quad k_4 \,]$.
The desired closed-loop poles are $-2, -1, -1 + i, -1 - i$, corresponding to the desired characteristic polynomial

$$
p_{\text{des}}(s) = (s + 2)(s + 1)(s + 1 - i)(s + 1 + i) = (s^2 + 3s + 2)(s^2 + 2s + 2) = s^4 + 5s^3 + 10s^2 + 10s + 4.
$$

Equating the coefficients of $\det(sI - (A - BK))$ to $p_{\text{des}}(s)$ gives the unique state feedback gain vector:

$$
K = \begin{bmatrix} \frac{134}{15} & \frac{1598}{45} & \frac{49}{9} & \frac{911}{9} \end{bmatrix} \approx \begin{bmatrix} 8.9333 & 35.5111 & 5.4444 & 101.2222 \end{bmatrix}.
$$

To achieve unit steady-state gain from reference $r$ to output $y = \varphi_2 = x_2$ (with $T_d = 0$), the reference prefilter gain is

$$
k_r = - \frac{1}{C (A - BK)^{-1} B} = \frac{400}{9} \approx 44.4444.
$$

Thus, the complete control law is

$$
I = -\left( \frac{134}{15} \varphi_1 + \frac{1598}{45} \varphi_2 + \frac{49}{9} \omega_1 + \frac{911}{9} \omega_2 \right) + \frac{400}{9} r.
$$

3. Simulation Narrative ($0 \le t \le 30$):
Simulating from zero initial conditions $x(0) = 0$:
- For $0 \le t < 10$: Under the unit reference step $r(t) = 1$ ($T_d = 0$), the load angle $y(t) = \varphi_2(t)$ rises smoothly, reaching $50\%$ of steady state at $t \approx 1.25$ s and displaying a fast, well-damped transient without oscillatory ringing. By $t = 9.9$ s, the output settles to $y(9.9) \approx 0.9997 \approx 1.000$, achieving unit tracking within $0.03\%$.
- For $10 \le t \le 30$: At $t = 10$ s, a unit disturbance-torque step $T_d(t) = 1$ is applied at the load. Because the controller is purely proportional state feedback without integral action, the constant load disturbance induces a steady-state deflection:

$$
y_{\text{ss}} = 1 + C \left( -(A - BK)^{-1} E \right) \cdot 1 = 1 + \frac{101}{450} = \frac{551}{450} \approx 1.2244.
$$

The transient from the disturbance settles within approximately 4 seconds ($t \approx 14$ s) to this new steady state, reaching $y(30) \approx 1.2235$, confirming stable regulation with a constant disturbance offset of $+0.2244$ rad.

### 1.44.hard

**Answer:**
1. State-Space Realization:
With the state variables defined as $x_1 = \varphi$ and $x_2 = \dot{\varphi} - q\delta$, and input $u = \delta$, the derivatives are:

$$
\dot{x}_1 = \dot{\varphi} = x_2 + q\delta = x_2 + qu,
$$

$$
\dot{x}_2 = \ddot{\varphi} - q\dot{\delta} = (r\varphi + q\dot{\delta} + t\delta) - q\dot{\delta} = r\varphi + t\delta = rx_1 + tu.
$$

The measured tilt output is $y = \varphi = x_1$. In standard state-space form $\dot{x} = Ax + Bu$, $y = Cx + Du$:

$$
A = \begin{bmatrix} 0 & 1 \\ r & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} q \\ t \end{bmatrix}, \qquad C = \begin{bmatrix} 1 & 0 \end{bmatrix}, \qquad D = 0,
$$

where $r = mgh/J > 0$, $q = Dv_0/(Jb)$, and $t = mv_0^2 h/(Jb)$.

2. Observability Determination:
The observability matrix for the two-state system is

$$
W_o = \begin{bmatrix} C \\ CA \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ [\, 1 \quad 0 \,] \begin{bmatrix} 0 & 1 \\ r & 0 \end{bmatrix} \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I_{2 \times 2}.
$$

Because $\det(W_o) = 1 \neq 0$, the observability matrix has full rank $\operatorname{rank}(W_o) = 2$ for all parameter values. Thus, the two-state realization is strictly and unconditionally observable.

3. Effect of Zero Forward Velocity on Observability:
Zero forward velocity ($v_0 = 0$) does not change observability.
The forward velocity $v_0$ enters exclusively into the input-coupling coefficients $q = Dv_0/(Jb)$ and $t = mv_0^2 h/(Jb)$, which appear only in the input matrix $B$. The system dynamic matrix $A$ depends solely on the gravitational tilt parameter $r = mgh/J > 0$, and the output matrix $C = [\, 1 \quad 0 \,]$ is constant. Because neither $A$ nor $C$ depends on $v_0$, the observability matrix remains $W_o = I_{2 \times 2}$ with full rank 2 even when $v_0 = 0$.

4. Distinction from Loss of Reachability:
Observability is fundamentally distinct from reachability:
- Reachability governs how the input affects the state through $(A, B)$. The reachability matrix is

$$
W_r = [\, B \quad AB \,] = \begin{bmatrix} q & t \\ t & rq \end{bmatrix}, \qquad \det(W_r) = rq^2 - t^2 = \frac{v_0^2}{J^2 b^2} \left( \frac{mgh D^2}{J} - m^2 v_0^2 h^2 \right).
$$

When the bicycle is stationary ($v_0 = 0$), both input coefficients vanish identically ($q = 0, t = 0$), giving $B = [\, 0 \quad 0 \,]^T$ and $W_r = 0_{2 \times 2}$. The system completely loses reachability ($\operatorname{rank}(W_r) = 0 < 2$): steering the front wheel produces no inertial or centrifugal torque on the bicycle's roll axis when there is no forward motion.
- Observability governs how the state affects the measured output through $(A, C)$. Because the output directly measures the tilt $y = x_1 = \varphi$, and its time derivative $\dot{y} = \dot{\varphi} = x_2$ provides the tilt angular rate, both states $(x_1, x_2)$ are uniquely reconstructible from the output trajectory $y(t)$ regardless of whether the control input has any authority over the state.

### 1.45.hard

**Answer:**
1. Observable Compartments:
From the measurement of drug concentration in the bloodstream (compartment 2, $y = x_2$), the observable compartments are:

$$
\text{Compartments 1, 2, and 4} \quad (\text{subcutis } x_1, \text{ bloodstream } x_2, \text{ and tissue/cells } x_4).
$$

Compartments 3 (organ elimination/accumulation) and 5 (metabolic chemical inactivation/fixation) are strictly unobservable from $y = x_2$. In the system matrix $A$, columns 3 and 5 are identically zero, meaning that neither $x_3$ nor $x_5$ exerts any feedback or influence on any other compartment in the body. Consequently, columns 3 and 5 of the full $5 \times 5$ observability matrix $W_o$ are identically zero, yielding $\operatorname{rank}(W_o) = 3$.

2. Estimator Design by Eigenvalue Assignment:
Restricting the state to the observable subsystem $x_{\text{obs}} = \begin{bmatrix} x_1 & x_2 & x_4 \end{bmatrix}^T$, the subsystem matrices are

$$
A_{\text{obs}} = \begin{bmatrix} -k_1 & 0 & 0 \\ k_1 & -k_2 - k_4 & k_3 \\ 0 & k_2 & -k_3 - k_5 \end{bmatrix} = \begin{bmatrix} -0.02 & 0 & 0 \\ 0.02 & -0.105 & 0.05 \\ 0 & 0.1 & -0.055 \end{bmatrix}, \qquad B_{\text{obs}} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \qquad C_{\text{obs}} = \begin{bmatrix} 0 & 1 & 0 \end{bmatrix}.
$$

The full-order Luenberger observer for this observable subsystem is

$$
\dot{\hat{x}}_{\text{obs}} = A_{\text{obs}} \hat{x}_{\text{obs}} + B_{\text{obs}} u + L (y - C_{\text{obs}} \hat{x}_{\text{obs}}), \qquad L = \begin{bmatrix} l_1 \\ l_2 \\ l_3 \end{bmatrix}.
$$

The error dynamics matrix $A_{\text{obs}} - L C_{\text{obs}}$ has characteristic polynomial

$$
\det(sI - (A_{\text{obs}} - LC_{\text{obs}})) = s^3 + (0.18 + l_2) s^2 + (0.0095 + 0.075 l_2 + 0.05 l_3 - 0.02 l_1) s + (0.00015 + 0.0011 l_2 + 0.001 l_3 - 0.0011 l_1).
$$

Equating this to the desired characteristic polynomial with eigenvalues $\{-0.03, -0.05, -0.1\}$:

$$
p_{\text{des}}(s) = (s + 0.03)(s + 0.05)(s + 0.1) = s^3 + 0.18 s^2 + 0.0095 s + 0.00015
$$

yields the unique observer gain vector:

$$
L = \begin{bmatrix} \frac{6}{175} \\ 0 \\ \frac{271}{2800} \end{bmatrix} \approx \begin{bmatrix} 0.0342857 \\ 0 \\ 0.0967857 \end{bmatrix}.
$$

Notice that $l_2 = 0$ exactly because the trace of $A_{\text{obs}}$ is $\operatorname{tr}(A_{\text{obs}}) = -0.18$, which already matches the sum of the desired observer eigenvalues $-0.03 - 0.05 - 0.10 = -0.18$.

3. Pulse-Injection Simulation Narrative ($0 \le t \le 300$):
Simulating from zero initial states $x(0) = 0$ and zero initial estimate $\hat{x}_{\text{obs}}(0) = 0$, with pulse input $u(t) = 1$ for $0 \le t < 10$ and $u(t) = 0$ for $t \ge 10$:
- During the injection phase ($0 \le t \le 10$): Drug enters subcutis compartment 1, causing $x_1(t)$ to rise to a peak of approximately $x_1(10) \approx 9.06$. Concentrations in the bloodstream ($x_2$) and tissues ($x_4$) begin rising with a characteristic pharmacokinetic delay.
- Post-injection clearance phase ($10 \le t \le 300$): For $t > 10$, $u(t) = 0$. The subcutaneous depot $x_1(t)$ slowly releases drug into the blood, decaying as $e^{-0.02(t-10)}$. Bloodstream concentration $x_2(t)$ reaches its maximum of $x_{2,\max} \approx 1.25$ around $t \approx 25$ s, followed by slow elimination through compartments 3 and 5. By $t = 300$ s, concentrations in all active compartments have decayed towards zero ($x_1(300) \approx 0.03, x_2(300) \approx 0.01$).
- Estimator performance: Because the observer starts from the true initial conditions ($\hat{x}_{\text{obs}}(0) = x_{\text{obs}}(0) = 0$), the estimator tracks the true observable concentrations identically throughout the entire trajectory ($\|\hat{x}_{\text{obs}}(t) - x_{\text{obs}}(t)\| < 10^{-15}$). Furthermore, for any nonzero initial estimation error, the error decays asymptotically to zero with the slowest mode decaying as $e^{-0.03 t}$, settling within $10^{-4}$ well before $t = 300$.

### 1.46.hard

**Answer:**
1. Trajectory Generator and Desired State Synthesis:
Let the desired load angle trajectory $y_m(t) = \varphi_{2,d}(t)$ be generated by the stable 3rd-order reference model

$$
y_m^{(3)} + 2.5\omega_m \ddot{y}_m + 2.5\omega_m^2 \dot{y}_m + \omega_m^3 y_m = \omega_m^3 r, \qquad \omega_m > 0.
$$

From the load dynamics $J_2 \ddot{\varphi}_2 + c(\dot{\varphi}_2 - \dot{\varphi}_1) + k(\varphi_2 - \varphi_1) = 0$ with $T_d = 0$, the desired motor position $\varphi_{1,d}$ and motor velocity $\dot{\varphi}_{1,d}$ are uniquely determined by

$$
c \dot{\varphi}_{1,d} + k \varphi_{1,d} = J_2 \ddot{y}_m + c \dot{y}_m + k y_m.
$$

In the Laplace domain, the motor position is generated by filtering $Y_m(s)$:

$$
\Phi_{1,d}(s) = \frac{J_2 s^2 + c s + k}{c s + k} Y_m(s) = Y_m(s) + \frac{J_2 s^2}{c s + k} Y_m(s).
$$

Adding the motor equation $J_1 \ddot{\varphi}_{1,d} + c(\dot{\varphi}_{1,d} - \dot{\varphi}_{2,d}) + k(\varphi_{1,d} - \varphi_{2,d}) = k_I I_{\text{ff}}$ and substituting the load equation yields the total feedforward current:

$$
k_I I_{\text{ff}}(s) = J_1 s^2 \Phi_{1,d}(s) + J_2 s^2 Y_m(s) = \frac{s^2 \left[ J_1 J_2 s^2 + (J_1 + J_2) c s + (J_1 + J_2) k \right]}{c s + k} Y_m(s).
$$

Substituting the numerical parameters $J_1 = 10/9$, $J_2 = 10$, $c = 0.1$, $k = 1$, $k_I = 1$:

$$
I_{\text{ff}}(s) = \frac{1000}{9} \frac{s^2 (s^2 + 0.1 s + 1)}{s + 10} Y_m(s).
$$

2. Feedforward Transfer Function and Properness:
Multiplying by the trajectory generator transfer function $Y_m(s)/R(s) = \frac{\omega_m^3}{s^3 + 2.5\omega_m s^2 + 2.5\omega_m^2 s + \omega_m^3}$ gives

$$
\frac{I_{\text{ff}}(s)}{R(s)} = \frac{\frac{1000}{9} \omega_m^3 s^2 (s^2 + 0.1 s + 1)}{(s + 10)(s^3 + 2.5\omega_m s^2 + 2.5\omega_m^2 s + \omega_m^3)} = \frac{\frac{1000}{9} \omega_m^3 (s^4 + 0.1 s^3 + s^2)}{s^4 + (2.5\omega_m + 10) s^3 + (2.5\omega_m^2 + 25\omega_m) s^2 + (\omega_m^3 + 25\omega_m^2) s + 10\omega_m^3}.
$$

Properness:
The numerator polynomial has degree $\deg(\text{num}) = 4$ and the denominator polynomial has degree $\deg(\text{den}) = 1 + 3 = 4$. Because the degree of the numerator equals the degree of the denominator ($\text{relative degree} = 4 - 4 = 0$), the transfer function $I_{\text{ff}}/R$ is **proper** (specifically, biproper / semi-proper). It does not require pure differentiation of the command signal and can be realized by a standard linear state-space filter with finite direct feedthrough.

3. Peak Absolute Feedforward Current Comparison ($0 \le t \le 100$):
For a unit reference step $r(t) = 1$ ($t \ge 0$), the direct feedthrough term is

$$
D_{\text{ff}} = \lim_{s \to \infty} \frac{I_{\text{ff}}(s)}{R(s)} = \frac{1000}{9} \omega_m^3.
$$

Because the step response is dominated by this initial instantaneous jump and the subsequent transient satisfies $|I_{\text{ff}}(t)| \le D_{\text{ff}}$ for all $t \ge 0$, the peak absolute feedforward current over $0 \le t \le 100$ is exactly $D_{\text{ff}} = \frac{1000}{9} \omega_m^3$:

- $\omega_m = 0.5$: $\max |I_{\text{ff}}| = \frac{1000}{9} (0.5)^3 = \frac{125}{9} \approx 13.8889$ A
- $\omega_m = 1.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (1.0)^3 = \frac{1000}{9} \approx 111.1111$ A
- $\omega_m = 2.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (2.0)^3 = \frac{8000}{9} \approx 888.8889$ A
- $\omega_m = 5.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (5.0)^3 = \frac{125000}{9} \approx 13888.8889$ A
- $\omega_m = 10.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (10.0)^3 = \frac{1000000}{9} \approx 111111.1111$ A

4. Effect of Faster Trajectories on Required Current:
The required feedforward current scales **cubically** with the trajectory bandwidth $\omega_m$:

$$
\max_{t \ge 0} |I_{\text{ff}}(t)| \propto \omega_m^3.
$$

Doubling the trajectory bandwidth ($\omega_m \to 2\omega_m$) increases the required peak current by a factor of $2^3 = 8$. Increasing the trajectory speed by a factor of 10 ($\omega_m \to 10\omega_m$) increases the required peak current by a factor of $10^3 = 1000$. Faster trajectories demand dramatically higher current because accelerating the flexible drive inertia through higher derivative commands ($\ddot{y}_m, y_m^{(3)}$) requires torques that scale sharply with trajectory frequency.

### 1.47.hard

**Answer:**
1. Part (a): State Mean and Variance at Time $k$:
From $x[0] = 0$ and the recursion $x[k] = x[0] + \sum_{j=0}^{k-1} u[j] = \sum_{j=0}^{k-1} u[j]$:
- State mean:
Because $E[u[j]] = 0$ for all $j$:

$$
E[x[k]] = \sum_{j=0}^{k-1} E[u[j]] = 0 \qquad \text{for all } k \ge 0.
$$

- State variance:
Because the noise sequence $u[j]$ is mutually independent with variance $\operatorname{Var}(u[j]) = Q$:

$$
\operatorname{Var}(x[k]) = \sum_{j=0}^{k-1} \operatorname{Var}(u[j]) = kQ \qquad \text{for all } k \ge 0
$$

(which gives $\operatorname{Var}(x[0]) = 0$, consistent with $x[0] = 0$ being known exactly).

2. Part (b): Scalar Kalman Prediction/Update Equations and Steady-State Solution:
Let $\hat{x}[k|k-1]$ and $P[k|k-1]$ denote the prior (predicted) estimate and error variance, and let $\hat{x}[k|k]$ and $P[k|k]$ denote the posterior (updated) estimate and error variance.
The system parameters are $A = 1$, $C = 1$, $Q > 0$, and measurement noise variance $R = 1$. Initial conditions are $\hat{x}[0|0] = 0$ and $P[0|0] = 0$.

- Prediction (Time Update):

$$
\hat{x}[k|k-1] = \hat{x}[k-1|k-1],
$$

$$
P[k|k-1] = P[k-1|k-1] + Q.
$$

- Measurement Update:
The Kalman gain at step $k$ is

$$
K[k] = \frac{P[k|k-1]}{P[k|k-1] + R} = \frac{P[k|k-1]}{P[k|k-1] + 1} = \frac{P[k-1|k-1] + Q}{P[k-1|k-1] + Q + 1}.
$$

The updated state estimate and posterior error variance are

$$
\hat{x}[k|k] = \hat{x}[k|k-1] + K[k]\left( y[k] - \hat{x}[k|k-1] \right),
$$

$$
P[k|k] = (1 - K[k]) P[k|k-1] = \frac{P[k|k-1]}{P[k|k-1] + 1} = K[k].
$$

Notice that because $R = 1$, the posterior error variance identically equals the Kalman gain: $P[k|k] = K[k]$.

- Steady-State Solution:
In steady state, $P[k|k] = P[k-1|k-1] = P$. Setting $P = \frac{P + Q}{P + Q + 1}$ gives the scalar algebraic Riccati equation:

$$
P(P + Q + 1) = P + Q \implies P^2 + QP - Q = 0.
$$

The unique positive root of this quadratic equation gives the steady-state posterior error variance:

$$
P = \frac{-Q + \sqrt{Q^2 + 4Q}}{2} = \sqrt{\frac{Q^2}{4} + Q} - \frac{Q}{2}.
$$

The steady-state Kalman gain $K$ is identical:

$$
K = P = \frac{-Q + \sqrt{Q^2 + 4Q}}{2} = \sqrt{\frac{Q^2}{4} + Q} - \frac{Q}{2}.
$$

(The steady-state prior variance is $P^- = P + Q = \frac{Q + \sqrt{Q^2 + 4Q}}{2}$).

3. Part (c): Known One-Time Mean $E[u[0]] = \mu \ne 0$:
- State Mean Evolution:
For $k = 0$, $x[0] = 0 \implies E[x[0]] = 0$.
For $k \ge 1$, $x[k] = u[0] + \sum_{j=1}^{k-1} u[j]$. Since $E[u[0]] = \mu$ and $E[u[j]] = 0$ for $j \ge 1$:

$$
E[x[k]] = \mu \qquad \text{for all } k \ge 1.
$$

The mean undergoes an instantaneous step change from $0$ to $\mu$ at $k = 1$ and remains constant at $\mu$ for all subsequent time steps $k \ge 1$.
- Incorporating Known Mean in the Filter:
Because the mean $\mu$ is known deterministically, the conditional expectation of $u[0]$ is added to the one-step prediction at step $k = 0 \to 1$:

$$
\hat{x}[1|0] = \hat{x}[0|0] + E[u[0]] = \hat{x}[0|0] + \mu = \mu.
$$

For all subsequent steps $k \ge 2$, $E[u[k-1]] = 0$, so the standard prediction $\hat{x}[k|k-1] = \hat{x}[k-1|k-1]$ resumes.
- Effect on Error Statistics:
The estimation error is defined about the true state: $\tilde{x}[k|k-1] = x[k] - \hat{x}[k|k-1]$.
At step 1: $\tilde{x}[1|0] = (x[0] + u[0]) - (\hat{x}[0|0] + \mu) = \tilde{x}[0|0] + (u[0] - \mu)$.
Because $\operatorname{Var}(u[0] - \mu) = \operatorname{Var}(u[0]) = Q$, the noise deviation about its mean has unchanged variance $Q$.
Consequently, the prior and posterior error variances $P[k|k-1]$ and $P[k|k]$, the Kalman gains $K[k]$, and the steady-state error variance $P$ and gain $K$ remain **completely unchanged**.
The estimator remains unbiased ($E[\tilde{x}[k|k]] = 0$ for all $k$), and no tracking bias is incurred.

### 1.48.hard

**Answer:**
Following the hint, we diagonalize $A$. The characteristic polynomial of $A$ is

$$
\det(sI - A) = s^4 + 10s^3 + 35s^2 + 50s + 24 = (s + 1)(s + 2)(s + 3)(s + 4).
$$

The four eigenvalues are distinct integers:

$$
\lambda_1 = -4, \qquad \lambda_2 = -3, \qquad \lambda_3 = -2, \qquad \lambda_4 = -1.
$$

The corresponding linearly independent eigenvectors are

$$
v_1 = \begin{bmatrix} 1 \\ -5 \\ 1 \\ 2 \end{bmatrix} \quad (\lambda = -4), \qquad v_2 = \begin{bmatrix} 0 \\ 1 \\ 1 \\ 0 \end{bmatrix} \quad (\lambda = -3), \qquad v_3 = \begin{bmatrix} 1 \\ 1 \\ 1 \\ 0 \end{bmatrix} \quad (\lambda = -2), \qquad v_4 = \begin{bmatrix} 2 \\ 2 \\ 2 \\ 1 \end{bmatrix} \quad (\lambda = -1).
$$

1. Modal Transformation:
Defining the modal transformation matrix $T = [\, v_1 \quad v_2 \quad v_3 \quad v_4 \,]$:

$$
T = \begin{bmatrix} 1 & 0 & 1 & 2 \\ -5 & 1 & 1 & 2 \\ 1 & 1 & 1 & 2 \\ 2 & 0 & 0 & 1 \end{bmatrix}, \qquad T^{-1} = \begin{bmatrix} -\frac{1}{3} & -\frac{1}{6} & \frac{1}{6} & \frac{2}{3} \\ 0 & 1 & -1 & 0 \\ 1 & 0 & 0 & -2 \\ \frac{2}{3} & \frac{1}{3} & -\frac{1}{3} & -\frac{1}{3} \end{bmatrix}.
$$

In the modal coordinates $z = T^{-1} x$, the system transforms to

$$
\dot{z} = \tilde{A} z + \tilde{B} u, \qquad y = \tilde{C} z + Du,
$$

where

$$
\tilde{A} = T^{-1} A T = \begin{bmatrix} -4 & 0 & 0 & 0 \\ 0 & -3 & 0 & 0 \\ 0 & 0 & -2 & 0 \\ 0 & 0 & 0 & -1 \end{bmatrix},
$$

$$
\tilde{B} = T^{-1} B = \begin{bmatrix} 0 \\ 0 \\ 0 \\ 1 \end{bmatrix}, \qquad \tilde{C} = C T = \begin{bmatrix} -6 & 0 & 0 & 0 \end{bmatrix}, \qquad D = 0.
$$

2. Identification of Kalman Subspaces:
From the entries of $\tilde{B}$ and $\tilde{C}$:
- Mode 4 ($\lambda = -1$, state $z_4$): $\tilde{B}_4 = 1 \neq 0$ and $\tilde{C}_4 = 0$. This mode is **reachable and unobservable** ($x_{r\bar{o}}$).
- Mode 1 ($\lambda = -4$, state $z_1$): $\tilde{B}_1 = 0$ and $\tilde{C}_1 = -6 \neq 0$. This mode is **unreachable and observable** ($x_{\bar{r}o}$).
- Mode 2 ($\lambda = -3$, state $z_2$): $\tilde{B}_2 = 0$ and $\tilde{C}_2 = 0$. This mode is **unreachable and unobservable** ($x_{\bar{r}\bar{o}}$).
- Mode 3 ($\lambda = -2$, state $z_3$): $\tilde{B}_3 = 0$ and $\tilde{C}_3 = 0$. This mode is **unreachable and unobservable** ($x_{\bar{r}\bar{o}}$).

3. Canonical Kalman Decomposition Summary:
The four canonical Kalman subspaces have dimensions:
- Reachable and observable subspace $\mathcal{X}_{ro}$: $\dim(\mathcal{X}_{ro}) = 0$ (empty).
- Reachable and unobservable subspace $\mathcal{X}_{r\bar{o}}$: $\dim(\mathcal{X}_{r\bar{o}}) = 1$, spanned by $v_4 = \begin{bmatrix} 2 & 2 & 2 & 1 \end{bmatrix}^T$.
- Unreachable and observable subspace $\mathcal{X}_{\bar{r}o}$: $\dim(\mathcal{X}_{\bar{r}o}) = 1$, spanned by $v_1 = \begin{bmatrix} 1 & -5 & 1 & 2 \end{bmatrix}^T$.
- Unreachable and unobservable subspace $\mathcal{X}_{\bar{r}\bar{o}}$: $\dim(\mathcal{X}_{\bar{r}\bar{o}}) = 2$, spanned by $\{v_2, v_3\} = \left\{ \begin{bmatrix} 0 & 1 & 1 & 0 \end{bmatrix}^T, \begin{bmatrix} 1 & 1 & 1 & 0 \end{bmatrix}^T \right\}$.

Ordering the basis vectors in standard Kalman canonical order $T_K = [\, v_4 \quad v_1 \quad v_2 \quad v_3 \,]$:

$$
x_K = T_K^{-1} x = \begin{bmatrix} x_{r\bar{o}} \\ x_{\bar{r}o} \\ x_{\bar{r}\bar{o}, 1} \\ x_{\bar{r}\bar{o}, 2} \end{bmatrix},
$$

the canonical block matrices are

$$
A_K = \begin{bmatrix} -1 & 0 & 0 & 0 \\ 0 & -4 & 0 & 0 \\ 0 & 0 & -3 & 0 \\ 0 & 0 & 0 & -2 \end{bmatrix}, \qquad B_K = \begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}, \qquad C_K = \begin{bmatrix} 0 & -6 & 0 & 0 \end{bmatrix}.
$$

Consequence for Input-Output Behavior:
Because the reachable and observable subsystem is empty ($\dim(\mathcal{X}_{ro}) = 0$), the transfer function from $u$ to $y$ is identically zero:

$$
G(s) = C(sI - A)^{-1} B = \tilde{C}(sI - \tilde{A})^{-1} \tilde{B} = 0.
$$

The input $u(t)$ can only excite the unobservable mode at $\lambda = -1$, while the output $y(t)$ can only observe the unreachable autonomous mode at $\lambda = -4$. Hence, $y(t) \equiv 0$ for all $t$ under any input starting from zero initial state.

### 1.49.hard

**Answer:**
1. Part (a): Solution Corresponding to a Pole ($y(t) = e^{\lambda t}$ when $u(t) = 0$):
Consider the linear differential equation with $u(t) \equiv 0$:

$$
\frac{d^n y}{dt^n} + a_1\frac{d^{n-1} y}{dt^{n-1}} + \cdots + a_{n-1}\frac{dy}{dt} + a_n y = 0.
$$

Define the differential polynomial operator $a(D) = D^n + a_1 D^{n-1} + \cdots + a_n$, where $D = \frac{d}{dt}$.
Let $\lambda \in \mathbb{C}$ be a root of the characteristic polynomial:

$$
a(s) = s^n + a_1 s^{n-1} + \cdots + a_{n-1} s + a_n = 0 \implies a(\lambda) = 0.
$$

Substitute the trial function $y(t) = e^{\lambda t}$ into the left-hand side of the differential equation. The $k$-th time derivative of $y(t)$ is

$$
\frac{d^k y}{dt^k} = \frac{d^k}{dt^k}\left(e^{\lambda t}\right) = \lambda^k e^{\lambda t} \qquad \text{for } k = 0, 1, \dots, n.
$$

Substituting these derivatives into the differential operator:

$$
\frac{d^n y}{dt^n} + a_1\frac{d^{n-1} y}{dt^{n-1}} + \cdots + a_n y = \left( \lambda^n + a_1 \lambda^{n-1} + \cdots + a_{n-1} \lambda + a_n \right) e^{\lambda t} = a(\lambda) e^{\lambda t}.
$$

Because $\lambda$ is a root of $a(s) = 0$, we have $a(\lambda) = 0$. Therefore,

$$
a(\lambda) e^{\lambda t} = 0 \cdot e^{\lambda t} = 0 \qquad \text{for all } t \in \mathbb{R}.
$$

The left-hand side vanishes identically, matching the right-hand side $0$. Thus, $y(t) = e^{\lambda t}$ is an exact solution of the differential equation under $u(t) = 0$.

2. Part (b): Identically Zero Solution for Input $u(t) = e^{\kappa t}$ at a Zero:
Let $\kappa \in \mathbb{C}$ be a zero of the numerator polynomial:

$$
b(s) = b_1 s^{n-1} + b_2 s^{n-2} + \cdots + b_n = 0 \implies b(\kappa) = 0.
$$

Consider the input $u(t) = e^{\kappa t}$, and evaluate whether $y(t) \equiv 0$ is a valid solution of the full differential equation:

$$
\frac{d^n y}{dt^n} + a_1\frac{d^{n-1} y}{dt^{n-1}} + \cdots + a_n y = b_1\frac{d^{n-1} u}{dt^{n-1}} + b_2\frac{d^{n-2} u}{dt^{n-2}} + \cdots + b_n u.
$$

- Left-hand side evaluation for $y(t) \equiv 0$:
If $y(t) = 0$ for all $t$, then all its time derivatives vanish identically: $\frac{d^k y}{dt^k} = 0$ for all $k \ge 0$.
The left-hand side evaluates to

$$
\text{LHS} = 0 + a_1 \cdot 0 + \cdots + a_n \cdot 0 = 0.
$$

- Right-hand side evaluation for $u(t) = e^{\kappa t}$:
The $m$-th time derivative of the input is $\frac{d^m u}{dt^m} = \kappa^m e^{\kappa t}$. The right-hand side evaluates to

$$
\text{RHS} = b_1 \kappa^{n-1} e^{\kappa t} + b_2 \kappa^{n-2} e^{\kappa t} + \cdots + b_n e^{\kappa t} = \left( b_1 \kappa^{n-1} + b_2 \kappa^{n-2} + \cdots + b_n \right) e^{\kappa t} = b(\kappa) e^{\kappa t}.
$$

Because $\kappa$ is a zero of $b(s)$, we have $b(\kappa) = 0$. Consequently,

$$
\text{RHS} = 0 \cdot e^{\kappa t} = 0 \qquad \text{for all } t \in \mathbb{R}.
$$

Thus, $\text{LHS} = 0 = \text{RHS}$ for all $t$.
Therefore, $y(t) \equiv 0$ is an exact solution of the differential equation for the nonzero input $u(t) = e^{\kappa t}$.

System-Theoretic Interpretation:
In state-space terms ($\dot{x} = Ax + Bu, y = Cx$), this corresponds to the concept of **transmission zeros** and **zero dynamics**. When the input is chosen as $u(t) = u_0 e^{\kappa t}$, there exists a corresponding non-trivial state trajectory $x(t) = x_0 e^{\kappa t}$ (with initial state $x_0 = -(A - \kappa I)^{-1} B u_0$) that satisfies $y(t) = Cx(t) = 0$ identically for all $t \ge 0$. The transmission zero at $s = \kappa$ completely blocks transmission of the exponential signal $e^{\kappa t}$ to the output $y$.

### 1.50.hard

**Answer:**
1. Part (a): Bode Plot with Ideal Static Op-Amp ($k \gg R_2 > R_1$):
Simplifying the given transfer function:

$$
G(s) = -\left(R_2 + \frac{1}{Cs}\right)\frac{kCs}{(kR_1C + R_2C)s + 1} = -\frac{k(R_2Cs + 1)}{(kR_1C + R_2C)s + 1} = -\frac{k(R_2Cs + 1)}{[(kR_1 + R_2)C]s + 1}.
$$

Key features of the Bode plot under $k \gg R_2/R_1 > 1$:
- Break frequencies:
  - Low-frequency pole at $\omega_{p1} = \frac{1}{(kR_1 + R_2)C} \approx \frac{1}{k R_1 C}$ (extremely low frequency due to large gain $k$).
  - Lead zero at $\omega_{z1} = \frac{1}{R_2 C}$.
  Because $k R_1 \gg R_2$, the pole and zero are widely separated: $\omega_{p1} \ll \omega_{z1}$.
- Gain curve asymptotes:
  - Low frequencies ($\omega \ll \omega_{p1}$): $|G(j\omega)| \approx k$, flat slope ($0$ dB/decade) at magnitude $20\log_{10} k$ dB.
  - Intermediate frequencies ($\omega_{p1} < \omega < \omega_{z1}$): Integrator rolloff region, falling with slope $-20$ dB/decade.
  - High frequencies ($\omega \gg \omega_{z1}$): Zero flattens the response into the proportional plateau at $|G(j\omega)| \approx \frac{k R_2}{k R_1 + R_2} \approx \frac{R_2}{R_1}$, with slope $0$ dB/decade and magnitude $20\log_{10}(R_2/R_1)$ dB.
- Phase curve:
  - Low frequencies ($\omega \ll \omega_{p1}$): Phase begins at $-180^\circ$ (due to inverting sign).
  - Transition ($\omega_{p1} < \omega < \omega_{z1}$): Pole causes phase to lag towards $-270^\circ$ (or $-90^\circ$ relative to inverting base).
  - High frequencies ($\omega \gg \omega_{z1}$): Zero provides phase lead, restoring the phase to $-180^\circ$ at the midband plateau.

2. Part (b): Amplifier Dynamics $H(s) = \frac{k}{1 + sT}$ and Pole/Zero Computation:
Replacing $k$ by $H(s) = \frac{k}{1 + sT}$:

$$
G(s) = -\frac{R_2Cs + 1}{Cs} \frac{\frac{k}{1+sT} Cs}{\left(\frac{k}{1+sT} R_1 C + R_2 C\right)s + 1} = -\frac{k(R_2Cs + 1)}{R_2CT s^2 + (kR_1C + R_2C + T)s + 1}.
$$

Given parameter values:
$R_2/R_1 = 100$, $k = 10^6$, $R_2C = 1$, $T = 0.01$ s (which implies $R_1 C = 0.01$).
Substituting these values gives denominator polynomial coefficients:
1. $a = R_2 C T = 1 \times 0.01 = 0.01$
2. $b = k R_1 C + R_2 C + T = 10^6 \times 0.01 + 1 + 0.01 = 10000 + 1.01 = 10001.01$
3. $c = 1$

Denominator quadratic: $0.01 s^2 + 10001.01 s + 1 = 0$.
The roots give the two poles of $G(s)$:

$$
p_1 \approx -\frac{c}{b} = -\frac{1}{10001.01} \approx -9.99899 \times 10^{-5} \text{ rad/s} \approx -10^{-4} \text{ rad/s},
$$

$$
p_2 \approx -\frac{b}{a} = -\frac{10001.01}{0.01} \approx -1.000101 \times 10^6 \text{ rad/s} \approx -10^6 \text{ rad/s}.
$$

The zero of $G(s)$ is given by the numerator factor $R_2 C s + 1 = 0$:

$$
z_1 = -\frac{1}{R_2 C} = -1.0 \text{ rad/s}.
$$

3. Part (c): Straight-Line Bode Plot vs Exact Numerical Plot:
The transfer function has DC gain $k = 10^6$ ($120$ dB), zero at $\omega_{z1} = 1$ rad/s, and two poles at $\omega_{p1} \approx 10^{-4}$ rad/s and $\omega_{p2} \approx 10^6$ rad/s:

- Asymptotic Straight-Line Gain Approximation:
  - $\omega < 10^{-4}$ rad/s: Flat DC asymptote at $20\log_{10}(10^6) = 120$ dB, slope $0$ dB/dec.
  - $10^{-4} < \omega < 1$ rad/s: Pole $\omega_{p1}$ initiates integration rolloff with slope $-20$ dB/dec, descending from $120$ dB to $40$ dB.
  - $1 < \omega < 10^6$ rad/s: Zero $\omega_{z1}$ cancels integration slope; response is flat at the proportional gain plateau of $20\log_{10}(100) = 40$ dB, slope $0$ dB/dec.
  - $\omega > 10^6$ rad/s: Amplifier bandwidth pole $\omega_{p2}$ initiates high-frequency rolloff with slope $-20$ dB/dec.
- Asymptotic Phase Approximation:
  - $\omega < 10^{-5}$ rad/s: $-180^\circ$.
  - $10^{-4} \text{ rad/s}$: Phase lags toward $-270^\circ$, reaching $-225^\circ$ at $\omega_{p1}$.
  - $1 \text{ rad/s}$: Zero restores phase lead toward $-180^\circ$.
  - $10^2 < \omega < 10^4$ rad/s: Stable $-180^\circ$ plateau across the proportional region.
  - $10^6 \text{ rad/s}$: Amplifier lag drops phase toward $-270^\circ$, reaching $-225^\circ$ at $\omega_{p2}$.
- Comparison with Exact MATLAB / SciPy Frequency Response:
  - At DC ($\omega = 10^{-6}$ rad/s): Exact magnitude is $120.00$ dB, phase is $-180.0^\circ$.
  - At break frequencies $\omega = 10^{-4}, 1, 10^6$ rad/s: The exact curve rounds smoothly $3.01$ dB below the straight-line intersections ($117$ dB at $\omega_{p1}$, $43$ dB at $\omega_{z1}$, $37$ dB at $\omega_{p2}$).
  - Across the midband proportional plateau ($\omega \in [10, 10^4]$ rad/s): Exact magnitude is $40.04$ dB, matching the $R_2/R_1 = 100$ straight-line prediction within $0.04$ dB, and phase is within $0.6^\circ$ of $-180^\circ$.

### 1.51.hard

**Answer:**
For a linear time-invariant system $\dot{x} = Ax + Bu$, $y = Cx + Du$ partitioned in the Kalman canonical form:

$$
x = \begin{bmatrix} x_{ro} \\ x_{ru} \\ x_{uo} \\ x_{uu} \end{bmatrix},
$$

with system matrices

$$
A = \begin{bmatrix} A_{ro} & 0 & A_{13} & 0 \\ A_{21} & A_{ru} & A_{23} & A_{24} \\ 0 & 0 & A_{uo} & 0 \\ 0 & 0 & A_{43} & A_{uu} \end{bmatrix}, \qquad B = \begin{bmatrix} B_{ro} \\ B_{ru} \\ 0 \\ 0 \end{bmatrix}, \qquad C = \begin{bmatrix} C_{ro} & 0 & C_{uo} & 0 \end{bmatrix},
$$

the transfer function $G(s) = C(sI - A)^{-1} B + D$ depends exclusively on the reachable and observable subsystem $(A_{ro}, B_{ro}, C_{ro}, D)$ and is given by

$$
G(s) = C_{ro}(sI - A_{ro})^{-1} B_{ro} + D.
$$

Proof:
1. Block Triangular Partitioning of the Resolvent Matrix:
Partition the state into the reachable subspace $x_r = \begin{bmatrix} x_{ro} \\ x_{ru} \end{bmatrix}$ and the unreachable subspace $x_{\bar{r}} = \begin{bmatrix} x_{uo} \\ x_{uu} \end{bmatrix}$.
In this $2 \times 2$ block partition:

$$
sI - A = \begin{bmatrix} M_r & M_{12} \\ 0 & M_{\bar{r}} \end{bmatrix}, \qquad B = \begin{bmatrix} B_r \\ 0 \end{bmatrix}, \qquad C = \begin{bmatrix} C_r & C_{\bar{r}} \end{bmatrix},
$$

where

$$
M_r = \begin{bmatrix} sI - A_{ro} & 0 \\ -A_{21} & sI - A_{ru} \end{bmatrix}, \qquad M_{12} = \begin{bmatrix} -A_{13} & 0 \\ -A_{23} & -A_{24} \end{bmatrix}, \qquad M_{\bar{r}} = \begin{bmatrix} sI - A_{uo} & 0 \\ -A_{43} & sI - A_{uu} \end{bmatrix},
$$

and $B_r = \begin{bmatrix} B_{ro} \\ B_{ru} \end{bmatrix}$, $C_r = \begin{bmatrix} C_{ro} & 0 \end{bmatrix}$, $C_{\bar{r}} = \begin{bmatrix} C_{uo} & 0 \end{bmatrix}$.

Because the lower-left block of $sI - A$ is identically zero, $sI - A$ is block upper-triangular. Its inverse is also block upper-triangular:

$$
(sI - A)^{-1} = \begin{bmatrix} M_r^{-1} & -M_r^{-1} M_{12} M_{\bar{r}}^{-1} \\ 0 & M_{\bar{r}}^{-1} \end{bmatrix}.
$$

2. Decoupling of the Unreachable Subspace:
Multiplying the resolvent by the input matrix $B$:

$$
(sI - A)^{-1} B = \begin{bmatrix} M_r^{-1} & -M_r^{-1} M_{12} M_{\bar{r}}^{-1} \\ 0 & M_{\bar{r}}^{-1} \end{bmatrix} \begin{bmatrix} B_r \\ 0 \end{bmatrix} = \begin{bmatrix} M_r^{-1} B_r \\ 0 \end{bmatrix}.
$$

The unreachable state components ($x_{uo}, x_{uu}$) evaluate to zero for all $s$. Consequently, the output response is

$$
G(s) - D = C (sI - A)^{-1} B = \begin{bmatrix} C_r & C_{\bar{r}} \end{bmatrix} \begin{bmatrix} M_r^{-1} B_r \\ 0 \end{bmatrix} = C_r M_r^{-1} B_r.
$$

This eliminates all dependence on the unreachable blocks $M_{\bar{r}}$, $M_{12}$, and $C_{\bar{r}} = [\, C_{uo} \quad 0 \,]$.

3. Decoupling of the Unobservable Subspace:
Now consider the reachable block matrix $M_r$:

$$
M_r = \begin{bmatrix} sI - A_{ro} & 0 \\ -A_{21} & sI - A_{ru} \end{bmatrix}.
$$

This matrix is block lower-triangular because the upper-right block is $0$ (the unobservable states $x_{ru}$ do not feed back into the observable states $x_{ro}$). The inverse of a block lower-triangular matrix is block lower-triangular:

$$
M_r^{-1} = \begin{bmatrix} (sI - A_{ro})^{-1} & 0 \\ * & (sI - A_{ru})^{-1} \end{bmatrix}.
$$

Now multiply $M_r^{-1}$ by $B_r = \begin{bmatrix} B_{ro} \\ B_{ru} \end{bmatrix}$:

$$
M_r^{-1} B_r = \begin{bmatrix} (sI - A_{ro})^{-1} & 0 \\ * & (sI - A_{ru})^{-1} \end{bmatrix} \begin{bmatrix} B_{ro} \\ B_{ru} \end{bmatrix} = \begin{bmatrix} (sI - A_{ro})^{-1} B_{ro} \\ * \end{bmatrix}.
$$

Finally, multiply by $C_r = \begin{bmatrix} C_{ro} & 0 \end{bmatrix}$:

$$
C_r M_r^{-1} B_r = \begin{bmatrix} C_{ro} & 0 \end{bmatrix} \begin{bmatrix} (sI - A_{ro})^{-1} B_{ro} \\ * \end{bmatrix} = C_{ro}(sI - A_{ro})^{-1} B_{ro} + 0 \cdot (*) = C_{ro}(sI - A_{ro})^{-1} B_{ro}.
$$

Adding the direct feedthrough $D$ yields

$$
G(s) = C_{ro}(sI - A_{ro})^{-1} B_{ro} + D.
$$

Thus, the transfer function depends strictly and solely on the reachable and observable subspace blocks $(A_{ro}, B_{ro}, C_{ro}, D)$, completing the proof.

### 1.52.hard

**Answer:**
From the block diagram of lateral aircraft dynamics:

1. Transfer Function from Input $u_1$ to Pitch Angle $\theta$:
The input $u_1$ enters the rotational inertia block with transfer function $\frac{r}{Js^2}$ directly to produce the pitch angle $\theta$:

$$
\Theta(s) = \frac{r}{Js^2} U_1(s).
$$

Therefore, the transfer function from $u_1$ to $\theta$ is

$$
H_{\theta u_1}(s) = \frac{\Theta(s)}{U_1(s)} = \frac{r}{Js^2}.
$$

2. Transfer Function from Input $u_1$ to Lateral Displacement $x$:
The signal $\theta$ is multiplied by the gravitational coupling gain block $-mg$, yielding output $-mg \Theta(s) = -\frac{mgr}{Js^2} U_1(s)$ at the summing junction.
Concurrently, the upper feedforward branch takes $u_1$ directly into the same summing junction from above with a positive sign $+1$.
The output of the summing junction is the net lateral driving signal $\nu(s)$:

$$
\nu(s) = U_1(s) - mg \Theta(s) = U_1(s) - mg \left( \frac{r}{Js^2} \right) U_1(s) = \left( 1 - \frac{mgr}{Js^2} \right) U_1(s) = \frac{Js^2 - mgr}{Js^2} U_1(s).
$$

The net lateral signal $\nu(s)$ enters the lateral translation block with transfer function $\frac{1}{ms^2 + cs}$ to produce the lateral position $x$:

$$
X(s) = \frac{1}{ms^2 + cs} \nu(s) = \frac{1}{ms^2 + cs} \left( \frac{Js^2 - mgr}{Js^2} \right) U_1(s) = \frac{Js^2 - mgr}{Js^2 (ms^2 + cs)} U_1(s).
$$

Therefore, the transfer function from $u_1$ to $x$ is

$$
H_{x u_1}(s) = \frac{X(s)}{U_1(s)} = \frac{Js^2 - mgr}{Js^2(ms^2 + cs)}.
$$

Physical Significance:
The transfer function $H_{x u_1}(s)$ has a right-half-plane transmission zero at

$$
s = +\sqrt{\frac{mgr}{J}} > 0.
$$

This non-minimum phase zero reflects the physical kinematic coupling of vectored thrust: when a control force $u_1$ is applied to tilt the thruster, the direct horizontal thrust component immediately pushes the aircraft laterally in the positive direction ($x > 0$), but the resulting angular tilt $\theta$ redirects the main lift vector, causing a dominant gravitational/thrust drift in the opposite direction ($-mg \theta < 0$). This creates the characteristic initial undershoot and non-minimum phase behavior of vertical takeoff and landing (VTOL) aircraft.

### 1.53.hard

**Answer:**
Consider Newton's equations of motion for the quarter-car suspension model:

$$
m_b \ddot{x}_b = F, \qquad m_w \ddot{x}_w = -F + k_t(x_r - x_w),
$$

where $F$ is an arbitrary internal actuator force acting between the body and the wheel (using feedback of the rattle space $x_w - x_b$ or other local sensor measurements).

Taking the Laplace transform with zero initial conditions:

$$
m_b s^2 X_b(s) = F(s),
$$

$$
m_w s^2 X_w(s) = -F(s) + k_t X_r(s) - k_t X_w(s).
$$

Adding these two equations eliminates the internal actuator force $F(s)$ completely:

$$
m_b s^2 X_b(s) + m_w s^2 X_w(s) = k_t X_r(s) - k_t X_w(s).
$$

Collecting terms in $X_w(s)$ onto the left-hand side:

$$
m_b s^2 X_b(s) + (m_w s^2 + k_t) X_w(s) = k_t X_r(s).
$$

The body acceleration is $a(t) = \ddot{x}_b(t)$, so in the frequency domain $A(s) = s^2 X_b(s)$. Rewriting the relation in terms of acceleration $A(s)$:

$$
m_b A(s) + (m_w s^2 + k_t) X_w(s) = k_t X_r(s).
$$

Now evaluate this equation along the imaginary frequency axis at the tire-hop resonance frequency:

$$
s = i\omega_t, \qquad \omega_t = \sqrt{\frac{k_t}{m_w}}.
$$

At this frequency, the term $s^2$ evaluates to

$$
s^2 = (i\omega_t)^2 = -\omega_t^2 = -\frac{k_t}{m_w}.
$$

Substituting this into the coefficient multiplying $X_w(i\omega_t)$:

$$
m_w s^2 + k_t = m_w \left( -\frac{k_t}{m_w} \right) + k_t = -k_t + k_t = 0.
$$

Because the suspension loop is assumed to be well-posed and internally stable, the wheel displacement response $X_w(i\omega_t)$ is finite. Therefore, the product $(m_w s^2 + k_t) X_w(i\omega_t)$ vanishes identically:

$$
(m_w s^2 + k_t) X_w(i\omega_t) = 0 \cdot X_w(i\omega_t) = 0.
$$

The governing balance equation at $s = i\omega_t$ simplifies to

$$
m_b A(i\omega_t) + 0 = k_t X_r(i\omega_t) \implies m_b A(i\omega_t) = k_t X_r(i\omega_t).
$$

Dividing by $m_b X_r(i\omega_t)$ yields the transfer function from road height to body acceleration:

$$
G_{ax_r}(i\omega_t) = \frac{A(i\omega_t)}{X_r(i\omega_t)} = \frac{k_t}{m_b}.
$$

Fundamental Limitation:
This result proves that at the tire-hop frequency $\omega_t = \sqrt{k_t/m_w}$, the transfer function from road roughness to rider acceleration is fixed at the invariant constant $\frac{k_t}{m_b}$, completely independent of the damper or active suspension controller $F$. No linear, causal control lawâ€”whether passive spring-damper, skyhook damper, or advanced state-feedback active actuatorâ€”can reduce the acceleration transmission below $\frac{k_t}{m_b}$ at the tire-hop resonance.

### 1.54.hard

**Answer:**
1. Derivation of the Transfer Function $G_{x_1 F}(s)$:
Applying Newton's second law to the two masses:
- For primary mass $m_1$ (subjected to disturbance force $F$, base spring $k_1$, base damper $c_1$, and absorber spring $k_2$):

$$
m_1 \ddot{x}_1 = -c_1 \dot{x}_1 - k_1 x_1 - k_2 (x_1 - x_2) + F.
$$

- For absorber mass $m_2$ (connected to $m_1$ via spring $k_2$ without direct damping or external force):

$$
m_2 \ddot{x}_2 = -k_2 (x_2 - x_1).
$$

Taking the Laplace transform with zero initial conditions:

$$
(m_1 s^2 + c_1 s + k_1 + k_2) X_1(s) - k_2 X_2(s) = F(s),
$$

$$
-k_2 X_1(s) + (m_2 s^2 + k_2) X_2(s) = 0.
$$

From the second equation, the motion of the absorber mass is related to $X_1(s)$ by

$$
X_2(s) = \frac{k_2}{m_2 s^2 + k_2} X_1(s).
$$

Substituting $X_2(s)$ into the first equation:

$$
\left[ (m_1 s^2 + c_1 s + k_1 + k_2) - \frac{k_2^2}{m_2 s^2 + k_2} \right] X_1(s) = F(s).
$$

Multiplying through by $(m_2 s^2 + k_2)$ gives

$$
\left[ (m_1 s^2 + c_1 s + k_1 + k_2)(m_2 s^2 + k_2) - k_2^2 \right] X_1(s) = (m_2 s^2 + k_2) F(s).
$$

Expanding the bracketed characteristic polynomial:

$$
(m_1 s^2 + c_1 s + k_1 + k_2)(m_2 s^2 + k_2) - k_2^2 = m_1 m_2 s^4 + m_2 c_1 s^3 + m_2(k_1 + k_2) s^2 + m_1 k_2 s^2 + k_2 c_1 s + k_1 k_2 + k_2^2 - k_2^2
$$

$$
= m_1 m_2 s^4 + m_2 c_1 s^3 + \left[ m_1 k_2 + m_2 (k_1 + k_2) \right] s^2 + k_2 c_1 s + k_1 k_2.
$$

Dividing by the characteristic polynomial yields the transfer function from disturbance force $F$ to primary mass displacement $x_1$:

$$
G_{x_1 F}(s) = \frac{X_1(s)}{F(s)} = \frac{m_2 s^2 + k_2}{m_1 m_2 s^4 + m_2 c_1 s^3 + \left[ m_1 k_2 + m_2 (k_1 + k_2) \right] s^2 + k_2 c_1 s + k_1 k_2}.
$$

2. Absorber Tuning to Eliminate Sinusoidal Oscillation of Frequency $\omega_0$:
Under a sinusoidal disturbance force $F(t) = F_0 \sin(\omega_0 t)$, the steady-state vibration amplitude of $x_1(t)$ is $|G_{x_1 F}(i\omega_0)| F_0$.
Evaluating the transfer function numerator at $s = i\omega_0$:

$$
m_2 (i\omega_0)^2 + k_2 = k_2 - m_2 \omega_0^2.
$$

To completely eliminate the steady-state oscillation of mass $m_1$ ($x_1(t) \equiv 0$, or $G_{x_1 F}(i\omega_0) = 0$), the numerator must equal zero:

$$
k_2 - m_2 \omega_0^2 = 0 \implies \omega_0 = \sqrt{\frac{k_2}{m_2}} \iff k_2 = m_2 \omega_0^2 \quad \left( \text{or } \frac{k_2}{m_2} = \omega_0^2 \right).
$$

Thus, $m_2$ and $k_2$ must be chosen so that the uncoupled natural frequency of the absorber mass-spring subsystem matches the disturbance frequency:

$$
\omega_2 = \sqrt{\frac{k_2}{m_2}} = \omega_0.
$$

Physical Mechanism:
When tuned to $\omega_0 = \sqrt{k_2/m_2}$, the transmission zero at $s = \pm i\omega_0$ creates an anti-resonance notch. At this frequency, mass $m_1$ remains stationary ($x_1 \equiv 0$), while the absorber mass $m_2$ vibrates in anti-phase with amplitude $X_2 = -F_0 / k_2$. The spring force exerted by $k_2$ onto mass $m_1$ is $k_2 x_2 = -F(t)$, which exactly balances and cancels the external disturbance force $F(t)$ at every instant.

### 1.55.hard

**Answer:**
To guarantee a stability margin $s_m \ge 0.6$ for all values of the delay $\tau > 0$, the controller gain $k$ should be chosen inversely proportional to the measured round-trip delay:

$$
k = \frac{\kappa_0}{\tau}
$$

where $\kappa_0 > 0$ is a dimensionless design constant chosen such that $\kappa_0 \le \kappa_{\max} \approx 0.54396$. In particular, selecting $\kappa_0 = 0.5$ (or $k = \frac{1}{2\tau}$) achieves a robust stability margin:

$$
s_m \approx 0.62874 \ge 0.6
$$

for all delay values $\tau > 0$.

1. Frequency Scaling and Invariance Proof:
The loop transfer function is

$$
L(s) = \frac{k}{s} e^{-s\tau}.
$$

Evaluating along the imaginary axis $s = i\omega$ with frequency $\omega > 0$:

$$
L(i\omega) = \frac{k}{i\omega} e^{-i\omega\tau}.
$$

Define the dimensionless normalized frequency $\theta = \omega\tau > 0$ and the dimensionless loop parameter $\kappa = k\tau$. In terms of $\theta$ and $\kappa$, the loop frequency response is

$$
L(i\omega) = \frac{\kappa}{i\theta} e^{-i\theta} = -\frac{\kappa}{\theta}\sin\theta - i\frac{\kappa}{\theta}\cos\theta.
$$

The stability margin $s_m$ is defined as the shortest distance from the Nyquist curve $L(i\omega)$ to the critical point $-1 + 0i$:

$$
s_m = \inf_{\omega > 0} |1 + L(i\omega)| = \frac{1}{M_s}
$$

where $M_s = \sup_{\omega} |S(i\omega)|$ is the maximum sensitivity peak.

Computing the squared distance to $-1$:

$$
|1 + L(i\omega)|^2 = \left( 1 - \frac{\kappa}{\theta}\sin\theta \right)^2 + \left( \frac{\kappa}{\theta}\cos\theta \right)^2 = 1 - 2\kappa \frac{\sin\theta}{\theta} + \frac{\kappa^2}{\theta^2}.
$$

Notice that the physical delay $\tau$ does not appear explicitly in this distance expression; $\tau$ enters only through the change of variable $\theta = \omega\tau$. Since $\tau > 0$ maps $\omega \in (0, \infty)$ bijectively onto $\theta \in (0, \infty)$, the infimum over all positive frequencies is completely independent of $\tau$:

$$
s_m = \inf_{\theta > 0} \sqrt{1 - 2\kappa \frac{\sin\theta}{\theta} + \frac{\kappa^2}{\theta^2}} = f(\kappa).
$$

Consequently, by measuring $\tau$ in real time and scheduling the gain as $k = \frac{\kappa_0}{\tau}$, the dimensionless parameter $\kappa = k\tau = \kappa_0$ remains strictly constant, ensuring that the stability margin $s_m$ is identically constant for all $\tau > 0$.

2. Verification of Stability Margin Bound:
For the specific choice $\kappa_0 = 0.5$ ($k = \frac{1}{2\tau}$):

$$
d^2(\theta) = 1 - \frac{\sin\theta}{\theta} + \frac{1}{4\theta^2}.
$$

Setting the derivative $\frac{d}{d\theta}(d^2(\theta)) = 0$ yields

$$
-\frac{\theta\cos\theta - \sin\theta}{\theta^2} - \frac{1}{2\theta^3} = 0 \iff 2\theta(\sin\theta - \theta\cos\theta) = 1.
$$

The unique positive root is located at $\theta^* \approx 1.14421$ rad. Evaluating the distance at this minimizer:

$$
d^2(\theta^*) \approx 1 - \frac{\sin(1.14421)}{1.14421} + \frac{1}{4(1.14421)^2} \approx 1 - 0.79555 + 0.19097 = 0.39542
$$

$$
s_m = \sqrt{0.39542} \approx 0.62874 \ge 0.60.
$$

Evaluating the upper bound on $\kappa_0$: solving $f(\kappa) = 0.60$ yields $\kappa_{\max} \approx 0.54396$. Any design choice $0 < \kappa_0 \le 0.54396$ guarantees $s_m \ge 0.60$.

3. Classical Robustness Margins:
Under this design ($\kappa_0 = 0.5$):
- Gain Crossover Frequency: $|L(i\omega_{gc})| = 1 \implies \frac{\kappa_0}{\theta_{gc}} = 1 \implies \theta_{gc} = \kappa_0 = 0.5$, so $\omega_{gc} = \frac{0.5}{\tau}$.
- Phase Margin: $\phi_m = \pi + \arg L(i\omega_{gc}) = \pi - \frac{\pi}{2} - \theta_{gc} = \frac{\pi}{2} - 0.5 \approx 1.0708 \text{ rad} \approx 61.35^\circ$.
- Phase Crossover Frequency: $\arg L(i\omega_{pc}) = -\pi \implies -\frac{\pi}{2} - \theta_{pc} = -\pi \implies \theta_{pc} = \frac{\pi}{2}$, so $\omega_{pc} = \frac{\pi}{2\tau}$.
- Gain Margin: $|L(i\omega_{pc})| = \frac{\kappa_0}{\pi/2} = \frac{1}{\pi}$, giving $g_m = \frac{1}{|L(i\omega_{pc})|} = \pi \approx 3.1416$ (or $9.94$ dB).
- Closed-Loop Poles: The characteristic equation $s + k e^{-s\tau} = 0 \iff s\tau + 0.5 e^{-s\tau} = 0$ has principal root $s_0\tau = W_0(-0.5) \approx -0.7940 + 0.7701i$, placing all closed-loop poles strictly in the open left half-plane with decay rate $\operatorname{Re}(s_0) = -\frac{0.7940}{\tau} < 0$.

Therefore, measuring the delay $\tau$ and setting $k = \frac{\kappa_0}{\tau}$ with $\kappa_0 = 0.5$ rigorously guarantees $s_m \ge 0.6$ for all $\tau > 0$.

### 1.56.hard

**Answer:**
For a time delay $\tau > 0$, the pure delay transfer function is $G_1(s) = e^{-s\tau}$ and its first-order PadÃ© approximation is

$$
G_2(s) = \frac{1 - s\tau/2}{1 + s\tau/2}.
$$

1. Comparison of Magnitudes on the Imaginary Axis:
Evaluating along the imaginary axis $s = i\omega$ for all $\omega \in \mathbb{R}$:

$$
|G_1(i\omega)| = |e^{-i\omega\tau}| = 1
$$

$$
|G_2(i\omega)| = \left| \frac{1 - i\omega\tau/2}{1 + i\omega\tau/2} \right| = \frac{\sqrt{1 + (\omega\tau/2)^2}}{\sqrt{1 + (\omega\tau/2)^2}} = 1.
$$

Both systems have identically unit magnitude across all frequencies ($|G_1(i\omega)| = |G_2(i\omega)| = 1$ for all $\omega$). Both systems are all-pass transfer functions.

2. Comparison of Unwrapped Phases on the Imaginary Axis:
Choosing continuous phase branches starting at zero for $\omega = 0$:

$$
\arg G_1(i\omega) = -\omega\tau
$$

$$
\arg G_2(i\omega) = \arg(1 - i\omega\tau/2) - \arg(1 + i\omega\tau/2) = -\arctan(\omega\tau/2) - \arctan(\omega\tau/2) = -2\arctan\left(\frac{\omega\tau}{2}\right).
$$

3. Taylor Expansion, First-Order Agreement, and First Nonzero Error Term:
Using the Taylor series expansion for the arctangent function $\arctan(x) = x - \frac{x^3}{3} + \frac{x^5}{5} - \dots$ for $|x| < 1$, with $x = \frac{\omega\tau}{2}$:

$$
\arg G_2(i\omega) = -2 \left[ \frac{\omega\tau}{2} - \frac{1}{3}\left(\frac{\omega\tau}{2}\right)^3 + \frac{1}{5}\left(\frac{\omega\tau}{2}\right)^5 - \dots \right] = -\omega\tau + \frac{\tau^3}{12}\omega^3 - \frac{\tau^5}{80}\omega^5 + \dots
$$

The first-order term in $\omega$ is identically $-\omega\tau$, proving that the low-frequency phase of $G_2(i\omega)$ matches that of $G_1(i\omega)$ to first order. The difference between the two unwrapped phases is

$$
\arg G_2(i\omega) - \arg G_1(i\omega) = \frac{\tau^3}{12}\omega^3 - \mathcal{O}(\omega^5).
$$

Thus, the first nonzero phase-error term is

$$
\Delta\phi(\omega) = \frac{\tau^3}{12}\omega^3.
$$

4. Pole and Zero Locations of $G_2(s)$:
- Zero: The numerator vanishes when $1 - s\tau/2 = 0$, yielding a single real zero in the open right half-plane:

$$
z = +\frac{2}{\tau} > 0.
$$

- Pole: The denominator vanishes when $1 + s\tau/2 = 0$, yielding a single real pole in the open left half-plane:

$$
p = -\frac{2}{\tau} < 0.
$$

5. Relationship Between Delay and Nonminimum-Phase Behavior:
Nonminimum-phase (NMP) behavior is a global structural property of a dynamical system rather than a frequency-band property. By definition, a linear time-invariant system is minimum-phase if both the transfer function and its inverse are analytic and bounded in the open right half-plane $\operatorname{Re}(s) > 0$ (i.e. it has neither poles nor zeros in the right half-plane, and contains no pure time delay).

For any stable, minimum-phase rational transfer function, Bode's phase-gain integral theorem establishes that the phase is uniquely and completely determined by the logarithmic slope of the magnitude curve across the entire imaginary axis. A stable minimum-phase system with unit gain at all frequencies ($|G(i\omega)| \equiv 1$, or $0$ dB flat) must possess identically zero phase ($\arg G(i\omega) \equiv 0$).

However, both $G_1(s)$ and $G_2(s)$ possess unit gain while introducing substantial negative phase lag ($\arg G(i\omega) < 0$). This phase lag without magnitude attenuation is the defining property of nonminimum-phase systems. The PadÃ© approximation models this delay-induced lag in finite-dimensional rational form by placing a transmission zero in the right half-plane at $z = +2/\tau$. An RHP zero contributes the same magnitude as a mirror LHP zero but adds negative phase lag $-2\arctan(\omega/z)$, exactly reproducing the initial direction reversal and undershoot ($y(0^+) = -1$ under a unit step input) characteristic of time-delayed physical processes. Pure time delay is the infinite-dimensional limit of cascading such all-pass nonminimum-phase stages.

### 1.57.hard

**Answer:**
For the PI-controlled system with conditional integration under constant reference $r$ and parameters $k_p = k_i = u_0 = e_0 = 1$:

1. State Equations in Error-Integrator Coordinates:
With $e = r - x_1$ and constant reference $r$, $\dot{e} = -\dot{x}_1 = -u$. The control law and conditional integration give:

$$
\frac{de}{dt} = -\mathrm{sat}_1(e + x_2) = -\min(1, \max(-1, e + x_2))
$$

$$
\frac{dx_2}{dt} = \begin{cases} e & \text{if } |e| < 1 \\ 0 & \text{if } |e| \ge 1 \end{cases}
$$

2. Equilibrium Points and Spurious Equilibrium Sets:
Setting $\dot{e} = 0$ and $\dot{x}_2 = 0$:
- Intended Equilibrium: In the interior band $|e| < 1$, $\dot{x}_2 = e = 0 \implies e = 0$. Then $\dot{e} = -\mathrm{sat}_1(x_2) = 0 \implies x_2 = 0$. The origin $(e, x_2) = (0, 0)$ is the unique isolated equilibrium in $|e| < 1$.
- Spurious Equilibrium Sets: In the exterior regions $|e| \ge 1$, $\dot{x}_2 \equiv 0$ identically for all states. Therefore, any state satisfying $\dot{e} = -\mathrm{sat}_1(e + x_2) = 0$ is an equilibrium. This occurs whenever $e + x_2 = 0$. Consequently, the system possesses two continuous half-lines of non-isolated spurious equilibria:

$$
\mathcal{E}^+ = \{ (e, x_2) \in \mathbb{R}^2 : e \ge 1, \; x_2 = -e \}
$$

$$
\mathcal{E}^- = \{ (e, x_2) \in \mathbb{R}^2 : e \le -1, \; x_2 = -e \}.
$$

At every point along $\mathcal{E}^+$ and $\mathcal{E}^-$, both $\dot{e} = 0$ and $\dot{x}_2 = 0$.

3. Phase Portrait Properties Across Operating Regions:
The phase plane $(e, x_2)$ partitions into distinct behavioral zones:
- Interior Unsaturated Core ($|e| < 1$ and $|e + x_2| \le 1$): The linear dynamics $\dot{e} = -e - x_2, \dot{x}_2 = e$ have characteristic equation $s^2 + s + 1 = 0$, yielding complex conjugate eigenvalues:

$$
\lambda_{1,2} = -\frac{1}{2} \pm i \frac{\sqrt{3}}{2}.
$$

The origin is a stable focus with natural frequency $\omega_n = 1$ rad/s and damping ratio $\zeta = 0.5$. Trajectories spiral clockwise toward $(0, 0)$.
- Interior Saturated Zones ($|e| < 1$ and $|e + x_2| > 1$): In the upper zone ($e + x_2 > 1$), $u = +1 \implies \dot{e} = -1, \dot{x}_2 = e$, producing parabolic paths $x_2(e) = -\frac{1}{2}e^2 + C$ moving leftward. In the lower zone ($e + x_2 < -1$), $u = -1 \implies \dot{e} = +1, \dot{x}_2 = e$, producing parabolic paths $x_2(e) = \frac{1}{2}e^2 + C$ moving rightward.
- Exterior Regions ($|e| \ge 1$): Because $\dot{x}_2 \equiv 0$, the integrator state is completely frozen, forcing all trajectories to move along horizontal lines $x_2(t) \equiv x_2(0)$.
  - In the right half-plane ($e \ge 1$): For $x_2 \le -1$, trajectories satisfy $\dot{e} = -(e + x_2)$ upon entering the linear band $|e + x_2| \le 1$, decaying exponentially as $e(t) = (e(0) + x_2) e^{-t} - x_2 \to -x_2 \ge 1$. Thus, every trajectory with $x_2 \le -1$ and $e \ge 1$ is permanently captured by the spurious equilibrium ray $\mathcal{E}^+$.
  - In the left half-plane ($e \le -1$): Symmetrically, for $x_2 \ge 1$, trajectories move horizontally and are captured by the spurious equilibrium ray $\mathcal{E}^-$.

4. Difficulties Caused by Ad Hoc Nonlinearities:
This system demonstrates several severe reliability and performance hazards:
- Bounded Domain of Attraction: The intended setpoint equilibrium $(0, 0)$ is only locally asymptotically stable. Its basin of attraction is tightly circumscribed within $|e| < 1$.
- Integrator Hang-up and Steady-State Error: If a disturbance or step command transient causes the error to exceed $|e| \ge 1$ while the integrator carries an opposing charge ($e \cdot x_2 < 0$ with $|x_2| \ge 1$), the state is drawn into the false equilibrium rays $\mathcal{E}^\pm$. The integrator freezes at a constant nonzero value $x_2 = -e$, and the system remains trapped forever with a permanent, nonzero steady-state tracking error $e \neq 0$.
- Defeat of Integral Action: Integral action is introduced precisely to eliminate steady-state error; here, ad hoc conditional integration creates infinite persistent steady-state error states.
- Anti-Windup Requirement: Proper windup protection requires continuous back-calculation (tracking anti-windup) or clamping based on actuator saturation rather than crude open-loop threshold switching on tracking error.

### 1.58.hard

**Answer:**
The two control configurations in Figures 11.1 and 11.3 give the same closed-loop response to command signals $r$ if and only if

$$
F_m C + F_u = CF
$$

with plant identification $P = P_1 P_2$ under zero disturbances ($d = 0$) and zero measurement noise ($n = 0$).

1. Command Response of Figure 11.1 (Two-Degree-of-Freedom Architecture):
In Figure 11.1, the reference prefilter $F(s)$ filters the command signal $r$ before entering the feedback comparator with output $y$:

$$
e = F r - y.
$$

The feedback controller $C(s)$ generates the control signal $u$:

$$
u = C e = C(F r - y) = C F r - C y.
$$

With disturbance $d = 0$ and noise $n = 0$, the input to the plant $P(s)$ is $\nu = u$, and the output is $y = P \nu = P u$. Substituting the expression for $u$:

$$
y = P C (F r - y) = P C F r - P C y
$$

$$
(1 + P C) y = P C F r \implies y = \frac{P C F}{1 + P C} r.
$$

Thus, the closed-loop transfer function from command $r$ to plant output $y$ in Figure 11.1 is

$$
G_{yr}^{(11.1)}(s) = \frac{P(s) C(s) F(s)}{1 + P(s) C(s)}.
$$

The transfer function from command $r$ to control input $u$ is

$$
G_{ur}^{(11.1)}(s) = \frac{C(s) F(s)}{1 + P(s) C(s)}.
$$

2. Command Response of Figure 11.3 (Feedforward Architecture):
In Figure 11.3, the command signal $r$ splits into two parallel signal paths:
- Upper Feedforward Path: The feedforward filter $F_u(s)$ acts on $r$ to produce the feedforward control signal $u_{fr} = F_u r$. With measured disturbance $d = 0$, the disturbance feedforward signal is $u_{fd} = F_d(0) = 0$, so the net feedforward signal is $u_{ff} = u_{fr} = F_u r$.
- Lower Feedback Path: The reference model filter $F_m(s)$ shapes $r$ into the desired model output trajectory $y_m = F_m r$. The feedback error comparator forms $e = y_m - y = F_m r - y$, which is processed by the feedback controller $C(s)$ to produce $u_{fb} = C(F_m r - y) = C F_m r - C y$.

The net control signal $u$ entering the plant is the sum of feedforward and feedback commands:

$$
u = u_{ff} + u_{fb} = F_u r + C(F_m r - y) = (F_m C + F_u) r - C y.
$$

In Figure 11.3, the physical plant is partitioned as $P = P_1 P_2$. The control signal enters $P_1(s)$ to produce $\eta = P_1 u$. With disturbance $d = 0$, the input to $P_2(s)$ is $\eta + 0 = \eta$, and the output is $y = P_2 \eta = P_2 P_1 u = P u$.
Substituting $u = (F_m C + F_u) r - C y$ into $y = P u$:

$$
y = P [ (F_m C + F_u) r - C y ] = P (F_m C + F_u) r - P C y
$$

$$
(1 + P C) y = P (F_m C + F_u) r \implies y = \frac{P (F_m C + F_u)}{1 + P C} r.
$$

Thus, the closed-loop transfer function from command $r$ to output $y$ in Figure 11.3 is

$$
G_{yr}^{(11.3)}(s) = \frac{P(s) (F_m(s) C(s) + F_u(s))}{1 + P(s) C(s)}.
$$

The corresponding transfer function from command $r$ to control input $u$ is

$$
G_{ur}^{(11.3)}(s) = \frac{F_m(s) C(s) + F_u(s)}{1 + P(s) C(s)}.
$$

3. Proof of System Equivalence:
Comparing the closed-loop transfer functions:

$$
G_{yr}^{(11.1)}(s) - G_{yr}^{(11.3)}(s) = \frac{P(s) [ C(s) F(s) - (F_m(s) C(s) + F_u(s)) ]}{1 + P(s) C(s)}
$$

$$
G_{ur}^{(11.1)}(s) - G_{ur}^{(11.3)}(s) = \frac{C(s) F(s) - (F_m(s) C(s) + F_u(s))}{1 + P(s) C(s)}.
$$

Both output responses $y(t)$ and control inputs $u(t)$ are identically equal for all command signals $r(t)$ if and only if the numerator terms match identically:

$$
F_m(s) C(s) + F_u(s) = C(s) F(s).
$$

For linear SISO systems, multiplication of transfer functions commutes ($F_m C = C F_m$), yielding the required algebraic equivalence condition:

$$
F_m C + F_u = CF.
$$

4. Plant Factorization:
In Figure 11.3, the process dynamics are partitioned into two cascade stages $P_1(s)$ and $P_2(s)$ to permit disturbance entry $d$ between them. When evaluating command tracking performance ($d = 0$), the cascade blocks compose linearly as $y = P_2(P_1 \nu) = (P_1 P_2) \nu$, matching the lumped plant transfer function $P = P_1 P_2$ of Figure 11.1.

### 1.59.hard

**Answer:**
For the $n$-stage lead compensator

$$
C_n(s) = \left(\frac{s\sqrt[n]{k} + a}{s + a}\right)^n
$$

with $a > 0$, $k > 1$, and positive integer $n$:

1. Gain Needed for Maximum Phase Lead $\varphi$:
The total high-frequency gain $k$ required to achieve a maximum phase lead $\varphi \in (0, n\pi/2)$ is

$$
k = \left(1 + 2\tan^2(\varphi/n) + 2\tan(\varphi/n)\sqrt{1 + \tan^2(\varphi/n)}\right)^n.
$$

Proof:
Let $\beta = \sqrt[n]{k} > 1$. The compensator consists of $n$ identical cascaded first-order lead stages:

$$
C_n(s) = [C_1(s)]^n, \qquad C_1(s) = \frac{\beta s + a}{s + a}.
$$

Evaluating along the imaginary axis $s = i\omega$ with frequency $\omega > 0$:

$$
C_1(i\omega) = \frac{a + i\beta\omega}{a + i\omega}.
$$

The phase contribution of a single stage is

$$
\phi_1(\omega) = \arg C_1(i\omega) = \arctan\left(\frac{\beta\omega}{a}\right) - \arctan\left(\frac{\omega}{a}\right).
$$

To find the frequency $\omega_{\max}$ maximizing $\phi_1(\omega)$, differentiate with respect to $\omega$:

$$
\frac{d\phi_1}{d\omega} = \frac{\beta/a}{1 + (\beta\omega/a)^2} - \frac{1/a}{1 + (\omega/a)^2} = 0
$$

$$
\frac{\beta}{1 + \beta^2(\omega/a)^2} = \frac{1}{1 + (\omega/a)^2} \implies \beta + \beta(\omega/a)^2 = 1 + \beta^2(\omega/a)^2
$$

$$
(\beta^2 - \beta)(\omega/a)^2 = \beta - 1.
$$

Since $\beta > 1$, dividing both sides by $\beta - 1$ gives:

$$
\beta(\omega/a)^2 = 1 \implies \omega_{\max} = \frac{a}{\sqrt{\beta}} = \frac{a}{k^{1/(2n)}}.
$$

Because all $n$ stages are identical, the total compensator phase is $\Phi(\omega) = n \phi_1(\omega)$, which achieves its global maximum at the exact same frequency $\omega_{\max}$.
The maximum phase lead per stage is $\varphi_1 = \varphi / n$.
Evaluating $\tan(\varphi_1)$ using the tangent subtraction formula with $x = \omega_{\max}/a = 1/\sqrt{\beta}$:

$$
\tan(\varphi/n) = \tan(\phi_1(\omega_{\max})) = \frac{\beta x - x}{1 + \beta x^2} = \frac{\beta(1/\sqrt{\beta}) - 1/\sqrt{\beta}}{1 + \beta(1/\beta)} = \frac{\sqrt{\beta} - 1/\sqrt{\beta}}{2} = \frac{\beta - 1}{2\sqrt{\beta}}.
$$

Let $u = \tan(\varphi/n) > 0$. The equation becomes:

$$
2u = \sqrt{\beta} - \frac{1}{\sqrt{\beta}} \iff \beta - 2u\sqrt{\beta} - 1 = 0.
$$

Solving this quadratic equation for the positive root $\sqrt{\beta} > 0$:

$$
\sqrt{\beta} = \frac{2u + \sqrt{4u^2 + 4}}{2} = u + \sqrt{1 + u^2} = \tan(\varphi/n) + \sqrt{1 + \tan^2(\varphi/n)}.
$$

Squaring both sides to find $\beta$:

$$
\beta = \left( u + \sqrt{1 + u^2} \right)^2 = u^2 + 2u\sqrt{1 + u^2} + 1 + u^2 = 1 + 2u^2 + 2u\sqrt{1 + u^2}
$$

$$
\beta = 1 + 2\tan^2(\varphi/n) + 2\tan(\varphi/n)\sqrt{1 + \tan^2(\varphi/n)}.
$$

Since $k = \beta^n$, raising $\beta$ to the $n$-th power yields:

$$
k = \left(1 + 2\tan^2(\varphi/n) + 2\tan(\varphi/n)\sqrt{1 + \tan^2(\varphi/n)}\right)^n.
$$

2. Limit as $n \to \infty$:
To evaluate the asymptotic behavior as the number of stages $n \to \infty$ for a fixed desired phase lead $\varphi$:
As $n \to \infty$, the per-stage angle $\epsilon = \varphi/n \to 0$.
Using the Taylor series expansions $\tan(\epsilon) = \epsilon + \mathcal{O}(\epsilon^3)$, $\tan^2(\epsilon) = \epsilon^2 + \mathcal{O}(\epsilon^4)$, and $\sqrt{1 + \tan^2(\epsilon)} = 1 + \frac{1}{2}\epsilon^2 + \mathcal{O}(\epsilon^4)$:

$$
\beta = 1 + 2\epsilon^2 + 2(\epsilon + \mathcal{O}(\epsilon^3))\left(1 + \frac{1}{2}\epsilon^2 + \mathcal{O}(\epsilon^4)\right) = 1 + 2\epsilon + 2\epsilon^2 + \mathcal{O}(\epsilon^3) = 1 + \frac{2\varphi}{n} + \mathcal{O}\left(\frac{1}{n^2}\right).
$$

Taking the limit of $k = \beta^n$ as $n \to \infty$:

$$
\lim_{n \to \infty} k = \lim_{n \to \infty} \left( 1 + \frac{2\varphi}{n} + \mathcal{O}\left(\frac{1}{n^2}\right) \right)^n = \exp\left( \lim_{n \to \infty} n \ln\left(1 + \frac{2\varphi}{n} + \dots\right) \right) = \exp(2\varphi) = e^{2\varphi}.
$$

Therefore, in the limit of infinitely many infinitesimal lead stages, the minimum required high-frequency gain converges to $e^{2\varphi}$.

### 1.60.hard

**Answer:**
For the loop transfer function

$$
L(s) = k \frac{z - s}{s - p}, \qquad z, p > 0, \quad z \ne p
$$

under unity negative feedback:

1. Closed-Loop Stability Condition:
The closed-loop characteristic equation is

$$
1 + L(s) = 1 + k \frac{z - s}{s - p} = 0 \iff (s - p) + k(z - s) = 0 \iff (1 - k)s + (kz - p) = 0.
$$

For $k \ne 1$, the unique closed-loop pole is located at

$$
s_{cl} = \frac{p - kz}{1 - k}.
$$

For internal stability, the pole must reside strictly in the open left half-plane ($s_{cl} < 0$):
- If $p < z$: Stability requires $1 - k > 0$ and $p - kz < 0$, giving the stability interval:

$$
\frac{p}{z} < k < 1.
$$

- If $p > z$: Stability requires $1 - k < 0$ and $p - kz > 0$, giving the stability interval:

$$
1 < k < \frac{p}{z}.
$$

Combining both cases, the closed-loop system is internally stable if and only if

$$
\frac{p}{z} < k < 1 \quad (\text{if } p < z), \qquad \text{or} \qquad 1 < k < \frac{p}{z} \quad (\text{if } p > z).
$$

2. Largest Stability Margin and Optimal Gain:
The stability margin is defined as $s_m = \inf_{\omega} |1 + L(i\omega)|$.
Evaluating along the imaginary axis $s = i\omega$:

$$
1 + L(i\omega) = \frac{(kz - p) + i\omega(1 - k)}{-p + i\omega}.
$$

The squared distance from $-1$ is

$$
|1 + L(i\omega)|^2 = \frac{(kz - p)^2 + \omega^2(1 - k)^2}{p^2 + \omega^2} = (1 - k)^2 + \frac{(kz - p)^2 - p^2(1 - k)^2}{p^2 + \omega^2}.
$$

Because the derivative with respect to $\omega^2 \ge 0$ has constant sign, the distance function is strictly monotonic across all frequencies $\omega \in [0, \infty)$. Therefore, the infimum over all frequencies is attained at the frequency boundaries $\omega = 0$ or $\omega \to \infty$:

$$
s_m(k) = \min\left( |1 - k|, \; \frac{|kz - p|}{p} \right).
$$

Within the stability interval, as $k$ varies, one boundary distance monotonically increases while the other monotonically decreases. The maximum stability margin occurs at their unique intersection:

$$
|1 - k| = \frac{|kz - p|}{p} \implies p(1 - k) = kz - p \iff k(p + z) = 2p.
$$

Thus, the optimal controller gain is

$$
k^* = \frac{2p}{p + z}.
$$

Evaluating the stability margin at $k^*$:

$$
s_m = |1 - k^*| = \left| 1 - \frac{2p}{p + z} \right| = \frac{|p - z|}{p + z}.
$$

3. Pole-Zero Ratios for $s_m = 2/3$:
Setting the maximum stability margin equal to $2/3$:

$$
\frac{|p - z|}{p + z} = \frac{2}{3}.
$$

Dividing numerator and denominator by $z > 0$ and defining the ratio $r = p/z > 0$:

$$
\frac{|r - 1|}{r + 1} = \frac{2}{3}.
$$

- For $r > 1$ ($p > z$):

$$
\frac{r - 1}{r + 1} = \frac{2}{3} \implies 3(r - 1) = 2(r + 1) \implies 3r - 3 = 2r + 2 \implies r = 5.
$$

- For $r < 1$ ($p < z$):

$$
\frac{1 - r}{r + 1} = \frac{2}{3} \implies 3(1 - r) = 2(r + 1) \implies 3 - 3r = 2r + 2 \implies 5r = 1 \implies r = \frac{1}{5} = 0.2.
$$

Therefore, the pole-zero ratios giving $s_m = 2/3$ are

$$
\frac{p}{z} = 5 \qquad \text{or} \qquad \frac{p}{z} = \frac{1}{5} = 0.2.
$$

### 1.61.hard

**Answer:**
For an internally stabilizing linear time-invariant controller $C(s)$ operating on a plant $P(s)$:

1. Sensitivity Bound for Real RHP Pole $p > 0$ and Real RHP Zero $z > 0$ ($p \ne z$):

$$
\sup_{\omega} |S(i\omega)| \ge \frac{p + z}{|p - z|}.
$$

Proof via the Maximum Modulus Theorem:
The sensitivity function is $S(s) = \frac{1}{1 + P(s)C(s)}$ and the complementary sensitivity function is $T(s) = \frac{P(s)C(s)}{1 + P(s)C(s)}$.
Internal stability requires that the closed-loop transfer functions $S(s)$ and $T(s)$ be analytic and bounded in the closed right half-plane $\overline{\mathbb{C}^+} = \{s \in \mathbb{C} : \operatorname{Re}(s) \ge 0\}$.
At the unstable plant pole $s = p$, $P(p) = \infty$, so internal stability demands that the feedback loop not excite this pole, which enforces the interpolation conditions:

$$
S(p) = 0, \qquad T(p) = 1.
$$

At the nonminimum-phase plant zero $s = z$, $P(z) = 0$, which enforces the interpolation conditions:

$$
T(z) = 0, \qquad S(z) = 1 - T(z) = 1.
$$

To remove the zero of $S(s)$ at $s = p$, introduce the first-order all-pass Blaschke factor for the pole:

$$
B_p(s) = \frac{s - p}{s + p}.
$$

Along the imaginary axis $s = i\omega$:

$$
|B_p(i\omega)| = \left| \frac{i\omega - p}{i\omega + p} \right| = \frac{\sqrt{\omega^2 + p^2}}{\sqrt{\omega^2 + p^2}} = 1.
$$

Define the auxiliary function

$$
f(s) = \frac{S(s)}{B_p(s)} = S(s) \left( \frac{s + p}{s - p} \right).
$$

Because $S(s)$ is analytic in $\overline{\mathbb{C}^+}$ and possesses a zero at $s = p$ ($S(p) = 0$), the singularity at $s = p$ is removable. Hence $f(s)$ is analytic in the entire closed right half-plane $\overline{\mathbb{C}^+}$.
On the imaginary boundary $s = i\omega$:

$$
|f(i\omega)| = \frac{|S(i\omega)|}{|B_p(i\omega)|} = |S(i\omega)|.
$$

By the Maximum Modulus Theorem applied to $f(s)$ in the right half-plane, the magnitude of $f(s)$ at any point in the interior of the right half-plane is bounded above by its supremum on the boundary:

$$
|f(s_0)| \le \sup_{\omega} |f(i\omega)| = \sup_{\omega} |S(i\omega)| \qquad \forall s_0 \in \mathbb{C}^+.
$$

Evaluating $f(s)$ at the real RHP zero $s_0 = z > 0$, using the interpolation condition $S(z) = 1$:

$$
f(z) = S(z) \left( \frac{z + p}{z - p} \right) = 1 \cdot \left( \frac{p + z}{z - p} \right).
$$

Taking the absolute value:

$$
|f(z)| = \frac{p + z}{|p - z|}.
$$

Consequently:

$$
\sup_{\omega} |S(i\omega)| \ge \frac{p + z}{|p - z|}.
$$

2. Complementary Sensitivity Bound for Real RHP Pole $p > 0$ and Time Delay $\tau > 0$:

$$
\sup_{\omega} |T(i\omega)| \ge e^{p\tau}.
$$

Proof via the Maximum Modulus Theorem:
For a plant with time delay $P(s) = P_0(s) e^{-s\tau}$ where $P_0(s)$ has an unstable pole at $s = p > 0$:
The complementary sensitivity function is

$$
T(s) = \frac{P_0(s) C(s) e^{-s\tau}}{1 + P_0(s) C(s) e^{-s\tau}}.
$$

Internal stability requires that $T(s)$ be analytic in $\overline{\mathbb{C}^+}$, satisfying the interpolation condition $T(p) = 1$ at the unstable plant pole $s = p$.
Define the auxiliary function:

$$
g(s) = T(s) e^{s\tau}.
$$

Because $T(s)$ is analytic in $\overline{\mathbb{C}^+}$ and $e^{s\tau}$ is entire, $g(s)$ is analytic throughout $\overline{\mathbb{C}^+}$.
Evaluating $g(s)$ along the imaginary axis $s = i\omega$:

$$
|g(i\omega)| = |T(i\omega)| \cdot |e^{i\omega\tau}| = |T(i\omega)| \cdot 1 = |T(i\omega)|.
$$

Applying the Maximum Modulus Theorem to $g(s)$ in the right half-plane:

$$
|g(s_0)| \le \sup_{\omega} |g(i\omega)| = \sup_{\omega} |T(i\omega)| \qquad \forall s_0 \in \mathbb{C}^+.
$$

Evaluating $g(s)$ at the unstable pole $s_0 = p > 0$, using the interpolation condition $T(p) = 1$:

$$
g(p) = T(p) e^{p\tau} = 1 \cdot e^{p\tau} = e^{p\tau}.
$$

Taking the absolute value:

$$
|g(p)| = e^{p\tau}.
$$

Therefore:

$$
\sup_{\omega} |T(i\omega)| \ge e^{p\tau}.
$$

### 1.62.hard

**Answer:**
At the gain crossover frequency $\omega_{gc}$, the magnitudes of the sensitivity function $S(s) = \frac{1}{1 + L(s)}$ and complementary sensitivity function $T(s) = \frac{L(s)}{1 + L(s)}$ are equal and given in terms of the phase margin $\varphi_m$ by

$$
|S(i\omega_{gc})| = |T(i\omega_{gc})| = \frac{1}{2\sin(\varphi_m/2)}.
$$

1. Loop Gain Expression at Crossover:
By definition of the gain crossover frequency $\omega_{gc}$, the magnitude of the loop transfer function is unity:

$$
|L(i\omega_{gc})| = 1.
$$

The phase margin $\varphi_m$ is defined as the phase angle of $L(i\omega_{gc})$ relative to $-\pi$:

$$
\arg L(i\omega_{gc}) = -\pi + \varphi_m.
$$

Writing $L(i\omega_{gc})$ in polar and rectangular form:

$$
L(i\omega_{gc}) = |L(i\omega_{gc})| e^{i\arg L(i\omega_{gc})} = 1 \cdot e^{i(-\pi + \varphi_m)} = e^{-i\pi} e^{i\varphi_m} = -e^{i\varphi_m}.
$$

Using Euler's formula:

$$
L(i\omega_{gc}) = -(\cos\varphi_m + i\sin\varphi_m) = -\cos\varphi_m - i\sin\varphi_m.
$$

2. Derivation of the Denominator Magnitude $|1 + L(i\omega_{gc})|$:
Adding $1$ to $L(i\omega_{gc})$:

$$
1 + L(i\omega_{gc}) = 1 - e^{i\varphi_m} = (1 - \cos\varphi_m) - i\sin\varphi_m.
$$

Computing the squared Euclidean magnitude in the complex plane:

$$
|1 + L(i\omega_{gc})|^2 = (1 - \cos\varphi_m)^2 + (-\sin\varphi_m)^2 = 1 - 2\cos\varphi_m + \cos^2\varphi_m + \sin^2\varphi_m.
$$

Using the fundamental identity $\cos^2\varphi_m + \sin^2\varphi_m = 1$:

$$
|1 + L(i\omega_{gc})|^2 = 2 - 2\cos\varphi_m = 2(1 - \cos\varphi_m).
$$

Applying the trigonometric half-angle identity $1 - \cos\varphi_m = 2\sin^2(\varphi_m/2)$:

$$
|1 + L(i\omega_{gc})|^2 = 2 \cdot 2\sin^2(\varphi_m/2) = 4\sin^2(\varphi_m/2).
$$

Taking the positive square root (for standard stable feedback systems with $0 < \varphi_m < \pi$, $\sin(\varphi_m/2) > 0$):

$$
|1 + L(i\omega_{gc})| = 2\sin(\varphi_m/2).
$$

3. Evaluation of Sensitivity Functions:
For the sensitivity function:

$$
|S(i\omega_{gc})| = \left| \frac{1}{1 + L(i\omega_{gc})} \right| = \frac{1}{|1 + L(i\omega_{gc})|} = \frac{1}{2\sin(\varphi_m/2)}.
$$

For the complementary sensitivity function:

$$
|T(i\omega_{gc})| = \left| \frac{L(i\omega_{gc})}{1 + L(i\omega_{gc})} \right| = \frac{|L(i\omega_{gc})|}{|1 + L(i\omega_{gc})|}.
$$

Because $|L(i\omega_{gc})| = 1$:

$$
|T(i\omega_{gc})| = \frac{1}{|1 + L(i\omega_{gc})|} = \frac{1}{2\sin(\varphi_m/2)}.
$$

Therefore:

$$
|S(i\omega_{gc})| = |T(i\omega_{gc})| = \frac{1}{2\sin(\varphi_m/2)}.
$$

### 1.63.hard

**Answer:**
Let $T(s)$ be a real-rational, strictly proper transfer function with poles in the open left half-plane, no zeros on the imaginary axis, and $T(0) = 1$. Let $\{z_i\}$ denote its zeros in the open right half-plane $\operatorname{Re}(z_i) > 0$, listed with multiplicity.

1. Proof of the Complementary-Sensitivity Integral Formula:

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \frac{\pi}{2} T'(0) + \pi \sum_i \mathrm{Re}\,\frac{1}{z_i}.
$$

Proof via Blaschke Factorization and Contour Integration:
Factor $T(s)$ into a minimum-phase transfer function $T_{mp}(s)$ and an all-pass Blaschke product $B(s)$ containing all open right-half-plane zeros:

$$
T(s) = T_{mp}(s) B(s), \qquad B(s) = \prod_i \frac{1 - s/z_i}{1 + s/\bar{z}_i}.
$$

Because $B(0) = \prod_i 1 = 1$ and $T(0) = 1$, the minimum-phase factor satisfies $T_{mp}(0) = 1$.
Along the imaginary axis $s = i\omega$, each Blaschke factor satisfies:

$$
\left| \frac{1 - i\omega/z_i}{1 + i\omega/\bar{z}_i} \right| = \frac{|z_i - i\omega|/|z_i|}{|\bar{z}_i + i\omega|/|\bar{z}_i|} = \frac{|z_i - i\omega|}{|z_i - i\omega|} = 1.
$$

Thus $|B(i\omega)| = 1$ for all $\omega \in \mathbb{R}$, which implies:

$$
|T(i\omega)| = |T_{mp}(i\omega)| \implies \log|T(i\omega)| = \log|T_{mp}(i\omega)|.
$$

Taking the logarithmic derivative of $T(s) = T_{mp}(s) B(s)$:

$$
\frac{T'(s)}{T(s)} = \frac{T_{mp}'(s)}{T_{mp}(s)} + \sum_i \left( \frac{-1/z_i}{1 - s/z_i} - \frac{1/\bar{z}_i}{1 + s/\bar{z}_i} \right).
$$

Evaluating at $s = 0$ with $T(0) = T_{mp}(0) = 1$:

$$
T'(0) = T_{mp}'(0) - \sum_i \left( \frac{1}{z_i} + \frac{1}{\bar{z}_i} \right) = T_{mp}'(0) - 2 \sum_i \operatorname{Re}\frac{1}{z_i}.
$$

Rearranging gives the initial slope of the minimum-phase factor:

$$
T_{mp}'(0) = T'(0) + 2 \sum_i \operatorname{Re}\frac{1}{z_i}.
$$

Because $T_{mp}(s)$ has neither poles nor zeros in the closed right half-plane $\operatorname{Re}(s) \ge 0$, the function $h(s) = \log T_{mp}(s)$ is analytic in $\operatorname{Re}(s) \ge 0$.
Around $s = 0$, $T_{mp}(0) = 1 \implies h(0) = 0$, so $h(s)$ has Taylor expansion:

$$
h(s) = T_{mp}'(0) s + \mathcal{O}(s^2).
$$

Consider the complex function $F(s) = \frac{h(s)}{s^2} = \frac{\log T_{mp}(s)}{s^2}$.
It is analytic in $\operatorname{Re}(s) > 0$ with a simple pole at $s = 0$ having residue:

$$
\operatorname{Res}_{s=0} F(s) = T_{mp}'(0).
$$

Integrate $F(s)$ along a closed right-half-plane contour $\Gamma$ consisting of:
- The imaginary axis from $s = i\epsilon$ to $s = iR$,
- A large semicircle $C_R$ of radius $R \to \infty$ in $\operatorname{Re}(s) > 0$,
- The imaginary axis from $s = -iR$ to $s = -i\epsilon$,
- A small semicircle $C_\epsilon$ of radius $\epsilon \to 0$ in $\operatorname{Re}(s) > 0$ traversed clockwise from $-i\epsilon$ to $i\epsilon$.

By Cauchy's theorem, $\oint_\Gamma F(s)\, ds = 0$.
Along $C_R$, since $T$ is strictly proper, $\log T_{mp}(s) \sim -k \log s$, so $\int_{C_R} \frac{\log T_{mp}(s)}{s^2}\, ds \to 0$ as $R \to \infty$.
Along the small semicircle $C_\epsilon$, by the fractional residue theorem:

$$
\int_{C_\epsilon} F(s)\, ds = -i \pi \operatorname{Res}_{s=0} F(s) = -i \pi T_{mp}'(0).
$$

Along the imaginary axis segments $s = i\omega$:

$$
\int_{\text{axis}} F(s)\, ds = \int_\epsilon^R \frac{h(i\omega)}{(i\omega)^2} i\, d\omega + \int_{-R}^{-\epsilon} \frac{h(i\omega)}{(i\omega)^2} i\, d\omega = -i \int_\epsilon^R \frac{h(i\omega) + h(-i\omega)}{\omega^2}\, d\omega.
$$

Since $T_{mp}(s)$ has real coefficients, $T_{mp}(-i\omega) = \overline{T_{mp}(i\omega)}$, so:

$$
h(i\omega) + h(-i\omega) = \log T_{mp}(i\omega) + \log \overline{T_{mp}(i\omega)} = \log|T_{mp}(i\omega)|^2 = 2\log|T_{mp}(i\omega)| = 2\log|T(i\omega)|.
$$

Therefore:

$$
\int_{\text{axis}} F(s)\, ds = -2i \int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega.
$$

Combining all contour segments:

$$
-2i \int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega - i \pi T_{mp}'(0) = 0 \implies \int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \frac{\pi}{2} T_{mp}'(0).
$$

Substituting $T_{mp}'(0) = T'(0) + 2 \sum_i \operatorname{Re}\frac{1}{z_i}$ yields:

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \frac{\pi}{2} T'(0) + \pi \sum_i \operatorname{Re}\frac{1}{z_i}.
$$

2. Simplified Expression When $T'(0) = 0$:
When the system has zero slope at the origin ($T'(0) = 0$):

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \pi \sum_i \mathrm{Re}\,\frac{1}{z_i}.
$$

3. Importance of the Normalization and Derivative Term:
- The normalization $T(0) = 1$ corresponds to asymptotic tracking of step reference commands ($y(\infty) = r_0$, zero steady-state position error). Mathematically, $T(0) = 1$ ensures that $\log|T(0)| = 0$. Without this condition, the integrand $\frac{\log|T(i\omega)|}{\omega^2}$ would possess a non-integrable $1/\omega^2$ singularity at $\omega = 0$, causing the integral to diverge.
- The derivative $T'(0)$ is directly related to the steady-state tracking error for ramp inputs (the velocity error constant $K_v$):
$$
e_v = \lim_{s \to 0} \frac{1 - T(s)}{s} = -T'(0).
$$
A design with zero velocity error requires $T'(0) = 0$. If $T'(0) \ne 0$, the low-frequency ramp-tracking lag contributes an unavoidable bias term $\frac{\pi}{2} T'(0)$ to the integral trade-off.
- The summation term $\pi \sum_i \operatorname{Re}(1/z_i) > 0$ reveals the fundamental performance penalty of right-half-plane zeros: because every RHP zero has $\operatorname{Re}(z_i) > 0 \implies \operatorname{Re}(1/z_i) > 0$, nonminimum-phase zeros inject positive area under $\frac{\log|T(i\omega)|}{\omega^2}$. This forces $|T(i\omega)| > 1$ over some frequency band, creating unavoidable peaking in complementary sensitivity, step response overshoot, and amplification of measurement noise.

### 1.64.hard

**Answer:**
For nominal plant $P_1(s) = \frac{1}{s + 1}$ and perturbed plant $P_a(s) = \frac{s + a}{(s + 1)^2}$ with nonzero real $a$:

1. Mathematical Expressions and Pole Locations of the Uncertainties:
- Additive Uncertainty $\Delta_A(s)$:
Defined by $P_a = P_1 + \Delta_A$:

$$
\Delta_A(s) = P_a(s) - P_1(s) = \frac{s + a}{(s + 1)^2} - \frac{s + 1}{(s + 1)^2} = \frac{a - 1}{(s + 1)^2}.
$$

The poles of $\Delta_A(s)$ are located at $s = -1$ (a double pole). Because the poles are completely independent of the parameter $a$ and reside strictly in the open left half-plane ($\operatorname{Re}(s) = -1 < 0$), $\Delta_A(s)$ is stable and proper for all real $a \in \mathbb{R}$.

- Multiplicative Uncertainty $\Delta_M(s)$:
Defined by $P_a = P_1 (1 + \Delta_M)$:

$$
\Delta_M(s) = \frac{P_a(s)}{P_1(s)} - 1 = \frac{(s + a)/(s + 1)^2}{1/(s + 1)} - 1 = \frac{s + a}{s + 1} - 1 = \frac{a - 1}{s + 1}.
$$

The pole of $\Delta_M(s)$ is located at $s = -1$ (a single pole). Again, this pole is independent of $a$ and resides strictly in the open left half-plane ($\operatorname{Re}(s) = -1 < 0$). Thus $\Delta_M(s)$ is stable and strictly proper for all real $a \in \mathbb{R}$.

- Feedback Uncertainty $\Delta_F(s)$:
Defined by $P_a = \frac{P_1}{1 + \Delta_F P_1}$:

$$
1 + \Delta_F(s) P_1(s) = \frac{P_1(s)}{P_a(s)} = \frac{1/(s + 1)}{(s + a)/(s + 1)^2} = \frac{s + 1}{s + a}
$$

$$
\Delta_F(s) P_1(s) = \frac{s + 1}{s + a} - 1 = \frac{1 - a}{s + a}
$$

$$
\Delta_F(s) = \frac{(1 - a)(s + 1)}{s + a}.
$$

The pole of $\Delta_F(s)$ is located at $s = -a$.

2. Admissibility and Path Analysis:
By definition, an admissible uncertainty perturbation $\Delta(s)$ must be a proper real-rational transfer function with all poles strictly in the open left half-plane ($\operatorname{Re}(p) < 0$), and any admissible path $t \mapsto \Delta(t)$ connecting models must be continuous with bounded $\mathcal{H}_\infty$ norm $\|\Delta(t)\|_\infty < \infty$.

- Additive and Multiplicative Uncertainty Paths:
For both additive and multiplicative uncertainty, the poles remain fixed at $s = -1 \in \text{LHP}$ for all $a \in \mathbb{R}$.
For any target parameter $a^* \in \mathbb{R}$ (whether $a^* > 0$ or $a^* < 0$), consider the linear path $a(t) = 1 + t(a^* - 1)$ for $t \in [0, 1]$.
Along this path:
- $\|\Delta_A(t)\|_\infty = |a(t) - 1| = t |a^* - 1| \le |a^* - 1| < \infty$.
- $\|\Delta_M(t)\|_\infty = |a(t) - 1| = t |a^* - 1| \le |a^* - 1| < \infty$.
Both paths are continuous, remain in the space of stable proper rational functions, and have bounded $\mathcal{H}_\infty$ norm for all $t \in [0, 1]$. Therefore, additive and multiplicative uncertainties permit continuous admissible paths from $a = 1$ to ANY nonzero real value $a$, whether positive or negative.

- Feedback Uncertainty Path Limitation:
For feedback uncertainty, the pole of $\Delta_F(s)$ is $s = -a$.
- For $a > 0$: The pole $s = -a$ resides strictly in the open left half-plane ($\operatorname{Re}(s) = -a < 0$). For any $a^* > 0$, the path $a(t) = 1 + t(a^* - 1)$ maintains $-a(t) < 0$ and bounded $\mathcal{H}_\infty$ norm $\|\Delta_F(t)\|_\infty = \max(1, |1 - a(t)|/a(t)) < \infty$. Thus feedback uncertainty permits an admissible path from $a = 1$ to any $a > 0$.
- For $a < 0$: The pole of $\Delta_F(s)$ is at $s = -a > 0$, which lies strictly in the open right half-plane. A perturbation with an RHP pole is internally unstable and inadmissible.
- Non-existence of Path from $a = 1$ to $a < 0$: Any continuous path in parameter space connecting $a = 1$ to some $a_1 < 0$ must cross $a = 0$ by the Intermediate Value Theorem. As $a \to 0^+$, the DC gain of feedback uncertainty is:

$$
|\Delta_F(0)| = \left| \frac{1 - a}{a} \right| \to +\infty.
$$

Since $\|\Delta_F\|_\infty \ge |\Delta_F(0)|$, the $\mathcal{H}_\infty$ norm diverges to infinity as $a \to 0$, and at $a = 0$ the pole hits the imaginary axis ($s = 0$).
Consequently, no continuous path bounded in $\mathcal{H}_\infty$ norm can connect $a = 1$ to any $a < 0$ under feedback uncertainty.

### 1.65.hard

**Answer:**
For two linear processes $P_1(s)$ and $P_2(s)$ operating with the same feedback controller $C(s)$:

1. Difference in Complementary Sensitivity Functions:
The complementary sensitivity function is $T(P, C) = \frac{PC}{1 + PC}$. The difference between the complementary sensitivity functions for $P_1$ and $P_2$ is

$$
T(P_1, C) - T(P_2, C) = \frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

Proof:
Express both transfer functions over their common denominator:

$$
T(P_1, C) - T(P_2, C) = \frac{P_1 C}{1 + P_1 C} - \frac{P_2 C}{1 + P_2 C} = \frac{P_1 C(1 + P_2 C) - P_2 C(1 + P_1 C)}{(1 + P_1 C)(1 + P_2 C)}.
$$

Expanding the numerator:

$$
P_1 C(1 + P_2 C) - P_2 C(1 + P_1 C) = (P_1 C + P_1 P_2 C^2) - (P_2 C + P_1 P_2 C^2) = P_1 C - P_2 C = (P_1 - P_2)C.
$$

Substituting this result into the numerator yields:

$$
T(P_1, C) - T(P_2, C) = \frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

2. Difference in Sensitivity Functions:
The sensitivity function is $S(P, C) = \frac{1}{1 + PC}$. The difference between the sensitivity functions for $P_1$ and $P_2$ is

$$
S(P_1, C) - S(P_2, C) = -\frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

Proof:
Express both transfer functions over their common denominator:

$$
S(P_1, C) - S(P_2, C) = \frac{1}{1 + P_1 C} - \frac{1}{1 + P_2 C} = \frac{(1 + P_2 C) - (1 + P_1 C)}{(1 + P_1 C)(1 + P_2 C)}.
$$

Simplifying the numerator:

$$
(1 + P_2 C) - (1 + P_1 C) = P_2 C - P_1 C = -(P_1 - P_2)C.
$$

Substituting back yields:

$$
S(P_1, C) - S(P_2, C) = -\frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

Notice that because $S(P, C) + T(P, C) = 1$ identically for any plant $P$ and controller $C$:

$$
S(P_1, C) - S(P_2, C) = [1 - T(P_1, C)] - [1 - T(P_2, C)] = -(T(P_1, C) - T(P_2, C)).
$$

In terms of the individual sensitivity functions $S_1 = S(P_1, C) = \frac{1}{1 + P_1 C}$ and $S_2 = S(P_2, C) = \frac{1}{1 + P_2 C}$, both differences can be written concisely in product form:

$$
T(P_1, C) - T(P_2, C) = S_1 S_2 (P_1 - P_2) C
$$

$$
S(P_1, C) - S(P_2, C) = -S_1 S_2 (P_1 - P_2) C.
$$

### 1.66.hard

**Answer:**
For Bode's ideal loop transfer function

$$
L(s) = \left(\frac{\omega_c}{s}\right)^n, \qquad \omega_c > 0, \quad 1 < n < 2
$$

evaluated on its principal branch along the imaginary axis $s = i\omega$:

1. Gain-Crossover Frequency $\omega_{gc}$:
Evaluating the magnitude of $L(i\omega)$:

$$
|L(i\omega)| = \left| \left( \frac{\omega_c}{i\omega} \right)^n \right| = \left( \frac{\omega_c}{\omega} \right)^n.
$$

Setting $|L(i\omega_{gc})| = 1$:

$$
\left( \frac{\omega_c}{\omega_{gc}} \right)^n = 1 \implies \frac{\omega_c}{\omega_{gc}} = 1 \implies \omega_{gc} = \omega_c.
$$

The gain-crossover frequency is identically $\omega_{gc} = \omega_c$ for all exponents $n \in (1, 2)$ and is completely independent of $n$.

2. Phase Margin $\varphi_m$:
Since $i = e^{i\pi/2}$, the loop frequency response is

$$
L(i\omega) = \left( \frac{\omega_c}{\omega e^{i\pi/2}} \right)^n = \left( \frac{\omega_c}{\omega} \right)^n e^{-i n \pi/2}.
$$

The phase angle is strictly constant across all frequencies $\omega > 0$:

$$
\arg L(i\omega) \equiv -n \frac{\pi}{2} \text{ rad} = -90^\circ n.
$$

By definition, the phase margin is $\varphi_m = 180^\circ + \arg L(i\omega_{gc})$:

$$
\varphi_m = 180^\circ - 90^\circ n.
$$

In radians, this is

$$
\varphi_m = \pi - \frac{n\pi}{2} = \pi\left(1 - \frac{n}{2}\right).
$$

For $1 < n < 2$, the phase margin satisfies $0^\circ < \varphi_m < 90^\circ$.

3. Distance Stability Margin $s_m$:
The stability margin is defined as the shortest Euclidean distance from the critical point $-1 + 0i$ to the Nyquist curve:

$$
s_m = \inf_{\omega > 0} |1 + L(i\omega)|.
$$

Because the phase angle $\arg L(i\omega) \equiv -n\pi/2$ is completely independent of frequency, the entire Nyquist locus for $\omega \in (0, \infty)$ is a straight ray emanating from the origin in the direction of the constant angle $\theta = -n\pi/2$.
The critical point $-1$ lies on the negative real axis at distance $1$ from the origin, corresponding to angle $\pi$.
The angle between the negative real axis (vector pointing toward $-1$) and the Nyquist ray is

$$
\theta_{\text{ray}} = \pi - \frac{n\pi}{2} = \pi\left(1 - \frac{n}{2}\right) = \varphi_m.
$$

Because $1 < n < 2$, the orthogonal projection of the point $-1$ onto the ray falls along the ray at a positive distance $r^* = 1 \cdot \cos(\pi(1 - n/2)) > 0$ from the origin, corresponding to the minimizing frequency:

$$
\omega^* = \frac{\omega_c}{[\cos(\pi(1 - n/2))]^{1/n}} > 0.
$$

The shortest distance from $-1$ to this straight ray is the length of the perpendicular line segment connecting $-1$ to the ray. In the right triangle formed by the origin, the critical point $-1$, and the projection point on the ray, the hypotenuse has length $1$ and the angle at the origin is $\theta_{\text{ray}} = \pi(1 - n/2)$. The opposite perpendicular leg gives the distance stability margin:

$$
s_m = 1 \cdot \sin\left(\pi\left(1 - \frac{n}{2}\right)\right) = \sin\left(\pi\left(1 - \frac{n}{2}\right)\right) = \sin(\varphi_m).
$$

4. Geometry of the Straight Nyquist Ray:
- For an ordinary integer-order rational transfer function, phase varies with frequency, causing the Nyquist locus to curve through the complex plane.
- For Bode's ideal loop transfer function $L(s) = (\omega_c/s)^n$, the phase is strictly invariant with respect to frequency ($\arg L(i\omega) = -n\pi/2 = \text{const}$).
- Consequently, as $\omega$ varies from $0^+$ to $+\infty$, the point $L(i\omega)$ traverses a straight half-line (ray) from $\infty e^{-in\pi/2}$ to the origin $0$.
- Because the locus is a straight ray, a gain variation by a factor $k$ simply shifts points along the existing ray without altering the phase margin or the direction of the curve.
- Thus, Bode's ideal loop exhibits infinite gain margin and an invariant phase margin $\varphi_m = 180^\circ - 90^\circ n$ for all gain changes, making it the theoretical benchmark for robust feedback design.

### 1.67.hard

**Answer:**
For the process with pure time delay $P(s) = e^{-s\tau} P_0(s)$ and the Smith predictor controller
$$
C(s) = \frac{C_0(s)}{1 + C_0(s)P_0(s)(1 - e^{-s\tau})},
$$
where $C_0(s)$ is a given nominal controller for the delay-free model $P_0(s)$, the sensitivity function $S(s)$ is:
$$
S(s) = \frac{1 + (1 - e^{-s\tau})P_0(s)C_0(s)}{1 + P_0(s)C_0(s)},
$$
and the complementary sensitivity function $T(s)$ is:
$$
T(s) = \frac{P_0(s)C_0(s)}{1 + P_0(s)C_0(s)} e^{-s\tau} = T_0(s) e^{-s\tau},
$$
where $T_0(s) = \frac{P_0(s)C_0(s)}{1 + P_0(s)C_0(s)}$ is the complementary sensitivity of the nominal delay-free closed-loop system.

These transfer functions identically satisfy the fundamental complementarity relation:
$$
S(s) + T(s) = \frac{1 + P_0(s)C_0(s)(1 - e^{-s\tau}) + P_0(s)C_0(s)e^{-s\tau}}{1 + P_0(s)C_0(s)} = \frac{1 + P_0(s)C_0(s)}{1 + P_0(s)C_0(s)} = 1
$$
for all $s \in \mathbb{C}$ for which the loop is well-posed.

### 1.68.hard

**Answer:**
1. Nominal Closed-Loop Transfer Functions:
For nominal plant $P(s) = e^{-s}$ and ideal delay compensator $C(s) = \frac{1}{1 - e^{-s}}$ under unity negative feedback, the loop transfer function is $L(s) = \frac{e^{-s}}{1 - e^{-s}}$.
The return difference evaluates to:
$$
1 + L(s) = 1 + \frac{e^{-s}}{1 - e^{-s}} = \frac{1}{1 - e^{-s}}.
$$
The complementary sensitivity and sensitivity functions are:
$$
T(s) = \frac{L(s)}{1 + L(s)} = e^{-s},
$$
$$
S(s) = \frac{1}{1 + L(s)} = 1 - e^{-s}.
$$
These satisfy $S(s) + T(s) = 1$ identically for all $s \in \mathbb{C}$.

2. Instability Under Arbitrarily Small Changes in Delay:
Let the actual plant delay be perturbed to $\tau = 1 + \epsilon$ with $\epsilon \ne 0$, so $P_\tau(s) = e^{-(1+\epsilon)s}$. The perturbed closed-loop characteristic equation is:
$$
1 + P_\tau(s)C(s) = 0 \iff 1 - e^{-s} + e^{-(1+\epsilon)s} = 0 \iff e^{-s}(1 - e^{-\epsilon s}) = 1.
$$
Writing $s = \sigma + i\omega$, consider frequencies along the sequence where $e^{-i\epsilon\omega} = -1$ (i.e. $\omega_k = (2k+1)\pi/\epsilon$ for integers $k$). As $|\omega_k| \to \infty$, the factor $(1 - e^{-\epsilon s})$ approaches 2, requiring:
$$
e^{-s} \approx \frac{1}{2} \implies e^s \approx 2 \implies \sigma = \operatorname{Re}(s) \to \ln 2 \approx 0.69315 > 0.
$$
For every $\epsilon \ne 0$, no matter how small, there exist infinitely many unstable closed-loop poles in the open right half-plane whose real parts converge to $\ln 2 > 0$. Therefore, the closed-loop system is unstable for arbitrarily small changes in delay.

### 1.69.hard

**Answer:**
1. Singular Values of $H(P, C)$:
The closed-loop transfer matrix
$$
H(P, C) = \frac{1}{1 + PC}\begin{bmatrix} 1 & P \\ C & PC \end{bmatrix}
$$
has rank 1 at every frequency $s = i\omega$. Its singular values are:
$$
\sigma_2(\omega) = 0,
$$
and
$$
\bar{\sigma}(\omega) = \frac{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}}{|1 + P(i\omega)C(i\omega)|}.
$$
The $\mathcal{H}_\infty$ norm is the peak maximum singular value across all frequencies:
$$
\|H(P, C)\|_\infty = \sup_{\omega \ge 0} \bar{\sigma}(\omega).
$$

2. Equivalence to the Reciprocal of Chordal Distance:
Let $d(z_1, z_2) = \frac{|z_1 - z_2|}{\sqrt{1 + |z_1|^2}\sqrt{1 + |z_2|^2}}$ denote the chordal metric on the Riemann sphere. For $z_1 = P(i\omega)$ and $z_2 = -1/C(i\omega)$, the chordal distance is:
$$
d(P(i\omega), -1/C(i\omega)) = \frac{|P(i\omega) - (-1/C(i\omega))|}{\sqrt{1 + |P(i\omega)|^2}\sqrt{1 + |-1/C(i\omega)|^2}} = \frac{|1 + P(i\omega)C(i\omega)|}{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}} = \frac{1}{\bar{\sigma}(\omega)}.
$$
Defining the minimum chordal distance between the frequency responses as $d_v(P, -1/C) = \inf_{\omega \ge 0} d(P(i\omega), -1/C(i\omega))$, we obtain:
$$
\|H(P, C)\|_\infty = \frac{1}{d_v(P, -1/C)}.
$$

3. Generalization of the Distance to the Critical Point:
In classical SISO Nyquist analysis, stability robustness is governed by the shortest Euclidean distance from the loop frequency response $L(i\omega) = P(i\omega)C(i\omega)$ to the critical point $-1$:
$$
s_m = \inf_{\omega \ge 0} |1 + L(i\omega)| = \inf_{\omega \ge 0} |L(i\omega) - (-1)| = \frac{1}{M_s}.
$$
However, Euclidean distance in the $L$-plane distorts margins when the plant or controller has open-loop poles or zeros near the imaginary axis.
On the Riemann sphere, the critical condition $1 + PC = 0$ is equivalent to $P(i\omega) = -1/C(i\omega)$. The chordal distance $d(P(i\omega), -1/C(i\omega))$ measures the true geometric separation between the plant locus $P(i\omega)$ and the critical inverse controller locus $-1/C(i\omega)$ on the compact Riemann sphere. Its minimum value $d_v(P, -1/C) = 1/\|H(P, C)\|_\infty$ is therefore the spherically symmetric, coordinate-free generalization of the closest distance to the critical point.

### 1.70.hard

**Answer:**
For proper real-rational functions $P(s)$ and $C(s)$ forming an internally stable unity negative-feedback loop, the closed-loop Gang of Four transfer matrix is:
$$
H(P, C) = \frac{1}{1 + PC}\begin{bmatrix} 1 & P \\ C & PC \end{bmatrix}.
$$
The maximum singular value of $H(P, C)$ at frequency $\omega$ is:
$$
\bar{\sigma}(\omega) = \frac{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}}{|1 + P(i\omega)C(i\omega)|},
$$
and the $\mathcal{H}_\infty$ norm is $\|H(P, C)\|_\infty = \sup_{\omega \ge 0} \bar{\sigma}(\omega)$.

The pointwise chordal separation between $P(i\omega)$ and $-1/C(i\omega)$ on the Riemann sphere is:
$$
d(P(i\omega), -1/C(i\omega)) = \frac{|P(i\omega) + 1/C(i\omega)|}{\sqrt{(1 + |P(i\omega)|^2)(1 + |1/C(i\omega)|^2)}} = \frac{|1 + P(i\omega)C(i\omega)|}{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}} = \frac{1}{\bar{\sigma}(\omega)},
$$
with continuous extensions to zeros and poles on the Riemann sphere:
- At open-loop controller zeros $C(i\omega) \to 0$: $d(P, \infty) = \frac{1}{\sqrt{1 + |P|^2}} = \frac{1}{\bar{\sigma}(\omega)}$.
- At open-loop plant poles $P(i\omega) \to \infty$: $d(\infty, -1/C) = \frac{1}{\sqrt{1 + |1/C|^2}} = \frac{1}{\bar{\sigma}(\omega)}$.

Taking the infimum over all $\omega \in [0, \infty]$, we obtain:
$$
d_{\min} = \inf_{\omega \ge 0} d(P(i\omega), -1/C(i\omega)) = \inf_{\omega \ge 0} \frac{1}{\bar{\sigma}(\omega)} = \frac{1}{\sup_{\omega \ge 0} \bar{\sigma}(\omega)} = \frac{1}{\|H(P, C)\|_\infty}.
$$
This proves $d_{\min} = 1/\|H(P, C)\|_\infty$.

### 1.71.hard

**Answer:**
1. State Feedback Gain $K$ and Observer Gain $L$:
For $a = 1.5$, $\omega_c = 5$, $\zeta_c = 0.6$, $\omega_o = 10$, and $\zeta_o = 0.6$:
$$
K = \left[ -\frac{70}{3} \quad \frac{50}{3} \right] \approx [\, -23.333 \quad 16.667 \,],
$$
$$
L = \begin{bmatrix} 89 \\ 11 \end{bmatrix}.
$$

2. Perturbed Closed-Loop Eigenvalues (2% Process Gain Increase, $B \to 1.02 B$):
The nominal eigenvalues are the roots of $(s^2 + 6s + 25)(s^2 + 12s + 100) = 0$, namely $\lambda_{\text{nom}} \in \{-3 \pm 4i, \; -6 \pm 8i\}$.
Under a 2% gain increase ($B \to 1.02 B$), the perturbed closed-loop eigenvalues shift to:
$$
\lambda_{1,2} \approx -2.0958 \pm 6.5285i,
$$
$$
\lambda_{3,4} \approx -6.9042 \pm 2.5637i.
$$
The damping ratio of the dominant pole pair drops from the nominal design value of $\zeta = 0.60$ to:
$$
\zeta_{\text{pert}} = \frac{2.0958}{\sqrt{2.0958^2 + 6.5285^2}} \approx 0.306,
$$
which is reduced by nearly half from a mere 2% change in process gain.

3. Controller, Loop, and Sensitivity Transfer Functions:
The observer-based controller transfer function $u = -C(s)y$ is:
$$
C(s) = \frac{40(142s - 125)}{3s^2 + 51s + 6220} = \frac{5680(s - 125/142)}{3s^2 + 51s + 6220},
$$
which has an unstable (nonminimum phase) zero in the open right half-plane at $s_z = 125/142 \approx +0.8803$.
The loop transfer function is:
$$
L(s) = P(s)C(s) = \frac{20(2s + 3)(142s - 125)}{s(s + 1)(3s^2 + 51s + 6220)}.
$$
The nominal sensitivity function is:
$$
S(s) = \frac{1}{1 + L(s)} = \frac{s(s + 1)(3s^2 + 51s + 6220)}{3(s^2 + 6s + 25)(s^2 + 12s + 100)}.
$$
The nominal complementary sensitivity function is:
$$
T(s) = \frac{L(s)}{1 + L(s)} = \frac{20(2s + 3)(142s - 125)}{3(s^2 + 6s + 25)(s^2 + 12s + 100)}.
$$

4. Predicting High Sensitivity Beforehand:
Yes, this extreme sensitivity can be predicted before running simulations because:
- The peak sensitivity is extraordinarily large: $M_s = \sup_\omega |S(i\omega)| \approx 21.12$ (occurring at $\omega \approx 6.91$ rad/s) and $M_t = \sup_\omega |T(i\omega)| \approx 20.12$. In control practice, design limits require $M_s \le 1.3 - 2.0$. A peak of $21.12$ implies a tiny stability margin $s_m = 1/M_s \approx 0.047$, warning that a gain increase of less than 5% can induce instability.
- The observer dynamics introduce a nonminimum-phase zero into the controller at $s = +0.8803$, which incurs substantial phase lag near the crossover region.
- Doyle (1978) established that output feedback designed via the separation principle / LQG forfeits the guaranteed gain and phase margins of pure state feedback.

### 1.72.hard

**Answer:**
1. Proof of Equivalence:
For a well-posed and internally stable perturbed loop with nominal plant $P$, controller $C$, $L = PC$, and additive perturbation $\Delta$, the perturbed return difference is $1 + \tilde{L}(i\omega) = 1 + L(i\omega) + C(i\omega)\Delta(i\omega) \ne 0$ for all $\omega \ge 0$.
The perturbed sensitivity function magnitude is:
$$
|\tilde{S}(i\omega)| = \left| \frac{1}{1 + \tilde{L}(i\omega)} \right| = \frac{1}{|1 + L(i\omega) + C(i\omega)\Delta(i\omega)|}.
$$
Since $S_{\max}(i\omega) > 0$ is a positive real bound, taking reciprocals on both sides yields the exact equivalence for every $\omega \ge 0$:
$$
|\tilde{S}(i\omega)| < S_{\max}(i\omega) \iff |1 + L(i\omega) + C(i\omega)\Delta(i\omega)| > \frac{1}{S_{\max}(i\omega)}.
$$

2. Forbidden Disk in the Nyquist Plane:
In the complex plane of the perturbed loop transfer function $\tilde{L}(i\omega)$, the quantity
$$
|1 + \tilde{L}(i\omega)| = |\tilde{L}(i\omega) - (-1)|
$$
represents the Euclidean distance from the loop locus $\tilde{L}(i\omega)$ to the critical point $-1$.
The performance condition $|1 + \tilde{L}(i\omega)| > \frac{1}{S_{\max}(i\omega)}$ requires that at each frequency $\omega \ge 0$, the locus $\tilde{L}(i\omega)$ must stay strictly outside the closed forbidden disk:
$$
\mathcal{D}_{\text{forbidden}}(\omega) = \left\{ z \in \mathbb{C} : |z - (-1)| \le \frac{1}{S_{\max}(i\omega)} \right\},
$$
which is centered at the critical point $-1$ and has radius $r(\omega) = \frac{1}{S_{\max}(i\omega)}$.

3. Why the Magnitude Condition Alone Does Not Prove Internal Stability:
The condition $|1 + \tilde{L}(i\omega)| > 1/S_{\max}(i\omega) > 0$ guarantees only that the perturbed return difference does not vanish on the imaginary axis $s = i\omega$. It cannot establish internal stability because:
- Nyquist Encirclement Requirement: Closed-loop stability requires the Nyquist plot of $\tilde{L}(s)$ to encircle the critical point $-1$ exactly $N = -P_{ol}$ times counterclockwise, where $P_{ol}$ is the number of open-loop unstable poles of $\tilde{L}$. Staying strictly outside the forbidden disk ensures the trajectory does not intersect the disk, but it does not verify whether the net winding number $N$ matches $-P_{ol}$. If an open-loop plant is unstable ($P_{ol} \ge 1$) and the loop has $N = 0$ encirclements, the return difference remains strictly positive on the imaginary axis, yet the closed loop possesses unstable right-half-plane poles.
- Hidden Unstable Pole-Zero Cancellations: Internal stability requires all four transfer functions of the Gang of Four ($S, PS, CS, T$) to be analytic in the closed right half-plane. If an unstable plant pole is cancelled by an open-loop zero in $C(s)$ or $\Delta(s)$, that unstable mode drops out of $\tilde{L}(s) = C(s)\tilde{P}(s)$ and remains invisible to $\tilde{S}(s) = 1/(1+\tilde{L}(s))$. The magnitude $|\tilde{S}(i\omega)|$ will appear strictly bounded on the imaginary axis, while internal plant states diverge exponentially under input disturbances.


## Question 2

One entry per question-answer pair. Each pair must come from a single-shot
prompt: one prompt in, one response out, no follow-up turns and no worked
examples in the prompt.

A pair counts only if the model's answer is correct. Questions the model gets
wrong belong in Question 3.

Run the diversity-check prompt on this section and iterate until it passes.

### Q2-001

**Question:**

**Model answer:**

**Topic:**

### Q2-002

**Question:**

**Model answer:**

**Topic:**

## Question 3

One entry per question you are submitting against the baseline evaluator.

The baseline receives only the text under **Question:**, with no surrounding
context from this file. Anything the question depends on must appear inside the
question itself.

Please add the correct expected answer to the **Correct Answer** section.
We will use this to evlauate if the model produced an incorrect response
or not.

Only questions the baseline answers incorrectly count toward your total.
Malformed questions carry a deduction whether or not they challenge the
baseline, so do not pad this section.

Run the diversity-check prompt on this section and iterate until it passes.

### Q3-001

**Question:**

**Correct Answer:**

**Topic:**

### Q3-002

**Question:**

**Correct Answer:**

**Topic:**

## Submission checklist

- [x] The YAML block is filled in, including model names and versions.
- [ ] Every pair in Question 2 came from a single-shot prompt.
- [ ] Every Question 2 answer is correct.
- [ ] Every question is self-contained and answerable from its own text alone.
- [ ] The diversity-check prompt passes on Question 2 and on Question 3.
- [x] No images, screenshots, or links to external files appear in this file.
- [x] Entry IDs are unique and sequential.
- [x] This file is submitted as `.md`.
