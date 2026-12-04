# GATE 2011 MN Q47 - Weisbach triangle: bearing of CD
import math
def dms(d, m, s): return d + m / 60 + s / 3600
def todms(x):
    x = x % 360
    d = int(x); m = int((x - d) * 60); s = (x - d - m / 60) * 3600
    if s >= 59.995: s = 0; m += 1
    if m == 60: m = 0; d += 1
    return f"{d}d {m:02d}' {s:05.2f}\""
AB, BC, CA = 3.50, 2.75, 6.20
ACD, BCD = dms(179, 14, 33), dms(179, 10, 17)
brg_AB = dms(115, 23, 49)
gamma = ACD - BCD
print("angle ACB (gamma) =", round(gamma * 3600, 3), "sec")
alpha = math.degrees(math.asin(BC * math.sin(math.radians(gamma)) / AB))
print("angle at A (alpha) = BC/AB * gamma =", round(alpha * 3600, 3), "sec")
brg_AC = brg_AB + alpha
print("bearing AC =", todms(brg_AC))
brg_CA = brg_AC + 180
brg_CD = brg_CA + ACD
print("bearing CD via wire A =", todms(brg_CD))
# via wire B: exterior angle at B = alpha + gamma
brg_BC = brg_AB + alpha + gamma
brg_CD2 = brg_BC + 180 + BCD
print("bearing CD via wire B =", todms(brg_CD2))
# via B with delta = (CA/AB) gamma
delta = CA / AB * gamma
print("bearing CD via B using (CA/AB)gamma =", todms(brg_AB + delta + 180 + BCD))
print("sides check: AB+BC =", AB + BC, "vs CA =", CA)
# what alpha would make option B exact
optB = dms(114, 41, 49)
print("alpha implied by option B =", round(((optB - 180 - ACD) % 360 - brg_AB) * 3600, 2), "sec")
