# GATE 2013 MN Q15: VOD for a given explosive/rock impedance ratio
rho_e, rho_r, Vp, ratio = 1.25, 3.20, 3000.0, 0.5
Zr = rho_r * Vp
VOD = ratio * Zr / rho_e
print(f"rock impedance (SG x Vp) = {Zr:.1f}")
print(f"VOD = {ratio} x {Zr:.1f} / {rho_e} = {VOD:.1f} m/s")
print(f"ratio inverted (2.0): {2.0*Zr/rho_e:.1f} m/s")
print(f"ignoring densities: {ratio*Vp:.1f}; rock/explosive with ratio 1: {Zr/rho_e:.1f}")
