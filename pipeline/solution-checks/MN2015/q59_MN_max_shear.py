# GATE 2015 MN Q59: maximum in-plane shear stress and its direction
import math
# tension positive; figure: 10 MPa compression along x, 6 MPa tension along y,
# shear 2 MPa acting +y on the +x face and +x on the +y face (positive tau_xy)
sx, sy, txy = -10.0, 6.0, 2.0
R = math.hypot((sx - sy) / 2, txy)
print("tau_max = R =", round(R, 4))
thp = 0.5 * math.degrees(math.atan2(2 * txy, sx - sy))
print("principal angle (atan2) =", round(thp, 4))
def sn(t):
    t = math.radians(t); return (sx + sy) / 2 + (sx - sy) / 2 * math.cos(2 * t) + txy * math.sin(2 * t)
def tn(t):
    t = math.radians(t); return -(sx - sy) / 2 * math.sin(2 * t) + txy * math.cos(2 * t)
for th in (-7.0181, 82.9819, 37.9819, -52.0181, 52.0181, 127.9819):
    print(f"theta = {th:9.4f}: sigma_n = {sn(th):8.4f}, tau = {tn(th):8.4f}")
ths = 0.5 * math.degrees(math.atan(-(sx - sy) / (2 * txy)))
print("theta_s from tan(2 theta_s) = -(sx-sy)/(2 txy):", round(ths, 4))
print("mixed convention (compression +, engineering shear): theta_s =",
      round(0.5 * math.degrees(math.atan2(2 * 2.0, 10 - (-6))) + 45, 4))
