"""
run_analysis.py
---------------
Numerical analysis and plots of the complex correction factor for Frequency-Domain
Probe Beam Deflection (FD-PBD) thermoelastic measurements on a single-layer Nickel (Ni) sample.

The complex correction factor C is defined as:
    C = theta_coherent / theta_eq17
where:
    - theta_coherent is the signal calculated using the coherent diffraction model (mode='rigorous')
    - theta_eq17 is the signal calculated using the approximation of Eq. 17 of Sun et al. (mode='eq17')

Cases analyzed:
1) Pump and probe radii = 13.5 um, beam offset = 13.5 um:
   Frequency range from 0.1 * fc to 10 * fc, where fc is the characteristic frequency (peak |out-of-phase|).
   Phase plotted in units of radians.
2) Pump and probe radii = 13.5 um, characteristic frequency fc:
   Beam offsets from 10 to 50 um.
   Phase plotted in units of radians.
3) Beam offset = 13.5 um, characteristic frequency fc:
   Probe radius varying from 0 to sqrt(2) * 13.5 um (~19.09 um) while keeping the RMS value of pump and probe radius
   fixed at 13.5 um (i.e. sqrt((w_pump^2 + w_probe^2) / 2) = 13.5 um), so that w_pump decreases to zero.
   Phase plotted in units of radians.
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar
from coherent_deflection import NI, compute_pbd_theta

# Ensure UTF-8 output in Windows console
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Configure matplotlib aesthetics
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.titlesize': 14,
    'lines.linewidth': 2.0,
    'grid.alpha': 0.3
})


def find_characteristic_frequency(
    r0: float = 13.5e-6,
    w_pump: float = 13.5e-6,
    w_probe: float = 13.5e-6
) -> float:
    """
    Finds the characteristic thermal frequency fc where the out-of-phase
    signal |Y(f)| has a maximum for the coherent diffraction model.
    """
    f_coarse = np.logspace(2.0, 6.0, 100)
    th_coarse = compute_pbd_theta(NI, f_coarse, r0=r0, w_pump=w_pump, w_probe=w_probe, mode="rigorous")
    Y_coarse = np.imag(th_coarse)
    idx_max = np.argmax(np.abs(Y_coarse))
    f_guess = f_coarse[idx_max]

    res = minimize_scalar(
        lambda log_f: -np.abs(np.imag(compute_pbd_theta(
            NI, np.exp(log_f), r0=r0, w_pump=w_pump, w_probe=w_probe, mode="rigorous"
        ))),
        bounds=(np.log(f_guess * 0.5), np.log(f_guess * 2.0)),
        method='bounded'
    )
    fc = float(np.exp(res.x))
    return fc


def run_case_1(fc: float, w0: float = 13.5e-6, r0: float = 13.5e-6, n_pts: int = 100):
    """
    Case 1:
    Pump and probe radii = 13.5 um, beam offset = 13.5 um.
    Frequencies from 0.1 * fc to 10 * fc.
    Calculate amplitude and phase (radians) of C = theta_coherent / theta_eq17.
    """
    print("=" * 85)
    print("CASE 1: Frequency Dependence [0.1 * fc, 10 * fc]")
    print(f"        w_pump = {w0*1e6:.1f} um, w_probe = {w0*1e6:.1f} um, offset r0 = {r0*1e6:.1f} um")
    print(f"        Characteristic frequency fc = {fc:.1f} Hz ({fc/1e3:.2f} kHz)")
    print("=" * 85)

    f_arr = np.logspace(np.log10(0.1 * fc), np.log10(10.0 * fc), n_pts)
    th_rig = compute_pbd_theta(NI, f_arr, r0=r0, w_pump=w0, w_probe=w0, mode="rigorous")
    th_eq17 = compute_pbd_theta(NI, f_arr, r0=r0, w_pump=w0, w_probe=w0, mode="eq17")

    C = th_rig / th_eq17
    amp = np.abs(C)
    phase_rad = np.angle(C)

    # Print numerical evaluation summary
    print(f"{'Frequency (kHz)':<18} | {'f / fc':<10} | {'|C| (Amplitude)':<18} | {'Phase (radians)':<18} | {'Phase (deg)':<12}")
    print("-" * 85)
    check_freq_multipliers = [0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0]
    for mult in check_freq_multipliers:
        f_val = mult * fc
        idx = np.argmin(np.abs(f_arr - f_val))
        print(f"{f_arr[idx]/1e3:<18.3f} | {f_arr[idx]/fc:<10.2f} | {amp[idx]:<18.5f} | {phase_rad[idx]:<+18.5f} | {np.degrees(phase_rad[idx]):<+12.3f}")

    print(f"\nSummary for Case 1:")
    print(f"  Amplitude range : [{np.min(amp):.5f}, {np.max(amp):.5f}]")
    print(f"  Phase range (rad): [{np.min(phase_rad):+.5f}, {np.max(phase_rad):+.5f}] rad")

    return f_arr, amp, phase_rad, C


def run_case_2(fc: float, w0: float = 13.5e-6, n_pts: int = 100):
    """
    Case 2:
    Pump and probe radii = 13.5 um, modulation frequency = fc.
    Beam offset r0 varying between 10 and 50 um.
    Calculate amplitude and phase (radians) of C = theta_coherent / theta_eq17.
    """
    print("\n" + "=" * 85)
    print("CASE 2: Beam Offset Dependence [10 um, 50 um] at Characteristic Frequency")
    print(f"        w_pump = {w0*1e6:.1f} um, w_probe = {w0*1e6:.1f} um, f = fc = {fc:.1f} Hz")
    print("=" * 85)

    r0_arr = np.linspace(10.0e-6, 50.0e-6, n_pts)
    th_rig_list = []
    th_eq17_list = []

    for r in r0_arr:
        th_rig_list.append(compute_pbd_theta(NI, fc, r0=r, w_pump=w0, w_probe=w0, mode="rigorous"))
        th_eq17_list.append(compute_pbd_theta(NI, fc, r0=r, w_pump=w0, w_probe=w0, mode="eq17"))

    th_rig = np.array(th_rig_list)
    th_eq17 = np.array(th_eq17_list)

    C = th_rig / th_eq17
    amp = np.abs(C)
    phase_rad = np.angle(C)

    # Print numerical evaluation summary
    print(f"{'Offset r0 (um)':<18} | {'r0 / w0':<10} | {'|C| (Amplitude)':<18} | {'Phase (radians)':<18} | {'Phase (deg)':<12}")
    print("-" * 85)
    check_offsets = [10.0e-6, 13.5e-6, 20.0e-6, 30.0e-6, 40.0e-6, 50.0e-6]
    for r_check in check_offsets:
        idx = np.argmin(np.abs(r0_arr - r_check))
        print(f"{r0_arr[idx]*1e6:<18.2f} | {r0_arr[idx]/w0:<10.2f} | {amp[idx]:<18.5f} | {phase_rad[idx]:<+18.5f} | {np.degrees(phase_rad[idx]):<+12.3f}")

    print(f"\nSummary for Case 2:")
    print(f"  Amplitude range : [{np.min(amp):.5f}, {np.max(amp):.5f}]")
    print(f"  Phase range (rad): [{np.min(phase_rad):+.5f}, {np.max(phase_rad):+.5f}] rad")

    return r0_arr, amp, phase_rad, C


def run_case_3(fc: float, r0: float = 13.5e-6, r_rms: float = 13.5e-6, n_pts: int = 100):
    """
    Case 3:
    Beam offset = 13.5 um, modulation frequency = fc.
    Probe radius w_probe varying from 0 to sqrt(2) * 13.5 um (~19.09 um).
    RMS value of pump and probe radius fixed at 13.5 um:
        sqrt((w_pump^2 + w_probe^2) / 2) = r_rms = 13.5 um
        ==> w_pump = sqrt(2 * r_rms^2 - w_probe^2)
        At w_probe = sqrt(2) * 13.5 um, w_pump = 0 um.
    Calculate amplitude and phase (radians) of C = theta_coherent / theta_eq17.
    """
    w_probe_max = np.sqrt(2.0) * r_rms
    print("\n" + "=" * 85)
    print("CASE 3: Probe Radius Dependence [0 um, sqrt(2)*13.5 um] with Fixed RMS Radius = 13.5 um")
    print(f"        Offset r0 = {r0*1e6:.1f} um, f = fc = {fc:.1f} Hz, r_rms = {r_rms*1e6:.1f} um")
    print(f"        w_eff = sqrt(2) * r_rms = {np.sqrt(2)*r_rms*1e6:.2f} um (constant)")
    print(f"        w_probe range: [0.0 um, {w_probe_max*1e6:.2f} um], w_pump range: [{w_probe_max*1e6:.2f} um, 0.0 um]")
    print("=" * 85)

    w_probe_arr = np.linspace(0.0, w_probe_max, n_pts)
    w_pump_arr = np.sqrt(np.maximum(0.0, 2.0 * r_rms**2 - w_probe_arr**2))

    th_rig_list = []
    th_eq17_list = []

    for wp, wb in zip(w_pump_arr, w_probe_arr):
        th_rig_list.append(compute_pbd_theta(NI, fc, r0=r0, w_pump=wp, w_probe=wb, mode="rigorous"))
        th_eq17_list.append(compute_pbd_theta(NI, fc, r0=r0, w_pump=wp, w_probe=wb, mode="eq17"))

    th_rig = np.array(th_rig_list)
    th_eq17 = np.array(th_eq17_list)

    C = th_rig / th_eq17
    amp = np.abs(C)
    phase_rad = np.angle(C)

    # Print numerical evaluation summary
    print(f"{'w_probe (um)':<14} | {'w_pump (um)':<14} | {'RMS (um)':<10} | {'|C| (Amplitude)':<16} | {'Phase (rad)':<14} | {'Phase (deg)':<12}")
    print("-" * 85)
    check_w_probes = [0.0, 4.0e-6, 8.0e-6, 13.5e-6, 16.0e-6, w_probe_max]
    for wb_check in check_w_probes:
        idx = np.argmin(np.abs(w_probe_arr - wb_check))
        rms_val = np.sqrt(0.5 * (w_pump_arr[idx]**2 + w_probe_arr[idx]**2))
        print(f"{w_probe_arr[idx]*1e6:<14.2f} | {w_pump_arr[idx]*1e6:<14.2f} | {rms_val*1e6:<10.2f} | {amp[idx]:<16.5f} | {phase_rad[idx]:<+14.5f} | {np.degrees(phase_rad[idx]):<+12.3f}")

    print(f"\nSummary for Case 3:")
    print(f"  Amplitude range : [{np.min(amp):.5f}, {np.max(amp):.5f}]")
    print(f"  Phase range (rad): [{np.min(phase_rad):+.5f}, {np.max(phase_rad):+.5f}] rad")
    print(f"  At w_probe = 0  : |C| = {amp[0]:.6f}, phase = {phase_rad[0]:+.6f} rad (exact point-probe limit)")
    print(f"  At w_probe = 13.5 um: |C| = {amp[np.argmin(np.abs(w_probe_arr - 13.5e-6))]:.5f}, phase = {phase_rad[np.argmin(np.abs(w_probe_arr - 13.5e-6))]:+.5f} rad (symmetric w_pump = w_probe)")
    print(f"  At w_pump = 0   : |C| = {amp[-1]:.6f}, phase = {phase_rad[-1]:+.6f} rad (w_probe = sqrt(2)*13.5 um)")

    return w_probe_arr, w_pump_arr, amp, phase_rad, C


def plot_all_cases(case1_data, case2_data, case3_data, fc: float):
    """
    Plots amplitude and phase (in radians) of the correction factor for all three cases.
    Generates a unified 3x2 figure as well as separate plots for each individual case.
    """
    f_arr, amp1, phase1, _ = case1_data
    r0_arr, amp2, phase2, _ = case2_data
    w_probe_arr, _, amp3, phase3, _ = case3_data

    # --- Combined 3x2 Figure ---
    fig, axes = plt.subplots(3, 2, figsize=(13, 13))

    # Case 1: Frequency dependence
    ax = axes[0, 0]
    ax.semilogx(f_arr / 1e3, amp1, 'b-', lw=2.2, label=r'$|C(f)|$')
    ax.axvline(fc / 1e3, color='gray', linestyle=':', label=f'$f_c$ = {fc/1e3:.2f} kHz')
    ax.set_title(r"Case 1: Amplitude $|C|$ vs. Frequency ($w = 13.5\,\mu$m, $r_0 = 13.5\,\mu$m)")
    ax.set_xlabel("Frequency (kHz)")
    ax.set_ylabel(r"Amplitude $|C| = |\theta_{\rm coherent} / \theta_{\rm eq17}|$")
    ax.grid(True)
    ax.legend()

    ax = axes[0, 1]
    ax.semilogx(f_arr / 1e3, phase1, 'r-', lw=2.2, label=r'$\arg(C(f))$')
    ax.axvline(fc / 1e3, color='gray', linestyle=':', label=f'$f_c$ = {fc/1e3:.2f} kHz')
    ax.set_title(r"Case 1: Phase $\arg(C)$ vs. Frequency ($w = 13.5\,\mu$m, $r_0 = 13.5\,\mu$m)")
    ax.set_xlabel("Frequency (kHz)")
    ax.set_ylabel("Phase (radians)")
    ax.grid(True)
    ax.legend()

    # Case 2: Offset dependence
    ax = axes[1, 0]
    ax.plot(r0_arr * 1e6, amp2, 'b-', lw=2.2, label=r'$|C(r_0)|$')
    ax.axvline(13.5, color='gray', linestyle=':', label=r'$r_0 = 13.5\,\mu$m')
    ax.set_title(r"Case 2: Amplitude $|C|$ vs. Beam Offset ($w = 13.5\,\mu$m, $f = f_c$)")
    ax.set_xlabel(r"Beam Offset $r_0$ ($\mu$m)")
    ax.set_ylabel(r"Amplitude $|C| = |\theta_{\rm coherent} / \theta_{\rm eq17}|$")
    ax.grid(True)
    ax.legend()

    ax = axes[1, 1]
    ax.plot(r0_arr * 1e6, phase2, 'r-', lw=2.2, label=r'$\arg(C(r_0))$')
    ax.axvline(13.5, color='gray', linestyle=':', label=r'$r_0 = 13.5\,\mu$m')
    ax.set_title(r"Case 2: Phase $\arg(C)$ vs. Beam Offset ($w = 13.5\,\mu$m, $f = f_c$)")
    ax.set_xlabel(r"Beam Offset $r_0$ ($\mu$m)")
    ax.set_ylabel("Phase (radians)")
    ax.grid(True)
    ax.legend()

    # Case 3: Probe radius dependence
    ax = axes[2, 0]
    ax.plot(w_probe_arr * 1e6, amp3, 'b-', lw=2.2, label=r'$|C(w_{\rm probe})|$')
    ax.axhline(1.0, color='gray', linestyle=':', label='Point probe limit (|C| = 1)')
    ax.axvline(13.5, color='orange', linestyle='--', alpha=0.7, label=r'$w_{\rm probe} = 13.5\,\mu$m')
    ax.set_title(r"Case 3: Amplitude $|C|$ vs. Probe Radius ($r_0 = 13.5\,\mu$m, $r_{\rm rms} = 13.5\,\mu$m)")
    ax.set_xlabel(r"Probe Radius $w_{\rm probe}$ ($\mu$m)")
    ax.set_ylabel(r"Amplitude $|C| = |\theta_{\rm coherent} / \theta_{\rm eq17}|$")
    ax.grid(True)
    ax.legend()

    ax = axes[2, 1]
    ax.plot(w_probe_arr * 1e6, phase3, 'r-', lw=2.2, label=r'$\arg(C(w_{\rm probe}))$')
    ax.axhline(0.0, color='gray', linestyle=':', label='Point probe limit (phase = 0)')
    ax.axvline(13.5, color='orange', linestyle='--', alpha=0.7, label=r'$w_{\rm probe} = 13.5\,\mu$m')
    ax.set_title(r"Case 3: Phase $\arg(C)$ vs. Probe Radius ($r_0 = 13.5\,\mu$m, $r_{\rm rms} = 13.5\,\mu$m)")
    ax.set_xlabel(r"Probe Radius $w_{\rm probe}$ ($\mu$m)")
    ax.set_ylabel("Phase (radians)")
    ax.grid(True)
    ax.legend()

    plt.tight_layout()
    fig.savefig("ni_correction_factor_analysis.png", dpi=300)
    print("\nSaved combined 3-case figure to: ni_correction_factor_analysis.png")
    plt.close(fig)

    # --- Individual Figures ---
    # Case 1
    fig1, (ax1a, ax1b) = plt.subplots(1, 2, figsize=(12, 4.8))
    ax1a.semilogx(f_arr / 1e3, amp1, 'b-', lw=2.2)
    ax1a.axvline(fc / 1e3, color='gray', linestyle=':', label=f'$f_c$ = {fc/1e3:.2f} kHz')
    ax1a.set_title("Case 1: Amplitude vs Frequency")
    ax1a.set_xlabel("Frequency (kHz)")
    ax1a.set_ylabel(r"Amplitude $|C|$")
    ax1a.grid(True)
    ax1a.legend()

    ax1b.semilogx(f_arr / 1e3, phase1, 'r-', lw=2.2)
    ax1b.axvline(fc / 1e3, color='gray', linestyle=':', label=f'$f_c$ = {fc/1e3:.2f} kHz')
    ax1b.set_title("Case 1: Phase vs Frequency")
    ax1b.set_xlabel("Frequency (kHz)")
    ax1b.set_ylabel("Phase (radians)")
    ax1b.grid(True)
    ax1b.legend()

    plt.tight_layout()
    fig1.savefig("case1_frequency_dependence.png", dpi=300)
    print("Saved Case 1 figure to: case1_frequency_dependence.png")
    plt.close(fig1)

    # Case 2
    fig2, (ax2a, ax2b) = plt.subplots(1, 2, figsize=(12, 4.8))
    ax2a.plot(r0_arr * 1e6, amp2, 'b-', lw=2.2)
    ax2a.axvline(13.5, color='gray', linestyle=':', label=r'$r_0 = 13.5\,\mu$m')
    ax2a.set_title("Case 2: Amplitude vs Beam Offset")
    ax2a.set_xlabel(r"Beam Offset $r_0$ ($\mu$m)")
    ax2a.set_ylabel(r"Amplitude $|C|$")
    ax2a.grid(True)
    ax2a.legend()

    ax2b.plot(r0_arr * 1e6, phase2, 'r-', lw=2.2)
    ax2b.axvline(13.5, color='gray', linestyle=':', label=r'$r_0 = 13.5\,\mu$m')
    ax2b.set_title("Case 2: Phase vs Beam Offset")
    ax2b.set_xlabel(r"Beam Offset $r_0$ ($\mu$m)")
    ax2b.set_ylabel("Phase (radians)")
    ax2b.grid(True)
    ax2b.legend()

    plt.tight_layout()
    fig2.savefig("case2_offset_dependence.png", dpi=300)
    print("Saved Case 2 figure to: case2_offset_dependence.png")
    plt.close(fig2)

    # Case 3
    fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(12, 4.8))
    ax3a.plot(w_probe_arr * 1e6, amp3, 'b-', lw=2.2)
    ax3a.axhline(1.0, color='gray', linestyle=':', label='Point-probe limit (|C| = 1)')
    ax3a.axvline(13.5, color='orange', linestyle='--', alpha=0.7, label=r'$w_{\rm probe} = 13.5\,\mu$m')
    ax3a.set_title(r"Case 3: Amplitude vs Probe Radius ($r_{\rm rms} = 13.5\,\mu$m)")
    ax3a.set_xlabel(r"Probe Radius $w_{\rm probe}$ ($\mu$m)")
    ax3a.set_ylabel(r"Amplitude $|C|$")
    ax3a.grid(True)
    ax3a.legend()

    ax3b.plot(w_probe_arr * 1e6, phase3, 'r-', lw=2.2)
    ax3b.axhline(0.0, color='gray', linestyle=':', label='Point-probe limit (phase = 0)')
    ax3b.axvline(13.5, color='orange', linestyle='--', alpha=0.7, label=r'$w_{\rm probe} = 13.5\,\mu$m')
    ax3b.set_title(r"Case 3: Phase vs Probe Radius ($r_{\rm rms} = 13.5\,\mu$m)")
    ax3b.set_xlabel(r"Probe Radius $w_{\rm probe}$ ($\mu$m)")
    ax3b.set_ylabel("Phase (radians)")
    ax3b.grid(True)
    ax3b.legend()

    plt.tight_layout()
    fig3.savefig("case3_probe_radius_dependence.png", dpi=300)
    print("Saved Case 3 figure to: case3_probe_radius_dependence.png")
    plt.close(fig3)


def main():
    print("#" * 85)
    print("FD-PBD CORRECTION FACTOR ANALYSIS FOR SINGLE-LAYER NICKEL (Ni)")
    print("Correction Factor C = theta_coherent / theta_eq17")
    print("#" * 85)

    # Base parameters for Case 1 and characteristic frequency
    w0 = 13.5e-6
    r0 = 13.5e-6

    # Determine characteristic frequency fc
    print("\nLocating characteristic frequency fc (peak |out-of-phase|)...")
    fc = find_characteristic_frequency(r0=r0, w_pump=w0, w_probe=w0)
    print(f"Determined characteristic frequency: fc = {fc:.1f} Hz ({fc/1e3:.2f} kHz)")

    # Execute Case 1
    case1_data = run_case_1(fc=fc, w0=w0, r0=r0, n_pts=100)

    # Execute Case 2
    case2_data = run_case_2(fc=fc, w0=w0, n_pts=100)

    # Execute Case 3
    case3_data = run_case_3(fc=fc, r0=r0, r_rms=13.5e-6, n_pts=100)

    # Generate all plots
    plot_all_cases(case1_data, case2_data, case3_data, fc=fc)

    print("\n" + "#" * 85)
    print("ANALYSIS COMPLETE FOR ALL 3 CASES.")
    print("#" * 85)


if __name__ == "__main__":
    main()
