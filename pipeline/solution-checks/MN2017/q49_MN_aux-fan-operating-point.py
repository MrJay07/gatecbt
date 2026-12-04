# GATE 2017 MN Q49: auxiliary fan in 100 m x 0.6 m duct, operating point
import math
k, L, d = 0.0066, 100.0, 0.6
C = math.pi*d; A = math.pi*d**2/4
Rd = k*C*L/A**3
print(f"perimeter = {C:.5f} m, area = {A:.5f} m2, A^3 = {A**3:.6f}")
print(f"duct resistance R = {Rd:.4f} Ns2/m8")
# 5Q^2 - 250Q + 1000 = R Q^2  ->  (R-5)Q^2 + 250Q - 1000 = 0
a, b, c = Rd - 5, 250.0, -1000.0
Q = (-b + math.sqrt(b*b - 4*a*c)) / (2*a)
print(f"Q = {Q:.4f} m3/s -> {Q:.2f}")
print(f"check: fan p = {5*Q*Q - 250*Q + 1000:.3f} Pa, duct p = {Rd*Q*Q:.3f} Pa")
# mistakes
R2 = k*C*L/A**2
a2 = R2 - 5; Q2 = (-b + math.sqrt(b*b - 4*a2*c))/(2*a2)
print(f"mistake: R = kCL/A^2 = {R2:.4f} -> Q = {Q2:.2f}")
Qfree = (250 - math.sqrt(250**2 - 4*5*1000)) / (2*5)
print(f"mistake: free delivery (fan pressure = 0) -> Q = {Qfree:.2f}")
