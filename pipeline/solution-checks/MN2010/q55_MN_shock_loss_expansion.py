# GATE 2010 MN Q55: area doubles; static 60 Pa in, 90 Pa out; linked to Q54 (v1 = 10 m/s)
rho, v1 = 1.2, 10.0
v2 = v1 / 2
pv1, pv2 = 0.5 * rho * v1 ** 2, 0.5 * rho * v2 ** 2
ps1, ps2 = 60.0, 90.0
shock = (ps1 + pv1) - (ps2 + pv2)
print("pv1 =", pv1, "pv2 =", pv2, "; total in =", ps1 + pv1, "total out =", ps2 + pv2)
print("shock loss =", shock, "Pa")
print("Borda-Carnot (1 - A1/A2)^2 * pv1 =", (1 - 0.5) ** 2 * pv1, "Pa")
print("wrong: velocity-pressure drop only =", pv1 - pv2, "; static rise =", ps2 - ps1)
