# GATE 2019 MN Q51: Kirsch boundary stress, vertical P, horizontal kP
# sigma_theta = P[(1+k) + 2(1-k) cos 2theta], theta from the horizontal (springline) axis
import math
def st(k, th_deg, P=1.0):
    return P * ((1 + k) + 2 * (1 - k) * math.cos(math.radians(2 * th_deg)))
# A at 45 deg: (1+k)P ; B at sidewall (0 deg): (3-k)P ; (1+k) = 3(3-k) -> k = 2
k = 8 / 4
print(f"k = {k}")
print(f"sigma_A = {st(k,45):.4f} P ; sigma_B = {st(k,0):.4f} P ; ratio = {st(k,45)/st(k,0):.4f}")
print(f"crown (90 deg) = {st(k,90):.4f} P (= 3k-1)")
# mistake: B taken as the crown point (3k-1): (1+k) = 3(3k-1) -> k = 0.5
k2 = 4 / 8
print(f"mistake: using crown stress for B: k = {k2}, ratio check {st(k2,45)/st(k2,90):.4f}")
