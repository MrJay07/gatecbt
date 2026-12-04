# GATE 2014 MN Q4: sum of principal stresses in 2-D = first stress invariant
import math
sx, sy, txy = 5.0, 10.0, -2.0
c = (sx + sy) / 2
r = math.sqrt(((sx - sy) / 2) ** 2 + txy ** 2)
s1, s2 = c + r, c - r
print("centre =", c, " radius =", round(r, 4))
print("sigma1 =", round(s1, 4), " sigma2 =", round(s2, 4))
print("sigma1 + sigma2 =", round(s1 + s2, 6), " ; sx + sy =", sx + sy)
print("mistake: sx + sy + txy =", sx + sy + txy)
print("mistake: product s1*s2 =", round(s1 * s2, 4), "; s1 - s2 =", round(s1 - s2, 4))
