# GATE 2025 MN Q61 - Atkinson frictional pressure drop in a gate road
k, L, h, w, v = 0.022, 900.0, 2.5, 3.0, 1.2
A = h * w; C = 2 * (h + w); Q = v * A
p = k * C * L * Q**2 / A**3
print("A =", A, " C =", C, " Q =", Q)
print("p = kCLQ^2/A^3 (Pa) =", round(p, 5))
print("check kCLv^2/A =", round(k * C * L * v**2 / A, 5))
print("mistake: C = h + w:", round(k * (h + w) * L * v**2 / A, 4))
print("mistake: v instead of v^2:", round(k * C * L * v / A, 4))
