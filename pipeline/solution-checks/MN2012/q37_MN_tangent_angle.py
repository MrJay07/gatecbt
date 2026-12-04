# GATE 2012 MN Q37: angle between tangents of R = t^2 i + 2t j at t = +1 and t = -1
import math
def dR(t): return (2 * t, 2.0)
a, b = dR(1), dR(-1)
dot = a[0] * b[0] + a[1] * b[1]
ang = math.acos(dot / (math.hypot(*a) * math.hypot(*b)))
print("tangents", a, b, "dot =", dot, "angle =", round(math.degrees(ang), 4), "deg")
