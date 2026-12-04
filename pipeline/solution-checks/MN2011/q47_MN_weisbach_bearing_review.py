# Review check, GATE 2011 MN Q.47: Weisbach triangle bearing, and consistency of the printed sides.
import math
def dms(d, m=0, s=0): return d + m/60 + s/3600
def fmt(x):
    x = x % 360; t = round(x * 3600, 2); d = int(t // 3600); r = t - 3600*d; m = int(r // 60); s = r - 60*m; return f"{d}d {m:02d}' {s:05.2f}\""
AB, BC, CA = 3.50, 2.75, 6.20
ACD, BCD, brgAB = dms(179, 14, 33), dms(179, 10, 17), dms(115, 23, 49)
g = (ACD - BCD) * 3600
alpha = BC / AB * g
print(f"gamma = {g:.1f} sec; alpha = (BC/AB) gamma = {alpha:.2f} sec = {fmt(alpha/3600)}")
# exact sine rule (no small-angle approximation)
alpha_exact = math.degrees(math.asin(BC / AB * math.sin(math.radians(g/3600)))) * 3600
print(f"alpha by exact sine rule = {alpha_exact:.3f} sec")
brgAC = brgAB + alpha/3600
brgCD = brgAC + 180 + ACD
print("bearing AC =", fmt(brgAC), "; bearing CD =", fmt(brgCD))
brgBC = brgAB + (alpha + g)/3600
print("check via B: bearing CD =", fmt(brgBC + 180 + BCD))
# angle at C implied by the three printed sides (cosine rule)
cosC = (BC**2 + CA**2 - AB**2) / (2 * BC * CA)
print(f"angle at C from the three sides = {math.degrees(math.acos(cosC)):.3f} deg (measured: {g/3600:.4f} deg)")
optB = dms(114, 41, 49)
need = (optB - (brgAB + 180 + ACD - 360)) * 3600
print(f"option B implies alpha = {need:.1f} sec = {fmt(need/3600)}; difference from computed = {(optB - (brgCD - 360))*3600:.1f} sec")
for k, v in {"A": dms(102, 27, 16), "C": dms(115, 27, 16), "D": dms(179, 14, 16)}.items():
    print(f"option {k}: differs from computed by {(v - (brgCD - 360)):.4f} deg")
