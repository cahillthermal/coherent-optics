"""
run_analysis.py
---------------
Error analysis of Equation (17) approximation (center-slope of effective pump)
in comparison to the ground truth of rigorous coherent diffraction for single-layer
bare Nickel (Ni).

Material properties (Ni):
  - Thermal conductivity: Lambda = 90.0 W/(m K)
  - Volumetric heat capacity: C = 3.96 J/(cm^3 K) = 3.96e6 J/(m^3 K)
  - CTE: alpha_T = 13.0 ppm/K = 13.0e-6 1/K
  - Poisson's ratio: nu = 0.31
  - Thermal diffusivity: D = Lambda / C = 2.2727e-5 m^2/s

Methodology:
  - Ground truth: Rigorous coherent diffraction of Gaussian probe beam by surface deformation,
    interfering on a split detector in the Fourier plane.
  - Approximation: Equation (17) / Center slope approximation with effective 1/e^2 beam radius
    w_eff = sqrt(w_pump^2 + w_probe^2).
  - Analysis window: spans a factor of 100 in frequency from fc / 10 to 10 * fc,
    where fc is the characteristic frequency (position of maximum in |out-of-phase|).
  - Ratio plotting: uses log scale for the y-axis (log-log plot).
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar
from coherent_deflection import (
    NI,
    MaterialParams,
    compute_pbd_theta,
    simulate_2d_wave_optics,
    fit_thermal_conductivity
)

# Ensure UTF-8 output in Windows terminal
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Configure plot aesthetics
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.titlesize': 14,
    'lines.linewidth': 2.0,
    'lines.markersize': 5,
    'grid.alpha': 0.3
})


def find_characteristic_frequency(r0: float, w0: float = 8.3e-6) -> tuple[float, float, float]:
    """
    Finds the characteristic frequency fc where the out-of-phase signal |Y(f)| has a maximum.
    Returns: (fc, X_at_fc, Y_at_fc)
    """
    # Fine frequency sweep to locate peak
    f_coarse = np.logspace(2.0, 6.0, 100)
    th_coarse = compute_pbd_theta(NI, f_coarse, r0=r0, w_pump=w0, w_probe=w0, mode="rigorous")
    Y_coarse = np.imag(th_coarse)
    idx_max = np.argmax(np.abs(Y_coarse))
    f_guess = f_coarse[idx_max]

    # Refine with 1D scalar minimization of -|Y(f)|
    res = minimize_scalar(
        lambda log_f: -np.abs(np.imag(compute_pbd_theta(NI, np.exp(log_f), r0=r0, w_pump=w0, w_probe=w0, mode="rigorous"))),
        bounds=(np.log(f_guess * 0.5), np.log(f_guess * 2.0)),
        method='bounded'
    )
    fc = np.exp(res.x)
    th_peak = compute_pbd_theta(NI, fc, r0=r0, w_pump=w0, w_probe=w0, mode="rigorous")
    return float(fc), float(np.real(th_peak)), float(np.imag(th_peak))


def analyze_ni_ratio_and_signals(offsets: list[float] = [19.6e-6, 9.8e-6], w0: float = 8.3e-6):
    """
    Analyzes in-phase, out-of-phase, ratio (-X/Y on log y-axis), and error metrics
    across a 100x frequency window [fc / 10, 10 * fc] for bare Ni.
    """
    print("=" * 95)
    print("1. FREQUENCY RESPONSE & RATIO ANALYSIS FOR SINGLE-LAYER BARE NICKEL (Ni)")
    print(f"   Lambda = {NI.Lambda:.1f} W/(m K), C = {NI.C:.2e} J/(m^3 K), D = {NI.D:.4e} m^2/s, CTE = {NI.alpha_T*1e6:.1f} ppm/K")
    print("=" * 95)

    fig, axes = plt.subplots(3, 2, figsize=(14, 12))

    summary_records = []

    for col, r0 in enumerate(offsets):
        fc, X_fc, Y_fc = find_characteristic_frequency(r0, w0)
        ratio_fc = np.abs(X_fc) / np.abs(Y_fc)

        f_min = fc / 10.0
        f_max = fc * 10.0
        f_span = np.logspace(np.log10(f_min), np.log10(f_max), 50) # 50 points spanning 100x in freq

        # Calculate Rigorous (Ground Truth) vs Eq. 17 (Approximation)
        th_rig = compute_pbd_theta(NI, f_span, r0=r0, w_pump=w0, w_probe=w0, mode="rigorous")
        th_eq17 = compute_pbd_theta(NI, f_span, r0=r0, w_pump=w0, w_probe=w0, mode="eq17")

        X_rig = np.real(th_rig)
        Y_rig = np.imag(th_rig)
        ratio_rig = -X_rig / Y_rig

        X_eq17 = np.real(th_eq17)
        Y_eq17 = np.imag(th_eq17)
        ratio_eq17 = -X_eq17 / Y_eq17

        amp_rig = np.abs(th_rig)
        amp_eq17 = np.abs(th_eq17)

        phase_rig = np.angle(th_rig, deg=True)
        phase_eq17 = np.angle(th_eq17, deg=True)

        amp_err_eq17 = (amp_eq17 - amp_rig) / amp_rig * 100.0
        phase_err_eq17 = phase_eq17 - phase_rig
        ratio_err_eq17 = (ratio_eq17 - ratio_rig) / ratio_rig * 100.0

        # Discrepancy at peak frequency fc
        th_eq17_fc = compute_pbd_theta(NI, fc, r0=r0, w_pump=w0, w_probe=w0, mode="eq17")
        err_amp_fc = (np.abs(th_eq17_fc) - np.abs(X_fc + 1j * Y_fc)) / np.abs(X_fc + 1j * Y_fc) * 100.0
        err_phase_fc = np.angle(th_eq17_fc, deg=True) - np.angle(X_fc + 1j * Y_fc, deg=True)
        ratio_eq17_fc = -np.real(th_eq17_fc) / np.imag(th_eq17_fc)
        err_ratio_fc = (ratio_eq17_fc - ratio_fc) / ratio_fc * 100.0

        summary_records.append({
            'r0': r0,
            'fc': fc,
            'X_fc': X_fc,
            'Y_fc': Y_fc,
            'ratio_fc': ratio_fc,
            'err_amp_fc': err_amp_fc,
            'err_phase_fc': err_phase_fc,
            'err_ratio_fc': err_ratio_fc,
            'f_span': f_span,
            'th_rig': th_rig,
            'th_eq17': th_eq17,
            'ratio_rig': ratio_rig,
            'ratio_eq17': ratio_eq17
        })

        print(f"\nBeam Offset r0 = {r0*1e6:.1f} um (r0 / w0 = {r0/w0:.2f}):")
        print(f"  Characteristic Frequency (out-of-phase maximum): fc = {fc:.1f} Hz")
        print(f"  Analysis Window (100x span):                     [{f_min:.1f} Hz, {f_max:.1f} Hz]")
        print(f"  In-phase signal at fc:                           X = {X_fc:+.4e} rad (positive)")
        print(f"  Out-of-phase signal at fc:                       Y = {Y_fc:+.4e} rad (negative)")
        print(f"  Opposite signs verified:                         X > 0 is {X_fc > 0}, Y < 0 is {Y_fc < 0}")
        print(f"  Ratio |X| / |Y| at fc:                           {ratio_fc:.4f}  (cf. pi/2 = {np.pi/2:.4f})")
        print(f"  At fc: Eq. 17 Amp Err = {err_amp_fc:+.2f}%, Phase Err = {err_phase_fc:+.3f} deg, Ratio Err = {err_ratio_fc:+.2f}%")

        # Row 0: In-phase X and Out-of-phase Y
        ax0 = axes[0, col]
        ax0.semilogx(f_span, X_rig * 1e3, 'b-', label='Rigorous In-phase (X > 0)')
        ax0.semilogx(f_span, Y_rig * 1e3, 'r-', label='Rigorous Out-of-phase (Y < 0)')
        ax0.semilogx(f_span, X_eq17 * 1e3, 'b--', label='Eq. 17 In-phase')
        ax0.semilogx(f_span, Y_eq17 * 1e3, 'r--', label='Eq. 17 Out-of-phase')
        ax0.axvline(fc, color='gray', linestyle=':', label=f'fc = {fc:.0f} Hz')
        ax0.set_title(f"Ni: In-phase & Out-of-phase (r0 = {r0*1e6:.1f} um)")
        ax0.set_xlabel("Frequency (Hz)")
        ax0.set_ylabel("Deflection Angle (mrad / W)")
        ax0.grid(True)
        ax0.legend()

        # Row 1: Lock-in Ratio -X / Y on LOG-LOG Axes
        ax1 = axes[1, col]
        ax1.loglog(f_span, ratio_rig, 'k-', label='Rigorous Ground Truth')
        ax1.loglog(f_span, ratio_eq17, 'b--', label='Eq. 17 Approximation')
        ax1.axvline(fc, color='gray', linestyle=':', label=f'fc = {fc:.0f} Hz')
        ax1.axhline(np.pi / 2.0, color='green', linestyle='-.', alpha=0.7, label='Ratio = pi/2')
        ax1.set_title(f"Ni: Lock-in Ratio -X/Y (Log-Log) (r0 = {r0*1e6:.1f} um)")
        ax1.set_xlabel("Frequency (Hz)")
        ax1.set_ylabel("Ratio -X / Y (Log Scale)")
        ax1.grid(True, which="both")
        ax1.legend()

        # Row 2: Relative Error of Eq. 17 vs. Rigorous
        ax2 = axes[2, col]
        ax2.semilogx(f_span, amp_err_eq17, 'b-o', markevery=4, label='Amplitude Error (%)')
        ax2.semilogx(f_span, ratio_err_eq17, 'g-s', markevery=4, label='Ratio Error (%)')
        ax2.axvline(fc, color='gray', linestyle=':')
        ax2.set_title(f"Ni: Error in Eq. 17 vs Rigorous (r0 = {r0*1e6:.1f} um)")
        ax2.set_xlabel("Frequency (Hz)")
        ax2.set_ylabel("Error (%)")
        ax2.grid(True)
        ax2.legend()

    plt.tight_layout()
    fig.savefig("ni_fd_pbd_analysis.png", dpi=300)
    print("\nSaved Ni frequency response & ratio figure to: ni_fd_pbd_analysis.png")
    plt.close(fig)

    return summary_records


def analyze_ni_thermal_conductivity_fitting(summary_records: list[dict], w0: float = 8.3e-6):
    """
    Fits thermal conductivity Lambda using Eq. (17) on the synthetic Rigorous data
    over the 100x frequency window [fc / 10, 10 * fc].
    Plots ratio and phase fits with log y-axis for ratio.
    """
    print("\n" + "=" * 95)
    print("2. THERMAL CONDUCTIVITY FITTING OVER 100x FREQUENCY WINDOW [fc/10, 10*fc]")
    print("=" * 95)

    print(f"{'Offset r0':<12} | {'fc (Hz)':<10} | {'True Lambda':<14} | {'Phase Fit':<20} | {'-X/Y Ratio Fit':<20} | {'Y(f) Shape Fit':<20}")
    print("-" * 105)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    for i, rec in enumerate(summary_records):
        r0 = rec['r0']
        fc = rec['fc']
        f_span = rec['f_span']
        th_rig = rec['th_rig']
        th_eq17_true = rec['th_eq17']

        fit_phase, err_phase = fit_thermal_conductivity(
            NI, f_span, th_rig, w_pump=w0, w_probe=w0, r0=r0, fit_mode="phase"
        )
        fit_ratio, err_ratio = fit_thermal_conductivity(
            NI, f_span, th_rig, w_pump=w0, w_probe=w0, r0=r0, fit_mode="ratio"
        )
        fit_y, err_y = fit_thermal_conductivity(
            NI, f_span, th_rig, w_pump=w0, w_probe=w0, r0=r0, fit_mode="out_of_phase_normalized"
        )

        print(
            f"{r0*1e6:<6.1f} um     | {fc:<10.0f} | {NI.Lambda:<14.3f} | "
            f"{fit_phase:<7.3f} ({err_phase:+.2f}%)     | "
            f"{fit_ratio:<7.3f} ({err_ratio:+.2f}%)     | "
            f"{fit_y:<7.3f} ({err_y:+.2f}%)"
        )

        mat_fit_ratio = MaterialParams(name="Ni_fit_ratio", Lambda=fit_ratio, C=NI.C, alpha_T=NI.alpha_T, nu=NI.nu)
        mat_fit_phase = MaterialParams(name="Ni_fit_phase", Lambda=fit_phase, C=NI.C, alpha_T=NI.alpha_T, nu=NI.nu)

        th_eq17_fit_ratio = compute_pbd_theta(mat_fit_ratio, f_span, r0=r0, w_pump=w0, w_probe=w0, mode="eq17")
        th_eq17_fit_phase = compute_pbd_theta(mat_fit_phase, f_span, r0=r0, w_pump=w0, w_probe=w0, mode="eq17")

        # Row 0: Ratio -X / Y on LOG-LOG AXES (Log y-axis as requested)
        ax_ratio = axes[0, i]
        ratio_rig = -np.real(th_rig) / np.imag(th_rig)
        ratio_true = -np.real(th_eq17_true) / np.imag(th_eq17_true)
        ratio_fit = -np.real(th_eq17_fit_ratio) / np.imag(th_eq17_fit_ratio)

        ax_ratio.loglog(f_span, ratio_rig, 'b-', label='Rigorous (Synthetic Ground Truth)')
        ax_ratio.loglog(f_span, ratio_true, 'r--', label=f'Eq. 17 at True Lambda={NI.Lambda:.0f}')
        ax_ratio.loglog(f_span, ratio_fit, 'g:', label=f'Eq. 17 Fitted Lambda={fit_ratio:.2f} ({err_ratio:+.1f}%)')
        ax_ratio.axvline(fc, color='gray', linestyle=':', label=f'fc = {fc:.0f} Hz')
        ax_ratio.set_title(f"Ni Ratio -X/Y (Log-Log) [fc/10, 10*fc] (r0={r0*1e6:.1f} um)")
        ax_ratio.set_xlabel("Frequency (Hz)")
        ax_ratio.set_ylabel("-X / Y Ratio (Log Scale)")
        ax_ratio.grid(True, which="both")
        ax_ratio.legend()

        # Row 1: Phase (deg)
        ax_phase = axes[1, i]
        phase_rig = np.angle(th_rig, deg=True)
        phase_true = np.angle(th_eq17_true, deg=True)
        phase_fit = np.angle(th_eq17_fit_phase, deg=True)

        ax_phase.semilogx(f_span, phase_rig, 'b-', label='Rigorous (Synthetic Ground Truth)')
        ax_phase.semilogx(f_span, phase_true, 'r--', label=f'Eq. 17 at True Lambda={NI.Lambda:.0f}')
        ax_phase.semilogx(f_span, phase_fit, 'g:', label=f'Eq. 17 Fitted Lambda={fit_phase:.2f} ({err_phase:+.1f}%)')
        ax_phase.axvline(fc, color='gray', linestyle=':')
        ax_phase.set_title(f"Ni Phase vs Freq [fc/10, 10*fc] (r0={r0*1e6:.1f} um)")
        ax_phase.set_xlabel("Frequency (Hz)")
        ax_phase.set_ylabel("Phase (deg)")
        ax_phase.grid(True)
        ax_phase.legend()

    plt.tight_layout()
    fig.savefig("ni_fit_comparison.png", dpi=300)
    print("Saved Ni fitting comparison figure to: ni_fit_comparison.png")
    plt.close(fig)


def analyze_ni_offset_dependence(w0: float = 8.3e-6):
    """
    Analyzes error as a function of pump-probe beam offset r0 for Ni.
    """
    print("\n" + "=" * 95)
    print("3. BEAM OFFSET DEPENDENCE FOR Ni (w0 = 8.3 um)")
    print("=" * 95)

    r0_arr = np.linspace(4.0e-6, 35.0e-6, 50)
    # Evaluate at intermediate frequency f = 50 kHz
    f_test = 50000.0

    th_rig_list = []
    th_eq17_list = []

    for r in r0_arr:
        th_rig_list.append(compute_pbd_theta(NI, f_test, r0=r, w_pump=w0, w_probe=w0, mode="rigorous"))
        th_eq17_list.append(compute_pbd_theta(NI, f_test, r0=r, w_pump=w0, w_probe=w0, mode="eq17"))

    th_rig = np.array(th_rig_list)
    th_eq17 = np.array(th_eq17_list)

    amp_err_eq17 = (np.abs(th_eq17) - np.abs(th_rig)) / np.abs(th_rig) * 100.0
    phase_err_eq17 = np.angle(th_eq17, deg=True) - np.angle(th_rig, deg=True)

    ratio_rig = -np.real(th_rig) / np.imag(th_rig)
    ratio_eq17 = -np.real(th_eq17) / np.imag(th_eq17)
    ratio_err_eq17 = (ratio_eq17 - ratio_rig) / ratio_rig * 100.0

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    ax1.plot(r0_arr / w0, amp_err_eq17, 'b-o', markevery=3, label='Amplitude Error (%)')
    ax1.plot(r0_arr / w0, ratio_err_eq17, 'g-s', markevery=3, label='Ratio Error (%)')
    ax1.axvline(19.6 / 8.3, color='gray', linestyle=':', label='Standard r0 = 19.6 um (2.36 w0)')
    ax1.axvline(9.8 / 8.3, color='orange', linestyle=':', label='Standard r0 = 9.8 um (1.18 w0)')
    ax1.set_xlabel("Beam Offset r0 / w0")
    ax1.set_ylabel("Error (%)")
    ax1.set_title("Ni: Eq. 17 Error vs Beam Offset (f = 50 kHz)")
    ax1.grid(True)
    ax1.legend()

    ax2.plot(r0_arr / w0, phase_err_eq17, 'b-o', markevery=3)
    ax2.axvline(19.6 / 8.3, color='gray', linestyle=':')
    ax2.axvline(9.8 / 8.3, color='orange', linestyle=':')
    ax2.set_xlabel("Beam Offset r0 / w0")
    ax2.set_ylabel("Phase Error (deg)")
    ax2.set_title("Ni: Phase Error vs Beam Offset (f = 50 kHz)")
    ax2.grid(True)

    plt.tight_layout()
    fig.savefig("ni_offset_dependence.png", dpi=300)
    print("Saved Ni offset dependence figure to: ni_offset_dependence.png")
    plt.close(fig)

    for r_check in [9.8e-6, 19.6e-6]:
        idx = np.argmin(np.abs(r0_arr - r_check))
        print(f"  At offset r0 = {r_check*1e6:.1f} um ({r_check/w0:.2f} w0):")
        print(f"    Eq. 17 vs. Rigorous: Amplitude Error = {amp_err_eq17[idx]:+.2f}%, Phase Error = {phase_err_eq17[idx]:+.3f} deg, Ratio Error = {ratio_err_eq17[idx]:+.2f}%")


def cross_validate_ni_2d_wave_optics(f: float = 50000.0, r0: float = 19.6e-6, w0: float = 8.3e-6):
    """
    Direct cross-validation with 2D FFT wave-optics simulation for Ni.
    """
    print("\n" + "=" * 95)
    print("4. CROSS-VALIDATION: 1D HANKEL vs 2D FFT WAVE OPTICS (Ni, f = 50 kHz)")
    print("=" * 95)

    th_1d_rig = compute_pbd_theta(NI, f, r0=r0, w_pump=w0, w_probe=w0, mode="rigorous")
    th_1d_eq17 = compute_pbd_theta(NI, f, r0=r0, w_pump=w0, w_probe=w0, mode="eq17")
    th_2d_fft = simulate_2d_wave_optics(NI, f, r0=r0, w_pump=w0, w_probe=w0, N=2048, L=160e-6)

    diff_fft_1d = (th_2d_fft - th_1d_rig) / th_1d_rig * 100.0

    print(f"  1D Rigorous Coherent Deflection: {np.abs(th_1d_rig):.6e} rad, phase: {np.angle(th_1d_rig, deg=True):.3f} deg")
    print(f"  2D FFT Wave-Optics Simulation:   {np.abs(th_2d_fft):.6e} rad, phase: {np.angle(th_2d_fft, deg=True):.3f} deg")
    print(f"  Agreement between 1D and 2D:     Amplitude diff = {np.abs(diff_fft_1d):.2f}%")
    print(f"  1D Eq. 17 Approximation:         {np.abs(th_1d_eq17):.6e} rad, phase: {np.angle(th_1d_eq17, deg=True):.3f} deg")
    print(f"  Discrepancy (Eq. 17 vs 1D Rig):   Amp diff = {(np.abs(th_1d_eq17)-np.abs(th_1d_rig))/np.abs(th_1d_rig)*100:+.2f}%, Phase diff = {np.angle(th_1d_eq17, deg=True)-np.angle(th_1d_rig, deg=True):+.3f} deg")


if __name__ == "__main__":
    records = analyze_ni_ratio_and_signals()
    analyze_ni_thermal_conductivity_fitting(records)
    analyze_ni_offset_dependence()
    cross_validate_ni_2d_wave_optics()
    print("\n" + "=" * 95)
    print("NICKEL (Ni) COMPREHENSIVE ERROR ANALYSIS COMPLETE.")
    print("=" * 95)
