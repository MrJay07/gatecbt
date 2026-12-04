# GATE 2013 MN Q36: one simplex iteration (maximisation)
from fractions import Fraction as F
# rows: [X1, X2, X3, X4, RHS]
Z  = [F(-1), F(0), F(1), F(0), F(6)]
r2 = [F(1, 3), F(1), F(1, 3), F(0), F(2)]   # basic X2
r4 = [F(7, 3), F(0), F(-2, 3), F(1), F(2)]  # basic X4
enter = 0  # X1 has the only negative Z-row entry
ratios = {"X2": r2[4] / r2[enter], "X4": r4[4] / r4[enter]}
print("ratios:", {k: str(v) for k, v in ratios.items()})
piv = r4
newpiv = [x / piv[enter] for x in piv]
newZ = [z - Z[enter] * p for z, p in zip(Z, newpiv)]
new2 = [a - r2[enter] * p for a, p in zip(r2, newpiv)]
print("new X1 row:", [str(x) for x in newpiv])
print("new X2 row:", [str(x) for x in new2])
print("new Z row :", [str(x) for x in newZ])
print(f"new Z = {newZ[4]} = {float(newZ[4]):.5f}")
print("all Z-row entries >= 0 (optimal):", all(x >= 0 for x in newZ[:4]))
