# GATE 2008 MN Q39: pulp density of a sand-water slurry
Cw, rs, rw = 0.60, 3000.0, 1000.0
rp = 1.0 / (Cw / rs + (1 - Cw) / rw)
print("pulp density = %.2f kg/m3" % rp)
print("volume fraction of solids = %.4f" % ((Cw / rs) * rp))
print("mistake (weighted mean of densities) = %.1f" % (Cw * rs + (1 - Cw) * rw))
# solids content (wt) that each wrong option would imply
for opt, r in (("A", 1380), ("B", 1420), ("C", 1560)):
    print("option %s %d kg/m3 -> Cw = %.3f" % (opt, r, (1 - rw / r) / (1 - rw / rs)))
