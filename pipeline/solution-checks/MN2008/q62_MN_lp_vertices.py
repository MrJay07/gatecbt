# GATE 2008 MN Q62: maximise Z = 1600 x1 + 1200 x2 over the vertices of the feasible region
verts = [(0, 0), (3, 13), (8, 6), (12, 0)]
for x1, x2 in verts:
    print(f"({x1},{x2}): Z = {1600 * x1 + 1200 * x2}")
print("max Z =", max(1600 * a + 1200 * b for a, b in verts))
