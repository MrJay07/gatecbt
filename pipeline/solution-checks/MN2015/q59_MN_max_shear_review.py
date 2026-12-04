# Review check, GATE 2015 MN Q59 (key A)
import math
sx, sy, txy = -10.0, 6.0, 2.0   # tension positive; tau_xy +2 (up on +x face, right on +y face)
tmax = math.hypot((sx-sy)/2, txy)
ts = 0.5*math.degrees(math.atan2(-(sx-sy), 2*txy))
tp = 0.5*math.degrees(math.atan2(2*txy, sx-sy))
def tr(th):
    c, s = math.cos(math.radians(2*th)), math.sin(math.radians(2*th))
    return ((sx+sy)/2 + (sx-sy)/2*c + txy*s, -(sx-sy)/2*s + txy*c)
print("tau_max =", tmax, " theta_s =", ts, " theta_p =", tp)
for th in (tp, tp+90, ts, ts-90, ts+90):
    print(round(th, 2), [round(v, 3) for v in tr(th)])
# compression-positive normals with engineering shear sign kept (mixed convention)
print("mixed convention theta_s =", 0.5*math.degrees(math.atan2(-(10-(-6)), 2*txy)))
