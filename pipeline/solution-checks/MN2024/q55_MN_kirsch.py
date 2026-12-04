# GATE 2024 MN Q55: Kirsch boundary stresses of a circular tunnel
gamma = 27.0e-3   # MN/m3
z = 100.0
sv = gamma * z
sA = 5.0           # sidewall tangential stress = 3 sv - sh
sh = 3 * sv - sA
sB = 3 * sh - sv   # crown
print(f"sigma_v = {sv:.3f} MPa")
print(f"sigma_h = 3 sv - sigma_A = {sh:.3f} MPa (k = {sh/sv:.4f})")
print(f"sigma_theta at B (crown) = {sB:.4f} MPa -> {sB:.2f}")
print(f"mistake hydrostatic 2p = {2*sv:.2f}; swapping formulas -> sh = {(sA+sv)/3:.3f}, sB = {3*sv-(sA+sv)/3:.2f}")
