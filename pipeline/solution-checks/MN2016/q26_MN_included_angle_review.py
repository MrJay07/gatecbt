# GATE 2016 MN Q26 (review) - included angle between the planes z = 4 and z = 4 + 3x.
import math
n1 = (0.0, 0.0, 1.0)            # z - 4 = 0
n2 = (3.0, 0.0, -1.0)           # 3x - z + 4 = 0
dot = sum(a * b for a, b in zip(n1, n2))
m1 = math.sqrt(sum(a * a for a in n1)); m2 = math.sqrt(sum(b * b for b in n2))
c = dot / (m1 * m2)
print("n1.n2 = %.1f, |n1| = %.4f, |n2| = %.4f, cos = %.5f" % (dot, m1, m2, c))
print("angle between the normals as written = %.4f deg" % math.degrees(math.acos(c)))
print("acute angle = %.4f deg (atan 3 = %.4f)" % (math.degrees(math.acos(abs(c))), math.degrees(math.atan(3))))
print("obtuse angle = 180 - acute = %.4f deg" % (180 - math.degrees(math.atan(3))))
# section y = 0: trace of plane 1 is horizontal; trace of plane 2 rises with slope 3 from (0, 4)
u_flat_left = (-1.0, 0.0)       # along z = 4 towards x < 0
u_rising = (1.0, 3.0)           # along z = 4 + 3x towards x > 0
cg = (u_flat_left[0] * u_rising[0] + u_flat_left[1] * u_rising[1]) / math.hypot(*u_rising)
print("angle between flat half-plane (x<0) and rising half-plane (x>0) = %.4f deg" % math.degrees(math.acos(cg)))
print("complement (plane vs other normal) = %.4f deg" % (90 - math.degrees(math.atan(3))))
