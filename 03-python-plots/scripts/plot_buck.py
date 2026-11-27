from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from data_loader import load_ltspice_data


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    buck_path = root / "01-ltspice-buck" / "data" / "buck_transient.txt"
    out_dir = root / "03-python-plots" / "output"
    out_dir.mkdir(parents=True, exist_ok=True)

    data = load_ltspice_data(buck_path)
    t_ms = data[:, 0] * 1e3

    v_col = 2
    v_out = data[:, v_col]

    mask_ss = (t_ms >= 4.5) & (t_ms <= 5.0)
    v_out_ss_avg = float(np.mean(v_out[mask_ss]))

    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "legend.fontsize": 9,
    })

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.5, 6.5), dpi=300)

    ax1.plot(t_ms, v_out, color="#1f77b4", linewidth=1.2, label="V_out(t) [LTspice]")
    ax1.axhline(12.0, color="#555555", linestyle="--", linewidth=1.0, label="Ideal D·Vin (12.0 V)")
    ax1.axhline(
        v_out_ss_avg,
        color="#d62728",
        linestyle=":",
        linewidth=1.2,
        label=f"Steady-state avg 4.5–5.0 ms ({v_out_ss_avg:.2f} V)",
    )
    ax1.set_title("Buck Converter (24 V -> ~11.88 V @ 100 kHz, L=100 uH, C=47 uF, R=10 Ohm)")
    ax1.set_xlabel("Time [ms]")
    ax1.set_ylabel("Output Voltage V_out [V]")
    ax1.set_xlim(0.0, 5.0)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right")

    mask_zoom = (t_ms >= 4.73) & (t_ms <= 4.77)
    ax2.plot(
        t_ms[mask_zoom],
        v_out[mask_zoom],
        color="#1f77b4",
        linewidth=1.4,
        label="V_out(t) steady-state zoom",
    )
    ax2.set_title("Steady-State Switching Ripple & LC Envelope Detail (4.73–4.77 ms)")
    ax2.set_xlabel("Time [ms]")
    ax2.set_ylabel("Output Voltage V_out [V]")
    ax2.set_xlim(4.73, 4.77)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right")

    fig.tight_layout()
    out_file = out_dir / "buck_converter_analysis.png"
    fig.savefig(out_file, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Salvato: {out_file} | Steady-state avg: {v_out_ss_avg:.3f} V")


if __name__ == "__main__":
    main()