# GATE 2024 MN Q53: extraction ratio by tributary area theory
sv = 0.027 * 250
S, FS = 12.5, 1.5
sp = S / FS
e = 1 - sv / sp
print(f"vertical stress = {sv:.3f} MPa, allowed pillar stress = {sp:.4f} MPa")
print(f"1 - e = {sv/sp:.4f}, e = {e:.4f} -> {e:.2f}")
print(f"mistake (no FS): e = {1 - sv/S:.2f}; reporting 1-e: {sv/sp:.2f}")
