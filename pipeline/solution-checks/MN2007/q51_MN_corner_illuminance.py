# Q51: point source, E = I cos(theta)/d^2
import math
E0, h = 40.0, 4.0
I = E0*h**2
r = math.hypot(10, 10)
d = math.hypot(r, h)
cos = h/d
E = I*cos/d**2
print(f"I = {I:.0f} cd, horizontal = {r:.3f} m, d = {d:.3f} m, cos = {cos:.4f}")
print(f"E corner = {E:.3f} lux")
print(f"inverse square only (no cosine): {I/d**2:.3f} lux")
print(f"corner of 10x10 half-distance? using r=10: {I*(h/math.hypot(10,h))/(10**2+h**2):.3f} lux")
print(f"distance ratio corner/below = {d/h:.3f}")
