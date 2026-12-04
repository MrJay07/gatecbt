# GATE 2014 MN Q28 - porosity by saturation in brine (SG 1.05)
import math
d, l = 5.0, 10.0  # cm
V = math.pi / 4 * d**2 * l
m_dry, m_sat, sg = 300.0, 330.0, 1.05
Vp = (m_sat - m_dry) / sg
print("bulk volume (cm3) =", round(V, 4))
print("pore volume (cm3) = 30/1.05 =", round(Vp, 4))
print("porosity % =", round(100 * Vp / V, 4))
print("mistake, brine taken as water:", round(100 * 30 / V, 4))
print("mistake, mass ratio 30/300:", round(100 * 30 / 300, 4))
