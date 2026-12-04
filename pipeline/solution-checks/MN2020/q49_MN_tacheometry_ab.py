# GATE 2020 MN Q49: stadia distances and length AB from bearings (cosine rule)
import math
K, Cc = 100.0, 0.0
PA = K*1.2 + Cc; PB = K*1.4 + Cc
ang = math.radians(210 - 135)
AB = math.sqrt(PA**2 + PB**2 - 2*PA*PB*math.cos(ang))
print("PA =", PA, "PB =", PB, "; included angle =", 210-135, "deg")
xa, ya = PA*math.sin(math.radians(210)), PA*math.cos(math.radians(210))
xb, yb = PB*math.sin(math.radians(135)), PB*math.cos(math.radians(135))
print("coords A (E,N) =", round(xa, 4), round(ya, 4), "; B =", round(xb, 4), round(yb, 4))
print("AB =", round(AB, 4), "; by coords =", round(math.hypot(xa-xb, ya-yb), 4), f"-> {AB:.1f}")
print("mistake, angle 345 deg (same cosine) =", round(math.sqrt(PA**2 + PB**2 - 2*PA*PB*math.cos(math.radians(345))), 1),
      "; using 105 deg:", round(math.sqrt(PA**2 + PB**2 - 2*PA*PB*math.cos(math.radians(105))), 1))
