# GATE 2021 MN Q55 - three bars in series, net change in length
A, E = 0.01, 200e9
# point loads (+ to the right) at x = 0, 250, 750, 1000 mm
loads = [(0.0, +400e3), (0.250, -500e3), (0.750, +300e3), (1.000, -200e3)]
print("sum of loads = %.1f kN" % (sum(f for _, f in loads) / 1e3))
segs = [(0.0, 0.250), (0.250, 0.750), (0.750, 1.000)]
total = 0.0
for x0, x1 in segs:
    # internal force (tension +) from the free body to the left of the cut
    N = -sum(f for x, f in loads if x <= x0)
    d = N * (x1 - x0) / (A * E)
    total += d
    print("segment %.3f-%.3f m: N = %+.0f kN, dL = %+.4f mm" % (x0, x1, N / 1e3, d * 1e3))
print("overall change = %+.3f mm" % (total * 1e3))
print("mistake (all compressive magnitudes added): %.3f mm" % ((400e3 * 0.25 + 100e3 * 0.5 + 200e3 * 0.25) / (A * E) * 1e3))
