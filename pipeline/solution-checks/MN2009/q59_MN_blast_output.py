# GATE 2009 MN Q59: output per blast
n, S, B, L, J, rho = 9, 6.0, 5.0, 8.0, 1.0, 2.43
H = L - J
V = n * S * B * H
print("bench height = %.1f m, volume = %.1f m3, tonnes = %.2f t" % (H, V, V * rho))
print("mistake: H = hole length 8 m -> %.1f t ; H = 9 m -> %.1f t" % (n * S * B * 8 * rho, n * S * B * 9 * rho))
print("mistake: burden = spacing = 6 m and H = 8 m -> %.1f t" % (n * 6 * 6 * 8 * rho))
for t in (4593, 5905, 6124, 6299):
    print("option %d t -> implied volume %.1f m3" % (t, t / rho))
