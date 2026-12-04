# GATE 2025 MN Q34 (review) - swell factor from in-situ and broken densities
# Key 0.700 to 0.740: swell factor = V_bank / V_loose = rho_loose / rho_bank (< 1)
rho_bank, rho_loose = 1320.0, 952.0
sf = rho_loose / rho_bank
swell = rho_bank / rho_loose - 1
print(f"swell factor = {rho_loose:.0f}/{rho_bank:.0f} = {sf:.6f} -> {sf:.3f}")
print(f"swell = {swell:.6f} = {100 * swell:.2f}%  check 1/(1+swell) = {1 / (1 + swell):.6f}")
print(f"inverse ratio (bulking factor) = {rho_bank / rho_loose:.6f} -> {rho_bank / rho_loose:.3f}")
print(f"fractional density loss (1320-952)/1320 = {(rho_bank - rho_loose) / rho_bank:.4f}")
print(f"swell given as a fraction = {swell:.3f}")
