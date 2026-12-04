# GATE 2008 MN Q53: homogeneous system, determinant test
import numpy as np
M = np.array([[1, 4, 3], [3, 5, 2], [8, 10, 12]], dtype=float)
print("det =", round(np.linalg.det(M), 6))
for opt, v in (("A", (0, 0, 0)), ("B", (1, -1, 1)), ("C", (2, -1, -2)), ("D", (-3, 0, 1))):
    print(opt, v, "-> M v =", M @ np.array(v, dtype=float))
