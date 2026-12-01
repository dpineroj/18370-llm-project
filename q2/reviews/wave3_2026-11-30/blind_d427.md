# Blind second-model solve: q2 d427

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A unity-feedback servo has a type-1 loop with velocity error constant $K_{v}=2$ per second. A lag compensator $C(s)=\dfrac{s+z_{c}}{s+p_{c}}$ with its zero at $z_{c}=0.4$ rad/s is inserted in series, and nothing else changes. Choose the pole $p_{c}>0$ so that the new velocity error constant is exactly 3 times the old one. Give $p_{c}$ in rad/s as an exact number.
````

## Response

The compensator's DC gain multiplies the velocity error constant:

$$K_v^{\text{new}} = \lim_{s\to 0} s\,C(s)G(s) = C(0)\,K_v = \frac{z_c}{p_c}\,K_v$$

For the new constant to be 3 times the old one, $z_c/p_c = 3$, so

$$p_c = \frac{z_c}{3} = \frac{0.4}{3} = \frac{2}{15}\ \text{rad/s} \approx 0.1333\ \text{rad/s}$$

The new constant is $K_v = 6\ \text{s}^{-1}$.
