# GATE 2015 MN Q46: angle of draw from a tanh subsidence profile
import math
D = 250.0
s = lambda x: 0.8 * (0.996 - math.tanh(8.3 * x / D))
u = math.atanh(0.996)          # 8.3 x / D at zero subsidence
x0 = u * D / 8.3
ang = math.degrees(math.atan(x0 / D))
print("atanh(0.996) =", round(u, 5))
print("x at s = 0, m =", round(x0, 4), " check s(x0) =", round(s(x0), 10))
print("s at inflection point (x=0) =", round(s(0), 4), " max subsidence =", round(0.8 * 1.996, 4))
print("angle of draw, deg =", round(ang, 4))
print("mistake - measuring from horizontal:", round(90 - ang, 4))
