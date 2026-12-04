# GATE 2011 MN Q51 - booster fan in split B to equalise flows, main fan pressure 500 Pa unchanged
import math
RA, RB, Rt, p = 0.8, 3.2, 0.2, 500.0
# 500 = Rt*Q^2 + RA*(Q/2)^2
Q = math.sqrt(p / (Rt + RA / 4))
q = Q / 2
pA, pB = RA * q**2, RB * q**2
print("Q =", round(Q, 4), " each split =", round(q, 4))
print("drop in A =", round(pA, 3), " drop in B =", round(pB, 3), " booster =", round(pB - pA, 3), "Pa")
for qq in (17.67, 17.68, 17.675):
    print(" with q rounded to", qq, ": booster =", round((RB - RA) * qq**2, 3))
# wrong: keep total 30 m3/s
print("wrong (total kept at 30): booster =", round((RB - RA) * 15**2, 3), "; main fan would need", round(Rt*900 + RA*225, 1))
print("alt (A kept at 20, B raised to 20): booster =", round((RB - RA) * 20**2, 1), "; main fan would need", round(Rt*40**2 + RA*20**2, 1), "Pa")
