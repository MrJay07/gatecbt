# GATE 2011 MN Q49 - mass of concentrate
cu_conc = 1000 * 0.015 * 0.90
print("Cu in concentrate =", cu_conc, "kg;  concentrate = Cu/0.20 =", round(cu_conc / 0.20, 4), "kg")
print("wrong: ignoring recovery 15/0.2 =", 15 / 0.2, "; ratio of concentration =", round(1000 / (cu_conc / 0.2), 3))
