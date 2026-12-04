# Q19 (MN2017): relative bulk strength of booster w.r.t. ANFO
e_b, rho_b = 680.0, 1.25    # cal/g, g/cc
e_a, rho_a = 912.0, 0.81
abs_b = e_b * rho_b
abs_a = e_a * rho_a
rbs = abs_b / abs_a
print(f"ABS booster = 680 x 1.25 = {abs_b:.2f} cal/cc")
print(f"ABS ANFO    = 912 x 0.81 = {abs_a:.2f} cal/cc")
print(f"RBS = {abs_b:.2f}/{abs_a:.2f} = {rbs:.4f}  (ANFO = 100 scale: {rbs*100:.2f})")
print(f"RWS (mistake) = 680/912 = {e_b/e_a:.4f}")
print(f"inverse (mistake) = {1/rbs:.4f}")
