# GATE 2021 MN Q51 - truck speed minimising trip cost
from math import sqrt
D, price, other = 100.0, 70.0, 500.0
def cost(x): return (D / x) * (price * (20 + x**2 / 50) + other)
# C(x) = D*(price*20 + other)/x + D*price*x/50  -> x* = sqrt(50*(price*20+other)/price)
xs = sqrt(50 * (price * 20 + other) / price)
print("x* = %.4f km/h -> %.1f" % (xs, xs))
print("cost at x*: %.2f ; at x*-1: %.2f ; at x*+1: %.2f" % (cost(xs), cost(xs - 1), cost(xs + 1)))
print("mistake (fuel only): %.1f" % sqrt(50 * 20))
