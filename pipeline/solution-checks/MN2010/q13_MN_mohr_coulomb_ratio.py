# GATE 2010 MN Q13: Mohr-Coulomb sigma_c / sigma_t
import math
c = 5.0
for phi_deg in (20, 30, 40):
    p = math.radians(phi_deg)
    sc = 2 * c * math.cos(p) / (1 - math.sin(p))
    st = 2 * c * math.cos(p) / (1 + math.sin(p))
    print(f"phi={phi_deg}: sc={sc:.4f} MPa, st={st:.4f} MPa, sc/st={sc/st:.4f}, (1+sin)/(1-sin)={(1+math.sin(p))/(1-math.sin(p)):.4f}")
