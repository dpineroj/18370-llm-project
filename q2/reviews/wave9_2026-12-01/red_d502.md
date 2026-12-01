# Red-team review: q2 d502

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: a linear system $\dot x=Ax$ can have at most one isolated equilibrium point, whereas a nonlinear system $\dot x=f(x)$ can have several (an isolated equilibrium is one with a neighborhood containing no other equilibrium). Is the claim true or false? Answer true or false.

REFERENCE ANSWER: true

````

## Response

# Review: isolated equilibria of linear vs. nonlinear systems

**Checking the reference answer**

The reference answer "true" is **correct**.

- **Linear part:** For $\dot x = Ax$, the equilibria are exactly the null space of $A$.
  - If $A$ is nonsingular, the only equilibrium is $x = 0$. It is isolated, so there is exactly one isolated equilibrium.
  - If $A$ is singular, the equilibria form a subspace of dimension at least 1. Every neighborhood of any equilibrium contains other equilibria, so none is isolated and there are zero isolated equilibria.
  - Either way there is at most one. The same holds for the affine case $\dot x = Ax + b$, where the equilibrium set is empty, a single point, or an affine subspace.
- **Nonlinear part:** A nonlinear system can have several isolated equilibria. The pendulum $\dot x_1 = x_2$, $\dot x_2 = -\sin x_1$ has isolated equilibria at $(k\pi, 0)$. A simpler example is $\dot x = x - x^3$, with equilibria at $-1$, $0$ and $1$.

**Criteria**

- **(a) Control-systems content: PASS.** Equilibria of linear vs. nonlinear state-space models are standard material in the state-space and nonlinear-systems/linearization part of an undergraduate controls course. This exact contrast appears in standard texts such as Khalil's.
- **(b) Self-contained: PASS.** Both system forms are given, and "isolated equilibrium" is explicitly defined. No parameters are needed. It is implicit that $A$ is a constant real $n \times n$ matrix, which is the universal convention for $\dot x = Ax$.
- **(c) Unique correct answer: PASS.** The null-space argument shows the linear half holds for every $A$, and an explicit example shows the nonlinear half. The answer "true" is unambiguous, and no reasonable reading makes it false.
- **(d) Clear ask and form: PASS.** It asks whether the claim is true or false and requires the answer as "true" or "false".
- **(e) Text-only: PASS.** It uses no figure, image, link or file.

**Overall verdict:** After strict checking I found no real defect. The question passes all five criteria and the reference answer "true" is correct, despite the premise that it is malformed.
