# GATE 2021 MN Q19: dimensional analysis p = k * n^a * D^b * rho^c
# dimensions [M, L, T]: p = M L^-1 T^-2, n = T^-1, D = L, rho = M L^-3
import numpy as np
A = np.array([[0, 0, 1],     # M: a*0 + b*0 + c*1 = 1
              [0, 1, -3],    # L: b - 3c = -1
              [-1, 0, 0]])   # T: -a = -2
rhs = np.array([1, -1, -2])
a, b, c = np.linalg.solve(A, rhs)
print(f"exponents: n^{a:.0f} D^{b:.0f} rho^{c:.0f}")
# power check: P = p*Q, Q ~ n D^3
print(f"power exponents: n^{a+1:.0f} D^{b+3:.0f} rho^{c:.0f}")
