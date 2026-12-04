# GATE 2011 MN Q40 - regulator area to cut flow from 24 to 16 m3/s at constant fan pressure
import math
p, Q1, Q2 = 1200.0, 24.0, 16.0
R = p / Q1**2
p_district = R * Q2**2
p_reg = p - p_district
A = 1.2 * Q2 / math.sqrt(p_reg)
print("R =", round(R, 5), " district drop at 16 =", round(p_district, 3), " regulator drop =", round(p_reg, 3), "Pa")
print("A = 1.2 Q / sqrt(p_reg) =", round(A, 4), "m2")
# orifice check with c = 0.65, rho = 1.2
A2 = Q2 / (0.65 * math.sqrt(2 * p_reg / 1.2))
print("orifice form Q/(0.65 sqrt(2p/rho)) =", round(A2, 4))
print("wrong: regulator drop = whole 1200 Pa ->", round(1.2 * Q2 / math.sqrt(p), 4))
