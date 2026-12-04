# GATE 2009 MN Q22: sum of eigenvalues = trace
import numpy as np
A = np.array([[1, 2], [1, 0]], dtype=float)
ev = np.linalg.eigvals(A)
print("eigenvalues:", np.round(np.sort(ev), 6))
print("sum =", round(ev.sum().real, 6), " trace =", np.trace(A), " product =", round(np.prod(ev).real, 6), " det =", round(np.linalg.det(A), 6))
