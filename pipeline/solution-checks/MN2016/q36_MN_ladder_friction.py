# GATE 2016 MN Q36 - ladder on rough floor, smooth wall, limiting equilibrium
import math
L, w, g, th = 13.0, 4.0, 9.81, math.radians(60)
W = L * w * g
Rw = W * (L / 2) * math.cos(th) / (L * math.sin(th))
mu = Rw / W
print("W = %.3f N, wall reaction = %.3f N" % (W, Rw))
print("mu = %.5f ; 1/(2 tan60) = %.5f" % (mu, 1 / (2 * math.tan(th))))
print("mistakes: 1/tan60 = %.4f, 1/(2 tan30) = %.4f" % (1 / math.tan(th), 1 / (2 * math.tan(math.radians(30)))))
