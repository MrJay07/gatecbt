# GATE 2008 MN Q25: inset height for a 15 m object, shaft width D = 7 m, object at 45 deg
import math
L, D, th = 15.0, 7.0, math.radians(45)
# Rigorous geometry of the figure: lower end on the inset floor, object passes the shaft-side
# top corner of the inset (height H), upper end against the far shaft wall.
H45 = L * math.sin(th) - D * math.tan(th)
print(f"at 45 deg: H = L sin45 - D tan45 = {L*math.sin(th):.4f} - {D*math.tan(th):.4f} = {H45:.4f} m")
# worst position over all angles (ladder-round-a-corner): H = (L^(2/3) - D^(2/3))^(3/2)
Hmax = (L**(2/3) - D**(2/3))**1.5
thc = math.degrees(math.acos((D / L)**(1/3)))
print(f"worst angle {thc:.1f} deg: H = {Hmax:.4f} m")
# Reconstruction matching option (C): object from the floor point H from the shaft (foot of the
# 45 deg line) to the far side at height H:  H^2 + (H + D)^2 = L^2
a, b, c = 2.0, 2 * D, D * D - L * L
Hc = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
print(f"H^2 + (H+D)^2 = L^2 -> H = {Hc:.4f} m")
print(f"check: sqrt(H^2+(H+D)^2) = {math.hypot(Hc, Hc + D):.4f} m")
print(f"other combinations: L sin45 = {L*math.sin(th):.3f}, (L-D) sin45 = {(L-D)*math.sin(th):.3f}")
