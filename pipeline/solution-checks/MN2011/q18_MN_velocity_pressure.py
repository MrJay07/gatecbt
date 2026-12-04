# GATE 2011 MN Q18: total 20 mm wg, static 10 mm wg, rho = 1.2 kg/m3
from math import sqrt
rho = 1.2
for g in (9.81, 9.80):
    pv = (20-10)*g          # 1 mm water gauge = g Pa (rho_w = 1000)
    v = sqrt(2*pv/rho)
    print(f"g={g}: pv = {pv:.2f} Pa, v = sqrt(2 pv/rho) = {v:.3f} m/s")
pt = 20*9.81
print(f"mistake: using total pressure 20 mm -> v = {sqrt(2*pt/rho):.2f} m/s ; forgetting factor 2 -> {sqrt(10*9.81/rho):.2f} m/s")
for vopt in (14.08, 12.78, 8.53, 6.24):
    pv = 0.5*rho*vopt**2
    print(f"option v = {vopt}: implied pv = {pv:.1f} Pa = {pv/9.81:.2f} mm wg")
