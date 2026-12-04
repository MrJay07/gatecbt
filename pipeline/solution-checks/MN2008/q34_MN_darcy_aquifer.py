# GATE 2008 MN Q34: Darcy's law, confined aquifer, flow per metre width
K, b, dh, L = 40.0, 75.0, 1.5, 2500.0
i = dh / L
print("gradient i =", i)
print("q = K*i*b = %.4f m3/day per m" % (K * i * b))
print("mistake: K*i (no thickness) = %.4f" % (K * i))
