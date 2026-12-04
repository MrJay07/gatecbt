# GATE 2010 MN Q27: volume of tetrahedron (0,0,0),(1,0,0),(0,1,0),(0,0,1)
import random
M = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
       + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
print("det =", det, "; volume = |det|/6 =", abs(det) / 6)
random.seed(1)
n = 1_000_000
hit = sum(1 for _ in range(n) if random.random() + random.random() + random.random() <= 1)
print(f"Monte Carlo volume ~ {hit/n:.4f}")
