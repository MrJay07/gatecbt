# Q5 (MN2017): Cauchy traction T = sigma . n
import math
sxx, syy, txy = 5.0, -10.0, 2.0
nx, ny = math.sqrt(3) / 2, -0.5
Tx = sxx * nx + txy * ny
Ty = txy * nx + syy * ny
print(f"nx={nx:.4f}, ny={ny:.4f}")
print(f"Tx = 5(0.8660) + 2(-0.5) = {Tx:.4f}")
print(f"Ty = 2(0.8660) + (-10)(-0.5) = {Ty:.4f}")
print(f"T = {Tx:.2f} i + {Ty:.2f} j")
# Normal and shear on the plane (extra check)
sn = Tx * nx + Ty * ny
print(f"normal stress on plane = {sn:.4f} MPa")
