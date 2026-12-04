# GATE 2017 MN Q39: porosity from bulk volume, wet mass, moisture content, grain density
V, M, w, Gs = 75.0, 180.0, 0.15, 2.6
Md = M / (1 + w)                # dry mass (w on dry-mass basis)
Vs = Md / Gs
n = (V - Vs) / V * 100
print(f"dry mass = {Md:.4f} g, grain volume = {Vs:.4f} cm3, void volume = {V-Vs:.4f} cm3")
print(f"porosity = {n:.4f} % -> {n:.2f}")
Md2 = M * (1 - w); n2 = (V - Md2/Gs)/V*100
print(f"mistake: wet-basis moisture -> {n2:.2f} %")
n3 = (V - M/Gs)/V*100
print(f"mistake: wet mass used as solids -> {n3:.2f} %")
# consistency check: water volume vs void volume
Vw = M - Md
print(f"water = {Vw:.4f} cm3 vs voids = {V - Vs:.4f} cm3 -> degree of saturation = {Vw/(V - Vs)*100:.1f} % (data not physically consistent)")
print(f"formula route: bulk density = {M/V:.4f}, dry density = {M/V/(1+w):.5f}, n = 1 - rho_d/Gs = {(1 - M/V/(1+w)/Gs)*100:.4f} %")
