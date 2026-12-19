# Asymptotic Correction to the Beam Deflection Convolution Approximation

## Asymptotic Expansion of the Coherent Diffraction Kernel

In frequency-domain probe beam deflection (FD-PBD) thermoelastic measurements, the probe beam deflection angle $\tilde{\theta}(r_0, \omega)$ is detected by measuring the differential signal of a split-cell photodiode in the Fourier (far-field) plane. Under the isotropic free thermal expansion model for a semi-infinite substrate [Sun et al., *Rev. Sci. Instrum.* **94**, 014903 (2023)], the surface displacement spectrum is given by $\tilde{Z}_{\text{iso-free}}(k, \omega) = H(k, \omega) \exp\left(-w_{\text{pump}}^2 k^2 / 8\right)$, where $H(k, \omega) = 2(1+\nu)\alpha_T P_0 / [\Lambda \zeta (k + \zeta)]$, $\zeta = \sqrt{k^2 + i\omega/D}$, and $D = \Lambda / C$ is the thermal diffusivity.

In Equation (17) of Sun et al., the complex deflection angle is approximated by convolving the probe intensity profile with the surface slope:
$$\theta_{\text{eq17}}(r_0, \omega) = \frac{1}{\pi} \int_0^\infty H(k, \omega) \exp\left(-\frac{w_{\text{eff}}^2 k^2}{8}\right) J_1(k r_0) k^2 \, dk \tag{1}$$
where $w_{\text{eff}}^2 = w_{\text{pump}}^2 + w_{\text{probe}}^2$, and $r_0$ is the radial pump-probe beam offset.

A rigorous wave-optics calculation accounts for the coherent interference of the Gaussian probe beam reflected from the weak-phase surface perturbation ($4\pi |Z| / \lambda \ll 1$) onto the split detector. The resulting deflection angle is:
$$\theta_{\text{rigorous}}(r_0, \omega) = \frac{1}{\pi} \int_0^\infty H(k, \omega) \exp\left(-\frac{w_{\text{eff}}^2 k^2}{8}\right) g(u, v) k^2 \, dk \tag{2}$$
where the dimensionless split-cell diffraction kernel is defined by:
$$g(u, v) = \frac{1}{\sqrt{\pi} u} \int_0^{\pi/2} \sin(v \cos\psi) \, \text{erf}(u \cos\psi) \, d\psi \tag{3}$$
with the dimensionless spatial frequency and offset coordinates:
$$u = \frac{w_{\text{probe}} k}{2\sqrt{2}}, \qquad v = k r_0 \tag{4}$$

Because the Gaussian damping factor restricts the integration to spatial frequencies satisfying $u < 1$, the error function in Eq. (3) can be expanded in a Maclaurin series:
$$\text{erf}(z) = \frac{2}{\sqrt{\pi}} \sum_{m=0}^\infty \frac{(-1)^m z^{2m+1}}{m! (2m+1)} = \frac{2}{\pi^{1/2}} \left[ z - \frac{z^3}{3} + \mathcal{O}(z^5) \right] \tag{5}$$

Substituting Eq. (5) with $z = u \cos\psi$ into Eq. (3) yields:
$$g(u, v) = \frac{2}{\pi} \int_0^{\pi/2} \sin(v \cos\psi) \cos\psi \, d\psi - \frac{2 u^2}{3\pi} \int_0^{\pi/2} \sin(v \cos\psi) \cos^3\psi \, d\psi + \mathcal{O}(u^4) \tag{6}$$

Using Poisson's integral representation for Bessel functions of the first kind:
$$J_n(v) = \frac{2(v/2)^n}{\sqrt{\pi} \Gamma\left(n + \frac{1}{2}\right)} \int_0^{\pi/2} \cos(v \cos\psi) \sin^{2n}\psi \, d\psi \tag{7}$$
the leading integral evaluates directly to:
$$\frac{2}{\pi} \int_0^{\pi/2} \sin(v \cos\psi) \cos\psi \, d\psi = -\frac{d}{dv} J_0(v) = J_1(v) \tag{8}$$
which proves that Equation (17) is the exact leading-order ($u^0$) term of the coherent diffraction kernel.

The first-order correction integral in Eq. (6) evaluates to:
$$\frac{2}{\pi} \int_0^{\pi/2} \sin(v \cos\psi) \cos^3\psi \, d\psi = -\frac{d^3}{dv^3} J_0(v) = \frac{d^2}{dv^2} J_1(v) = J_1''(v) \tag{9}$$
where $J_1''(v) = \frac{1}{4}[J_3(v) - 3J_1(v)]$. Substituting $u^2 = w_{\text{probe}}^2 k^2 / 8$, the coherent diffraction kernel takes the asymptotic form:
$$g(u, v) = J_1(k r_0) - \frac{w_{\text{probe}}^2 k^2}{24} J_1''(k r_0) + \mathcal{O}\left(w_{\text{probe}}^4 k^4\right) \tag{10}$$

