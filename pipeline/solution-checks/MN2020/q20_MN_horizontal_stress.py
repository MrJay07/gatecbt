# GATE 2020 MN Q20: sigma_h = nu/(1-nu) * gamma * z (laterally confined elastic ground)
gamma, nu, z = 25e3, 1/3, 200
sv = gamma * z / 1e6
k = nu / (1 - nu)
print(f"sigma_v = {sv} MPa, k = {k:.4f}, sigma_h = {k*sv:.4f} MPa")
print(f"slip nu*sigma_v = {nu*sv:.4f}; slip using (1-nu)/nu = {sv/k:.4f}")
