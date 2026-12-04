# GATE 2009 MN Q43: is {3x+2y>=15, 2x+3y<=6, x,y>=0} feasible?
# maximise 3x+2y over 2x+3y<=6, x,y>=0 (vertices of that triangle)
verts = [(0, 0), (3, 0), (0, 2)]
for x, y in verts:
    print("vertex", (x, y), "3x+2y =", 3 * x + 2 * y)
print("max of 3x+2y in region =", max(3 * x + 2 * y for x, y in verts), "< 15 -> infeasible")
