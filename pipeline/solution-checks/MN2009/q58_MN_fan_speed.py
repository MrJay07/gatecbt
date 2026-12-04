# GATE 2009 MN Q58: fan law p ~ N^2, pressure 500 -> 700 Pa
import math
N1, p1 = 280.0, 75e3 * 0.70 / 105.0
p2 = p1 + 200
N2 = N1 * math.sqrt(p2 / p1)
print("p1 = %.1f Pa, p2 = %.1f Pa" % (p1, p2))
print("N2 = 280 sqrt(%.3f) = %.2f rpm" % (p2 / p1, N2))
print("wrong laws: N ~ p -> %.1f ; N ~ p^2 -> %.1f ; N ~ p^3 -> %.1f"
      % (N1 * p2 / p1, N1 * (p2 / p1)**2, N1 * (p2 / p1)**3))
