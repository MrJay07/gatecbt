# GATE 2010 MN Q20: ladder 50 N at 45 deg, smooth wall and floor, horizontal string at base
import math
W, th = 50.0, math.radians(45)
L = 1.0
Rw = W * (L / 2) * math.cos(th) / (L * math.sin(th))   # moments about base
N = W
T = Rw
print(f"floor reaction N = {N:.2f} N; wall reaction = {Rw:.2f} N; string tension T = {T:.2f} N")
print("if weight taken at top instead of mid-length:", round(W / math.tan(th), 2))
