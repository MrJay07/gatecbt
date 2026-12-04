# GATE 2018 MN Q2: |4-x  sqrt3; sqrt3  6-x| = 0
import numpy as np
print("characteristic polynomial x^2 - 10x + 21 roots:", np.roots([1, -10, 21]))
print("eigenvalues of [[4, sqrt3],[sqrt3, 6]]:", np.linalg.eigvalsh(np.array([[4, 3**0.5], [3**0.5, 6]])))
for a, b in ((6, 4), (4, 9), (5, 6), (3, 7)):
    print((a, b), [round((4 - x) * (6 - x) - 3, 10) for x in (a, b)])
