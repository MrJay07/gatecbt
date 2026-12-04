# GATE 2025 MN Q28: Hubbert-Willis breakdown pressure, vertical hole, no pore pressure
# Pb = 3*sigma3 - sigma1 + T  ->  sigma1 = 3*sigma3 + T - Pb
T, s3, Pb = 6.0, 8.0, 10.0
s1 = 3 * s3 + T - Pb
print(f"sigma1 = 3*{s3} + {T} - {Pb} = {s1:.2f} MPa")
print(f"sign error on T: {3 * s3 - T - Pb:.2f}; ignoring T: {3 * s3 - Pb:.2f}")
