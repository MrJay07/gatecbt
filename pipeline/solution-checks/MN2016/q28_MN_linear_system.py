# GATE 2016 MN Q28 - solve 3x+y+2z=3, 2x-3y-z=-3, x+2y+z=4
import numpy as np
A = np.array([[3, 1, 2], [2, -3, -1], [1, 2, 1]], float)
b = np.array([3, -3, 4], float)
D = np.linalg.det(A)
Ax = A.copy(); Ax[:, 0] = b
print("det A = %.4f, det Ax = %.4f, x = %.4f" % (D, np.linalg.det(Ax), np.linalg.det(Ax) / D))
print("solution (x, y, z) =", np.linalg.solve(A, b))
