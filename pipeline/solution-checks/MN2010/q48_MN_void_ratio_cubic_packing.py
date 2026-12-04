# GATE 2010 MN Q48: spheres of diameter D in simple cubic packing; cube 2D x 2D x 2D holds 8 spheres
import math
D = 1.0
V_total = (2 * D) ** 3
V_solid = 8 * math.pi * D ** 3 / 6
Vv = V_total - V_solid
print("solid fraction =", round(V_solid / V_total, 5), "(pi/6)")
print("void ratio e = Vv/Vs =", round(Vv / V_solid, 4))
print("porosity n = Vv/V =", round(Vv / V_total, 4))
print("2-D (circles in square) e =", round((4 - math.pi) / math.pi, 4))
