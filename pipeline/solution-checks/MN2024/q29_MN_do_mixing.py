# GATE 2024 MN Q29: flow-weighted DO after mixing
Qw = 300 / 86400        # m3/s
Qs = 0.04
DOs, DOw = 8.5, 4.0
mix = (Qs * DOs + Qw * DOw) / (Qs + Qw)
print(f"Qw = {Qw:.6f} m3/s")
print(f"DO mix = {mix:.5f} -> {mix:.2f}")
print(f"simple average = {(DOs + DOw)/2:.2f}; per-day flows mistaken (300 vs 0.04): {(0.04*DOs + 300*DOw)/(300.04):.2f}")
print(f"effluent DO taken as zero: {(Qs * DOs)/(Qs + Qw):.2f}")
