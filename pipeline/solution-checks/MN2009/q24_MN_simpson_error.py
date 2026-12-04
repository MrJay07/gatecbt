# GATE 2009 MN Q24: exact integral of x^3(1-x) on [0,1] vs Simpson's 1/3 rule
from fractions import Fraction as F
f = lambda x: x ** 3 * (1 - x)
exact = F(1, 4) - F(1, 5)
def simpson(n):
    h = F(1, n)
    s = f(F(0)) + f(F(1))
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(i * h)
    return h / 3 * s
for n in (2, 4):
    S = simpson(n)
    print(f"n={n}: Simpson = {S} = {float(S):.6f}, exact = {exact} = {float(exact):.6f}, difference = {exact - S} = {float(exact - S):.6f}")
