# GATE 2010 MN Q49: dry unit weight for simple cubic packing, unit weight of solids 25 kN/m3
import math
gs = 25.0
e = 6 / math.pi - 1
gd = gs / (1 + e)
print("e =", round(e, 4), "; gamma_d = gamma_s/(1+e) =", round(gd, 3), "kN/m3 (= 25*pi/6 =", round(25 * math.pi / 6, 3), ")")
print("2-D packing fraction pi/4 would give", round(25 * math.pi / 4, 2))
