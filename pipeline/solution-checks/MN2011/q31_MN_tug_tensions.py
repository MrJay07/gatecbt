# GATE 2011 MN Q31: T1 at 30 deg, T2 at 45 deg either side of the axis, resultant 5000 N along the axis
from math import sin, cos, radians as r
R = 5000.0
T1 = R*sin(r(45))/sin(r(75))
T2 = R*sin(r(30))/sin(r(75))
print(f"T1 = R sin45/sin75 = {T1:.1f} N, T2 = R sin30/sin75 = {T2:.1f} N")
print(f"check transverse: T1 sin30 - T2 sin45 = {T1*sin(r(30)) - T2*sin(r(45)):.2e}")
print(f"check axial: T1 cos30 + T2 cos45 = {T1*cos(r(30)) + T2*cos(r(45)):.1f}")
for name, (a, b) in {"A": (9700, 6831), "B": (6831, 9700), "C": (3660, 2588), "D": (2588, 3660)}.items():
    print(f"option {name}: transverse T1 sin30 - T2 sin45 = {a*sin(r(30)) - b*sin(r(45)):8.1f} N, axial = {a*cos(r(30)) + b*cos(r(45)):8.1f} N")
