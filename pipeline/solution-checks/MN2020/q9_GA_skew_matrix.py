# GATE 2020 GA Q9: independent entries of a 4x4 skew-symmetric matrix
n = 4
upper = [(i, j) for i in range(1, n + 1) for j in range(1, n + 1) if i < j]
print("independent entries (i<j):", upper)
print("count =", len(upper), "= n(n-1)/2 =", n * (n - 1) // 2)
