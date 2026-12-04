# GATE 2014 MN Q49 - point source illuminance, cosine law
import math
h, x, EA = 3.0, 4.0, 5.0
I = EA * h**2
d = math.hypot(h, x)
EB = I * (h / d) / d**2
print("I (cd) =", I, " SB =", d, " cos =", h / d)
print("E_B (lux) =", round(EB, 4))
print("mistake, no cosine:", round(I / d**2, 4), "; mistake, cos^2 :", round(I * (h/d)**2 / d**2, 4))
