# GATE 2008 MN Q47: tubs run down by gravity when tan(theta) >= mu
import math
mu = 1 / math.sqrt(3)
print("mu = %.5f" % mu)
print("limiting angle = %.3f deg" % math.degrees(math.atan(mu)))
for th in (30, 35, 55, 60):
    t = math.radians(th)
    print(th, "deg: g(sin - mu cos) = %.4f g" % (math.sin(t) - mu * math.cos(t)))
