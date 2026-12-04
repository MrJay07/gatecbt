# GATE 2019 MN Q53: lifting a 100 kg block with two 10 deg wedges, smooth rollers between wedges,
# mu = 0.3 at A/C (floor) and B/D (wall). Minimum horizontal P on A.
import math
W = 100.0      # kg(f)
a = math.radians(10); mu = 0.3
# Wedge B: roller reaction R normal to the 10 deg interface (up and towards wall D)
# horizontal: N_D = R sin a ; vertical: R cos a = W + mu N_D
R = W / (math.cos(a) - mu * math.sin(a))
ND = R * math.sin(a)
# Wedge A: N_C = R cos a ; P = R sin a + mu N_C
NC = R * math.cos(a)
P = R * math.sin(a) + mu * NC
phi = math.atan(mu)
print(f"R = {R:.4f} kg ; N_D = {ND:.4f} kg ; N_C = {NC:.4f} kg")
print(f"P = {P:.4f} kg -> {P:.1f}")
print(f"check W tan(alpha + phi) = {W*math.tan(a+phi):.4f}, phi = {math.degrees(phi):.4f} deg")
print(f"in newtons: {P*9.81:.2f} N")
# mistakes
print(f"mistake: no friction anywhere: {W*math.tan(a):.4f}")
print(f"mistake: ignore wall friction at D: {W*(math.tan(a)+mu):.4f}")
print(f"mistake: ignore floor friction at C: {W*math.sin(a)/(math.cos(a)-mu*math.sin(a)):.4f}")
