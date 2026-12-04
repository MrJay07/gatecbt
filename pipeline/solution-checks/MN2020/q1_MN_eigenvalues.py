# GATE 2020 MN Q1: eigenvalues of [[1,4],[3,2]]
import numpy as np
A = np.array([[1, 4], [3, 2]], dtype=float)
tr, det = np.trace(A), np.linalg.det(A)
print("trace =", tr, " det =", round(det, 6))
print("roots of l^2 - 3l - 10:", np.roots([1, -tr, det]))
print("numpy eigenvalues:", np.linalg.eigvals(A))
