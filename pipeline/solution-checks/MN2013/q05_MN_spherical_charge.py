# GATE 2013 MN Q5: maximum length of a "spherical" charge (L/D <= 6)
d_mm = 25.0
ratio = 6.0
L_mm = ratio * d_mm
print(f"L = {ratio} x {d_mm} mm = {L_mm} mm = {L_mm/10:.1f} cm")
for r in (1, 10, 12, 60):
    print(f"  ratio {r}: {r*d_mm/10:.1f} cm")
