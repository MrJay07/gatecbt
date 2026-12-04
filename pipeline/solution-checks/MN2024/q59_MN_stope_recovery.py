# GATE 2024 MN Q59: ore recovery of a stope block (longitudinal section)
import math
H = 60.0          # level interval
R = 6.25          # corner radius
op = 2.5          # opening through crown/sill pillar
cp = 3.0          # crown and sill pillar thickness
rib = 4.0         # rib pillar width (block boundary at its centre line)
w = 2 * R + op                     # stope width
h = H - 2 * cp                     # stope height between crown and sill pillars
corner = R**2 * (1 - math.pi / 4)  # area cut off at one rounded corner
stope = w * h - 4 * corner
openings = 2 * op * cp
mined = stope + openings
block = (w + rib) * H
rec = mined / block * 100
print(f"stope width = {w} m, stope height = {h} m")
print(f"one corner fillet = {corner:.4f} m2, four = {4*corner:.4f} m2")
print(f"stope body = {stope:.4f} m2, openings = {openings} m2, mined = {mined:.4f} m2")
print(f"block = {w+rib} x {H} = {block} m2")
print(f"recovery = {rec:.4f} % -> {rec:.2f}")
print(f"mistake (openings left out): {stope/block*100:.2f} %")
print(f"mistake (full 4 m rib each side in block): {mined/((w+2*rib)*H)*100:.2f} %")
print(f"mistake (stope only, no pillar in block): {mined/(w*H)*100:.2f} %")
