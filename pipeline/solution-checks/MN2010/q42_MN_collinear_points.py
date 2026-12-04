# GATE 2010 MN Q42: (5,5), (k,1), (10,7) collinear
from fractions import Fraction as F
def area2(k):
    x1, y1, x2, y2, x3, y3 = 5, 5, k, 1, 10, 7
    return x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)
# area2(k) = 5*(1-7) + k*(7-5) + 10*(5-1) = -30 + 2k + 40 = 2k + 10
k = F(-10, 2)
print("2*area(k) = 2k + 10; zero at k =", k)
for kk in (-5, 5, -2, 2):
    print("k =", kk, " 2*area =", area2(kk))
