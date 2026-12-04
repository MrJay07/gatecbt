# GATE 2018 MN Q55: d/dx ln(x^2+x+6) = (2x+1)/(x^2+x+6) at x=2
import math
from fractions import Fraction
x = 2
exact = Fraction(2*x + 1, x*x + x + 6)
h = 1e-6
g = lambda t: math.log(t*t + t + 6)
num = (g(x+h) - g(x-h))/(2*h)
print("exact =", exact, "=", round(float(exact), 6), " numeric =", round(num, 6))
print("mistake dy/dx only:", 2*x+1, " mistake 1/y:", Fraction(1, x*x+x+6), "=", round(1/12, 4), " mistake ln y:", round(math.log(12), 4))
