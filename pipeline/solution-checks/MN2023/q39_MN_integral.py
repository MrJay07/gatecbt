# Q39: check d/dx [ (1/e) ln(e^x + x^e) ] equals the integrand
import math
e = math.e
f = lambda x: (math.exp(x - 1) + x ** (e - 1)) / (math.exp(x) + x ** e)
cands = {"A": lambda x: math.log(math.exp(x) + x ** e),
         "B": lambda x: math.log(math.exp(x) - x ** e) / e,
         "C": lambda x: math.log(math.exp(x) + x ** e) / e,
         "D": lambda x: math.log(math.exp(x) - x ** e)}
for x in (0.5, 1.7, 4.0):
    h = 1e-6
    row = {k: round((g(x + h) - g(x - h)) / (2 * h), 6) for k, g in cands.items()}
    print("x =", x, " integrand =", round(f(x), 6), " derivatives:", row)
