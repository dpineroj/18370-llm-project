# Cross-model packet

Problems that are `flagged`, or `verified` with confidence below 0.97. Each
entry has the problem text and a ready-to-paste prompt, and **no answer**, so
that a different model's answer is independent of ours.


## 1.7.easy

Reason: verified, confidence 0.93.

### Problem

Consider the system in Figure 11.1. Give all signal pairs that are related by the transfer functions

$$
\frac{1}{1 + PC}, \qquad \frac{P}{1 + PC}, \qquad \frac{C}{1 + PC}, \qquad \frac{PC}{1 + PC}.
$$

For each input-output transfer function, set all other independent inputs to zero.

Figure (text description): Block diagram with two dashed boxes, "Controller" (left) and "Process" (right). Signal $r$ enters block $F(s)$; its output goes to a summing junction $\Sigma$ together with the output of a block labeled $-1$ whose input is $y$ (fed back from the far right). The summing junction output is $e$, which enters $C(s)$; its output is $u$, which leaves the controller box. In the process box, $u$ enters a summing junction $\Sigma$ with disturbance $d$ entering from above; the sum is $\nu$, which enters $P(s)$; its output is $\eta$, which enters a summing junction $\Sigma$ with noise $n$ from above; the sum is $y$, which exits to the right and is also fed back to the $-1$ block. No minus signs are marked on any summing junction; the sign inversion is the explicit $-1$ block. Implied equations: $e = F r - y$, $u = C e$, $\nu = u + d$, $\eta = P \nu$, $y = \eta + n$. The signal between the disturbance junction and $P(s)$ is the Greek letter $\nu$ (nu); confirmed at 1200 DPI against the embedded figure (it can be misread as Latin v). Caption: "Figure 11.1: A basic feedback loop with feedback controller C and feedforward block F. The inputs are reference r, load disturbance d, and measurement noise n; the process output is η and the control signal is u."

### Prompt to paste

````text
Solve the following control-systems problem exactly as written (it may differ from a textbook version you know). Show your reasoning briefly, then give a clearly marked section titled FINAL ANSWER that answers every part of the question, with exact values and decimals where relevant.

Consider the system in Figure 11.1. Give all signal pairs that are related by the transfer functions

$$
\frac{1}{1 + PC}, \qquad \frac{P}{1 + PC}, \qquad \frac{C}{1 + PC}, \qquad \frac{PC}{1 + PC}.
$$

For each input-output transfer function, set all other independent inputs to zero.

Figure (text description): Block diagram with two dashed boxes, "Controller" (left) and "Process" (right). Signal $r$ enters block $F(s)$; its output goes to a summing junction $\Sigma$ together with the output of a block labeled $-1$ whose input is $y$ (fed back from the far right). The summing junction output is $e$, which enters $C(s)$; its output is $u$, which leaves the controller box. In the process box, $u$ enters a summing junction $\Sigma$ with disturbance $d$ entering from above; the sum is $\nu$, which enters $P(s)$; its output is $\eta$, which enters a summing junction $\Sigma$ with noise $n$ from above; the sum is $y$, which exits to the right and is also fed back to the $-1$ block. No minus signs are marked on any summing junction; the sign inversion is the explicit $-1$ block. Implied equations: $e = F r - y$, $u = C e$, $\nu = u + d$, $\eta = P \nu$, $y = \eta + n$. The signal between the disturbance junction and $P(s)$ is the Greek letter $\nu$ (nu); confirmed at 1200 DPI against the embedded figure (it can be misread as Latin v). Caption: "Figure 11.1: A basic feedback loop with feedback controller C and feedforward block F. The inputs are reference r, load disturbance d, and measurement noise n; the process output is η and the control signal is u."
````

## 1.2.medium

Reason: verified, confidence 0.92.

### Problem

True or false: Can the Bode phase plot be uniquely constructed from the Bode magnitude plot alone for a stable, minimum-phase transfer function?

### Prompt to paste

