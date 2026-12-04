# GATE 2011 MN Q29: integral_0^1 sqrt((1+x)/(1-x)) dx
from math import pi, sqrt, cos, sin
# substitute x = sin t: integrand -> (1 + sin t), t from 0 to pi/2
N = 200000
h = (pi/2)/N
I = sum((1 + sin((i+0.5)*h))*h for i in range(N))
print(f"numerical = {I:.6f}; pi/2 + 1 = {pi/2+1:.6f}; pi/2 - 1 = {pi/2-1:.6f}; pi - 1 = {pi-1:.6f}; pi + 1 = {pi+1:.6f}")
