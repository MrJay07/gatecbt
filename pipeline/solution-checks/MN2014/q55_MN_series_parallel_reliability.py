# GATE 2014 MN Q55 - two series branches in parallel
RA, RB, RC, RD = 0.6, 0.6, 0.5, 0.5
r1, r2 = RA * RB, RC * RD
R = 1 - (1 - r1) * (1 - r2)
print("branch AB =", round(r1, 4), " branch CD =", round(r2, 4), " system =", round(R, 4))
print("mistake, all in series:", round(RA*RB*RC*RD, 4), "; branches added:", round(r1 + r2, 4))
print("mistake, parallel pairs then series:", round((1-(1-RA)*(1-RC))*(1-(1-RB)*(1-RD)), 4))
