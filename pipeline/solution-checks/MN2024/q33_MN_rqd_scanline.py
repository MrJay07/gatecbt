# GATE 2024 MN Q33: RQD from scanline joint frequency (Priest-Hudson form)
import math
joints = 13          # joints crossing the 2 m scanline (counted from the figure)
L = 2.0              # m
lam = joints / L
rqd = 100 * (0.1 * lam + 1) * math.exp(-0.1 * lam)
print(f"lambda = {joints}/{L} = {lam} per m")
print(f"0.1*lambda + 1 = {0.1*lam+1:.4f}, exp(-0.1*lambda) = {math.exp(-0.1*lam):.6f}")
print(f"RQD = {rqd:.4f} -> {rqd:.2f}")
for n in (12, 14):
    l = n / L
    print(f"  if {n} joints were counted: RQD = {100*(0.1*l+1)*math.exp(-0.1*l):.2f}")
l = 13  # frequency per 1 m by mistake (not dividing by length)
print(f"  using 13 per m (not dividing by 2 m): RQD = {100*(0.1*l+1)*math.exp(-0.1*l):.2f}")
