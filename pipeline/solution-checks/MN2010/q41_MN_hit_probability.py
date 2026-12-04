# GATE 2010 MN Q41: A hits w.p. 1/3, B w.p. 2/5, independent; P(target hit)
from fractions import Fraction as F
pA, pB = F(1, 3), F(2, 5)
miss = (1 - pA) * (1 - pB)
print("P(both miss) =", miss, "; P(hit at least once) =", 1 - miss, "=", (1 - miss) * 15, "/15")
print("both hit =", pA * pB, "; exactly one =", pA * (1 - pB) + (1 - pA) * pB)
