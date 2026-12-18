"""
coherent_deflection.py
----------------------
Rigorous coherent diffraction theory vs. Equation 17 approximation for 
Frequency-Domain Probe Beam Deflection (FD-PBD) thermoelastic measurements.

References:
- Jinchi Sun, Guangxin Lv, and David G. Cahill, Rev. Sci. Instrum. 94, 014903 (2023).
  Section II.A: Isotropic free thermal expansion model.
"""

from dataclasses import dataclass
import numpy as np
from scipy.special import erf, jv
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, curve_fit


@dataclass
class MaterialParams:
    name: str
    Lambda: float     # Thermal conductivity [W/(m K)]
    C: float          # Volumetric heat capacity [J/(m^3 K)]
    alpha_T: float    # Linear thermal expansion coefficient [1/K]
    nu: float         # Poisson's ratio

    @property
    def D(self) -> float:
        """Thermal diffusivity [m^2/s]."""
        return self.Lambda / self.C


# Standard materials from Table I of Sun et al. (2023)
# Single-layer material: Nickel (Ni)
# Thermal conductivity: 90 W/(m K)
# Volumetric heat capacity: 3.96 J/(cm^3 K) = 3.96e6 J/(m^3 K)
# CTE: 13 ppm/K = 13e-6 1/K
# Poisson's ratio: 0.31
NI = MaterialParams(
    name="Ni",
    Lambda=90.0,
    C=3.96e6,
    alpha_T=13.0e-6,
    nu=0.31
)

POLYSTYRENE = MaterialParams(
    name="Polystyrene",
    Lambda=0.156,
    C=1.3e6,
    alpha_T=73.0e-6,
    nu=0.35
)

SRTIO3 = MaterialParams(
    name="SrTiO3",
    Lambda=11.0,
    C=2.75e6,
    alpha_T=10.4e-6,
    nu=0.24
)

AU = MaterialParams(
    name="Au",
    Lambda=315.0,
    C=2.48e6,
    alpha_T=14.2e-6,
    nu=0.44
)


def compute_g_rigorous_scalar(u: float, v: float) -> float:
    """
    Computes the coherent diffraction split-detector kernel:
      g(u, v) = 1 / (sqrt(pi) * u) * int_0^{pi/2} sin(v * cos(psi)) * erf(u * cos(psi)) d_psi
    For u -> 0, g(u, v) -> J_1(v).
    """
    if u < 1e-6:
        return float(jv(1, v))
    val, _ = quad(lambda psi: np.sin(v * np.cos(psi)) * erf(u * np.cos(psi)), 0.0, np.pi / 2.0)
    return float(val / (np.sqrt(np.pi) * u))


def precompute_g_kernel(k_arr: np.ndarray, w_probe: float, r0: float) -> np.ndarray:
    """
    Vectorized computation of g(u, v) over the integration array k_arr.
    u = w_probe * k / (2 * sqrt(2))
    v = k * r0
    """
    u_arr = w_probe * k_arr / (2.0 * np.sqrt(2.0))
    v_arr = k_arr * r0
    g_arr = np.empty_like(u_arr)
    for i, (u, v) in enumerate(zip(u_arr, v_arr)):
        g_arr[i] = compute_g_rigorous_scalar(u, v)
    return g_arr


