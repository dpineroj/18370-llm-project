$$\Phi \approx \begin{bmatrix} 0.1627 & 0.1426 \\ -1.462 & -0.2651 \end{bmatrix}, \qquad \Gamma \approx \begin{bmatrix} 0.1634 \\ 0.2852 \end{bmatrix}$$

The method is a closed form for $e^{At}$ from the complex eigenvalues of $A$, then $\Gamma = A^{-1}(\Phi - I)B$.

**Eigenvalues.** The characteristic equation is $s^2 + 3s + 10.25 = 0$, which gives $s = -1.5 \pm j\,2\sqrt2$. So $\sigma = 1.5$ and $\omega = 2\sqrt2 \approx 2.828427$.

**Matrix exponential.** For complex eigenvalues $-\sigma \pm j\omega$:

$$e^{At} = e^{-\sigma t}\left[\cos(\omega t)\, I + \frac{\sin(\omega t)}{\omega}(A + \sigma I)\right], \qquad A + \sigma I = \begin{bmatrix} 1.5 & 1 \\ -10.25 & -1.5 \end{bmatrix}$$

At $h = 0.6$:
- $\omega h = 1.697056$
- $\cos(\omega h) = -0.125925$
- $\sin(\omega h) = 0.992040$
- $\sin(\omega h)/\omega = 0.350739$
- $e^{-0.9} = 0.406570$

**Entries of $\Phi$:**
- $\Phi_{11} = 0.406570\,(-0.125925 + 1.5 \cdot 0.350739) = 0.1627$
- $\Phi_{12} = 0.406570 \cdot 0.350739 = 0.1426$
- $\Phi_{21} = -10.25\,\Phi_{12} = -1.462$
- $\Phi_{22} = 0.406570\,(-0.125925 - 1.5 \cdot 0.350739) = -0.2651$

**Input matrix.** Since $A$ is invertible, $\Gamma = A^{-1}(\Phi - I)B$. With $A^{-1} = \tfrac{1}{10.25}\begin{bmatrix} -3 & -1 \\ 10.25 & 0 \end{bmatrix}$ this simplifies to:
- $\Gamma_1 = \dfrac{2}{10.25}\,(1 - \Phi_{11}) = 0.195122 \times 0.837297 = 0.1634$
- $\Gamma_2 = 2\,\Phi_{12} = 0.2852$
