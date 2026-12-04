# GATE 2007 MN Q84: inverse distance weighting estimate at A
g1, d1 = 0.56, 8.0
g2, d2 = 0.64, 16.0
for p in (1, 2):
    w1, w2 = 1 / d1**p, 1 / d2**p
    est = (w1 * g1 + w2 * g2) / (w1 + w2)
    print("power %d: weights %.5f, %.5f -> grade = %.4f %%" % (p, w1, w2, est))
print("simple mean = %.2f" % ((g1 + g2) / 2))
print("distance-weighted (wrong way) = %.4f" % ((d1 * g1 + d2 * g2) / (d1 + d2)))
