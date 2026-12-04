# GATE 2024 MN Q37: natural ventilation pressure from resistance after sealing a district
p = 1150.0            # Pa
Q4 = 3500 / 60        # m3/s
R4 = p / Q4**2
dR = 0.072
R3 = R4 + dR
Qn = 850 / 60
nvp = R3 * Qn**2
print(f"Q = {Q4:.4f} m3/s, R(4 districts) = {R4:.5f} Ns2/m8")
print(f"R(3 districts) = {R3:.5f} Ns2/m8")
print(f"Q (fan stopped) = {Qn:.4f} m3/s, Q^2 = {Qn**2:.3f}")
print(f"NVP = {nvp:.4f} Pa -> {nvp:.2f}")
print(f"mistake, original resistance only: {R4*Qn**2:.2f} Pa")
print(f"mistake, resistance reduced instead of increased: {(R4-dR)*Qn**2:.2f} Pa")
for v in (72.12, 105.56, 144.56):
    print(f"option {v}: would need R = {v/Qn**2:.4f}")
