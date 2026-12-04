# GATE 2017 MN Q41: load hung from two symmetric ropes; T = mg / (2 cos(theta)), tan(theta) = (d/2)/h
import math
m, g, d = 1.0, 9.81, 1.0
for h in [4.0, 2.0, 1.0, 0.5, 0.25, 0.1]:
    th = math.atan((d/2)/h)
    T = m*g/(2*math.cos(th))
    print(f"h/d = {h/d:5.2f}: theta = {math.degrees(th):6.2f} deg, T/mg = {T/(m*g):.4f}")
