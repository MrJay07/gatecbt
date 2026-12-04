# GATE 2018 MN Q31: cone stack grade after raising from 10 m to 20 m (same angle of repose)
import math
a = math.radians(38)
def V(h):
    r = h / math.tan(a)
    return math.pi * r**2 * h / 3
V1, V2 = V(10), V(20)
print("V1 =", round(V1, 2), "m3  V2 =", round(V2, 2), "m3  ratio =", round(V2/V1, 6))
add = V2 - V1
g = (V1*60 + add*50) / V2
print("added =", round(add, 2), "m3  fraction old =", round(V1/V2, 6))
print("mean grade % =", round(g, 6))
print("mistake (height-weighted 10:10) =", (60+50)/2, " mistake volume ratio as h^2:", round((100*60+300*50)/400, 4))
