# GATE 2025 MN Q32: airways in parallel, p = R Q^2  ->  1/sqrt(Req) = sum 1/sqrt(Ri)
import math
R = [4.0, 6.25, 9.0]
s = sum(1 / math.sqrt(r) for r in R)
Req = 1 / s**2
print("1/sqrt(Ri) =", [round(1 / math.sqrt(r), 6) for r in R], "sum =", round(s, 6))
print(f"Req = {Req:.6f} -> {Req:.2f} Ns2/m8")
print(f"electrical rule 1/R = sum 1/Ri: {1 / sum(1 / r for r in R):.4f}; series: {sum(R):.2f}")
