# GATE 2018 GA Q10: 7 rolls, P(green) = 4/6; most likely number of greens
from fractions import Fraction as F
from math import comb
p = F(2, 3)
for g in range(8):
    pr = comb(7, g) * p**g * (1 - p)**(7 - g)
    print(f"{g} green, {7-g} red: P = {pr} = {float(pr):.4f}")
