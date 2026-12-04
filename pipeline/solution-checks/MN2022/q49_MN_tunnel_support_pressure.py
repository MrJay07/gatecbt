# GATE 2022 MN Q49 - support pressure to limit radial wall displacement, hydrostatic field
a, p0, E, nu, u = 3.0, 15.0, 5000.0, 0.25, 0.004   # m, MPa, MPa, -, m
# u = (p0 - pi) a (1+nu)/E  = (p0 - pi) a / (2G)
dp = u * E / (a * (1 + nu))
pi_ = p0 - dp
G = E / (2 * (1 + nu))
print("G = %.1f MPa, p0 - pi = %.4f MPa" % (G, dp))
print("pi = %.4f MPa -> %.2f" % (pi_, pi_))
print("unsupported wall displacement = %.3f mm" % (p0 * a * (1 + nu) / E * 1000))
print("mistakes: without (1+nu) -> %.2f; with (1-nu^2) -> %.2f"
      % (p0 - u * E / a, p0 - u * E / (a * (1 - nu**2))))
