# GATE 2007 MN Q67: find A and B from A+B and A-B, then A.B
import numpy as np
S = np.array([[1, -1], [3, 0]], float)   # A + B
D = np.array([[3, 1], [1, 4]], float)    # A - B
A = (S + D) / 2
B = (S - D) / 2
print("A =", A.tolist())
print("B =", B.tolist())
AB = A @ B
print("A.B =", AB.tolist())
print("A.B / (-2) =", (AB / -2).tolist())
print("B.A =", (B @ A).tolist())
