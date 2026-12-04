# GATE 2020 GA Q10: revenue = investment*(1 + profit%/100), equal investment I each year 2013-2018
from fractions import Fraction as F
P = [10, 20, 40, 40, 50, 40]
Q = [20, 30, 30, 50, 60, 60]
I = 100
revP = sum(I * (1 + F(p, 100)) for p in P)
revQ = sum(I * (1 + F(q, 100)) for q in Q)
print("sum profit % P =", sum(P), " Q =", sum(Q))
print("revenue P =", revP, " revenue Q =", revQ, " ratio =", revP / revQ)
print("slip (ratio of profits only):", F(sum(P), sum(Q)))
