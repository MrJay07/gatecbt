# GATE 2016 MN Q26 - angle between planes z = 4 and z = 4 + 3x
import math
n1 = (0, 0, 1)
n2 = (-3, 0, 1)   # 3x - z + 4 = 0 -> normal (3,0,-1) ~ (-3,0,1)
dot = sum(a * b for a, b in zip(n1, n2))
m1 = math.sqrt(sum(a * a for a in n1)); m2 = math.sqrt(sum(a * a for a in n2))
cos_t = abs(dot) / (m1 * m2)
print("cos theta =", cos_t, " = 1/sqrt(10)")
th = math.degrees(math.acos(cos_t))
print("theta = %.4f deg" % th)
print("check atan(3) = %.4f deg" % math.degrees(math.atan(3)))
print("obtuse supplement = %.4f deg, complement = %.4f deg" % (180 - th, 90 - th))
