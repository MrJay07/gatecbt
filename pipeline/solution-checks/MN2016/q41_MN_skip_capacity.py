# GATE 2016 MN Q41 - single-skip hoisting capacity
H, v, a, cap, tl, tu = 1000.0, 20.0, 2.0, 10.0, 2.5 * 60, 1.5 * 60
ta = v / a; sa = v**2 / (2 * a)
tc = (H - 2 * sa) / v
tw = 2 * ta + tc
print("accel time %.1f s, accel dist %.1f m, const-speed time %.1f s, wind time %.1f s" % (ta, sa, tc, tw))
cyc = tl + tw + tu + tw
print("cycle = %.1f s = %.3f min; trips/h = %.3f; capacity = %.2f t/h" % (cyc, cyc / 60, 3600 / cyc, 3600 / cyc * cap))
print("mistake - no return trip: %.2f t/h" % (3600 / (tl + tw + tu) * cap))
tw0 = H / v
print("mistake - no acceleration: %.2f t/h" % (3600 / (tl + tu + 2 * tw0) * cap))
print("balanced two-skip reading: %.2f t/h" % (3600 / (max(tl, tu) + tw) * cap))
