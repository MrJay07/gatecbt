# Review check, GATE 2015 MN Q31: air to dilute methane (key 4.6 to 4.9)
q, B, C = 0.05, 0.002, 0.0125
Q_std = q / (C - B)                 # standard (Hartman-type) dilution formula
Q_exact = q * (1 - C) / (C - B)     # exact balance C(Q+q) = BQ + q
print(f"standard Q = q/(C-B)          = {Q_std:.4f} m3/s")
print(f"exact    Q = q(1-C)/(C-B)     = {Q_exact:.4f} m3/s; return = {Q_exact+q:.4f}, conc = {(B*Q_exact+q)/(Q_exact+q):.5f}")
print(f"q/C (ignore intake CH4)       = {q/C:.4f}")
print(f"q/(C+B) (sign slip)           = {q/(C+B):.4f}")
for v in (Q_std, Q_exact):
    print(v, 4.6 <= v <= 4.9)
