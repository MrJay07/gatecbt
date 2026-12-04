"""Review check, GATE 2012 MN Q.47: rock-lining interface pressure, lining placed before any deformation.

Rock wall convergence (hydrostatic field, support pressure p): u_r = (p0 - p) a / (2G).
Lining taken as a radial strut of thickness t: u_l = p t / E.  Compatibility u_r = u_l gives
p = p0 / (1 + 2 G t / (E a)).  The thickness is not given; t = 1 m reproduces option (C).
"""
import math

p0, G, E, a = 20.0, 2000.0, 3000.0, 1.85  # MPa, MPa, MPa, m

def strut(t):
    return p0 / (1 + 2 * G * t / (E * a))

for t in (1.0, math.sqrt(2), 2.0):
    print(f"t = {t:.4f} m: 2Gt/(Ea) = {2*G*t/(E*a):.4f}, p = {strut(t):.3f} MPa")
p = strut(1.0)
print(f"check at p = {p:.3f}: rock wall movement {(p0-p)*a*1000/(2*G):.3f} mm, lining shortening {p*1000/E:.3f} mm")
print(f"solid elastic core (u = pa/E): p = p0 E/(E+2G) = {p0*E/(E+2*G):.3f} MPa")
t_D = (p0 / 13.33 - 1) * E * a / (2 * G)
print(f"option D 13.33 = two-thirds of p0 = p0 G/E = {p0*G/E:.3f}; strut thickness needed {t_D:.3f} m")
