# GATE 2017 MN Q36: two series branches (A-B-C) and (D-E-F) in parallel
RA, RB, RC, RD, RE, RF = 0.98, 0.96, 0.99, 0.84, 0.80, 0.75
R1 = RA*RB*RC
R2 = RD*RE*RF
Rs = 1 - (1 - R1)*(1 - R2)
print(f"upper branch = {R1:.6f}, lower branch = {R2:.6f}")
print(f"system reliability = {Rs:.6f} -> {Rs:.3f}")
print(f"mistake (all six in series) = {R1*R2:.4f}")
# parallel-series (each column A||D, B||E, C||F in series) for comparison
ps = (1-(1-RA)*(1-RD))*(1-(1-RB)*(1-RE))*(1-(1-RC)*(1-RF))
print(f"mistake (pairs in parallel, then series) = {ps:.4f}")
