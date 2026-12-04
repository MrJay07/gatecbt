# GATE 2019 MN Q35: double integral of sqrt(xy - y^2) over triangle (0,0),(10,1),(1,1)
# region: 0 <= y <= 1, y <= x <= 10y ; inner integral = sqrt(y)*(2/3)*(9y)^(3/2) = 18 y^2
import math
# analytic
inner_coeff = math.sqrt(1) * (2/3) * 9**1.5
print(f"inner integral = (2/3)*27*y^2 = {inner_coeff:.4f} y^2 ; outer = {inner_coeff/3:.4f}")
# numeric check (midpoint rule in transformed coordinates x = y + t*9y, t in [0,1])
N = 1500
tot = 0.0
for i in range(N):
    y = (i + 0.5) / N
    for j in range(N):
        t = (j + 0.5) / N
        x = y + 9 * y * t
        tot += math.sqrt(max(x*y - y*y, 0.0)) * 9 * y   # dx = 9y dt
tot /= N * N
print(f"numeric value = {tot:.5f}")
