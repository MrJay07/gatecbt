# Q30 (MN2017): volume between contours 120 m and 195 m, interval 15 m
import math
h = 15.0
A = [1992, 2000, 2008, 2095, 3025, 3054]   # RL 120, 135, 150, 165, 180, 195
trap = h * ((A[0] + A[-1]) / 2 + sum(A[1:-1]))
print(f"Trapezoidal (end-area): 15 x [({A[0]}+{A[-1]})/2 + {sum(A[1:-1])}] = {trap:.1f} m^3")
for i in range(5):
    print(f"  slice {120+15*i}-{135+15*i}: {h*(A[i]+A[i+1])/2:.1f}")
# Prismoidal (Simpson) on 4 intervals + trapezoid on the remaining one
simp_lo = h / 3 * (A[0] + 4*A[1] + 2*A[2] + 4*A[3] + A[4])
last = h * (A[4] + A[5]) / 2
print(f"Prismoidal 120-180 + trapezoid 180-195 = {simp_lo:.1f} + {last:.1f} = {simp_lo+last:.1f}")
simp_hi = h / 3 * (A[1] + 4*A[2] + 2*A[3] + 4*A[4] + A[5])
first = h * (A[0] + A[1]) / 2
print(f"Trapezoid 120-135 + prismoidal 135-195 = {first:.1f} + {simp_hi:.1f} = {first+simp_hi:.1f}")
cone = sum(h / 3 * (A[i] + A[i+1] + math.sqrt(A[i]*A[i+1])) for i in range(5))
print(f"Frustum (cone) formula = {cone:.1f}")
print(f"mistake: sum of all areas x 15 = {h*sum(A):.1f}")
