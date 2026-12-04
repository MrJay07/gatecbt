# GATE 2008 MN Q76: driving force on a planar failure surface (unit width, no tension crack, dry)
import math
H, psi_f, psi_p, gamma = 25.0, 45.0, 35.0, 24.5     # m, deg, deg, kN/m^3
cot = lambda d: 1 / math.tan(math.radians(d))
W = 0.5 * gamma * H**2 * (cot(psi_p) - cot(psi_f))  # kN per m
D = W * math.sin(math.radians(psi_p))
print(f"cot35 - cot45 = {cot(psi_p) - cot(psi_f):.5f}")
print(f"W = {W:.1f} kN/m")
print(f"driving force W sin35 = {D:.1f} kN/m = {D/1000:.3f} MN")
