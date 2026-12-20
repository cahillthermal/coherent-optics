# Coherent Optics: FD-PBD Error Analysis Framework

This repository provides a rigorous theoretical and computational framework to analyze the validity of the **Equation (17) convolution approximation** against exact **Coherent Diffraction Theory** in Frequency-Domain Probe Beam Deflection (FD-PBD) thermoelastic measurements.

The theoretical foundation is based on:
> Jinchi Sun, Guangxin Lv, and David G. Cahill, *"Frequency-domain probe beam deflection method for measurement of thermal conductivity of materials on micron length scale"*, **Review of Scientific Instruments 94**, 014903 (2023); [doi:10.1063/5.0126717](https://doi.org/10.1063/5.0126717).

Specifically, this package focuses on **Section II.A: Isotropic Free Thermal Expansion Model** for a single-layer semi-infinite substrate of bare Nickel (Ni).

---

## Table of Contents

- [Overview](#overview)
- [Theoretical Background](#theoretical-background)
  - [Thermoelastic Surface Displacement](#thermoelastic-surface-displacement)
  - [Equation (17) Approximation (Center-Slope Convolution)](#equation-17-approximation-center-slope-convolution)
  - [Rigorous Coherent Diffraction Theory](#rigorous-coherent-diffraction-theory)
  - [Complex Correction Factor Definition](#complex-correction-factor-definition)
- [Source File Documentation](#source-file-documentation)
  - [`coherent_deflection.py`](#coherent_deflectionpy)
  - [`run_analysis.py`](#run_analysispy)
- [Analyzed Cases and Quantitative Findings for Nickel (Ni)](#analyzed-cases-and-quantitative-findings-for-nickel-ni)
  - [Case 1: Frequency Dependence](#case-1-frequency-dependence)
  - [Case 2: Beam Offset Dependence](#case-2-beam-offset-dependence)
  - [Case 3: Probe Radius Dependence with Fixed RMS Radius](#case-3-probe-radius-dependence-with-fixed-rms-radius)
- [Generated Plots](#generated-plots)
- [Installation and Usage](#installation-and-usage)

---

## Overview

In FD-PBD experiments, an intensity-modulated Gaussian pump laser beam heats the sample surface at frequency $f = \omega / (2\pi)$, generating localized periodic thermoelastic expansion. A continuous-wave Gaussian probe laser beam, offset radially by distance $r_0$, is reflected from the distorted surface onto a split-cell photodetector (or quadrant photoreceiver).

In Sun et al. (2023), **Equation (17)** approximates the probe beam deflection angle $\tilde{\theta}$ by assuming that the deflection is proportional to the surface slope evaluated at the probe center, with an effective $1/e^2$ beam radius:

$$w_{\text{eff}} = \sqrt{w_{\text{pump}}^2 + w_{\text{probe}}^2} \tag{1}$$

While computationally convenient, this approximation replaces the true wave-optical coherent interference of the probe beam across the split detector with a first-order Bessel kernel $J_1(k r_0)$. This repository quantifies the discrepancy by evaluating the complex correction factor across modulation frequencies, beam offset distances, and relative beam radii.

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

Here, the spatial kernel is the first-order Bessel function of the first kind, $J_1(k r_0)$.

### Rigorous Coherent Diffraction Theory

A rigorous wave-optics treatment models the reflection of a Gaussian probe beam:

$$E_{\text{inc}}(x, y) = \exp\left(-\frac{(x - r_0)^2 + y^2}{w_{\text{probe}}^2}\right) \tag{8}$$

off the thermoelastically deformed surface $Z(x, y)$, and its Fourier-plane interference detected by a split-cell photodetector. Integrating analytically yields the dimensionless coherent diffraction kernel $g(u, v)$:

$$g(u, v) = \frac{1}{\sqrt{\pi} u} \int_0^{\pi/2} \sin(v \cos\psi) \, \operatorname{erf}(u \cos\psi) \, d\psi \tag{9}$$

where:

$$u = \frac{w_{\text{probe}} k}{2\sqrt{2}}, \qquad v = k r_0 \tag{10}$$

In the point-probe limit ($w_{\text{probe}} \to 0$, $u \to 0$), the kernel simplifies identically to:

$$\lim_{u \to 0} g(u, v) = J_1(v) \tag{11}$$

The rigorous complex deflection angle is computed via:

$$\theta_{\text{coherent}}(r_0, \omega) = \frac{1}{\pi} \int_0^\infty H(k, \omega) \exp\left(-\frac{w_{\text{eff}}^2 k^2}{8}\right) g\left(\frac{w_{\text{probe}} k}{2\sqrt{2}}, k r_0\right) k^2 \, dk \tag{12}$$

### Complex Correction Factor Definition

The complex correction factor $C$ is defined as the signal calculated using the coherent diffraction model divided by the signal calculated using the approximation of Eq. 17 of Sun et al.:

$$C \equiv \frac{\theta_{\text{coherent}}}{\theta_{\text{eq17}}}$$

- **Amplitude**: $|C| = \left|\frac{\theta_{\text{coherent}}}{\theta_{\text{eq17}}}\right| = \frac{|\theta_{\text{coherent}}|}{|\theta_{\text{eq17}}|}$
- **Phase**: $\arg(C) = \arg(\theta_{\text{coherent}}) - \arg(\theta_{\text{eq17}})$ (in **radians**)

---

## Source File Documentation

### `coherent_deflection.py`

This module contains the core analytical and numerical modeling routines for coherent deflection and Eq. (17) approximations.

- **`MaterialParams`**: Dataclass encapsulating thermophysical and elastic properties:
  - `name: str` — Material identifier.
  - `Lambda: float` — Thermal conductivity $[{\rm W/(m\cdot K)}]$.
  - `C: float` — Volumetric heat capacity $[{\rm J/(m^3\cdot K)}]$.
  - `alpha_T: float` — Linear coefficient of thermal expansion $[{\rm 1/K}]$.
  - `nu: float` — Poisson's ratio.
  - `D: float` — Derived property returning thermal diffusivity $D = \Lambda / C$ $[{\rm m^2/s}]$.
  - *Standard presets included*: `NI` (Nickel), `POLYSTYRENE`, `SRTIO3`, and `AU` (Gold).

- **`compute_g_rigorous_scalar(u, v)`**:
  Computes the coherent diffraction split-detector kernel $g(u, v)$ using numerical quadrature (`scipy.integrate.quad`). Returns $J_1(v)$ in the limit $u < 10^{-6}$.

- **`precompute_g_kernel(k_arr, w_probe, r0)`**:
  Vectorized helper that precomputes $g(u, v)$ over a 1D array of spatial frequencies $k$.

- **`compute_pbd_theta(material, f, r0, w_pump, w_probe, P0, mode, n_k, k_cut_factor)`**:
  Computes the complex probe beam deflection angle $\tilde{\theta}(f)$ using Gauss-Legendre quadrature (`np.polynomial.legendre.leggauss`).
  - Supported modes:
    - `"rigorous"`: Rigorous coherent diffraction theory using $g(u, v)$.
    - `"eq17"`: Equation (17) convolution approximation using $J_1(k r_0)$ and $w_{\text{eff}} = \sqrt{w_{\text{pump}}^2 + w_{\text{probe}}^2}$.
    - `"center_slope"`: Surface slope evaluated at the probe center with RMS radius $r_{\text{rms}} = w_{\text{eff}}/\sqrt{2}$.

---

### `run_analysis.py`

This script executes the numerical analysis and plot generation exclusively for single-layer bare Nickel (Ni):
- $\Lambda = 90.0\,{\rm W/(m\cdot K)}$
- $C = 3.96\times 10^6\,{\rm J/(m^3\cdot K)}$
- $D = 2.2727\times 10^{-5}\,{\rm m^2/s}$
- $\alpha_T = 13.0\times 10^{-6}\,{\rm K^{-1}}$
- $\nu = 0.31$

The script contains:
- **`find_characteristic_frequency(r0, w_pump, w_probe)`**:
  Finds the characteristic thermal frequency $f_c$ where the out-of-phase signal $|Y(f)| = |\text{Im}(\theta)|$ reaches its maximum. For $w_{\text{pump}} = w_{\text{probe}} = r_0 = 13.5\,\mu\text{m}$, $f_c = 48696.5\,\text{Hz}$ ($48.70\,\text{kHz}$).
- **`run_case_1(fc, w0, r0, n_pts)`**:
  Calculates and prints amplitude and phase of $C(f)$ over $[0.1 f_c, 10 f_c]$.
- **`run_case_2(fc, w0, n_pts)`**:
  Calculates and prints amplitude and phase of $C(r_0)$ for offsets $r_0 \in [10, 50]\,\mu\text{m}$ at $f = f_c$.
- **`run_case_3(fc, r0, r_rms, n_pts)`**:
  Calculates and prints amplitude and phase of $C(w_{\text{probe}})$ as $w_{\text{probe}}$ varies from $0$ to $\sqrt{2}\times 13.5\,\mu\text{m}$ ($19.09\,\mu\text{m}$) with $r_{\text{rms}} = 13.5\,\mu\text{m}$ fixed ($w_{\text{pump}} = \sqrt{2 r_{\text{rms}}^2 - w_{\text{probe}}^2}$).
- **`plot_all_cases(case1_data, case2_data, case3_data, fc)`**:
  Generates and saves the composite figure `ni_correction_factor_analysis.png` and individual figures for each case.

---

## Analyzed Cases and Quantitative Findings for Nickel (Ni)

### Case 1: Frequency Dependence
- **Parameters**: $w_{\text{pump}} = 13.5\,\mu\text{m}$, $w_{\text{probe}} = 13.5\,\mu\text{m}$, beam offset $r_0 = 13.5\,\mu\text{m}$.
- **Frequency span**: $f \in [0.1 f_c, 10 f_c] = [4.870\,\text{kHz}, 486.965\,\text{kHz}]$, where $f_c = 48.70\,\text{kHz}$.

| Frequency $f$ | $f / f_c$ | Amplitude $|C|$ | Phase (rad) | Phase (deg) |
|:---|:---:|:---:|:---:|:---:|
| $4.870\,\text{kHz}$ | $0.10$ | $0.93700$ | $-0.00615$ | $-0.352^\circ$ |
| $9.784\,\text{kHz}$ | $0.20$ | $0.93406$ | $-0.00846$ | $-0.485^\circ$ |
| $24.807\,\text{kHz}$ | $0.51$ | $0.92807$ | $-0.01136$ | $-0.651^\circ$ |
| $47.577\,\text{kHz}$ | $0.98$ | $0.92259$ | $-0.01239$ | $-0.710^\circ$ |
| $95.593\,\text{kHz}$ | $1.96$ | $0.91645$ | $-0.01176$ | $-0.674^\circ$ |
| $242.364\,\text{kHz}$ | $4.98$ | $0.91012$ | $-0.00847$ | $-0.485^\circ$ |
| $486.965\,\text{kHz}$ | $10.00$ | $0.90747$ | $-0.00578$ | $-0.331^\circ$ |

- **Summary**:
  - $|C|$ decreases monotonically across frequency from $0.93700$ down to $0.90747$.
  - Phase $\arg(C)$ reaches a minimum of $-0.01243\,\text{rad}$ ($-0.712^\circ$) near $f_c$.

---

### Case 2: Beam Offset Dependence
- **Parameters**: $w_{\text{pump}} = 13.5\,\mu\text{m}$, $w_{\text{probe}} = 13.5\,\mu\text{m}$, frequency $f = f_c = 48.70\,\text{kHz}$.
- **Offset span**: $r_0 \in [10.0, 50.0]\,\mu\text{m}$.

| Offset $r_0$ | $r_0 / w_0$ | Amplitude $|C|$ | Phase (rad) | Phase (deg) |
|:---|:---:|:---:|:---:|:---:|
| $10.00\,\mu\text{m}$ | $0.74$ | $0.90869$ | $-0.01505$ | $-0.862^\circ$ |
| $13.64\,\mu\text{m}$ | $1.01$ | $0.92303$ | $-0.01226$ | $-0.702^\circ$ |
| $20.10\,\mu\text{m}$ | $1.49$ | $0.96426$ | $+0.00209$ | $+0.120^\circ$ |
| $29.80\,\mu\text{m}$ | $2.21$ | $1.03571$ | $+0.07293$ | $+4.179^\circ$ |
| $39.90\,\mu\text{m}$ | $2.96$ | $1.03963$ | $+0.05939$ | $+3.403^\circ$ |
| $50.00\,\mu\text{m}$ | $3.70$ | $1.05491$ | $+0.05230$ | $+2.997^\circ$ |

- **Summary**:
  - $|C|$ rises from $0.90869$ at small offset ($10\,\mu\text{m}$) and peaks at $1.06206$ around $r_0 \approx 47.7\,\mu\text{m}$.
  - Phase $\arg(C)$ crosses zero near $r_0 \approx 19.5\,\mu\text{m}$ and peaks at $+0.09298\,\text{rad}$ ($+5.327^\circ$) around $r_0 \approx 34\,\mu\text{m}$.

---

### Case 3: Probe Radius Dependence with Fixed RMS Radius
- **Parameters**: Offset $r_0 = 13.5\,\mu\text{m}$, frequency $f = f_c = 48.70\,\text{kHz}$, fixed RMS radius $r_{\text{rms}} = \sqrt{(w_{\text{pump}}^2 + w_{\text{probe}}^2)/2} = 13.5\,\mu\text{m}$.
- **Effective radius**: $w_{\text{eff}} = \sqrt{2} r_{\text{rms}} = 19.09\,\mu\text{m}$ (constant).
- **Beam radius sweep**: $w_{\text{probe}} \in [0.0, 19.09]\,\mu\text{m}$ with $w_{\text{pump}} = \sqrt{2 r_{\text{rms}}^2 - w_{\text{probe}}^2}$, such that $w_{\text{pump}}$ decreases from $19.09\,\mu\text{m}$ to $0\,\mu\text{m}$.

| $w_{\text{probe}}$ | $w_{\text{pump}}$ | $r_{\text{rms}}$ | Amplitude $|C|$ | Phase (rad) | Phase (deg) | Note |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| $0.00\,\mu\text{m}$ | $19.09\,\mu\text{m}$ | $13.50\,\mu\text{m}$ | $1.00000$ | $+0.00000$ | $+0.000^\circ$ | Point-probe limit ($u \to 0$, $g \to J_1$) |
| $4.05\,\mu\text{m}$ | $18.66\,\mu\text{m}$ | $13.50\,\mu\text{m}$ | $0.99224$ | $-0.00123$ | $-0.070^\circ$ | Small probe |
| $7.91\,\mu\text{m}$ | $17.38\,\mu\text{m}$ | $13.50\,\mu\text{m}$ | $0.97130$ | $-0.00455$ | $-0.261^\circ$ | Intermediate |
| $13.50\,\mu\text{m}$ | $13.50\,\mu\text{m}$ | $13.50\,\mu\text{m}$ | $0.92240$ | $-0.01240$ | $-0.711^\circ$ | Equal radii ($w_{\text{pump}} = w_{\text{probe}}$) |
| $16.01\,\mu\text{m}$ | $10.41\,\mu\text{m}$ | $13.50\,\mu\text{m}$ | $0.89553$ | $-0.01675$ | $-0.960^\circ$ | Large probe |
| $19.09\,\mu\text{m}$ | $0.00\,\mu\text{m}$ | $13.50\,\mu\text{m}$ | $0.86003$ | $-0.02253$ | $-1.291^\circ$ | Zero-radius pump limit ($w_{\text{pump}} = 0$) |

- **Summary**:
  - Isolates the explicit probe size effect: because $w_{\text{eff}}$ is held constant, $\theta_{\text{eq17}}$ remains completely unchanged across the entire sweep.
  - As $w_{\text{probe}}$ expands from $0$ to $19.09\,\mu\text{m}$, $|C|$ decreases smoothly from $1.00000$ to $0.86003$, and the phase retards smoothly from $0.00000\,\text{rad}$ to $-0.02253\,\text{rad}$.

---

## Generated Plots

Running [`run_analysis.py`](run_analysis.py) produces four high-resolution figures:

1. **`ni_correction_factor_analysis.png`**:
   - Comprehensive $3 \times 2$ composite layout illustrating Amplitude $|C|$ (left column) and Phase $\arg(C)$ in radians (right column) across all three cases.
2. **`case1_frequency_dependence.png`**:
   - Case 1 amplitude and phase vs. modulation frequency on semilog-x axes.
3. **`case2_offset_dependence.png`**:
   - Case 2 amplitude and phase vs. beam offset $r_0$ ($10$ to $50\,\mu\text{m}$).
4. **`case3_probe_radius_dependence.png`**:
   - Case 3 amplitude and phase vs. probe radius $w_{\text{probe}}$ ($0$ to $19.09\,\mu\text{m}$) with fixed $r_{\text{rms}} = 13.5\,\mu\text{m}$.

---

## Installation and Usage

### Prerequisites

Python 3.10+ with standard scientific libraries:

```bash
pip install numpy scipy matplotlib
```

### Running the Analysis

To execute the analysis and regenerate all figures:

```bash
python run_analysis.py
```
