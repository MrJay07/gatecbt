# GATE 2012 GA Q61: P(A hits) = 3p, P(B hits) = p, P(no hit) = 0.5
import math
# (1-3p)(1-p) = 0.5  ->  3p^2 - 4p + 0.5 = 0
a, b, c = 3, -4, 0.5
r = [(-b - math.sqrt(b*b - 4*a*c)) / (2*a), (-b + math.sqrt(b*b - 4*a*c)) / (2*a)]
print("roots:", [round(x, 4) for x in r], "-> valid p =", round(r[0], 4), "; 3p =", round(3*r[0], 4))
print("check (1-3p)(1-p) =", round((1 - 3*r[0]) * (1 - r[0]), 4))
print("mistake: 1-4p = 0.5 ->", 0.125)
