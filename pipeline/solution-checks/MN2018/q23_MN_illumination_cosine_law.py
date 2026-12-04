# GATE 2018 MN Q23: point source on roof; E = I cos(theta)/d^2
import math
EA = 20.0                      # lux directly below (theta = 0)
th = math.radians(40)
c = math.cos(th)
print("cos40 =", round(c, 6), " cos^3 40 =", round(c**3, 6))
EB = EA * c**3
print("E_B = 20 cos^3 40 =", round(EB, 4), "lux")
print("mistake cos only:", round(EA*c, 3), " cos^2:", round(EA*c**2, 3))
