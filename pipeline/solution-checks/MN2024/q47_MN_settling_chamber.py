# GATE 2024 MN Q47: gravity settling chamber length (Stokes law)
g = 9.81
d = 50e-6; rho = 2000.0; mu = 1.8e-5; H = 0.5; u = 1.0
vs = g * d**2 * rho / (18 * mu)
t = H / vs
L = u * t
print(f"settling velocity = {vs:.6f} m/s")
print(f"time to fall {H} m = {t:.4f} s")
print(f"minimum length = {L:.4f} m -> {L:.2f}")
vs2 = 9.8 * d**2 * rho / (18 * mu)
print(f"(with g = 9.8: L = {u*H/vs2:.4f})")
vsr = g * (2*d)**2 * rho / (18 * mu)
print(f"mistake: 50 um used as radius -> L = {u*H/vsr:.2f}")
Re = 1.2 * vs * d / mu
print(f"particle Reynolds number (air 1.2 kg/m3) = {Re:.3f} (< 1, Stokes valid)")
