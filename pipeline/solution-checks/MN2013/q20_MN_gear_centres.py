# GATE 2013 MN Q20: centre distance of meshing spur gears
m, z1, z2 = 6, 24, 42
d1, d2 = m*z1, m*z2
C = (d1 + d2) / 2
print(f"pitch diameters: {d1} mm, {d2} mm")
print(f"centre distance = ({d1}+{d2})/2 = {C} mm")
print(f"sum of diameters (wrong) = {d1+d2} mm; m*(z2-z1)/... = {m*(z2-z1)}")
