# GATE 2012 MN Q7: normal and shear stress on a plane at 45 deg to the axis, uniaxial 50 MPa
import math
s1 = 50.0
th = math.radians(45)   # angle between plane normal and the load axis (plane at 45 deg to axis)
sn = s1 * math.cos(th) ** 2
tau = s1 * math.sin(th) * math.cos(th)
print(f"sigma_n = {sn:.2f} MPa, tau = {tau:.2f} MPa")
