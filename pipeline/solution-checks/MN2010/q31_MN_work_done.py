# GATE 2010 MN Q31: W = F . d, F = (50, -50) N, d = (4, 2) m
F = (50.0, -50.0)
d = (4.0, 2.0)
W = F[0] * d[0] + F[1] * d[1]
import math
print(f"W = {W:.1f} J")
print(f"|F||d| = {math.hypot(*F)*math.hypot(*d):.1f} J; ignoring sign of Fy: {50*4+50*2:.1f} J")
