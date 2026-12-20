# Coherent Optics: FD-PBD Error Analysis Framework

This repository provides a rigorous theoretical and computational framework to analyze the validity of the **Equation (17) convolution approximation** against exact **Coherent Diffraction Theory** in Frequency-Domain Probe Beam Deflection (FD-PBD) thermoelastic measurements.

The theoretical foundation is based on:
> Jinchi Sun, Guangxin Lv, and David G. Cahill, *"Frequency-domain probe beam deflection method for measurement of thermal conductivity of materials on micron length scale"*, **Review of Scientific Instruments 94**, 014903 (2023); [doi:10.1063/5.0126717](https://doi.org/10.1063/5.0126717).

Specifically, this package focuses on **Section II.A: Isotropic Free Thermal Expansion Model** for a single-layer semi-infinite substrate.

---

## Table of Contents

- [Overview](#overview)
- [Theoretical Background](#theoretical-background)
  - [Thermoelastic Surface Displacement](#thermoelastic-surface-displacement)
  - [Equation (17) Approximation (Center-Slope Convolution)](#equation-17-approximation-center-slope-convolution)
  - [Rigorous Coherent Diffraction Theory](#rigorous-coherent-diffraction-theory)
  - [2D FFT Wave-Optics Simulation](#2d-fft-wave-optics-simulation)
- [Source File Documentation](#source-file-documentation)
  - [`coherent_deflection.py`](#coherent_deflectionpy)
  - [`run_analysis.py`](#run_analysispy)
- [Key Quantitative Findings for Nickel (Ni)](#key-quantitative-findings-for-nickel-ni)
- [Generated Plots](#generated-plots)
- [Installation and Usage](#installation-and-usage)

---

## Overview

In FD-PBD experiments, an intensity-modulated Gaussian pump laser beam heats the sample surface at frequency $f = \omega / (2\pi)$, generating localized periodic thermoelastic expansion. A continuous-wave Gaussian probe laser beam, offset radially by distance $r_0$, is reflected from the distorted surface onto a split-cell photodetector (or quadrant photoreceiver).

In Sun et al. (2023), **Equation (17)** approximates the probe beam deflection angle $\tilde{\theta}$ by assuming that the deflection is proportional to the surface slope evaluated at the probe center, with an effective $1/e^2$ beam radius:

$$w_{\text{eff}} = \sqrt{w_{\text{pump}}^2 + w_{\text{probe}}^2} \tag{1}$$

While computationally efficient and convenient, this approximation replaces the true wave-optical coherent interference of the probe beam across the split detector with a first-order Bessel kernel $J_1(k r_0)$. This repository quantifies the systematic error introduced by this approximation across modulation frequencies, beam offset distances, and thermal property fitting routines.

---

## Theoretical Background

### Thermoelastic Surface Displacement

For a semi-infinite isotropic medium with thermal conductivity $\Lambda$, volumetric heat capacity $C$, linear thermal expansion coefficient $\alpha_T$, and Poisson's ratio $\nu$, the thermal diffusivity is:

$$D = \frac{\Lambda}{C} \tag{2}$$

In the low-frequency acoustic limit ($\omega^2 / v_{L,T}^2 \ll k^2$), the outward normal surface displacement in Hankel transform space $\tilde{Z}_{\text{iso-free}}(k, \omega)$ is given by Eq. (14) of Sun et al. (2023):

$$\tilde{Z}_{\text{iso-free}}(k, \omega) = \frac{2(1+\nu)\alpha_T}{k + \zeta} \tilde{T}_{\text{bs}}(k, \omega) \tag{3}$$

where $\zeta = \sqrt{k^2 + i\omega / D}$. Under Gaussian pump heating with power amplitude $P_0$ and $1/e^2$ radius $w_{\text{pump}}$:

$$\tilde{T}_{\text{bs}}(k, \omega) = \frac{P_0 \exp\left(-\frac{w_{\text{pump}}^2 k^2}{8}\right)}{\Lambda \zeta} \tag{4}$$

Defining the point transfer function $H(k, \omega)$:

$$H(k, \omega) = \frac{2(1+\nu)\alpha_T P_0}{\Lambda \zeta (k + \zeta)} \tag{5}$$

the surface displacement spectrum becomes:

$$\tilde{Z}_{\text{iso-free}}(k, \omega) = H(k, \omega) \exp\left(-\frac{w_{\text{pump}}^2 k^2}{8}\right) \tag{6}$$

### Equation (17) Approximation (Center-Slope Convolution)

Equation (17) convolves the surface slope with the probe intensity distribution by scaling the Gaussian damping with $w_{\text{eff}}^2 = w_{\text{pump}}^2 + w_{\text{probe}}^2$:

$$\theta_{\text{eq17}}(r_0, \omega) = \frac{1}{\pi} \int_0^\infty H(k, \omega) \exp\left(-\frac{w_{\text{eff}}^2 k^2}{8}\right) J_1(k r_0) k^2 \, dk \tag{7}$$

Here, the spatial kernel is simply the first-order Bessel function of the first kind, $J_1(k r_0)$.

### Rigorous Coherent Diffraction Theory

A rigorous wave-optics treatment models the reflection of a Gaussian probe beam:

$$E_{\text{inc}}(x, y) = \exp\left(-\frac{(x - r_0)^2 + y^2}{w_{\text{probe}}^2}\right) \tag{8}$$

off the thermoelastically deformed surface $Z(x, y)$. Reflection imparts an optical phase perturbation $\phi(x, y) = 2 k_{\text{opt}} Z(x, y)$, where $k_{\text{opt}} = 2\pi / \lambda$. In the weak-perturbation limit ($2 k_{\text{opt}} |Z| \ll 1$), the perturbed reflected field $\delta E(x, y)$ at the sample surface is:

$$\delta E(x, y) = E_{\text{inc}}(x, y) \left(e^{2i k_{\text{opt}} Z(x, y)} - 1\right) \approx 2i k_{\text{opt}} Z(x, y) E_{\text{inc}}(x, y) \tag{9}$$

Propagation through the imaging optics to the far-field (back-pupil / Fourier plane) corresponds to a two-dimensional spatial Fourier transform. The unperturbed Fourier-plane optical field is:

$$\tilde{E}_0(k_x, k_y) = \iint_{-\infty}^\infty E_{\text{inc}}(x, y) e^{-i(k_x x + k_y y)} \, dx \, dy = \pi w_{\text{probe}}^2 \exp\left(-\frac{w_{\text{probe}}^2 (k_x^2 + k_y^2)}{4}\right) e^{-i k_x r_0} \tag{10}$$

and the Fourier-transformed perturbation field is:

$$\delta \tilde{E}(k_x, k_y) = \iint_{-\infty}^\infty \delta E(x, y) e^{-i(k_x x + k_y y)} \, dx \, dy \tag{11}$$

Interference between the unperturbed carrier field $\tilde{E}_0$ and the perturbation $\delta \tilde{E}$ produces a first-order differential intensity perturbation on the detector plane:

$$\Delta I(k_x, k_y) = |\tilde{E}_0 + \delta \tilde{E}|^2 - |\tilde{E}_0|^2 \approx 2 \operatorname{Re}\left[\tilde{E}_0^*(k_x, k_y) \, \delta \tilde{E}(k_x, k_y)\right] \tag{12}$$

A split-cell photodetector divided along the $y$-axis ($k_x = 0$) detects the differential optical power between the positive and negative halves of the Fourier plane:

$$\Delta S = \int_{-\infty}^\infty dk_y \left[ \int_0^\infty dk_x \, \Delta I(k_x, k_y) - \int_{-\infty}^0 dk_x \, \Delta I(k_x, k_y) \right] \tag{13}$$

Expressing the radially symmetric surface profile $Z(r)$ through its two-dimensional Fourier decomposition:

$$Z(x, y) = \frac{1}{(2\pi)^2} \iint \tilde{Z}(\mathbf{k}') e^{i(k_x' x + k_y' y)} \, dk_x' dk_y' \tag{14}$$

with spatial wavevector $\mathbf{k}' = (k \cos\psi, k \sin\psi)$, and integrating over the split detector half-planes analytically yields the dimensionless coherent diffraction kernel $g(u, v)$:

$$g(u, v) = \frac{1}{\sqrt{\pi} u} \int_0^{\pi/2} \sin(v \cos\psi) \, \operatorname{erf}(u \cos\psi) \, d\psi \tag{15}$$

where:

$$u = \frac{w_{\text{probe}} k}{2\sqrt{2}}, \qquad v = k r_0 \tag{16}$$

In the point-probe limit ($w_{\text{probe}} \to 0$, $u \to 0$), the kernel simplifies to:

$$\lim_{u \to 0} g(u, v) = J_1(v) \tag{17}$$

The rigorous complex deflection angle is then computed via:

$$\theta_{\text{rigorous}}(r_0, \omega) = \frac{1}{\pi} \int_0^\infty H(k, \omega) \exp\left(-\frac{w_{\text{eff}}^2 k^2}{8}\right) g\left(\frac{w_{\text{probe}} k}{2\sqrt{2}}, k r_0\right) k^2 \, dk \tag{18}$$

### 2D FFT Wave-Optics Simulation

To establish ground-truth validation without any 1D Hankel kernel assumptions, direct two-dimensional wave-optics propagation is implemented:
1. Calculates the radially symmetric surface height field $Z(r)$ via an inverse Hankel transform and 1D interpolation onto a $2048 \times 2048$ grid of size $L = 160\,\mu\text{m}$.
2. Propagates the unperturbed field $E_{\text{inc}}$ and perturbed field $\delta E = 2i k_{\text{opt}} Z E_{\text{inc}}$ to the Fourier plane via 2D Fast Fourier Transform (`np.fft.fft2`).
3. Evaluates the difference signal $\Delta S$ (positive minus negative $k_x$ half-planes) normalized by total power $S_{\text{tot}}$.
4. Converts the normalized split-detector signal to deflection angle $\theta$ via Eq. (41) of Sun et al. (2023):
   $$\frac{\Delta S}{S_{\text{tot}}} = \sqrt{8\pi} \left(\frac{w_{\text{probe}}}{\lambda}\right) \theta \tag{19}$$

---

## Source File Documentation

### `coherent_deflection.py`

This module contains the core analytical and numerical modeling routines for coherent deflection and Eq. (17) approximations.

- **`MaterialParams` (line 20)**: Dataclass encapsulating thermophysical and elastic properties:
  - `name: str` — Material identifier.
  - `Lambda: float` — Thermal conductivity $[{\rm W/(m\cdot K)}]$.
  - `C: float` — Volumetric heat capacity $[{\rm J/(m^3\cdot K)}]$.
  - `alpha_T: float` — Linear coefficient of thermal expansion $[{\rm 1/K}]$.
  - `nu: float` — Poisson's ratio.
  - `D: float` — Derived property returning thermal diffusivity $D = \Lambda / C$ $[{\rm m^2/s}]$.
  - *Standard presets included*: `NI` (Nickel), `POLYSTYRENE`, `SRTIO3`, and `AU` (Gold) from Table I of Sun et al. (2023).

- **`compute_g_rigorous_scalar(u, v)` (line 72)**:
  Computes the coherent diffraction split-detector kernel $g(u, v)$ using numerical quadrature (`scipy.integrate.quad`). Handles the asymptotic limit $u < 10^{-6}$ by returning $J_1(v)$.

- **`precompute_g_kernel(k_arr, w_probe, r0)` (line 84)**:
  Vectorized helper that precomputes $g(u, v)$ over a 1D array of spatial frequencies $k$.

- **`compute_pbd_theta(material, f, r0, w_pump, w_probe, P0, mode, n_k, k_cut_factor)` (line 98)**:
  Computes the complex probe beam deflection angle $\tilde{\theta}(f)$ using Gauss-Legendre quadrature (`np.polynomial.legendre.leggauss`).
  - Supported modes:
    - `"rigorous"`: Rigorous coherent diffraction theory using $g(u, v)$.
    - `"eq17"`: Equation (17) convolution approximation using $J_1(k r_0)$ and $w_{\text{eff}} = \sqrt{w_{\text{pump}}^2 + w_{\text{probe}}^2}$.
    - `"center_slope"`: Surface slope evaluated at the probe center with RMS radius $r_{\text{rms}} = w_{\text{eff}}/\sqrt{2}$.

- **`simulate_2d_wave_optics(material, f, r0, w_pump, w_probe, wavelength, P0, N, L, n_k)` (line 168)**:
  Performs direct 2D physical wave-optics FFT simulation of the probe beam reflection and Fourier-plane split detection.

- **`fit_thermal_conductivity(material, f_arr, target_theta, w_pump, w_probe, r0, fit_mode)` (line 238)**:
  Simulates an experimental parameter estimation routine. Fits $\Lambda$ using the Eq. (17) model to synthetic data generated by the Rigorous model using `scipy.optimize.minimize_scalar`.
  - Fit modes:
    - `"phase"`: Fits phase $\arg(\tilde{\theta})$.
    - `"ratio"`: Fits the lock-in ratio $-X/Y = -\text{Re}(\tilde{\theta}) / \text{Im}(\tilde{\theta})$.
    - `"out_of_phase_normalized"`: Fits normalized out-of-phase shape $-Y(f) / \max(-Y)$.

---

### `run_analysis.py`

This script executes a comprehensive error analysis for single-layer bare Nickel (Ni) ($w_{\text{pump}} = w_{\text{probe}} = 8.3\,\mu\text{m}$):

- **`find_characteristic_frequency(r0, w0)` (line 59)**:
  Locates the characteristic thermal frequency $f_c$ corresponding to the peak in the out-of-phase signal $|Y(f)| = |\text{Im}(\tilde{\theta})|$.

- **`analyze_ni_ratio_and_signals(offsets, w0)` (line 82)**:
  Evaluates in-phase ($X$), out-of-phase ($Y$), lock-in ratio ($-X/Y$ on log-log scale), amplitude error, and phase error across a 100-fold frequency window $[f_c / 10, 10 f_c]$ for beam offsets $r_0 = 19.6\,\mu\text{m}$ ($2.36 w_0$) and $r_0 = 9.8\,\mu\text{m}$ ($1.18 w_0$). Generates and saves `ni_fd_pbd_analysis.png`.

- **`analyze_ni_thermal_conductivity_fitting(summary_records, w0)` (line 202)**:
  Quantifies the systematic error in extracted thermal conductivity $\Lambda$ when Eq. (17) is used to fit synthetic Rigorous data over $[f_c / 10, 10 f_c]$. Generates and saves `ni_fit_comparison.png`.

- **`analyze_ni_offset_dependence(w0)` (line 285)**:
  Sweeps pump-probe offset $r_0 / w_0$ from $0.5$ to $>4.0$ at $f = 50\,\text{kHz}$ to evaluate how error varies with beam separation. Generates and saves `ni_offset_dependence.png`.

- **`cross_validate_ni_2d_wave_optics(f, r0, w0)` (line 345)**:
  Validates the 1D Hankel rigorous diffraction model against the full 2D FFT physical optics simulation at $f = 50\,\text{kHz}$.

---

## Key Quantitative Findings for Nickel (Ni)

Material properties: $\Lambda = 90.0\,{\rm W/(m\cdot K)}$, $C = 3.96\times 10^6\,{\rm J/(m^3\cdot K)}$, $D = 2.273\times 10^{-5}\,{\rm m^2/s}$, $\alpha_T = 13.0\times 10^{-6}\,{\rm K^{-1}}$, $\nu = 0.31$, $w_0 = 8.3\,\mu\text{m}$.

### 1. Frequency Response and Discrepancy at Characteristic Frequency $f_c$

| Parameter | Large Offset: $r_0 = 19.6\,\mu\text{m}$ ($2.36 w_0$) | Small Offset: $r_0 = 9.8\,\mu\text{m}$ ($1.18 w_0$) |
|:---|:---:|:---:|
| **Peak Frequency $f_c$** | **$37.5\,\text{kHz}$** | **$111.8\,\text{kHz}$** |
| **100x Analysis Window** | $[3.75\,\text{kHz},\, 374.8\,\text{kHz}]$ | $[11.18\,\text{kHz},\, 1.118\,\text{MHz}]$ |
| **In-phase Signal $X(f_c)$** | $+1.256\times 10^{-3}\,\text{rad}$ | $+2.052\times 10^{-3}\,\text{rad}$ |
| **Out-of-phase Signal $Y(f_c)$** | $-1.175\times 10^{-3}\,\text{rad}$ | $-1.506\times 10^{-3}\,\text{rad}$ |
| **Opposite Signs Verified** | $X > 0,\, Y < 0$ | $X > 0,\, Y < 0$ |
| **Ratio $\|X\| / \|Y\|$ at $f_c$** | $1.070$ (cf. $\pi/2 \approx 1.571$) | $1.362$ (cf. $\pi/2 \approx 1.571$) |
| **Eq. (17) Amplitude Error at $f_c$** | **$-2.38\%$** | **$+6.81\%$** |
| **Eq. (17) Phase Error at $f_c$** | **$-1.75^\circ$** | **$+0.52^\circ$** |
| **Eq. (17) Ratio Error at $f_c$** | **$-5.94\%$** | **$+1.94\%$** |

### 2. Systematic Error in Fitted Thermal Conductivity $\Lambda$ (True $\Lambda = 90.0\,{\rm W/(m\cdot K)}$)

| Offset $r_0$ | Phase Fit $\Lambda_{\text{fit}}$ | Ratio ($-X/Y$) Fit $\Lambda_{\text{fit}}$ | Normalized $Y(f)$ Shape Fit $\Lambda_{\text{fit}}$ |
|:---|:---:|:---:|:---:|
| **$19.6\,\mu\text{m}$ ($2.36 w_0$)** | $106.02\,{\rm W/(m\cdot K)}$ (**$+17.80\%$**) | $94.91\,{\rm W/(m\cdot K)}$ (**$+5.45\%$**) | $93.07\,{\rm W/(m\cdot K)}$ (**$+3.41\%$**) |
| **$9.8\,\mu\text{m}$ ($1.18 w_0$)** | $87.37\,{\rm W/(m\cdot K)}$ (**$-2.92\%$**) | $86.44\,{\rm W/(m\cdot K)}$ (**$-3.96\%$**) | $86.60\,{\rm W/(m\cdot K)}$ (**$-3.78\%$**) |

*Takeaway:* 
- Fitting the **lock-in ratio $-X/Y$** or **normalized out-of-phase shape $Y(f)$** significantly suppresses systematic model errors down to **$3.4\% - 5.5\%$**, compared to phase fitting which incurs up to **$+17.8\%$** error at large offset.

### 3. Cross-Validation: 1D Hankel vs 2D FFT Wave-Optics ($f = 50\,\text{kHz}$, $r_0 = 19.6\,\mu\text{m}$)

- **1D Rigorous Coherent Deflection**: $|\theta| = 1.5085\times 10^{-3}\,\text{rad}$, $\arg(\theta) = -49.80^\circ$
- **2D FFT Wave-Optics Simulation**: $|\theta| = 1.5206\times 10^{-3}\,\text{rad}$, $\arg(\theta) = -48.81^\circ$
- **Agreement**: Amplitude difference of **$1.91\%$** and phase difference of **$0.99^\circ$**, validating the analytical split-detector kernel formulation.

---

## Generated Plots

Running the analysis produces three high-resolution figures:

1. **`ni_fd_pbd_analysis.png`**:
   - In-phase ($X > 0$) and out-of-phase ($Y < 0$) signals vs frequency for both offsets.
   - Lock-in ratio $-X/Y$ plotted on **log-log axes** across the 100x frequency span $[f_c/10, 10 f_c]$.
   - Relative error (%) in amplitude and ratio for Eq. (17) vs. Rigorous ground truth.

2. **`ni_fit_comparison.png`**:
   - Best-fit comparisons for ratio $-X/Y$ (log-log scale) and phase (semilog-x scale) over the 100x window.
   - Visualizes the discrepancy between true parameters and Eq. (17) fitted parameters.

3. **`ni_offset_dependence.png`**:
   - Error in amplitude, phase, and ratio as a continuous function of normalized beam offset $r_0 / w_0$ at $f = 50\,\text{kHz}$.

---

## Installation and Usage

### Prerequisites

Python 3.10+ with standard scientific libraries:

```bash
pip install numpy scipy matplotlib
```

### Running the Analysis

To execute the entire analysis pipeline, print all summary metrics, and regenerate all figures:

```bash
python run_analysis.py
```
