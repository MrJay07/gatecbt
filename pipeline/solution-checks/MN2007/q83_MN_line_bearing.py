# GATE 2007 MN Q83: reduced bearing of AB (linked to Q82)
import math
dN, dE = 750.5 - 400.5, 320.5 - 620.2
L = math.hypot(dN, dE)
theta = math.degrees(math.atan(abs(dE) / abs(dN)))
print("tan(theta) = |dE|/|dN| = %.5f" % (abs(dE) / abs(dN)))
print("theta = %.3f deg -> N %.2f W" % (theta, theta))
print("check via sin: %.3f deg (L = %.3f)" % (math.degrees(math.asin(abs(dE) / L)), L))
print("WCB = %.2f deg" % (360 - theta))
print("swapped ratio atan(dN/dE) = %.2f deg" % math.degrees(math.atan(abs(dN) / abs(dE))))
