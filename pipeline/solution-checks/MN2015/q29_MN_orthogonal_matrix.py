# GATE 2015 MN Q29
import numpy as np
A = np.array([[-4, 2, 4], [4, 4, 2], [2, -4, 4]]) / 6
print("A A^T =\n", np.round(A @ A.T, 10))
print("symmetric?", np.allclose(A, A.T), " skew-symmetric?", np.allclose(A, -A.T),
      " diagonal?", np.allclose(A, np.diag(np.diag(A))))
print("det A =", round(np.linalg.det(A), 10))
