"""MN2009 Q17 review: the DGMS severity index is a weighted, exposure-normalised composite of
fatal and serious injuries (a fatality counted as 50 serious bodily injuries, per lakh man-shifts).
Cross-check of the weighting: GATE 2024 MN Q14 (key C, 31.21) uses the same index."""

def si(fatal, serious, manshifts, w=50):
    return (w * fatal + serious) * 1e5 / manshifts

# cross-check against the keyed 2024 item: 2 fatal, 3 serious, 1100 x 300 man-shifts
print(f"2024 check: SI = {si(2, 3, 1100 * 300):.2f} (key 31.21)")
for w in (10, 25, 50, 100):
    print(f"  weight {w:3d}: {si(2, 3, 1100 * 300, w):.2f}")

# illustration used in the solution: same fatalities and exposure, different serious injuries
x = si(1, 10, 3.0e5)
y = si(1, 2, 3.0e5)
print(f"Mine X (1 fatal, 10 serious, 3.0 lakh man-shifts): SI = {x:.2f}")
print(f"Mine Y (1 fatal,  2 serious, 3.0 lakh man-shifts): SI = {y:.2f}")
print("same fatality count and exposure, different index -> SI is not the fatality rate")
