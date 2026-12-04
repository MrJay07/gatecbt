# GATE 2016 GA Q1: volume of a sphere of diameter 1 vs a cube of side 1
import math
d = 1.0
Vs = math.pi * d**3 / 6
Vc = 1.0**3
print(f"sphere: pi d^3/6 = {Vs:.4f}; cube: {Vc:.4f}; sphere {'<' if Vs < Vc else '>='} cube")
