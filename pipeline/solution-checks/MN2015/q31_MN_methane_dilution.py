# GATE 2015 MN Q31: intake 0.2 % CH4, emission 0.05 m3/s, limit 1.25 %
q, B, C = 0.05, 0.002, 0.0125
Q_simple = q / (C - B)
Q_exact = q * (1 - C) / (C - B)     # mass balance including the gas volume in the return
print(f"standard dilution formula Q = q/(C - B) = {Q_simple:.4f} m3/s")
print(f"full mass balance Q = q(1 - C)/(C - B) = {Q_exact:.4f} m3/s; return = {Q_exact + q:.4f} m3/s")
print(f"check return concentration = {(B*Q_exact + q)/(Q_exact + q):.6f}")
print(f"mistake (intake methane ignored): q/C = {q/C:.4f} m3/s")
print(f"mistake (B added instead of subtracted): q/(C + B) = {q/(C + B):.4f} m3/s")
