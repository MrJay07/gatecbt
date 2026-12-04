# GATE 2022 MN Q58 - horizontal illuminance at floor centre from 4 corner luminaires
import math
L, W, H = 8.0, 6.0, 4.0
flux = 100 * 100.0                 # lm per luminaire
I = flux / (4 * math.pi)           # cd, uniform sphere
r = math.hypot(L / 2, W / 2)       # horizontal offset
d = math.hypot(r, H)
cos_t = H / d
E1 = I * cos_t / d**2
E = 4 * E1
print("I = %.4f cd, horizontal offset = %.1f m, d = %.4f m, cos = %.4f" % (I, r, d, cos_t))
print("E per luminaire = %.4f lx, total = %.4f lx -> %.2f" % (E1, E, E))
print("mistake: no cosine -> %.2f lx; I = flux (not /4pi) -> %.1f" % (4 * I / d**2, 4 * flux * cos_t / d**2))
