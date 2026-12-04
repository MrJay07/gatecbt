# GATE 2016 MN Q33 - gradient of drift joining two shaft bottoms
import math
A = (200.0, 100.0, -250.0)  # N, E, RL of bottom
B = (100.0, -100.0, -200.0)
dN, dE, dZ = B[0] - A[0], B[1] - A[1], B[2] - A[2]
hz = math.hypot(dN, dE)
print("dN =", dN, "dE =", dE, "dZ =", dZ, "horizontal =", round(hz, 4))
g = math.degrees(math.atan(abs(dZ) / hz))
print("gradient = %.4f deg (1 in %.3f)" % (g, hz / abs(dZ)))
print("mistakes: northing only %.2f, easting only %.2f, slope dist used %.2f" % (
    math.degrees(math.atan(50 / 100)), math.degrees(math.atan(50 / 200)), math.degrees(math.asin(50 / hz))))
