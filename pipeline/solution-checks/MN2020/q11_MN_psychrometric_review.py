# GATE 2020 MN Q11 (review): independent psychrometric check, ASHRAE wet-bulb relation at 101.325 kPa
import math
p = 101.325  # kPa

def pws(t):  # saturation pressure over water, kPa (Hyland-Wexler form, ASHRAE)
    T = t + 273.15
    C8, C9, C10, C11, C12, C13 = -5.8002206e3, 1.3914993, -4.8640239e-2, 4.1764768e-5, -1.4452093e-8, 6.5459673
    return math.exp(C8/T + C9 + C10*T + C11*T**2 + C12*T**3 + C13*math.log(T)) / 1000

def state(tdb, twb):
    ws_star = 0.621945*pws(twb)/(p - pws(twb))
    W = ((2501 - 2.326*twb)*ws_star - 1.006*(tdb - twb)) / (2501 + 1.86*tdb - 4.186*twb)
    h = 1.006*tdb + W*(2501 + 1.86*tdb)
    pw = W*p/(0.621945 + W)
    return W*1000, h, 100*pw/pws(tdb)

for name, tdb, twb in (("inlet", 30, 25), ("outlet", 26, 25)):
    W, h, rh = state(tdb, twb)
    print(f"{name}: DBT {tdb}, WBT {twb}: W = {W:.2f} g/kg, h = {h:.1f} kJ/kg, RH = {rh:.0f} %")
W1, h1, _ = state(30, 25); W2, h2, _ = state(26, 25)
print(f"moisture change = {W2-W1:+.2f} g/kg (rises), enthalpy change = {h2-h1:+.2f} kJ/kg (about constant) -> evaporative cooling (D)")
