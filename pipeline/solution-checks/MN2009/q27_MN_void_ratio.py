# GATE 2009 MN Q27: void ratio from grain density and dry bulk density
rho_s, rho_d = 3.0, 2.7  # g/cc
n = 1 - rho_d / rho_s
e = n / (1 - n)
print(f"porosity n = {n:.4f} = {n*100:.1f} %")
print(f"void ratio e = rho_s/rho_d - 1 = {rho_s/rho_d - 1:.4f} = {e*100:.1f} %")
