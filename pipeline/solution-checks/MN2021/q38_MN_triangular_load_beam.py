# GATE 2021 MN Q38 - SS beam, triangular load 0 at A to w at B
from math import sqrt
w, L = 5.0, 2.0
RA, RB = w * L / 6, w * L / 3
x = L / sqrt(3)
M = RA * x - w * x**3 / (6 * L)
print("RA = %.4f kN, RB = %.4f kN" % (RA, RB))
print("x(V=0) = %.4f m" % x)
print("Mmax = %.4f kN m (formula wL^2/(9 sqrt3) = %.4f)" % (M, w * L**2 / (9 * sqrt(3))))
print("mistakes: wL^2/8 = %.2f ; M at midspan = %.4f" % (w * L**2 / 8, RA * 1 - w * 1**3 / (6 * L)))
