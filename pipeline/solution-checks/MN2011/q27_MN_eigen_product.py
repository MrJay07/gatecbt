# GATE 2011 MN Q27: product of eigenvalues = det(A)
import numpy as np
A = np.array([[3, 2, 5], [2, 2, 1], [1, 5, 4]], float)
det = 3*(2*4-1*5) - 2*(2*4-1*1) + 5*(2*5-2*1)
ev = np.linalg.eigvals(A)
print("cofactor det =", det, " numpy det =", round(np.linalg.det(A), 6))
print("eigenvalues:", np.round(ev, 5), " product =", np.round(np.prod(ev).real, 6))
print("trace (sum of eigenvalues) =", np.trace(A))
