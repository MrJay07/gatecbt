# GATE 2016 MN Q30 - powder factor of a bench blast
B, S, H, J, T, AD, q, rho = 3.0, 4.0, 10.0, 1.0, 4.0, 1.0, 10.0, 2.0  # rho in t/m3
L = H + J
lc = L - T - AD
Q = lc * q
V = B * S * H
t = V * rho
print("hole length =", L, "m; charge length =", lc, "m; charge =", Q, "kg")
print("rock per hole =", V, "m3 =", t, "t")
print("powder factor = %.4f kg/t" % (Q / t))
print("mistake - subgrade in volume: %.4f; ignore air deck: %.4f" % (Q / (B * S * L * rho), (L - T) * q / t))
