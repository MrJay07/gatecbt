# GATE 2024 MN Q44: rate of rise of water in an inverted cone
import math
D, H = 10.0, 15.0
k = (D / 2) / H                  # r = k h
Q = 300 / 60                     # m3/min
h = 5.0
r = k * h
dVdh = math.pi * r**2            # = pi k^2 h^2
dhdt = Q / dVdh
print(f"r/h = {k:.5f}, r at h=5 = {r:.4f} m")
print(f"dV/dh = pi r^2 = {dVdh:.4f} m2")
print(f"Q = {Q} m3/min, dh/dt = {dhdt:.5f} m/min -> {dhdt:.2f}")
print(f"mistake: 10 m taken as radius -> {Q/(math.pi*(2*h/3)**2):.2f} m/min")
print(f"mistake: Q left in m3/h -> {300/dVdh:.2f} (m/h)")
