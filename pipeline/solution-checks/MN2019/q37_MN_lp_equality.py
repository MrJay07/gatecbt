# GATE 2019 MN Q37: max Z = 48 X1 + 36 X2 subject to constraints incl. X1 + X2 = 10
from fractions import Fraction as F
best = None
# on X1 + X2 = 10, scan X1 finely with exact fractions
for k in range(0, 1001):
    x1 = F(k, 100); x2 = 10 - x1
    ok = (x1 <= 5 and x2 <= 8 and 2*x1 + F(4, 3)*x2 <= 16 and x1 >= 4 and x2 >= 0)
    if ok:
        z = 48*x1 + 36*x2
        if best is None or z > best[0]:
            best = (z, x1, x2)
print("feasible optimum:", best[0], "at X1 =", best[1], "X2 =", best[2])
# constraint 3 on the line: 2X1 + 4/3(10 - X1) <= 16 -> (2/3) X1 <= 8/3 -> X1 <= 4
print("X1 upper bound from constraint 3:", F(8, 3) / F(2, 3))
print("mistake: ignoring constraint 3 -> X1 = 5, X2 = 5: Z =", 48*5 + 36*5)
