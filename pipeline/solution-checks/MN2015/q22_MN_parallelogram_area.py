# GATE 2015 MN Q22: area = |A x B| for A = 2i - 3j, B = 3i + 2j
import math
A = (2, -3, 0); B = (3, 2, 0)
cross = (A[1]*B[2]-A[2]*B[1], A[2]*B[0]-A[0]*B[2], A[0]*B[1]-A[1]*B[0])
print("A x B =", cross, " area =", math.sqrt(sum(c*c for c in cross)))
print("A . B =", sum(a*b for a, b in zip(A, B)), "(sides are perpendicular)")
print("|A| =", math.hypot(2, -3), " |B| =", math.hypot(3, 2), " |A||B| =", math.hypot(2, -3)*math.hypot(3, 2))
print("triangle area (half) =", math.sqrt(sum(c*c for c in cross)) / 2)
