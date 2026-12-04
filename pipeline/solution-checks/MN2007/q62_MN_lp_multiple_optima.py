# GATE 2007 MN Q62: LP with multiple optima, evaluate Z at the corner points
corners = [(0, 0), (4, 0), (4, 3), (2, 6), (0, 6)]
def feasible(x1, x2):
    return 2*x1 <= 8 + 1e-9 and 2*x2 <= 12 + 1e-9 and 3*x1 + 2*x2 <= 18 + 1e-9 and x1 >= 0 and x2 >= 0
for x1, x2 in corners:
    print((x1, x2), "feasible" if feasible(x1, x2) else "INFEASIBLE", " Z =", 6*x1 + 4*x2, " 3x1+2x2 =", 3*x1 + 2*x2)
# midpoint of (2,6)-(4,3)
print("midpoint (3, 4.5): Z =", 6*3 + 4*4.5)
