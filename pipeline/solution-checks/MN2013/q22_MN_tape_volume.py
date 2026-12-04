# GATE 2013 MN Q22: volume correction for a short tape
L_nom, short = 20.0, 0.20
L_true = L_nom - short
k = L_true / L_nom
V_meas = 4000.0
print(f"length factor = {k}")
print(f"true volume = 4000 x {k}^3 = {V_meas*k**3:.2f} m^3")
print(f"linear correction only: {V_meas*k:.2f}; area-type (k^2): {V_meas*k**2:.2f}")
print(f"wrong sign (tape long, (20.2/20)^3): {V_meas*(20.2/20)**3:.2f}")
