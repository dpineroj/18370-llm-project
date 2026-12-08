**Answer:** $S = \{0,\ 10\}$ rad/s, and $\omega_d \approx 16.59$ rad/s.

**Where the unit circle lands.** Put $z = e^{j\omega T}$. Then
$$\frac{z-1}{z+1} = j\tan\!\left(\frac{\omega T}{2}\right),$$
so the substitution gives $s = j\,c\tan(\omega T/2)$.

**Constants.** With $T = 0.1$, $\omega T/2 = 0.05\,\omega$ and $c = 10/\tan(0.5)$.

### (a) Exactly matched frequencies

For $0 \le \omega < \pi/T$, a frequency is matched when $c\tan(0.05\,\omega) = \omega$.

For $\omega > 0$, divide both sides by $0.05\,\omega$. With $x = 0.05\,\omega$, the condition becomes
$$\frac{\tan x}{x} = \frac{\tan 0.5}{0.5}.$$
The function $\tan x / x$ is strictly increasing on $(0, \pi/2)$. So $x = 0.5$ is the only solution, which gives $\omega = 10$ rad/s.

Endpoints:
- **$\omega = 0$:** $z = 1$ maps to $s = 0 = j\cdot 0$. This is matched, so $0 \in S$.
- **$\omega = \pi/T$:** $z = -1$ maps to $s = \infty$, which does not count as $j\omega$. So $\pi/T \notin S$.

$$S = \{0,\ 10\}\ \text{rad/s}$$

### (b) Location of the discrete notch

The notch zero falls where $c\tan(\omega_d T/2) = 20$. That gives
$$\tan(0.05\,\omega_d) = 2\tan(0.5) = 1.0926050.$$
Taking the arctangent, $0.05\,\omega_d = \arctan(1.0926050) = 0.829623$.

$$\omega_d \approx 16.59\ \text{rad/s}$$

The notch is warped downward from 20 rad/s, because exact matching holds only at 10 rad/s (and at 0).
