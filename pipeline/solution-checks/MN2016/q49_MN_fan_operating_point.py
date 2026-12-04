# GATE 2016 MN Q49 - fan p = 1000 - 10Q vs mine p = 0.3 Q^2
import math
R = 0.3
a, b, c = R, 10.0, -1000.0
Q = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
print("Q = %.4f m3/s, p = %.3f Pa (fan %.3f)" % (Q, R * Q * Q, 1000 - 10 * Q))
print("mistake - linear p = RQ: %.3f" % (1000 / (10 + R)))
