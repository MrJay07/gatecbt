# GATE 2018 MN Q19 (review): 34 m measured along the dip of the seam = slope distance on the seam.
import math

dz, s = 70 - 60, 34.0
dip = math.degrees(math.asin(dz / s))
plan = math.sqrt(s**2 - dz**2)
print(f"sin(dip) = {dz/s:.5f}  dip = {dip:.4f} deg  -> {dip:.2f}")
print(f"check: plan spacing = {plan:.3f} m, atan(10/plan) = {math.degrees(math.atan(dz/plan)):.4f} deg")
print(f"mistake plan reading atan(10/34) = {math.degrees(math.atan(dz/s)):.4f} deg")
print(f"mistake acos(10/34) = {math.degrees(math.acos(dz/s)):.4f} deg")
print("key range 16.5 to 17.5 contains", round(dip, 2), ":", 16.5 <= dip <= 17.5)
