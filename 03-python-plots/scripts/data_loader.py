from pathlib import Path
import numpy as np


def _find_repo_root(start: Path) -> Path:
    """Risale le cartelle fino a trovare quella contenente 01-ltspice-buck e 02-simulink-cubesat."""
    for candidate in [start, *start.parents]:
        if (candidate / "01-ltspice-buck").exists() and (candidate / "02-simulink-cubesat").exists():
            return candidate
    raise FileNotFoundError(
        f"Impossibile trovare la cartella radice del repository partendo da {start}"
    )


def load_ltspice_data(filepath: Path) -> np.ndarray:
    """Legge un file .txt esportato da LTspice e restituisce un array 2D float."""
    rows = []
    with filepath.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            parts = s.replace(",", ".").split()
            try:
                vals = [float(p) for p in parts]
                if len(vals) >= 2:
                    rows.append(vals)
            except ValueError:
                continue
    if not rows:
        raise ValueError(f"Nessun dato numerico trovato in: {filepath}")
    return np.array(rows, dtype=float)


def load_thermal_csv(filepath: Path) -> np.ndarray:
    """Legge il CSV [t_sec, T_degC] esportato da MATLAB/Simulink."""
    data = np.loadtxt(filepath, delimiter=",")
    if data.ndim == 1:
        data = data.reshape(-1, 2)
    return data


if __name__ == "__main__":
    root = _find_repo_root(Path(__file__).resolve().parent)
    buck_path = root / "01-ltspice-buck" / "data" / "buck_transient.txt"
    therm_path = root / "02-simulink-cubesat" / "data" / "cubesat_leo_thermal.csv"

    buck = load_ltspice_data(buck_path)
    therm = load_thermal_csv(therm_path)

    print(f"Buck shape: {buck.shape} | t_end = {buck[-1, 0]*1e3:.3f} ms | Vout_end = {buck[-1, 1]:.3f} V")
    print(f"Thermal shape: {therm.shape} | t_end = {therm[-1, 0]/60:.1f} min | T_end = {therm[-1, 1]:.2f} °C")