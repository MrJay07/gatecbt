# GATE 2018 MN Q19: contours RL 60 and 70 m, 34 m apart measured along the dip
import math
dh, s = 70 - 60, 34.0
print(f"34 m horizontal (plan) distance : dip = atan(10/34) = {math.degrees(math.atan(dh / s)):.4f} deg")
print(f"34 m inclined distance on seam  : dip = asin(10/34) = {math.degrees(math.asin(dh / s)):.4f} deg")
print(f"wrong: acos(10/34) = {math.degrees(math.acos(dh / s)):.4f} deg, atan(34/10) = {math.degrees(math.atan(s / dh)):.4f} deg")
