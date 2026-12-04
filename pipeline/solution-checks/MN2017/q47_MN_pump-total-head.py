# GATE 2017 MN Q47: total dynamic head from gauge readings
import math
Q, gam, g = 0.25, 9810.0, 9.81
dd, ds = 0.300, 0.350
pd, ps = 150e3, 20e3
zd, zs = 0.25, 0.0
vd = Q / (math.pi*dd**2/4); vs = Q / (math.pi*ds**2/4)
hp = (pd - ps)/gam; hv = (vd**2 - vs**2)/(2*g); hz = zd - zs
H = hp + hv + hz
print(f"v_d = {vd:.4f} m/s, v_s = {vs:.4f} m/s")
print(f"pressure head = {hp:.4f} m, velocity head diff = {hv:.4f} m, elevation = {hz:.2f} m")
print(f"TDH = {H:.4f} m -> {H:.2f}")
print(f"mistake: velocity heads ignored -> {hp + hz:.2f}")
print(f"mistake: elevation ignored -> {hp + hv:.2f}")
print(f"mistake: suction read as vacuum -> {(pd + ps)/gam + hv + hz:.2f}")
