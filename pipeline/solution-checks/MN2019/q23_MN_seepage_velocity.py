# GATE 2019 MN Q23: average linear (seepage) velocity v = K*i/n_e
K = 3.5e-3      # m/s
i = 0.00423     # m/m
n = 0.20        # porosity (taken as effective porosity)
q = K * i                      # Darcy flux (specific discharge), m/s
v = q / n                      # average linear velocity, m/s
print(f"Darcy flux q = K*i = {q:.6e} m/s = {q*1000:.6f} mm/s")
print(f"average linear velocity v = q/n = {v:.6e} m/s = {v*1000:.6f} mm/s -> {v*1000:.3f}")
print(f"mistake: multiply by n instead of divide: {q*n*1000:.6f} mm/s")
