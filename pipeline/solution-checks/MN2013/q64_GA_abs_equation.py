# GATE 2013 GA Q64: |-2X+9| = 3, value of |-X| - X^2
from fractions import Fraction as F
sols = [F(9 - 3, 2), F(9 + 3, 2)]
for x in sols:
    print(f"X = {x}: |-2X+9| = {abs(-2*x + 9)}, |-X| - X^2 = {abs(-x) - x*x}")
