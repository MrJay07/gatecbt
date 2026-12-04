# GATE 2007 MN Q59: reliability with exponential failure law
import math
tbf = [62, 58, 54, 50, 52, 60, 58, 57, 50, 53]
mtbf = sum(tbf) / len(tbf)
lam = 1 / mtbf
t = 50
R = math.exp(-lam * t)
print("sum =", sum(tbf), " n =", len(tbf))
print("MTBF = %.2f h, lambda = %.6f /h" % (mtbf, lam))
print("lambda*t = %.4f" % (lam * t))
print("R(50) = %.4f" % R)
print("F(50) = %.4f" % (1 - R))