def compute_pbd_theta(
    material: MaterialParams,
    f: np.ndarray | float,
    r0: float = 19.6e-6,
    w_pump: float = 8.3e-6,
    w_probe: float = 8.3e-6,
    P0: float = 1.0,
    mode: str = "rigorous",
    n_k: int = 140,
    k_cut_factor: float = 4.5
) -> np.ndarray | complex:
    """
    Computes the complex probe beam deflection angle theta(f) for a single-layer semi-infinite sample.

    Modes:
      - 'rigorous': Coherent diffraction of Gaussian probe beam onto split-cell detector in Fourier plane.
      - 'eq17': Equation 17 convolution approximation (w_eff^2 = w_pump^2 + w_probe^2, kernel = J_1(k*r0)).
      - 'center_slope': Slope evaluated at probe center using effective pump radius r_rms = sqrt((w_pump^2+w_probe^2)/2).
    """
    f_arr = np.atleast_1d(f)
    omega_arr = 2.0 * np.pi * f_arr
    D = material.D

    w_eff2 = w_pump**2 + w_probe**2
    r_rms2 = 0.5 * w_eff2

    k_max = k_cut_factor / np.sqrt(w_eff2 if mode != "center_slope" else r_rms2)
    nodes, weights = np.polynomial.legendre.leggauss(n_k)
    k_arr = 0.5 * k_max * (nodes + 1.0)
    w_scaled = 0.5 * k_max * weights

    # Kernel selection
    v_arr = k_arr * r0
    if mode == "rigorous":
        kernel = precompute_g_kernel(k_arr, w_probe, r0)
        damp = np.exp(-w_eff2 * (k_arr**2) / 8.0)
    elif mode == "eq17":
        kernel = jv(1, v_arr)
        damp = np.exp(-w_eff2 * (k_arr**2) / 8.0)
    elif mode == "center_slope":
        kernel = jv(1, v_arr)
        damp = np.exp(-r_rms2 * (k_arr**2) / 8.0)
    else:
        raise ValueError(f"Unknown mode: {mode}")

    # Broad cast over frequency (N_f, 1) and k (1, n_k)
    k_2d = k_arr[None, :]
    w_2d = w_scaled[None, :]
    kernel_2d = kernel[None, :]
    damp_2d = damp[None, :]

    q2_2d = (1j * omega_arr[:, None] / D)
    zeta_2d = np.sqrt(k_2d**2 + q2_2d)

    # Point transfer function H(k, omega) from Eq. (14)
    # H = 2 * (1 + nu) * alpha_T / (Lambda * zeta * (k + zeta))
    H_2d = (2.0 * (1.0 + material.nu) * material.alpha_T * P0) / (
        material.Lambda * zeta_2d * (k_2d + zeta_2d)
    )

    # Deflection angle integrand: (1 / pi) * H * damp * kernel * k^2
    # Deflection angle theta is outward (positive in-phase at low frequency)
    integrand = (1.0 / np.pi) * H_2d * damp_2d * kernel_2d * (k_2d**2)
    theta = np.sum(integrand * w_2d, axis=1)

    if np.ndim(f) == 0:
        return theta[0]
    return theta


def simulate_2d_wave_optics(
    material: MaterialParams,
    f: float,
    r0: float = 19.6e-6,
    w_pump: float = 8.3e-6,
    w_probe: float = 8.3e-6,
    wavelength: float = 640e-9,
    P0: float = 1.0,
    N: int = 2048,
    L: float = 160e-6,
    n_k: int = 150
) -> complex:
    """
    Direct 2D wave-optics / Fourier optics simulation using FFT.
    Evaluates surface height field Z(x, y), reflects probe beam,
    computes far-field / back-pupil plane intensity, and evaluates
    split detector signal (upper minus lower cell).
    """
    dx = L / N
    x = (np.arange(N) - N / 2.0) * dx
    X, Y = np.meshgrid(x, x)
    R = np.sqrt(X**2 + Y**2)

    omega = 2.0 * np.pi * f
    q2 = 1j * omega / material.D

    # Compute Z(r) via inverse Hankel transform
    k_max = 5.0 / w_pump
    nodes, weights = np.polynomial.legendre.leggauss(n_k)
    k_arr = 0.5 * k_max * (nodes + 1.0)
    w_scaled = 0.5 * k_max * weights

    zeta = np.sqrt(k_arr**2 + q2)
    H_k = (2.0 * (1.0 + material.nu) * material.alpha_T * P0) / (
        material.Lambda * zeta * (k_arr + zeta)
    )
    Z_tilde = H_k * np.exp(-w_pump**2 * (k_arr**2) / 8.0)

    # Radial integration for Z(R) using fast 1D radial interpolation
    r_1d = np.linspace(0.0, np.sqrt(2.0) * L / 2.0, 2000)
    kr_1d = np.outer(k_arr, r_1d)
    j0_vals = jv(0, kr_1d)
    Z_1d = (1.0 / (2.0 * np.pi)) * np.dot(w_scaled * k_arr * Z_tilde, j0_vals)
    Z_field = np.interp(R, r_1d, Z_1d)

    # Incident probe centered at (r0, 0)
    E_inc = np.exp(-((X - r0)**2 + Y**2) / w_probe**2)
    k_opt = 2.0 * np.pi / wavelength

    # First-order perturbation: delta_E = 2i * k_opt * Z * E_inc
    delta_E = 2j * k_opt * Z_field * E_inc

    E_fft_inc = np.fft.fftshift(np.fft.fft2(E_inc))
    E_fft_delta = np.fft.fftshift(np.fft.fft2(delta_E))

    # Interference term on detector
    dI = 2.0 * np.conj(E_fft_inc) * E_fft_delta

    kx = 2.0 * np.pi * np.fft.fftshift(np.fft.fftfreq(N, dx))
    KX, _ = np.meshgrid(kx, kx)

    # Split detector along positive deflection axis
    delta_S = -(np.sum(dI[KX > 0]) - np.sum(dI[KX < 0]))
    S_tot = np.sum(np.abs(E_fft_inc)**2)

    # Convert to theta using Eq. (41): delta_S / S_tot = sqrt(8*pi) * w_probe / wavelength * theta
    theta_fft = (delta_S / S_tot) / (np.sqrt(8.0 * np.pi) * w_probe / wavelength)
    return theta_fft


