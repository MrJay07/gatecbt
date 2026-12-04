# GATE 2018 MN Q32: max Z = 4X + 3Y over the polygon vertices read from the figure
pts = {'O': (0, 0), 'A': (10, 0), 'B': (14, 6), 'C': (3, 13), 'D': (0, 10)}
for k, (X, Y) in pts.items():
    print(k, (X, Y), "Z =", 4*X + 3*Y)
print("max =", max(4*X + 3*Y for X, Y in pts.values()))
print("mistake infeasible (14, 13):", 4*14 + 3*13)
