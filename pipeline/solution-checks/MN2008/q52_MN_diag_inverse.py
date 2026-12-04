# GATE 2008 MN Q52: inverse of a diagonal matrix
import numpy as np
A = np.diag([4.0, 2.0, 1.0])
Ai = np.linalg.inv(A)
print(Ai)
print("A @ Ai =\n", A @ Ai)
