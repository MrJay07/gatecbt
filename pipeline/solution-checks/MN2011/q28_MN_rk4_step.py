# GATE 2011 MN Q28: one RK4 step, y' = 2x + 3y, y(0) = 1, h = 0.1
from math import exp
f = lambda x, y: 2*x + 3*y
x0, y0, h = 0.0, 1.0, 0.1
k1 = h*f(x0, y0)
k2 = h*f(x0+h/2, y0+k1/2)
k3 = h*f(x0+h/2, y0+k2/2)
k4 = h*f(x0+h, y0+k3)
y1 = y0 + (k1 + 2*k2 + 2*k3 + k4)/6
print(f"k1={k1:.6f} k2={k2:.6f} k3={k3:.6f} k4={k4:.6f}")
print(f"y(0.1) RK4 = {y1:.6f}")
exact = 11/9*exp(3*0.1) - 2*0.1/3 - 2/9
print(f"exact y(0.1) = {exact:.6f}")
print(f"increment only (k-average) = {y1-y0:.4f}; Euler = {y0+k1:.4f}")
