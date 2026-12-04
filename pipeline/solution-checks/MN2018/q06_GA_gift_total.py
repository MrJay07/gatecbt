# GATE 2018 GA Q6: Rs 750 x (8/9) of men + Rs 1000 x (2/3) of women, men + women = 300
from fractions import Fraction as F
print("per eligible man  :", F(750) * F(8, 9))
print("per eligible woman:", F(1000) * F(2, 3))
totals = set()
for men in range(0, 301, 9):          # men must be a multiple of 9, women a multiple of 3
    women = 300 - men
    if women % 3:
        continue
    totals.add(750 * F(8, 9) * men + 1000 * F(2, 3) * women)
print("total for every admissible split:", totals)
