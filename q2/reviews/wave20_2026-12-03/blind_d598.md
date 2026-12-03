# Blind second-model solve: q2 d598

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The closed-loop characteristic polynomial of a system is $s^{3}+(5+a)s^{2}+(6+a)s+2a$, where $a\geq0$ is a design parameter. Rewrite the characteristic equation in the form $1+aL(s)=0$, with $L$ independent of $a$, so that root-locus rules apply to $a$. Give $L(s)$ in lowest terms as an expression in $s$.
````

## Response

$$L(s)=\frac{s^{2}+s+2}{s(s+2)(s+3)}$$

**Separating the terms.** Group the characteristic polynomial into the part without $a$ and the part multiplied by $a$:

$$s^{3}+(5+a)s^{2}+(6+a)s+2a=\underbrace{(s^{3}+5s^{2}+6s)}_{\text{no }a}+a\,(s^{2}+s+2)=0$$

**Factoring the $a$-free part.**

$$s^{3}+5s^{2}+6s=s(s^{2}+5s+6)=s(s+2)(s+3)$$

**Dividing through.** Divide by $s(s+2)(s+3)$:

$$1+a\,\frac{s^{2}+s+2}{s(s+2)(s+3)}=0$$

This gives the $L(s)$ above, which does not depend on $a$.

**Checking lowest terms.** The numerator $s^2+s+2$ has roots $-\tfrac12\pm j\tfrac{\sqrt7}{2}$. None of these is a pole at $0$, $-2$ or $-3$, so nothing cancels and the expression is already in lowest terms.

For the root locus in $a$, this means poles at $0, -2, -3$ and zeros at $-\tfrac12\pm j\tfrac{\sqrt7}{2}$.
