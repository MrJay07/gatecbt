# GATE 2021 MN Q55 - review check: overall change of length of the stepped set of bars
# Independent route: for a free bar in equilibrium, integral of N dx = sum(F_i * x_i),
# with F_i positive to the right and x_i measured from the left end.
A, E = 0.01, 200e9                      # m^2, Pa
AE = A * E
loads = [(0.000, +400e3), (0.250, -500e3), (0.750, +300e3), (1.000, -200e3)]  # (x m, F N)
print("sum of loads = %.1f kN" % (sum(F for _, F in loads) / 1e3))
moment = sum(F * x for x, F in loads)   # N m
d_signed = moment / AE * 1e3            # mm
print("sum F*x = %.1f kN m -> signed change = %+.4f mm" % (moment / 1e3, d_signed))
# segment route, for the values shown in the steps
segs = [(0.000, 0.250, -400e3), (0.250, 0.750, +100e3), (0.750, 1.000, -200e3)]
parts = [N * (x1 - x0) / AE * 1e3 for x0, x1, N in segs]
for (x0, x1, N), d in zip(segs, parts):
    print("segment %.3f-%.3f m: N = %+.0f kN, dL = %+.4f mm" % (x0, x1, N / 1e3, d))
print("sum of segments = %+.4f mm; amount of change = %.3f mm (shortening)" % (sum(parts), abs(sum(parts))))
lo, hi = 0.045, 0.055
print("key range %.3f-%.3f: 0.050 inside = %s, -0.050 inside = %s" % (lo, hi, lo <= 0.050 <= hi, lo <= -0.050 <= hi))
print("mistake (magnitudes added) = %.3f mm" % sum(abs(p) for p in parts))
print("mistake (middle segment compressive) = %+.3f mm" % (parts[0] - abs(parts[1]) + parts[2]))
