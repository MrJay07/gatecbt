# GATE 2008 MN Q1: trace of a 3x3 matrix = sum of the main-diagonal elements
A = [[2, 2, 3],
     [3, 2, 3],
     [4, 1, 2]]
trace = sum(A[i][i] for i in range(3))
anti = sum(A[i][2 - i] for i in range(3))
print("main diagonal:", [A[i][i] for i in range(3)], "-> trace =", trace)
print("anti-diagonal sum (not the trace):", anti)
