# GATE 2011 MN Q10: faces in a bord-and-pillar development district with n headings
# n heading faces + 2 faces in each of the (n-1) split/cross-cut positions = 3n - 2
for n in range(2, 9):
    print(f"n = {n}: faces = 3n - 2 = {3*n-2}")
print("n for 13 faces:", (13+2)/3)