````text
Solve the following control-systems problem exactly as written (it may differ from a textbook version you know). Show your reasoning briefly, then give a clearly marked section titled FINAL ANSWER that answers every part of the question, with exact values and decimals where relevant.

True or false: Can the Bode phase plot be uniquely constructed from the Bode magnitude plot alone for a stable, minimum-phase transfer function?
````

## 1.14.medium

Reason: verified, confidence 0.94.

### Problem

Let $P(s) = 4(s - 2)/(s + 1)^2$ be controlled in unity negative feedback by a proper controller, with internal stability and $S = 1/(1 + PC)$. Suppose $\|S\|_\infty = 1.5$. Give a strictly positive lower bound on

$$
m = \max_{0 \le \omega \le 0.1} |S(j\omega)|.
$$

You may use the interpolation condition $S(2) = 1$ and the Poisson-Jensen inequality for a stable rational $S$:

$$
\log|S(a)| \le \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{a}{a^2 + \omega^2} \log|S(j\omega)|\, d\omega, \qquad a > 0.
$$

### Prompt to paste

````text
Solve the following control-systems problem exactly as written (it may differ from a textbook version you know). Show your reasoning briefly, then give a clearly marked section titled FINAL ANSWER that answers every part of the question, with exact values and decimals where relevant.

Let $P(s) = 4(s - 2)/(s + 1)^2$ be controlled in unity negative feedback by a proper controller, with internal stability and $S = 1/(1 + PC)$. Suppose $\|S\|_\infty = 1.5$. Give a strictly positive lower bound on

$$
m = \max_{0 \le \omega \le 0.1} |S(j\omega)|.
$$

You may use the interpolation condition $S(2) = 1$ and the Poisson-Jensen inequality for a stable rational $S$:

$$
\log|S(a)| \le \frac{1}{\pi} \int_{-\infty}^{\infty} \frac{a}{a^2 + \omega^2} \log|S(j\omega)|\, d\omega, \qquad a > 0.
$$
````

## 1.63.medium

Reason: verified, confidence 0.92.

### Problem

(Disturbance reduction through feedback) An output has been measured to estimate potential disturbance attenuation by feedback. An analysis shows that a closed-loop system can be designed with sensitivity

$$
S(s) = \frac{s}{s^2 + s + 1}.
$$

Estimate the possible disturbance reduction for measured disturbance

$$
y(t) = 5\sin(0.1t) + 3\sin(0.17t) + 0.5\cos(0.9t) + 0.1t.
$$

### Prompt to paste

````text
Solve the following control-systems problem exactly as written (it may differ from a textbook version you know). Show your reasoning briefly, then give a clearly marked section titled FINAL ANSWER that answers every part of the question, with exact values and decimals where relevant.

(Disturbance reduction through feedback) An output has been measured to estimate potential disturbance attenuation by feedback. An analysis shows that a closed-loop system can be designed with sensitivity

$$
S(s) = \frac{s}{s^2 + s + 1}.
$$

Estimate the possible disturbance reduction for measured disturbance

$$
y(t) = 5\sin(0.1t) + 3\sin(0.17t) + 0.5\cos(0.9t) + 0.1t.
$$
````

## 1.6.easy

Reason: flagged.

### Problem

(Ziegler-Nichols tuning) Consider a system with transfer function $P(s) = e^{-s}/s$. Determine the parameters of P, PI, and PID controllers using the Ziegler-Nichols step- and frequency-response methods. Compare the parameter values obtained by the different rules and discuss the results.

### Prompt to paste

````text
Solve the following control-systems problem exactly as written (it may differ from a textbook version you know). Show your reasoning briefly, then give a clearly marked section titled FINAL ANSWER that answers every part of the question, with exact values and decimals where relevant.

(Ziegler-Nichols tuning) Consider a system with transfer function $P(s) = e^{-s}/s$. Determine the parameters of P, PI, and PID controllers using the Ziegler-Nichols step- and frequency-response methods. Compare the parameter values obtained by the different rules and discuss the results.
````

