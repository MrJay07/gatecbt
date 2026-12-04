# GATE 2020 MN Q11: moisture content and enthalpy at inlet (30/25) and outlet (26/25), p = 101.325 kPa
import math
p = 101.325
def ps(t):  # saturation vapour pressure, kPa (Magnus/Tetens form)
    return 0.6108 * math.exp(17.27 * t / (t + 237.3))
def state(td, tw):
    pw = ps(tw)
    ws = 0.622 * pw / (p - pw)                       # saturation moisture at wet bulb
    w = ((2501 - 2.326 * tw) * ws - 1.006 * (td - tw)) / (2501 + 1.86 * td - 4.186 * tw)  # ASHRAE
    h = 1.006 * td + w * (2501 + 1.86 * td)
    pv = w * p / (0.622 + w)
    rh = pv / ps(td)
    return w, h, rh
for name, td, tw in [("inlet", 30, 25), ("outlet", 26, 25)]:
    w, h, rh = state(td, tw)
    print(f"{name}: tdb={td}, twb={tw}: moisture = {w*1000:.3f} g/kg, enthalpy = {h:.2f} kJ/kg, RH = {rh*100:.1f} %")
