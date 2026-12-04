# GATE 2010 MN Q54: centre velocity 12.5 m/s, method (profile) factor 0.80, rho = 1.2 kg/m3
rho, vc, k = 1.2, 12.5, 0.80
v = k * vc
pv = 0.5 * rho * v ** 2
print("mean velocity =", v, "m/s; velocity pressure =", pv, "Pa")
print("using centre velocity:", 0.5 * rho * vc ** 2, "Pa")
