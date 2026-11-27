# Space Power & Thermal Engineering Portfolio

Hands-on engineering portfolio covering switched-mode power electronics (LTspice), orbital thermal modeling (MATLAB/Simulink), and automated data visualization/analysis (Python).

## Repository Structure

- `01-ltspice-buck/` — 100 kHz synchronous/diode Buck converter transient simulation (`24 V -> ~11.88 V` steady-state average on `4.5–5.0 ms` window, `L = 100 uH`, `C = 47 uF`, `R = 10 Ohm`, `BSC031N06NS3` MOSFET, `1N5819` diode) and exported transient dataset (`buck_transient.txt`).
- `02-simulink-cubesat/` — 1-node LEO CubeSat thermal model (`5400 s` orbital period: `3600 s` sun / `1800 s` eclipse over `180 min`, `C_th = 150 J/K`, radiative balance) and exported time-series dataset (`cubesat_leo_thermal.csv`).
- `03-python-plots/` — Reusable data loaders (`scripts/data_loader.py`) and 300 DPI technical plotting scripts (`scripts/plot_buck.py`, `scripts/plot_cubesat_thermal.py`) generating figures in `output/`.

## Generated Figures

- `03-python-plots/output/buck_converter_analysis.png`: full `0–5 ms` transient response (with `12.0 V` ideal duty-cycle reference and `11.88 V` steady-state average) plus `4.73–4.77 ms` switching-ripple zoom.
- `03-python-plots/output/cubesat_leo_1node.png`: 1-node temperature profile (`10.00 °C` initial to `-87.46 °C` minimum) across two 90-minute LEO cycles with shaded 30-minute eclipse windows.