## 1.23.medium

Reason: verified, confidence 0.9.

### Problem

(Motor drive) Consider a motor driving two masses connected by a torsional spring, as shown below.

The motor delivers torque proportional to current. The dynamics are

$$
J_1 \frac{d^2\varphi_1}{dt^2} + c\left(\frac{d\varphi_1}{dt} - \frac{d\varphi_2}{dt}\right) + k(\varphi_1 - \varphi_2) = k_I I,
$$

$$
J_2 \frac{d^2\varphi_2}{dt^2} + c\left(\frac{d\varphi_2}{dt} - \frac{d\varphi_1}{dt}\right) + k(\varphi_2 - \varphi_1) = T_d.
$$

Similar equations arise for robots with flexible arms and for DVD and optical disk drives. Derive a state-space model using the normalized state variables

$$
x_1 = \varphi_1, \quad x_2 = \varphi_2, \quad x_3 = \omega_1/\omega_0, \quad x_4 = \omega_2/\omega_0,
$$

$$
\omega_0 = \sqrt{\frac{k(J_1 + J_2)}{J_1 J_2}},
$$

where $\omega_0$ is the undamped natural frequency when the control signal is zero.

Here $\omega_i = d\varphi_i/dt$; the inputs are motor current $I$ and disturbance torque $T_d$.

Figure (text description): A block labeled "Motor" with an input arrow labeled $I$ entering from the left. A shaft leaves the motor to the right and carries a first disk (inertia $J_1$) with angle $\varphi_1$ marked above it and angular velocity $\omega_1$ marked by a curved arrow at the shaft to its left. A coiled torsional spring connects the first disk to a second disk (inertia $J_2$) with angle $\varphi_2$ marked above it and angular velocity $\omega_2$ marked by a curved arrow on the shaft to its right. Caption: "Motor drive: two inertias coupled by a flexible shaft."

### Prompt to paste

````text
Solve the following control-systems problem exactly as written (it may differ from a textbook version you know). Show your reasoning briefly, then give a clearly marked section titled FINAL ANSWER that answers every part of the question, with exact values and decimals where relevant.

(Motor drive) Consider a motor driving two masses connected by a torsional spring, as shown below.

The motor delivers torque proportional to current. The dynamics are

$$
J_1 \frac{d^2\varphi_1}{dt^2} + c\left(\frac{d\varphi_1}{dt} - \frac{d\varphi_2}{dt}\right) + k(\varphi_1 - \varphi_2) = k_I I,
$$

$$
J_2 \frac{d^2\varphi_2}{dt^2} + c\left(\frac{d\varphi_2}{dt} - \frac{d\varphi_1}{dt}\right) + k(\varphi_2 - \varphi_1) = T_d.
$$

Similar equations arise for robots with flexible arms and for DVD and optical disk drives. Derive a state-space model using the normalized state variables

$$
x_1 = \varphi_1, \quad x_2 = \varphi_2, \quad x_3 = \omega_1/\omega_0, \quad x_4 = \omega_2/\omega_0,
$$

$$
\omega_0 = \sqrt{\frac{k(J_1 + J_2)}{J_1 J_2}},
$$

where $\omega_0$ is the undamped natural frequency when the control signal is zero.

Here $\omega_i = d\varphi_i/dt$; the inputs are motor current $I$ and disturbance torque $T_d$.

Figure (text description): A block labeled "Motor" with an input arrow labeled $I$ entering from the left. A shaft leaves the motor to the right and carries a first disk (inertia $J_1$) with angle $\varphi_1$ marked above it and angular velocity $\omega_1$ marked by a curved arrow at the shaft to its left. A coiled torsional spring connects the first disk to a second disk (inertia $J_2$) with angle $\varphi_2$ marked above it and angular velocity $\omega_2$ marked by a curved arrow on the shaft to its right. Caption: "Motor drive: two inertias coupled by a flexible shaft."
````
