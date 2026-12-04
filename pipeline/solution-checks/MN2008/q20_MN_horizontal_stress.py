# GATE 2008 MN Q20: horizontal stress from vertical stress by Poisson effect (lateral strain = 0)
sv, nu = 10.0, 0.2
k = nu / (1 - nu)
print(f"k = nu/(1-nu) = {nu}/{1-nu} = {k:.3f}")
print(f"sigma_h = k*sigma_v = {k*sv:.2f} MPa   (both horizontal strains zero / plane strain)")
print(f"plane-stress reading (sigma_3 = 0): sigma_h = nu*sigma_v = {nu*sv:.2f} MPa")
