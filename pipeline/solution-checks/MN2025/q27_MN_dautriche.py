# GATE 2025 MN Q27: D'Autriche method, D = Df * l / (2 L)  ->  L = Df * l / (2 D)
D = 10500.0   # m/s explosive
Df = 7000.0   # m/s detonating fuse
l = 1.0       # m between fuse ends in the charge
L = Df * l / (2 * D)
print(f"time for detonation to travel 1 m in charge = {l / D * 1e6:.3f} us")
print(f"L = {L:.4f} m -> {L:.2f}")
print(f"without factor 2: {Df * l / D:.4f}; inverted ratio: {D * l / (2 * Df):.4f}")
