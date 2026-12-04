# GATE 2008 MN Q74-75: true dip from two apparent dips (boreholes A, B, C on a seam)
import math
def unit(az):
    r = math.radians(az)
    return math.sin(r), math.cos(r)          # (east, north)
# AB: S40W (azimuth 220), falls 1 in 5;  AC: S30E (azimuth 150), falls 1 in 3
d1, s1 = unit(220), -1 / 5
d2, s2 = unit(150), -1 / 3
# seam elevation z = a*E + b*N ; solve the 2x2 system
det = d1[0] * d2[1] - d1[1] * d2[0]
a = (s1 * d2[1] - d1[1] * s2) / det
b = (d1[0] * s2 - s1 * d2[0]) / det
grad = math.hypot(a, b)
dip_e, dip_n = -a / grad, -b / grad          # down-dip unit vector
az = math.degrees(math.atan2(dip_e, dip_n)) % 360
print(f"up-dip gradient vector (E, N) = ({a:.5f}, {b:.5f})")
print(f"down-dip azimuth = {az:.2f} deg -> S {180 - az:.2f} E")
print(f"true gradient tan(dip) = {grad:.5f} -> 1 in {1/grad:.3f}; dip = {math.degrees(math.atan(grad)):.2f} deg")
# plan construction with the drawn lengths: B and C are both 1 unit below A -> BC is a strike line
B = (5 * d1[0], 5 * d1[1]); C = (3 * d2[0], 3 * d2[1])
print(f"drop A->B = {5/5}, drop A->C = {3/3} (same level, so BC is strike)")
bc = (C[0] - B[0], C[1] - B[1])
dist = abs(B[0] * bc[1] - B[1] * bc[0]) / math.hypot(*bc)
strike = math.degrees(math.atan2(bc[0], bc[1])) % 360
print(f"strike BC azimuth = {strike:.2f} deg; perpendicular A to BC = {dist:.3f} -> 1 in {dist:.3f}")
# apparent-dip check
for name, az_l, s in (("AB", 220, 1/5), ("AC", 150, 1/3)):
    ang = abs(az_l - az)
    print(f"check {name}: tan(true)*cos({ang:.2f}) = {grad*math.cos(math.radians(ang)):.5f} vs {s:.5f}")
# opposite-sense reading (C above A): not an option, supports the 'both fall' reading
det2 = det
a2 = (s1 * d2[1] - d1[1] * (-s2)) / det2
b2 = (d1[0] * (-s2) - s1 * d2[0]) / det2
g2 = math.hypot(a2, b2)
az2 = math.degrees(math.atan2(-a2 / g2, -b2 / g2)) % 360
print(f"(if AC rose instead: dip azimuth {az2:.1f} deg, gradient 1 in {1/g2:.2f})")
