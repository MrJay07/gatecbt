# GATE 2013 MN Q54-55: water and solids in a saturated cut-and-fill lift
w, l, h, n = 4.6, 46.0, 3.0, 0.35
gam, g = 15.86, 9.81     # kN/m3 (saturated bulk unit weight of fill), m/s2
V = w * l * h
Vw = n * V
print(f"fill volume = {V:.2f} m3")
print(f"Q54: water volume = {n} x {V:.2f} = {Vw:.2f} m3")
Mtot = gam * V / g       # kN / (m/s2) -> t
Mw = Vw * 1.0            # t (1 t/m3)
print(f"total saturated mass = {gam}*{V:.2f}/{g} = {Mtot:.3f} t")
print(f"Q55: mass of solids = {Mtot:.3f} - {Mw:.3f} = {Mtot - Mw:.2f} t")
print(f"check with g = 9.8: {gam*V/9.8 - Mw:.2f} t")
# other readings
import math
wt = w / math.sin(math.radians(80))
print(f"true-thickness reading: horizontal width {wt:.4f} m -> water {n*wt*l*h:.2f} m3 (not offered)")
print(f"dry-unit-weight reading: solids = {Mtot:.2f} t (not offered)")
print(f"solids volume = {(1-n)*V:.2f} m3; implied solids density = {(Mtot-Mw)/((1-n)*V):.4f} t/m3")
print(f"particle-unit-weight reading: solids = {gam/g*(1-n)*V:.2f} t (not offered)")
print(f"g = 10 reading: {gam*V/10 - Mw:.2f} t")