def fit_thermal_conductivity(
    material: MaterialParams,
    f_arr: np.ndarray,
    target_theta: np.ndarray,
    w_pump: float = 8.3e-6,
    w_probe: float = 8.3e-6,
    r0: float = 19.6e-6,
    fit_mode: str = "phase"  # 'phase', 'out_of_phase', or 'ratio'
) -> tuple[float, float]:
    """
    Fits the thermal conductivity Lambda using the Eq. 17 approximation model
    to synthetic data generated by the Rigorous model.
    Returns: (fitted_Lambda, relative_error_pct)
    """
    true_Lambda = material.Lambda

    if fit_mode == "phase":
        target_val = np.angle(target_theta)

        def loss(log_lambda):
            test_mat = MaterialParams(
                name=material.name,
                Lambda=np.exp(log_lambda),
                C=material.C,
                alpha_T=material.alpha_T,
                nu=material.nu
            )
            theta_pred = compute_pbd_theta(
                test_mat, f_arr, r0=r0, w_pump=w_pump, w_probe=w_probe, mode="eq17"
            )
            pred_val = np.angle(theta_pred)
            return float(np.sum((pred_val - target_val)**2))

    elif fit_mode == "ratio":
        # -X / Y ratio (commonly used in lock-in FDTR / FD-PBD)
        target_val = -np.real(target_theta) / np.imag(target_theta)

        def loss(log_lambda):
            test_mat = MaterialParams(
                name=material.name,
                Lambda=np.exp(log_lambda),
                C=material.C,
                alpha_T=material.alpha_T,
                nu=material.nu
            )
            theta_pred = compute_pbd_theta(
                test_mat, f_arr, r0=r0, w_pump=w_pump, w_probe=w_probe, mode="eq17"
            )
            pred_val = -np.real(theta_pred) / np.imag(theta_pred)
            return float(np.sum((pred_val - target_val)**2))

    elif fit_mode == "out_of_phase_normalized":
        # Shape of Y(f) normalized by peak value (amplitude-independent)
        target_y = -np.imag(target_theta)
        target_val = target_y / np.max(target_y)

        def loss(log_lambda):
            test_mat = MaterialParams(
                name=material.name,
                Lambda=np.exp(log_lambda),
                C=material.C,
                alpha_T=material.alpha_T,
                nu=material.nu
            )
            theta_pred = compute_pbd_theta(
                test_mat, f_arr, r0=r0, w_pump=w_pump, w_probe=w_probe, mode="eq17"
            )
            pred_y = -np.imag(theta_pred)
            pred_val = pred_y / np.max(pred_y)
            return float(np.sum((pred_val - target_val)**2))
    else:
        raise ValueError(f"Unknown fit mode: {fit_mode}")

    res = minimize_scalar(
        loss,
        bounds=(np.log(0.1 * true_Lambda), np.log(10.0 * true_Lambda)),
        method='bounded'
    )
    fitted_Lambda = np.exp(res.x)
    err_pct = (fitted_Lambda - true_Lambda) / true_Lambda * 100.0
    return float(fitted_Lambda), float(err_pct)
