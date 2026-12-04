# GATE 2009 MN Q53: horizontal distance, staff vertical, inclined sight
import math
k, C = 100.0, 1.9
s = 5.36 - 0.80
th = math.radians(26 + 36 / 60)
D = k * s * math.cos(th)**2 + C * math.cos(th)
print("staff intercept s = %.2f m" % s)
print("cos = %.5f, cos^2 = %.5f" % (math.cos(th), math.cos(th)**2))
print("D = %.3f + %.3f = %.3f m" % (k * s * math.cos(th)**2, C * math.cos(th), D))
print("mistake: no additive term -> %.2f" % (k * s * math.cos(th)**2))
print("mistake: k s cos + C cos -> %.2f ; k s + C -> %.2f" % ((k * s + C) * math.cos(th), k * s + C))
