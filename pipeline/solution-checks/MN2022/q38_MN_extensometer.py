# GATE 2022 MN Q38 - 3-point borehole extensometer: locate the opening discontinuity
r0 = {1: 34.52, 2: 29.04, 3: 43.11}   # May 2, 2021 (initial)
r1 = {1: 40.56, 2: 34.67, 3: 44.78}   # June 1, 2021
d = {k: r1[k] - r0[k] for k in r0}    # collar movement relative to each anchor (mm)
for k in d: print("anchor-%d: change = %.2f mm" % (k, d[k]))
print("zone anchor-1 to anchor-2: %.2f mm" % (d[1] - d[2]))
print("zone anchor-2 to anchor-3: %.2f mm" % (d[2] - d[3]))
print("zone anchor-3 to collar   : %.2f mm" % d[3])
