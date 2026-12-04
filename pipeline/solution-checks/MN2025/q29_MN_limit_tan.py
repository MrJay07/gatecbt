# GATE 2025 MN Q29: lim x->0 tan(11x)/tan(5x)
import math
for x in (1e-2, 1e-4, 1e-6):
    print(f"x={x}: {math.tan(11 * x) / math.tan(5 * x):.6f}")
print("exact 11/5 =", 11 / 5)
