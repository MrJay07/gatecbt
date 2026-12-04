# GATE 2009 MN Q60: powder factor using Q59 output
import math
n, S, B, L, J, rho = 9, 6.0, 5.0, 8.0, 1.0, 2.43
d, rho_e, stem = 0.200, 900.0, 2.0
tonnes = n * S * B * (L - J) * rho
col = L - stem
q_m = math.pi / 4 * d**2 * rho_e
Q_hole = q_m * col
Q_tot = n * Q_hole
print("loading density = %.3f kg/m, column = %.1f m, charge/hole = %.3f kg, total = %.2f kg" % (q_m, col, Q_hole, Q_tot))
print("output = %.2f t, powder factor = %.4f t/kg" % (tonnes, tonnes / Q_tot))
for t in (5905, 6124, 6299):
    print("  with output %d t -> %.3f t/kg" % (t, t / Q_tot))
print("mistake: no stemming, 8 m charged -> %.3f t/kg" % (tonnes / (n * q_m * 8)))
