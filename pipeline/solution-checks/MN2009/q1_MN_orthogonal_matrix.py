# GATE 2009 MN Q1: for an orthogonal matrix A, A^T A = I, so A^T = A^-1
import math
import numpy as np
t = math.radians(30)
A = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])  # rotation (orthogonal)
print("A^T A =\n", np.round(A.T @ A, 12))
print("A^T == A^-1 :", np.allclose(A.T, np.linalg.inv(A)))
print("A^T == -A^-1:", np.allclose(A.T, -np.linalg.inv(A)))
print("A == A^-1   :", np.allclose(A, np.linalg.inv(A)))
print("A == -A^-1  :", np.allclose(A, -np.linalg.inv(A)))
