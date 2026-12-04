# GATE 2020 MN Q36: water head a coal barrier can hold, plug (punching) shear along the heading perimeter
w, h_, t = 4.0, 2.5, 60.0
tau, FS = 500e3, 10.0
A = w*h_; per = 2*(w + h_)
R_shear = tau*per*t
for g in (9.81, 9.8, 10.0):
    H = R_shear/FS/(1000*g*A)
    print(f"gamma_w = {1000*g/1e3} kN/m3 -> H = {H:.4f} m -> {H:.1f}")
print("shear area =", per*t, "m2; resistance =", R_shear/1e6, "MN; allowable =", R_shear/FS/1e6, "MN")
print("mistake, no FS:", f"{R_shear/(1000*9.81*A):.1f}")
print("mistake, shear on face area only (tau*A/FS):", f"{tau*A/FS/(1000*9.81*A):.1f}")
