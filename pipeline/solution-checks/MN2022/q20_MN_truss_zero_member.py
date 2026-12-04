# GATE 2022 MN Q20: force in BD of the roof truss; full method-of-joints solution
# Joint coordinates read from the snapshot (pixels, y up); only the shape matters
import numpy as np
J = {"A": (60, 0), "H": (355, 0), "D": (595, 0), "G": (828, 0), "C": (1130, 0),
     "B": (595, 385), "E": (272, 170), "F": (910, 165)}
M = ["AE", "EB", "BF", "FC", "AH", "HD", "DG", "GC", "EH", "HB", "BD", "BG", "GF"]
names = list(J)
# loads: 5 kN down at B; 2 kN at E normal to AB, pointing into the truss
ax, ay = np.subtract(J["B"], J["A"]); L = np.hypot(ax, ay)
n_in = np.array([ay, -ax]) / L                      # unit normal pointing down-right
loads = {"B": np.array([0.0, -5.0]), "E": 2.0 * n_in}
# unknowns: 13 member forces (tension +), Ax, Ay, Cy
nu = len(M) + 3
Amat = np.zeros((2 * len(names), nu)); bvec = np.zeros(2 * len(names))
for j, m in enumerate(M):
    a, b = m[0], m[1]
    u = np.subtract(J[b], J[a]); u = u / np.linalg.norm(u)
    ia, ib = names.index(a), names.index(b)
    Amat[2 * ia:2 * ia + 2, j] += u          # member pulls joint a towards b when in tension
    Amat[2 * ib:2 * ib + 2, j] -= u
ia, ic = names.index("A"), names.index("C")
Amat[2 * ia, len(M)] = 1; Amat[2 * ia + 1, len(M) + 1] = 1; Amat[2 * ic + 1, len(M) + 2] = 1
for k, F in loads.items():
    i = names.index(k); bvec[2 * i:2 * i + 2] -= F
sol = np.linalg.solve(Amat, bvec)
for m, f in zip(M, sol[:len(M)]):
    print(f"{m}: {f:+.4f} kN")
print("Reactions Ax, Ay, Cy =", np.round(sol[len(M):], 4))
print("Force in BD =", round(sol[M.index('BD')], 6), "kN")
