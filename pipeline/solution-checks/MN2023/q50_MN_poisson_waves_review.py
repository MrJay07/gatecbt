# Q50 review: Poisson's ratio from longitudinal and shear travel times in a cylindrical specimen
L = 0.100
tl, ts = 0.025e-3, 0.04e-3
VL, VS = L / tl, L / ts
r2 = (VL / VS) ** 2
print(f"V_L = {VL:.1f} m/s, V_S = {VS:.1f} m/s, (V_L/V_S)^2 = E/G = {r2:.4f}")
nu_bar = r2 / 2 - 1                       # bar: E = rho VL^2, G = rho VS^2, E = 2G(1+nu)
print(f"bar relation nu = E/2G - 1 = {nu_bar:.4f} -> {nu_bar:.2f}")
nu_inf = (r2 - 2) / (2 * (r2 - 1))         # unbounded medium P-wave relation
print(f"unbounded-medium relation nu = {nu_inf:.4f} -> {nu_inf:.2f}")
print(f"inverted ratio in bar relation: {(VS / VL) ** 2 / 2 - 1:.4f}")
print(f"factor 2 dropped (E/G - 1): {r2 - 1:.4f}")
# consistency: with nu = 0.28 the unbounded P velocity would be higher than the bar velocity
nu = nu_bar
print(f"Vp(unbounded)/V_bar for nu=0.28: {((1 - nu) / ((1 + nu) * (1 - 2 * nu))) ** 0.5:.4f}")
