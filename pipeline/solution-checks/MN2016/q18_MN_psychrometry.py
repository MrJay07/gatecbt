# GATE 2016 MN Q18: inlet 38/29 C (dry/wet bulb), outlet 32/29 C, assumed P = 101.325 kPa
import math
P = 101.325  # kPa (any realistic mine pressure gives the same conclusion)
es = lambda t: 0.6105 * math.exp(17.27 * t / (t + 237.3))   # kPa, saturation vapour pressure
def state(td, tw, P=P):
    xs = 0.622 * es(tw) / (P - es(tw))                          # kg/kg at wet bulb saturation
    x = ((2501 - 2.326 * tw) * xs - 1.006 * (td - tw)) / (2501 + 1.86 * td - 4.186 * tw)
    e = x * P / (0.622 + x)
    rh = e / es(td)
    h = 1.006 * td + x * (2501 + 1.86 * td)                     # kJ/kg dry air
    return x, rh, h
for name, (td, tw) in {"inlet": (38, 29), "outlet": (32, 29)}.items():
    x, rh, h = state(td, tw)
    print(f"{name}: td={td} tw={tw}: x = {x*1000:.2f} g/kg, RH = {rh*100:.1f} %, h = {h:.1f} kJ/kg")
x1, _, h1 = state(38, 29); x2, _, h2 = state(32, 29)
print(f"change: dx = {(x2-x1)*1000:+.2f} g/kg (moisture gained), dh = {h2-h1:+.2f} kJ/kg (about constant)")
# sensible cooling 38 -> 32 at constant x1 would give a wet bulb of:
def tw_for(td, x):
    lo, hi = -10.0, td
    for _ in range(80):
        mid = (lo + hi) / 2
        if state(td, mid)[0] < x: lo = mid
        else: hi = mid
    return (lo + hi) / 2
print(f"sensible cooling to 32 C at constant moisture would give tw = {tw_for(32, x1):.2f} C (not 29 C)")
