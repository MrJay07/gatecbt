# GATE 2011 MN Q35 - in situ stresses at the top of a coal seam (gravity loading, full lateral restraint)
g = 9.81
q = 10.0                       # MPa surcharge on top of sandstone
layers = {"sandstone": (50, 2.35, 26.40, 12.5), "shale": (25, 2.15, 20.50, 8.25), "coal": (20, 1.52, 2.41, 0.95)}
w = 0.0
for name in ("sandstone", "shale"):
    t, sg, E, G = layers[name]
    dw = t * sg * 1000 * g / 1e6   # MPa
    print(f"{name}: weight = {t} x {sg} x 9.81/1000 = {dw:.4f} MPa")
    w += dw
sz = q + w
print("overburden weight =", round(w, 4), "MPa;  sigma_z =", round(sz, 4), "MPa")
print("sigma_z if g is forgotten (kN vs MPa slip) =", round(q + (50*2.35 + 25*2.15)/1000, 4))
for name, (t, sg, E, G) in layers.items():
    nu = E / (2 * G) - 1
    k = nu / (1 - nu)
    print(f"{name}: nu = E/2G - 1 = {nu:.5f}, k = nu/(1-nu) = {k:.5f}, sigma_H = {k*sz:.4f} MPa")
nu = 0.24
k = nu / (1 - nu)
print("shale nu rounded to 0.24: k =", round(k, 5), " sigma_H =", round(k * sz, 4))
