# GATE 2019 MN Q40: two fans in series; mine resistance at Q = 70 m^3/s
Q = 70.0
P1 = 2000 - 6*Q - 0.2*Q**2
P2 = 3000 - 8*Q - 0.2*Q**2
P = P1 + P2
R = P / Q**2
print(f"P1 = {P1:.1f} Pa, P2 = {P2:.1f} Pa, total = {P:.1f} Pa")
print(f"R = P/Q^2 = {P:.1f}/{Q**2:.0f} = {R:.5f} Ns^2/m^8 -> {R:.2f}")
print(f"mistake: one fan only (larger): {P2/Q**2:.4f}")
print(f"mistake: R = P/Q: {P/Q:.3f}")
