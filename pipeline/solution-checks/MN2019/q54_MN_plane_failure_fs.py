# GATE 2019 MN Q54: plane failure, face 60 deg, joint 30 deg, block height 8 m, gamma 25, c 40 kPa, phi 25
import math
H, pf, pp = 8.0, math.radians(60), math.radians(30)
gamma, c, phi = 25.0, 40.0, math.radians(25)
area = 0.5 * H**2 * (1/math.tan(pp) - 1/math.tan(pf))
W = gamma * area                       # kN per m run
L = H / math.sin(pp)
resist = c * L + W * math.cos(pp) * math.tan(phi)
drive = W * math.sin(pp)
FS = resist / drive
print(f"block area = {area:.4f} m^2 ; W = {W:.4f} kN/m ; joint length = {L:.4f} m")
print(f"cohesion force = {c*L:.4f} ; friction = {W*math.cos(pp)*math.tan(phi):.4f} ; resisting = {resist:.4f} kN/m")
print(f"driving = {drive:.4f} kN/m ; FS = {FS:.5f} -> {FS:.2f}")
print(f"mistake: no cohesion: {math.tan(phi)/math.tan(pp):.4f}")
print(f"mistake: cohesion on 8 m length only: {(c*H + W*math.cos(pp)*math.tan(phi))/drive:.4f}")
