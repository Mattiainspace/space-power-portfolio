# LTspice Buck Converter (24 V -> ~11.88 V @ 100 kHz)
- MOSFET: BSC031N06NS3 (60 V, Rds(on) ~3.1 mOhm)
- Diode: 1N5819
- LC Filter & Load: L1 = 100 uH, C1 = 47 uF, R1 = 10 Ohm
- PWM: PULSE(0 10 0 10n 10n 5u 10u), f_sw = 100 kHz, D = 0.5
- Simulation: .tran 0 5m 0 100n (averaging window: 4.5–5.0 ms)

## Measured Values
- Vout_avg (4.5–5.0 ms): ~11.88 V (LC envelope ~11.85 V to ~11.92 V)
- Vout peak-to-valley (4.7475 ms to 4.7527 ms): ~17.3 mV
- Peak-to-peak variation between adjacent 100 kHz peaks (4.7475 ms to 4.7575 ms, dT = 10.00 us): ~1.94 mV
- P_M1_avg (MOSFET): 148.79 mW (~0.149 W)
- P_D1_avg (Diode): 252.57 mW (~0.253 W)
- P_in_avg (|V1|): 14.485 W (~14.49 W)
- P_out_avg (Vout_avg^2 / R1): ~14.11 W
- Efficiency (P_out_avg / P_in_avg * 100): ~97.4%