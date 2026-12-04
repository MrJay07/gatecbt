# GATE 2020 MN Q50: mid-ordinate of a simple curve, R = 500 m, angle marked 120 deg at P
import math
R = 500.0
for label, Delta in (("deflection angle = 120 deg (as marked)", 120.0), ("if 120 deg were the intersection angle", 60.0)):
    M = R*(1 - math.cos(math.radians(Delta/2)))
    T = R*math.tan(math.radians(Delta/2))
    E = R*(1/math.cos(math.radians(Delta/2)) - 1)
    LC = 2*R*math.sin(math.radians(Delta/2))
    print(f"{label}: Delta = {Delta}; M = {M:.4f} -> {M:.1f}; T = {T:.2f}; E = {E:.2f}; long chord = {LC:.2f}")
print("mistake, cos(Delta) instead of cos(Delta/2):", round(R*(1 - math.cos(math.radians(120))), 1),
      "; apex distance:", round(R*(1/math.cos(math.radians(60)) - 1), 1))
