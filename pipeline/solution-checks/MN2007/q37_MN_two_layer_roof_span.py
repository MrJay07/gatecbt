# Q37: two-layer roof, fixed-end beams (Obert & Duvall)
import math
E1, E2 = 60.0, 40.0          # GPa
R1, R2 = 20.0, 10.0          # MPa modulus of rupture
g1, g2 = 25.0, 20.0          # kN/m3
t1, t2 = 5.0, 2.5            # m
FS = 4.0
q1 = E1*t1**3*(g1*t1 + g2*t2)/(E1*t1**3 + E2*t2**3)   # kPa
print(f"E1 t1^3 = {E1*t1**3:.1f}, E2 t2^3 = {E2*t2**3:.3f}")
print(f"own weight layer1 = {g1*t1:.1f} kPa, combined load on layer1 q1 = {q1:.2f} kPa")
sall = R1/FS*1000  # kPa
L = math.sqrt(2*t1**2*sall/q1)
print(f"allowable tensile = {sall:.0f} kPa, L = sqrt(2 t1^2 sall/q1) = {L:.2f} m")
# distractor checks
print(f"layer1 own weight only: L = {math.sqrt(2*t1**2*sall/(g1*t1)):.2f} m")
print(f"layer2 alone: L = {math.sqrt(2*t2**2*(R2/FS*1000)/(g2*t2)):.2f} m")
print(f"simply supported with q1: L = {math.sqrt(4*t1**2*sall/(3*q1)):.2f} m")
print(f"R2 for layer 1 (2.5 MPa): L = {math.sqrt(2*t1**2*2500/q1):.2f} m")
print(f"average R 15 MPa (3.75 MPa): L = {math.sqrt(2*t1**2*3750/q1):.2f} m")
print(f"simply supported, own weight only: L = {math.sqrt(4*t1**2*sall/(3*g1*t1)):.2f} m")
