# GATE 2007 MN Q77: saturated density (linked to Q76)
G, rw = 2.8, 1000.0
n = 0.15
e_exact = n / (1 - n)
for label, e in (("e exact", e_exact), ("e = 0.176 (Q76 answer)", 0.176)):
    rsat = (G + e) / (1 + e) * rw
    print("%s: rho_sat = %.1f kg/m3" % (label, rsat))
print("check (1-n)G rw + n rw = %.1f" % ((1 - n) * G * rw + n * rw))
print("dry density = %.1f kg/m3" % ((1 - n) * G * rw))
print("solid density G rw = %.1f" % (G * rw))