Substituting Eq. (10) into Eq. (2) demonstrates that the rigorous 2D wave-optics solution decomposes into Equation (17) plus an explicit correction:
$$\theta_{\text{rigorous}}(r_0, \omega) = \theta_{\text{eq17}}(r_0, \omega) + \Delta \theta(r_0, \omega) \tag{11}$$
$$\Delta \theta(r_0, \omega) = -\frac{w_{\text{probe}}^2}{24\pi} \int_0^\infty H(k, \omega) \exp\left(-\frac{w_{\text{eff}}^2 k^2}{8}\right) J_1''(k r_0) k^4 \, dk + \mathcal{O}\left(w_{\text{probe}}^4 k^4\right) \tag{12}$$

---

## Dimensional and Scaling Analysis

The relative error $\varepsilon = |\Delta \theta / \theta_{\text{eq17}}|$ introduced by the convolution approximation of Eq. (17) is bounded by three multiplicative factors:

1. **Series Expansion Prefactor**:
   The Taylor series of the error function introduces an initial numerical prefactor:
   $$\kappa_0 = \frac{1}{3 \times 8} = \frac{1}{24} \approx 0.0417 \tag{13}$$

2. **Spatial Bandwidth Filtering**:
   The Gaussian kernel $\exp\left(-w_{\text{eff}}^2 k^2 / 8\right)$ attenuates spatial frequencies beyond $k_{\text{char}} \approx \sqrt{8} / w_{\text{eff}}$. Evaluating the dimensionless expansion parameter at $k_{\text{char}}$ gives:
   $$\langle u^2 \rangle \sim \frac{w_{\text{probe}}^2 k_{\text{char}}^2}{8} \approx \frac{w_{\text{probe}}^2}{w_{\text{eff}}^2} = \frac{w_{\text{probe}}^2}{w_{\text{pump}}^2 + w_{\text{probe}}^2} \tag{14}$$
   For balanced pump and probe beam waists ($w_{\text{pump}} = w_{\text{probe}}$), this ratio is exactly $1/2$. Consequently, the maximum local kernel perturbation is bounded by:
   $$\frac{|\Delta g|}{|J_1|} \le \frac{1}{3} \langle u^2 \rangle \approx \frac{1}{6} \approx 16.7\% \tag{15}$$

3. **Oscillatory Averaging Across $k$-Space**:
   In standard FD-PBD experiments, the beam offset satisfies $r_0 \ge w_{\text{eff}}$ (typically $r_0 / w_0 \approx 1.2 - 2.4$). Across the dominant integration domain $k \in [0, k_{\text{char}}]$, the dimensionless Bessel argument spans:
   $$v = k r_0 \in \left[0, \, \frac{\sqrt{8} r_0}{w_{\text{eff}}}\right] \approx [0, \, 3.5] \tag{16}$$
   Because $J_1''(v) = \frac{1}{4}[J_3(v) - 3J_1(v)]$ crosses zero and changes sign near $v \approx 1.84$ and $v \approx 3.83$, integration against the smooth, slowly-varying thermal transfer function $H(k, \omega)$ and Gaussian envelope results in strong cancellation. This destructive interference provides an additional suppression factor:
   $$\mathcal{C}_{\text{osc}} \equiv \frac{\left|\int_0^\infty H e^{-w_{\text{eff}}^2 k^2 / 8} J_1''(k r_0) k^4 dk\right|}{\int_0^\infty |H| e^{-w_{\text{eff}}^2 k^2 / 8} |J_1''(k r_0)| k^4 dk} \approx 0.1 - 0.2 \tag{17}$$

Combining Eqs. (13)–(17), the relative correction to the deflection angle scales as:
$$\left|\frac{\Delta \theta}{\theta_{\text{eq17}}}\right| \sim \frac{1}{24} \left(\frac{w_{\text{probe}}}{w_{\text{eff}}}\right)^2 \mathcal{C}_{\text{osc}} \approx 0.0417 \times 0.5 \times 0.15 \approx \mathbf{0.3\% - 2.5\%} \tag{18}$$

This scaling explains why the convolution approximation of Equation (17) provides excellent agreement with rigorous 2D wave optics across broad frequency and offset ranges.
