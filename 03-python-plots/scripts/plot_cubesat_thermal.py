from pathlib import Path
import matplotlib.pyplot as plt
from data_loader import _find_repo_root, load_thermal_csv


def main() -> None:
    root = _find_repo_root(Path(__file__).resolve().parent)
    therm_path = root / "02-simulink-cubesat" / "data" / "cubesat_leo_thermal.csv"
    out_dir = root / "03-python-plots" / "output"
    out_dir.mkdir(parents=True, exist_ok=True)

    data = load_thermal_csv(therm_path)
    t_min = data[:, 0] / 60.0
    t_degc = data[:, 1]

    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "legend.fontsize": 9,
    })

    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=300)

    eclipse_windows = [(60.0, 90.0), (150.0, 180.0)]
    for idx, (start_m, end_m) in enumerate(eclipse_windows):
        ax.axvspan(
            start_m,
            end_m,
            color="#888888",
            alpha=0.18,
            label="Eclipse phase (30 min)" if idx == 0 else None,
        )

    ax.plot(t_min, t_degc, color="#d95f02", linewidth=1.6, label="Node Temperature T [°C]")
    ax.set_title("1-Node LEO CubeSat Thermal Model (90-min Orbit, 60-min Sun / 30-min Eclipse)")
    ax.set_xlabel("Orbital Time [min]")
    ax.set_ylabel("Temperature [°C]")
    ax.set_xlim(0.0, float(t_min[-1]))
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(loc="upper right")

    fig.tight_layout()
    out_file = out_dir / "cubesat_leo_1node.png"
    fig.savefig(out_file, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Salvato: {out_file} | T_min = {t_degc.min():.2f} °C | T_max = {t_degc.max():.2f} °C")


if __name__ == "__main__":
    main()