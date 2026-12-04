# GATE 2016 MN Q29 - P tosses first; first head wins
from fractions import Fraction as F
p = F(1, 2)
PP = p / (1 - (1 - p) ** 2)
print("P(P wins) =", PP, "=", float(PP))
s = sum(float(p * (1 - p) ** (2 * k)) for k in range(200))
print("series check =", s)
