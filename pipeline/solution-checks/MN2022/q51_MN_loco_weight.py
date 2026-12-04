# GATE 2022 MN Q51 - minimum battery locomotive weight (adhesion limit)
g = 9.81
Wt, mu_r, mu_a = 3.0, 0.06, 0.2
v, t = 1.8, 3.0 * 60
G = 1 / 20
a = v / t
r = mu_r + G + a / g          # resistance per unit weight (rolling + grade + acceleration)
WL = Wt * r / (mu_a - r)
print("a = %.4f m/s2, a/g = %.6f" % (a, a / g))
print("total resistance factor = %.6f" % r)
print("loco weight = %.4f t -> %.1f" % (WL, WL))
# exact slope (sin, cos of atan 0.05 or sin = 0.05)
import math
th = math.asin(0.05)
WL2 = Wt * (mu_r * math.cos(th) + math.sin(th) + a / g) / (mu_a * math.cos(th) - (mu_r * math.cos(th) + math.sin(th) + a / g))
print("with cos(theta) terms: %.4f t" % WL2)
print("mistake: loco's own resistance ignored -> %.2f t" % (Wt * r / mu_a))
print("mistake: gradient ignored -> %.2f t" % (Wt * (mu_r + a / g) / (mu_a - mu_r - a / g)))
