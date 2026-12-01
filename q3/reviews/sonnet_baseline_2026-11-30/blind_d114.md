# Blind second-model solve: q3 d114

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $G(s)=\dfrac{1}{(s+0.5)(s+5)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.1$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.
````

## Response

**Zero: z ≈ −0.8327**

**Approach.** Use the zero-order-hold equivalent G(z) = (1 − z⁻¹)·𝒵{G(s)/s}, with a = 0.5, b = 5 and T = 0.1.

**1. Partial fractions of G(s)/s**

G(s)/s = 1/(s(s+0.5)(s+5)) = A₀/s + A₁/(s+0.5) + A₂/(s+5)

- A₀ = 1/(0.5·5) = 0.4
- A₁ = 1/(0.5·(0.5−5)) = −0.4444
- A₂ = 1/(5·(5−0.5)) = 0.04444

**2. Discrete poles**

- p₁ = e^(−0.05) = 0.951229
- p₂ = e^(−0.5) = 0.606531

**3. Pulse transfer function**

G(z) = A₀ + A₁(z−1)/(z−p₁) + A₂(z−1)/(z−p₂)

Put this over the common denominator (z−p₁)(z−p₂). Each A term multiplies the factor (z−p) of the *other* pole:

Numerator = A₀(z−p₁)(z−p₂) + A₁(z−1)(z−p₂) + A₂(z−1)(z−p₁)

The z² coefficient is A₀ + A₁ + A₂ = 0, so the numerator is first order. That gives exactly one finite zero.

- z coefficient: −A₀(p₁+p₂) − A₁(1+p₂) − A₂(1+p₁) = −0.623104 + 0.714014 − 0.086721 = 0.0041883
- constant term: A₀p₁p₂ + A₁p₂ + A₂p₁ = 0.230780 − 0.269569 + 0.042277 = 0.0034876

So G(z) = (0.0041883 z + 0.0034876) / ((z − 0.951229)(z − 0.606531)).

**4. The zero**

z = −0.0034876 / 0.0041883 ≈ **−0.8327**
