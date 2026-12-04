# Q41: consistency of y = 2x+3, y = 4x+5, y = 6x+2
import numpy as np
A = np.array([[-2.0, 1], [-4, 1], [-6, 1]])
b = np.array([3.0, 5, 2])
Ab = np.column_stack([A, b])
print("rank A =", np.linalg.matrix_rank(A), " rank [A|b] =", np.linalg.matrix_rank(Ab))
x = (5 - 3) / (2 - 4)
print("lines 1 & 2 meet at x =", x, " y =", 2 * x + 3, "; line 3 gives y =", 6 * x + 2)
