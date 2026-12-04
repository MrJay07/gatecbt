# GATE 2014 MN Q21 (review): caving height with the gable-shaped (triangular) caved zone of the figure.
# Figure: the void above the seam is a triangle whose base equals the extraction width b and whose apex is at height H.
t, k = 3.0, 1.2
b = 1.0  # any width; it cancels

# k * (b H / 2) = b t + b H / 2  ->  H = 2 t / (k - 1)
H = 2 * t / (k - 1)
print(f"H = 2t/(k-1) = {H:.4f} m")
cave = 0.5 * b * H
print(f"check (b = 1): caved rock in situ = {cave:.2f} m3/m, bulked = {k*cave:.2f} m3/m, space to fill = seam {b*t:.2f} + cavity {cave:.2f} = {b*t + cave:.2f} m3/m")
print(f"swell (k-1) x caved volume = {(k-1)*cave:.2f} = seam void {b*t:.2f}")

# readings / mistakes
print(f"mistake, caved zone taken as a full-width flat-topped block: t/(k-1) = {t/(k-1):.4f} m")
print(f"mistake, measured from the seam floor: H + t = {H + t:.4f} m")
print(f"mistake, dividing by k instead of k-1: 2t/k = {2*t/k:.4f} m")
