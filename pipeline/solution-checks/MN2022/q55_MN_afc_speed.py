# GATE 2022 MN Q55 - AFC speed to clear shearer output
t, web, vs = 3.0, 0.7, 12.0 / 60   # m, m, m/s
A, k = 0.4, 0.7
Qs = t * web * vs                  # m3/s cut
v = Qs / (A * k)
print("shearer output = %.4f m3/s (%.1f m3/min)" % (Qs, Qs * 60))
print("AFC speed = %.4f m/s -> %.1f" % (v, v))
print("if shearer moves with the chain: %.2f m/s; against: %.2f m/s" % (v + vs, v - vs))
print("mistake: no loading coefficient -> %.2f m/s" % (Qs / A))
